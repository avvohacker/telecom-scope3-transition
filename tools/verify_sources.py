#!/usr/bin/env python3
"""Verify source cards by downloading PDFs and checking SHA-256, byte size, and page count.

Also supports --output-state to generate verification-state.json.

Some publishers serve the file only to a real browser session and answer a
scripted client with 403. For those cards the repository records the download
in docs/sources/external-observations.json: the key, the address, the date, the
method that took the file, its SHA-256, byte count and page count. The verdict
for such a card is `ok-external` when the card declares the same hash and byte
count, `mismatch` when it does not. The automated fetcher cannot repeat the
download, and the register says so.

Run contract (2026-12-10): the full register is 138 cards. Measured on
2026-12-10 the whole sequential run took 357 seconds: 94 cards answer
`ok`, 19 are settled offline from recorded browser downloads, 4 are web
pages, 3 declare no public document, and the remaining 18 answer
`unreachable` or `wrong-endpoint` - mostly publisher blocks (403) that no
wait removes. One card alone (freitag-ict-climate-critique-2021) took
60.6 seconds: a landing page that times out twice at 30 seconds and is
then retried as a download. The time goes to (a) the number of cards,
(b) the fixed 1-second pause before each direct download (94 seconds of
the 357), and (c) slow hosts and large files (cellnex-2024: 24.8 seconds
for 44.2 MB). It does not go to one dead card: no card waits forever,
because every request has a timeout.

So the run is split into blocks: `--chunk-size N --chunk-index K` checks
the K-th block of N neighbouring cards in `collect_keys()` order, prints
the elapsed seconds per card and a block summary, and exits 0 only when
every card in the block reached the end. A block that is not run is
reported as not run; nothing is skipped silently. `--timeout` is the one
wait for every HTTP request (default 30 seconds, the value the script
always used); lowering it trades slow-but-real answers for speed and
must be declared in the run log.

`--output-report PATH` writes a JSON run report: one row per card in the
block with key, address, verdict, the HTTP reason when the answer is not
`ok`, and seconds; plus the run date, the per-request timeout used, the
verdict counts, and `unchecked`: how many of the register's cards were
outside this block and therefore not checked by this run. The report is
the honest summary a schedule or a page can publish; the console is only
for a person watching.

`--output-markdown PATH` writes the same run as a Markdown report with one
row per checked card (key, address, verdict, reason or `ok`) and the run
date in the header. The workflow merges the four block reports into the
versioned file `docs/reports/verify-sources.md` before it exits, so every
run leaves the proof inside the repository, not only in an artifact that
needs credentials to download. The JSON artifact stays as an extra.
"""

import argparse
import datetime
import hashlib
import http.cookiejar
import json
import os
import re
import sys
import time
import urllib.request
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse

# --- Paths ---
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES_DIR = os.path.join(PROJECT_ROOT, "sources")
DOCS_SOURCES_DIR = os.path.join(PROJECT_ROOT, "docs", "sources")
CACHE_DIR = os.path.join(PROJECT_ROOT, "sources_cache")
OBSERVATIONS_FILE = os.path.join(DOCS_SOURCES_DIR, "external-observations.json")

# Many publishers answer a scripted client with 403 and serve the file to a
# browser, so the download identifies itself as one. The cards record that.
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/126.0 Safari/537.36"
)

# Some registers, the EU Publications Office among them, answer only when the
# request asks for a PDF; HTML stays acceptable for a landing page.
DOWNLOAD_HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept": "application/pdf, text/html;q=0.9, */*;q=0.8",
    "Accept-Language": "eng, en;q=0.9",
}

# One wait for every HTTP request, in seconds (connect and read). It was
# the literal 30 in five places; it is one named value now so a faster run
# is a declared choice, not a hidden edit. Lowering it can turn a slow
# real answer into `unreachable`, so a run that lowers it must say so.
REQUEST_TIMEOUT = 30

# Pause before a direct download, in seconds. It spaces the requests to
# one host; it is not part of any verdict.
DOWNLOAD_PAUSE = 1.0

os.makedirs(CACHE_DIR, exist_ok=True)


PAGE_OBJECT = re.compile(r"/Type\s+/Page(?!s)")
KIDS = re.compile(r"/Kids\s*\[(.*?)\]", re.S)
REFERENCE = re.compile(r"(\d+)\s+\d+\s+R")


def count_pdf_pages(data):
    """Count the pages the page tree reaches, not the page objects in the file.

    A PDF updated in place can still carry a page object that no /Kids array
    points to: the object is no longer a page of the document, and counting it
    overstates the page count. When the tree can be read, only the pages it
    references are counted; when it cannot, the object scan is the fallback,
    as it is for PDFs whose objects live in compressed object streams.
    """
    try:
        text = data.decode("latin-1")
    except Exception:
        return None
    objects = re.findall(r"(\d+)\s+\d+\s+obj(.*?)endobj", text, re.S)
    # `/Type /Pages` is the page tree, not a page: it must not be counted.
    pages = {int(number) for number, body in objects if PAGE_OBJECT.search(body)}
    if not pages:
        return None
    children = set()
    for _, body in objects:
        for kids in KIDS.findall(body):
            children.update(int(reference) for reference in REFERENCE.findall(kids))
    reached = pages & children
    if reached:
        return len(reached)
    return len(pages)


def front_matter_value(fm_text, name, quoted=r'[^"]*', bare=r'\S+'):
    """Return the value of `name:` from the front matter, or None.

    Reads `name: value` and `name: "value"` alike, with or without a space
    after the colon. The pattern is anchored to the start of a line, so `url`
    never matches the `file_url` line. `quoted` is the pattern inside the
    quotes, `bare` the pattern of an unquoted value.
    """
    pattern = r'^%s\s*:\s*"(%s)"|^%s\s*:\s*(%s)' % (
        re.escape(name), quoted, re.escape(name), bare)
    m = re.search(pattern, fm_text, re.MULTILINE)
    if not m:
        return None
    return m.group(1) if m.group(1) is not None else m.group(2)


def parse_front_matter(filepath):
    """Parse YAML front matter from .md file.

    Handles both quoted (key: "value") and unquoted (key: value) fields.
    """
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    except Exception:
        return None

    mm = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not mm:
        return None

    fm_text = mm.group(1)
    fields = {}

    # title, url and file_url share one reader. A quoted value keeps its
    # spaces; an unquoted URL stops at the first space. ITU download links carry
    # "!!" in the query, so their cards quote them.
    title = front_matter_value(fm_text, "title")
    if title is not None:
        fields["title"] = title

    url = front_matter_value(fm_text, "url", quoted=r'https?[^"]*', bare=r'https?\S+')
    if url is not None:
        fields["url"] = url

    file_url = front_matter_value(fm_text, "file_url", quoted=r'https?[^\s"]+',
                                  bare=r'https?[^\s"]+')
    if file_url is not None:
        fields["file_url"] = file_url

    # file_status: a marker the card sets when the publisher serves no public
    # document, so no download is attempted and no hash is compared.
    file_status = front_matter_value(fm_text, "file_status", quoted=r'[a-z-]+',
                                     bare=r'[a-z-]+')
    if file_status is not None:
        fields["file_status"] = file_status

    # source_type: web-page marks a source that is a page, not a file. There is
    # nothing to hash, so the card is verified by reading the page.
    source_type = front_matter_value(fm_text, "source_type", quoted=r'[a-z-]+',
                                     bare=r'[a-z-]+')
    if source_type is not None:
        fields["source_type"] = source_type

    # bytes: unquoted integer
    m = re.search(r'bytes\s*:\s*(\d+)', fm_text)
    if m:
        fields["bytes"] = int(m.group(1))

    # sha256: may have surrounding quotes or not
    m = re.search(r'sha256\s*:\s*"?([a-f0-9]{64})"?', fm_text)
    if m:
        fields["sha256"] = m.group(1)

    # pages: unquoted integer
    m = re.search(r'pages\s*:\s*(\d+)', fm_text)
    if m:
        fields["pages"] = int(m.group(1))

    return fields if fields else None


def browser_opener():
    """Return an opener that keeps cookies across redirects.

    Some hosts (BT among them, behind Incapsula) answer the first request with
    a 302 to the same URL and a pair of cookies; the second request with those
    cookies returns the file. urllib stops on a redirect to the same URL, which
    made a reachable PDF look unreachable.
    """
    jar = http.cookiejar.CookieJar()
    return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))


def download_to_cache(url, cache_dir, timeout=REQUEST_TIMEOUT):
    """Download URL to cache_dir. Returns (filepath, content_type) or None."""
    try:
        req = urllib.request.Request(url, headers=DOWNLOAD_HEADERS)
        with browser_opener().open(req, timeout=timeout) as response:
            data = response.read()
            content_type = response.headers.get("Content-Type", "")
        filename = os.path.basename(url)
        if not filename or filename == "/":
            filename = "downloaded.pdf"
        filename = re.sub(r"[^a-zA-Z0-9_.-]", "_", filename)
        filepath = os.path.join(cache_dir, filename)
        with open(filepath, "wb") as f:
            f.write(data)
        return filepath, content_type
    except HTTPError:
        return None
    except URLError:
        return None
    except Exception:
        return None


def pdf_candidates(html_data):
    """Return the .pdf addresses a page links, in sorted order.

    The selector this replaces took the first address out of a `set`, and the
    order of a `set` of text changes from one process to the next, so the same
    card could be read from a different file on the same page on two runs. A
    sorted list is the same on every run.
    """
    try:
        text = html_data.decode("utf-8", errors="replace")
    except Exception:
        return []
    return sorted(set(re.findall(r'https?://[^"\']+\.pdf', text, re.IGNORECASE)))


def file_name_words(url):
    """Return the words of a link's file name, without extension or query."""
    name = os.path.basename(urlparse(url).path).rsplit(".", 1)[0]
    return {word for word in re.split(r"[^a-z0-9]+", name.lower()) if word}


def extra_words(candidate, wanted_name):
    """How many words in a link's file name the wanted name does not have."""
    wanted = {word for word in re.split(r"[^a-z0-9]+", (wanted_name or "").lower()) if word}
    return len(file_name_words(candidate) - wanted)


def rank_pdf_candidates(candidates, wanted_name):
    """Return the links in choice order: fewest extra words first, then sorted.

    Pure, and free of any `set` order: the same list in gives the same list
    out on every run, which is the property the old selector lacked.
    """
    return sorted(candidates, key=lambda url: (extra_words(url, wanted_name), url))


def choose_pdf(html_data, wanted_name, timeout=REQUEST_TIMEOUT):
    """Choose one PDF from a page by three stated rules, and say what it saw.

    Returns (url, candidates, note). The choice is the same on every run:

    1. Prefer the link whose file name does not name another document. The
       measure is the number of words in the file name that the wanted name,
       which is the card title, does not have. A page for a "methodology
       paper" that also links a "major-changes report" gives the second link
       two words the title lacks, so the first link is preferred. This is the
       "does not name another document" rule in a form a script can count.
    2. Among the links with the fewest extra words, prefer the one that
       answers `application/pdf`. A link that serves HTML, XML or a
       spreadsheet is not the document.
    3. If more than one link still remains, take the first in sorted order.

    `candidates` is every address the page offered, already sorted, and `note`
    states the list and the address taken, so the report can show both.
    """
    candidates = pdf_candidates(html_data)
    if not candidates:
        return None, [], "no PDF link on the page"

    ranked = rank_pdf_candidates(candidates, wanted_name)
    fewest = extra_words(ranked[0], wanted_name)
    shortlist = [url for url in ranked if extra_words(url, wanted_name) == fewest]

    chosen = None
    for url in shortlist:  # ranked order, so the fallback below is deterministic
        result = download_to_cache(url, CACHE_DIR, timeout=timeout)
        if not result:
            continue
        filepath, content_type = result
        try:
            if filepath and os.path.exists(filepath):
                os.remove(filepath)
        except Exception:
            pass
        if content_type and "application/pdf" in content_type.lower():
            chosen = url
            break
    if chosen is None:
        chosen = shortlist[0]

    note = (
        "page offered %d PDFs: %s; took %s (fewest file-name words absent from the "
        "card title, then application/pdf, then sorted order)"
        % (
            len(candidates),
            ", ".join(os.path.basename(urlparse(url).path) for url in candidates),
            os.path.basename(urlparse(chosen).path),
        )
    )
    return chosen, candidates, note


def find_card_file(key_name):
    """Locate the card that declares this key.

    Search order:
      1. the card whose front matter holds `id: <key_name>` on its own line
         (body text and indexes that merely mention the key are ignored);
      2. a file named `<key_name>.md` anywhere under sources/.
    Returns the path, or None when neither exists.
    """
    md_files = []
    for root, dirs, fn in os.walk(SOURCES_DIR):
        dirs.sort()
        for f in sorted(fn):
            if f.endswith(".md"):
                md_files.append(os.path.join(root, f))

    id_pattern = re.compile(
        r"^id\s*:\s*[\"']?" + re.escape(key_name) + r"[\"']?\s*$",
        re.MULTILINE,
    )
    for fp in md_files:
        with open(fp, "r", encoding="utf-8", errors="replace") as fh:
            content = fh.read()
        mm = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
        if not mm:
            continue
        if id_pattern.search(mm.group(1)):
            return fp

    target = key_name + ".md"
    for fp in md_files:
        if os.path.basename(fp) == target:
            return fp

    return None


def decide_verdict(declared_sha, declared_bytes, computed_sha, computed_bytes):
    """Return the verdict for one download.

    `ok` needs both the declared hash and the declared byte count to match the
    downloaded file; anything else is `mismatch`. Pages never take part.
    """
    sha_match = declared_sha is not None and computed_sha == declared_sha
    bytes_match = declared_bytes is not None and computed_bytes == declared_bytes
    return "ok" if sha_match and bytes_match else "mismatch"


def load_external_observations(path=OBSERVATIONS_FILE):
    """Return {key: observation} from the recorded browser downloads."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return {}
    observations = {}
    for entry in data.get("observations", []):
        key = entry.get("key")
        if key:
            observations[key] = entry
    return observations


def verdict_for_observation(declared_sha, declared_bytes, declared_pages, observation):
    """Compare a card with a recorded download of the same file.

    `ok-external` needs the declared hash and the declared byte count to equal
    what the recorded download produced; a declared page count must equal it
    too. A card that disagrees is `mismatch`. None means no observation.
    """
    if not observation:
        return None
    if observation.get("sha256") != declared_sha or observation.get("bytes") != declared_bytes:
        return "mismatch"
    recorded_pages = observation.get("pages")
    if declared_pages is not None and recorded_pages is not None and declared_pages != recorded_pages:
        return "mismatch"
    return "ok-external"


def verify_key(key_name, use_observations=True, timeout=REQUEST_TIMEOUT):
    """Verify a single source key. Returns dict with verdict per the rules."""
    # Find the card whose front matter declares this id
    md_file = find_card_file(key_name)

    if md_file is None:
        # No card declares this id and no <key_name>.md exists
        return {"key": key_name, "title": key_name, "url": None,
                "declared_sha": None, "declared_bytes": None, "declared_pages": None,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "no-frontmatter"}

    fm = parse_front_matter(md_file)
    if fm is None:
        return {"key": key_name, "title": key_name, "url": None,
                "declared_sha": None, "declared_bytes": None, "declared_pages": None,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "no-frontmatter"}

    title = fm.get("title", key_name)
    declared_sha = fm.get("sha256")
    declared_bytes = fm.get("bytes")
    declared_pages = fm.get("pages")
    file_url = fm.get("file_url") or fm.get("url")

    # A card that asserts no public document is not mismatched, unreachable or
    # wrong: there is nothing to download. The card carries the reason.
    if fm.get("file_status") == "no-public-document":
        return {
            "key": key_name, "title": title, "url": file_url,
            "declared_sha": declared_sha, "declared_bytes": declared_bytes,
            "declared_pages": declared_pages,
            "computed_sha": None, "computed_bytes": None, "computed_pages": None,
            "verdict": "no-file",
            "pages_missing": declared_pages is None,
        }

    # A card whose source is a web page, not a file, is checked by reading the
    # page: the tool asks for it as a browser would and keeps its byte count.
    # Nothing is hashed, because a page changes without notice.
    if fm.get("source_type") == "web-page" and declared_sha and declared_bytes:
        # A web page whose card declares the bytes it hashed is checked as a
        # file: the fetch is hashed and compared. A page that changes every
        # day then answers `mismatch`, which is the truth about that day's
        # bytes; a page whose card declares nothing is only asked to answer.
        page_headers = dict(DOWNLOAD_HEADERS)
        page_headers["Accept"] = fm.get("accept") or "text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.8"
        try:
            req = urllib.request.Request(file_url, headers=page_headers)
            with browser_opener().open(req, timeout=timeout) as resp:
                page_data = resp.read()
        except Exception:
            return {
                "key": key_name, "title": title, "url": file_url,
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": None, "computed_bytes": None,
                "computed_pages": None,
                "verdict": "unreachable",
                "pages_missing": declared_pages is None,
            }
        computed_sha = hashlib.sha256(page_data).hexdigest()
        computed_bytes = len(page_data)
        return {
            "key": key_name, "title": title, "url": file_url,
            "declared_sha": declared_sha, "declared_bytes": declared_bytes,
            "declared_pages": declared_pages,
            "computed_sha": computed_sha, "computed_bytes": computed_bytes,
            "computed_pages": None,
            "verdict": decide_verdict(declared_sha, declared_bytes, computed_sha, computed_bytes),
            "pages_missing": declared_pages is None,
        }

    if fm.get("source_type") == "web-page":
        page_headers = dict(DOWNLOAD_HEADERS)
        page_headers["Accept"] = "text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.8"
        try:
            req = urllib.request.Request(file_url, headers=page_headers)
            with browser_opener().open(req, timeout=timeout) as resp:
                page_data = resp.read()
                page_ct = (resp.headers.get("Content-Type") or "").lower()
                page_status = resp.status
        except Exception:
            page_data, page_ct, page_status = b"", "", None
        served = page_status == 200 and ("html" in page_ct or page_ct.startswith("text/plain"))
        return {
            "key": key_name, "title": title, "url": file_url,
            "declared_sha": declared_sha, "declared_bytes": declared_bytes,
            "declared_pages": declared_pages,
            "computed_sha": None,
            "computed_bytes": len(page_data) if served else None,
            "computed_pages": None,
            "verdict": "ok-page" if served else "unreachable",
            "pages_missing": declared_pages is None,
        }

    # A recorded browser download settles the card before any network access.
    observation = load_external_observations().get(key_name) if use_observations else None
    observed_verdict = verdict_for_observation(declared_sha, declared_bytes, declared_pages, observation)
    if observed_verdict:
        return {
            "key": key_name, "title": title, "url": file_url,
            "declared_sha": declared_sha, "declared_bytes": declared_bytes,
            "declared_pages": declared_pages,
            "computed_sha": observation.get("sha256"),
            "computed_bytes": observation.get("bytes"),
            "computed_pages": observation.get("pages"),
            "verdict": observed_verdict,
            "method": observation.get("method"),
            "observed": observation.get("observed"),
            "pages_missing": declared_pages is None,
        }

    if not file_url:
        return {"key": key_name, "title": title, "url": fm.get("url"),
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "no-url"}

    # Determine if landing page (not ending in .pdf)
    is_landing = not file_url.lower().endswith(".pdf")
    page_choice = None
    page_pdfs: list[str] = []

    # If landing page, download and look for PDF links
    if is_landing:
        try:
            req = urllib.request.Request(file_url, headers=DOWNLOAD_HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                landing_data = resp.read()
                landing_ct = resp.headers.get("Content-Type", "")
        except Exception:
            # Some hosts reject the PDF-preferring Accept header; retry plainly.
            try:
                req = urllib.request.Request(file_url, headers={"User-Agent": USER_AGENT})
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    landing_data = resp.read()
                    landing_ct = resp.headers.get("Content-Type", "")
            except Exception:
                return {"key": key_name, "title": title, "url": file_url,
                        "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                        "declared_pages": declared_pages,
                        "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                        "verdict": "unreachable"}

        lower_ct = (landing_ct or "").lower()
        if landing_ct and "pdf" not in lower_ct and not lower_ct.startswith("text/html") and not lower_ct.startswith("application/xhtml"):
            # The URL serves the document itself, in a format that is not HTML
            # (an XML full text, for example): hash what came back.
            with open(os.path.join(CACHE_DIR, "direct_download"), "wb") as fh:
                fh.write(landing_data)
            import hashlib as _hashlib
            computed_sha = _hashlib.sha256(landing_data).hexdigest()
            computed_bytes = len(landing_data)
            verdict = decide_verdict(declared_sha, declared_bytes, computed_sha, computed_bytes)
            try:
                os.remove(os.path.join(CACHE_DIR, "direct_download"))
            except OSError:
                pass
            return {
                "key": key_name, "title": title, "url": file_url,
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": computed_sha, "computed_bytes": computed_bytes,
                "computed_pages": None,
                "verdict": verdict, "pages_missing": declared_pages is None,
                "page_choice": page_choice, "page_pdfs": page_pdfs,
            }

        if "application/pdf" not in landing_ct.lower() and landing_ct:
            # Try to find PDF in HTML
            found, page_pdfs, selection = choose_pdf(landing_data, title, timeout=timeout)
            if found:
                file_url = found
                is_landing = False
                page_choice = selection
            else:
                return {"key": key_name, "title": title, "url": file_url,
                        "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                        "declared_pages": declared_pages,
                        "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                        "verdict": "wrong-endpoint"}
        else:
            # Content-Type is PDF even on landing page URL
            pass  # keep file_url as is, will download

    # Download the PDF
    time.sleep(DOWNLOAD_PAUSE)
    result = download_to_cache(file_url, CACHE_DIR, timeout=timeout)

    if result is None:
        return {"key": key_name, "title": title, "url": file_url,
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "unreachable"}

    cache_path, content_type = result

    with open(cache_path, "rb") as f:
        file_data = f.read()

    computed_sha = hashlib.sha256(file_data).hexdigest()
    computed_bytes = len(file_data)
    computed_pages = count_pdf_pages(file_data)

    try:
        os.remove(cache_path)
    except Exception:
        pass

    verdict = decide_verdict(declared_sha, declared_bytes, computed_sha, computed_bytes)

    # Track pages-missing separately
    pages_missing = declared_pages is None

    return {
        "key": key_name, "title": title, "url": file_url,
        "declared_sha": declared_sha, "declared_bytes": declared_bytes,
        "declared_pages": declared_pages,
        "computed_sha": computed_sha, "computed_bytes": computed_bytes,
        "computed_pages": computed_pages,
        "verdict": verdict, "pages_missing": pages_missing,
        "page_choice": page_choice, "page_pdfs": page_pdfs,
    }


def http_reason_for(url, headers=None, timeout=REQUEST_TIMEOUT):
    """Base name of the HTTP answer, e.g. `http-403`, `http-200`, or `no-answer`.

    One short request, used only to name a non-`ok` verdict in the run
    report. The verdict itself is never changed by this probe.
    """
    probe_headers = dict(headers or DOWNLOAD_HEADERS)
    try:
        req = urllib.request.Request(url, headers=probe_headers)
        with browser_opener().open(req, timeout=timeout) as resp:
            return f"http-{resp.status}"
    except urllib.error.HTTPError as exc:
        return f"http-{exc.code}"
    except Exception:
        return "no-answer"


def run_report_rows(results, timeout=REQUEST_TIMEOUT):
    """One report row per checked card, with the HTTP reason for a non-ok verdict."""
    rows = []
    for result in results:
        verdict = result["verdict"]
        reason = None
        if verdict == "unreachable" and result.get("url"):
            reason = http_reason_for(result["url"], timeout=timeout)
        elif verdict == "mismatch":
            reason = "bytes-differ"
        elif verdict == "wrong-endpoint":
            reason = "no-pdf-link"
        elif verdict == "no-file":
            # The card declares that no public document exists: the reason must
            # say that, or the row reads as `ok` in a table of red rows.
            reason = "no-public-document"
        if reason is None and result.get("page_choice"):
            # An `ok` row can still need a note: a page that offered several
            # PDFs must say which one was taken, or the row cannot be checked.
            reason = result["page_choice"]
        rows.append({
            "key": result["key"],
            "url": result.get("url"),
            "verdict": verdict,
            "reason": reason,
            "page_pdfs": result.get("page_pdfs") or [],
        })
    return rows


def markdown_report_lines(report):
    """Markdown lines for one run report: date, totals, one row per card.

    Pure: takes the report dict (the shape `--output-report` writes) and
    returns lines. The workflow calls it per block and also to merge the
    blocks into the versioned file; the same lines are printed to the log.
    """
    lines = [
        f"# Source address check — {report['date']}",
        "",
        f"Checked: {report['checked']} of {report['checked'] + report['unchecked']} "
        f"register cards; not checked: {report['unchecked']}. "
        f"Wait per request: {report['timeout_seconds']:g} seconds.",
        "",
        "| Key | Address | Verdict | Reason |",
        "|---|---|---|---|",
    ]
    for row in report["rows"]:
        reason = row.get("reason") or "ok"
        url = row.get("url") or ""
        lines.append(f"| {row['key']} | {url} | {row['verdict']} | {reason} |")
    return lines


def chunk_keys(keys, chunk_size, chunk_index):
    """Return the chunk_index-th block (0-based) of chunk_size neighbouring keys."""
    if chunk_size is None:
        return list(keys)
    start = chunk_index * chunk_size
    return list(keys[start:start + chunk_size])


def collect_keys(only_keys=None, limit=None):
    keys = []
    if only_keys:
        keys = list(only_keys)
    else:
        seen = set()
        for root, dirs, fn in os.walk(SOURCES_DIR):
            for f in fn:
                if not f.endswith(".md"):
                    continue
                fp = os.path.join(root, f)
                with open(fp, "r", encoding="utf-8", errors="replace") as fh:
                    c = fh.read()
                mm = re.search(r"^---\n(.*?)\n---", c, re.DOTALL)
                if not mm:
                    continue
                fm = mm.group(1)
                m = re.search(r"id\s*:\s*(\S+)", fm)
                key = m.group(1) if m else os.path.splitext(f)[0]
                kn = key.lower().replace("-", "-")
                if kn not in seen:
                    seen.add(kn)
                    keys.append(key)
    if limit and len(keys) > limit:
        keys = keys[:limit]
    return keys


def main():
    parser = argparse.ArgumentParser(description="Verify source cards")
    parser.add_argument("--timeout", type=float, default=REQUEST_TIMEOUT,
                        help="seconds to wait for one HTTP request (default 30)")
    parser.add_argument("--chunk-size", type=int, default=None,
                        help="check this many neighbouring cards per block")
    parser.add_argument("--chunk-index", type=int, default=0,
                        help="which block to check, 0-based")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--only", action="append", default=[])
    parser.add_argument("--delay", type=float, default=2.0)
    parser.add_argument("--cache", default="sources_cache")
    parser.add_argument("--output-report", default=None,
                        help="write a JSON run report (one row per card, with reason and unchecked count)")
    parser.add_argument("--output-markdown", default=None,
                        help="write the run as a Markdown report, one row per card")
    parser.add_argument("--output-state", default=None,
                        help="Path to write verification-state.json")
    parser.add_argument("--ignore-observations", action="store_true",
                        help="Try the network even for cards with a recorded browser download")
    global args
    args = parser.parse_args()

    if args.only:
        args.limit = len(args.only)

    all_keys = collect_keys(only_keys=args.only if args.only else None,
                            limit=args.limit)
    keys_to_check = chunk_keys(all_keys, args.chunk_size, args.chunk_index)
    if not keys_to_check:
        print(f"Chunk {args.chunk_index} is empty: {len(all_keys)} cards, "
              f"chunk size {args.chunk_size}. Nothing was verified.")
        return

    block_of = ""
    if args.chunk_size:
        blocks = -(-len(all_keys) // args.chunk_size)
        block_of = f" (chunk {args.chunk_index + 1} of {blocks})"
    print(f"Verifying {len(keys_to_check)} source cards{block_of} "
          f"of {len(all_keys)}; timeout {args.timeout:g}s per request...")
    print("=" * 80)

    results = []
    run_started = time.time()
    for i, key in enumerate(keys_to_check, 1):
        print(f"\n[{i}/{len(keys_to_check)}] {key}")
        started = time.time()
        result = verify_key(key, use_observations=not args.ignore_observations,
                            timeout=args.timeout)
        result["seconds"] = round(time.time() - started, 2)
        results.append(result)
        v = result["verdict"]
        print(f"  verdict: {v} ({result['seconds']:.1f}s)", end="")
        if result.get("pages_missing"):
            print("  pages-missing: Yes", end="")
        print()
    elapsed = time.time() - run_started

    counts = {}
    for r in results:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1

    print("\nSUMMARY")
    for v in sorted(counts):
        print(f"  {v}: {counts[v]}")

    print(f"\nOK: {counts.get('ok', 0)}, OK external: {counts.get('ok-external', 0)}, "
          f"Mismatch: {counts.get('mismatch', 0)}, "
          f"Unreachable: {counts.get('unreachable', 0)}, Wrong endpoint: {counts.get('wrong-endpoint', 0)}, "
          f"No file: {counts.get('no-file', 0)}, No URL: {counts.get('no-url', 0)}")

    # Block result: every card in this block reached a verdict. A card that
    # answers `unreachable` is a completed check with a red verdict, not a
    # missing one; the exit code stays 0 so the block can be read as done.
    print(f"\nBlock{block_of}: {len(results)} of {len(keys_to_check)} cards reached a "
          f"verdict in {elapsed:.1f}s; {len(all_keys) - len(keys_to_check)} cards are in "
          f"other blocks and were not checked by this run.")

    if args.output_report:
        rows = run_report_rows(results, timeout=args.timeout)
        counts = {}
        for row in rows:
            counts[row["verdict"]] = counts.get(row["verdict"], 0) + 1
        report = {
            "date": time.strftime("%Y-%m-%d"),
            "timeout_seconds": args.timeout,
            "chunk": {"size": args.chunk_size, "index": args.chunk_index,
                      "of_register": len(all_keys)},
            "checked": len(rows),
            "unchecked": len(all_keys) - len(keys_to_check),
            "counts": counts,
            "rows": rows,
        }
        with open(args.output_report, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
        print(f"Run report: {args.output_report} ({len(rows)} checked, "
              f"{report['unchecked']} unchecked)")
        if args.output_markdown:
            report_dir = os.path.dirname(os.path.abspath(args.output_markdown))
            os.makedirs(report_dir, exist_ok=True)
            lines = markdown_report_lines(report)
            with open(args.output_markdown, "w", encoding="utf-8") as fh:
                fh.write("\n".join(lines) + "\n")
            print(f"Markdown report: {args.output_markdown}")
            for line in lines:
                print(line)

    # Write state file if requested. With --chunk-* the file holds this block
    # only; merging blocks is the caller's job, and the file must not be read
    # as the full register state.
    if args.output_state:
        state_data = {
            "generated": datetime.date.today().isoformat(),
            "source": "verify_sources.py --output-state",
            "cards": results
        }
        with open(args.output_state, "w", encoding="utf-8") as f:
            json.dump(state_data, f, indent=2, ensure_ascii=False)
        print(f"\nVerification state written to {args.output_state}")

    sys.exit(0)


if __name__ == "__main__":
    main()