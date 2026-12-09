#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
from urllib.error import HTTPError, URLError

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES_DIR = os.path.join(PROJECT_ROOT, "sources")
DOCS_SOURCES_DIR = os.path.join(PROJECT_ROOT, "docs", "sources")
CACHE_DIR = os.path.join(PROJECT_ROOT, "sources_cache")
os.makedirs(CACHE_DIR, exist_ok=True)


def count_pdf_pages(data):
    try:
        text = data.decode("latin-1")
    except Exception:
        return None
    pages = re.findall(r"/Type\s+/Page", text)
    return len(pages) if pages else None


def parse_front_matter(filepath):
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
    for line in fm_text.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("title:"):
            val = line[len("title:"):].strip()
            if val.startswith('"') and val.endswith('"'):
                val = val[1:-1]
            fields["title"] = val
        elif line.startswith("url:"):
            val = line[len("url:"):].strip()
            if val.startswith('"') and val.endswith('"'):
                val = val[1:-1]
            fields["url"] = val
        elif line.startswith("file_url:"):
            val = line[len("file_url:"):].strip()
            if val.startswith('"') and val.endswith('"'):
                val = val[1:-1]
            fields["file_url"] = val
        elif line.startswith("bytes:"):
            fields["bytes"] = line[len("bytes:"):].strip()
        elif line.startswith("sha256:"):
            fields["sha256"] = line[len("sha256:"):].strip()
        elif line.startswith("pages:"):
            fields["pages"] = line[len("pages:"):].strip()
    return fields if fields else None


def download_to_cache(url, cache_dir, timeout=30):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Codebuff-Verify-Sources/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as response:
            data = response.read()
            content_type = response.headers.get("Content-Type", "")
            http_status = response.status
        filename = os.path.basename(url)
        if not filename or filename == "/":
            filename = "downloaded.pdf"
        filename = re.sub(r"[^a-zA-Z0-9_.-]", "_", filename)
        filepath = os.path.join(cache_dir, filename)
        with open(filepath, "wb") as f:
            f.write(data)
        return filepath, content_type, http_status
    except HTTPError as e:
        return None, None, e.code
    except URLError:
        return None, None, None
    except Exception:
        return None, None, None


def find_pdf_in_html(html_data, base_url):
    try:
        text = html_data.decode("utf-8", errors="replace")
    except Exception:
        return None
    pdf_urls = set(re.findall(r'https?://[^"\']+\.pdf', text, re.IGNORECASE))
    for pdf_url in pdf_urls:
        try:
            result = download_to_cache(pdf_url, CACHE_DIR)
            if result:
                filepath, ct, _ = result
                if ct and "application/pdf" in ct.lower():
                    try:
                        os.remove(filepath)
                    except Exception:
                        pass
                    return pdf_url
                try:
                    if filepath:
                        os.remove(filepath)
                except Exception:
                    pass
        except Exception:
            continue
    return None


def verify_key(key_name):
    md_file = None
    for root, dirs, fn in os.walk(SOURCES_DIR):
        for f in fn:
            if not f.endswith(".md"):
                continue
            fp = os.path.join(root, f)
            with open(fp, "r", encoding="utf-8", errors="replace") as fh:
                c = fh.read()
            mm = re.search(r'^id:\s*' + re.escape(key_name), c, re.IGNORECASE | re.MULTILINE)
            if mm:
                md_file = fp
                break
        if md_file:
            break

    if md_file is None:
        return {"key": key_name, "title": key_name, "url": None,
                "declared_sha": None, "declared_bytes": None, "declared_pages": None,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "not-found",
                "evidence": {"downloaded": False, "http_status": None, "date": None}}

    fm = parse_front_matter(md_file)
    if fm is None:
        return {"key": key_name, "title": key_name, "url": None,
                "declared_sha": None, "declared_bytes": None, "declared_pages": None,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "never-verified",
                "evidence": {"downloaded": False, "http_status": None, "date": None}}

    title = fm.get("title", key_name)
    declared_sha = fm.get("sha256")
    declared_bytes = fm.get("bytes")
    declared_pages = fm.get("pages")
    file_url = fm.get("file_url") or fm.get("url")

    today = "2026-12-08"
    evidence = {"downloaded": False, "http_status": None, "date": today}

    if not file_url:
        return {"key": key_name, "title": title, "url": fm.get("url"),
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "no-url",
                "evidence": evidence}

    is_landing = not file_url.lower().endswith(".pdf")

    if is_landing:
        try:
            req = urllib.request.Request(file_url, headers={"User-Agent": "Codebuff-Verify-Sources/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                landing_data = resp.read()
                landing_ct = resp.headers.get("Content-Type", "")
                http_status = resp.status
                evidence["downloaded"] = True
                evidence["http_status"] = http_status
        except HTTPError as e:
            evidence["downloaded"] = True
            evidence["http_status"] = e.code
            return {"key": key_name, "title": title, "url": file_url,
                    "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                    "declared_pages": declared_pages,
                    "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                    "verdict": "unreachable",
                    "evidence": evidence}
        except Exception:
            evidence["downloaded"] = True
            evidence["http_status"] = None
            return {"key": key_name, "title": title, "url": file_url,
                    "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                    "declared_pages": declared_pages,
                    "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                    "verdict": "unreachable",
                    "evidence": evidence}

        if "application/pdf" not in landing_ct.lower() and landing_ct:
            found = find_pdf_in_html(landing_data, file_url)
            if found:
                file_url = found
                is_landing = False
                evidence["http_status"] = None
            else:
                return {"key": key_name, "title": title, "url": file_url,
                        "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                        "declared_pages": declared_pages,
                        "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                        "verdict": "wrong-endpoint",
                        "evidence": evidence}

    # Download the file (for both landing pages and direct PDFs)
    result = download_to_cache(file_url, CACHE_DIR)

    if result is None:
        return {"key": key_name, "title": title, "url": file_url,
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "never-verified",
                "evidence": evidence}

    cache_path, content_type, http_status = result
    evidence["downloaded"] = True

    if cache_path is None:
        return {"key": key_name, "title": title, "url": file_url,
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "never-verified",
                "evidence": evidence}
    with open(cache_path, "rb") as f:
        file_data = f.read()

    computed_sha = hashlib.sha256(file_data).hexdigest()
    computed_bytes = len(file_data)
    computed_pages = count_pdf_pages(file_data)

    try:
        os.remove(cache_path)
    except Exception:
        pass

    # NEW VERDICT LOGIC (2026-12-08):

    result = download_to_cache(file_url, CACHE_DIR)

    if result is None:
        return {"key": key_name, "title": title, "url": file_url,
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "never-verified",
                "evidence": evidence}

    cache_path, content_type, http_status = result
    evidence["downloaded"] = True
    evidence["http_status"] = http_status

    if cache_path is None:
        return {"key": key_name, "title": title, "url": file_url,
                "declared_sha": declared_sha, "declared_bytes": declared_bytes,
                "declared_pages": declared_pages,
                "computed_sha": None, "computed_bytes": None, "computed_pages": None,
                "verdict": "never-verified",
                "evidence": evidence}
    with open(cache_path, "rb") as f:
        file_data = f.read()

    computed_sha = hashlib.sha256(file_data).hexdigest()
    computed_bytes = len(file_data)
    computed_pages = count_pdf_pages(file_data)

    try:
        os.remove(cache_path)
    except Exception:
        pass

    # NEW VERDICT LOGIC (2026-12-08):
    declared_sha_present = declared_sha is not None and str(declared_sha).strip() not in ("unavailable", "N/A", "")
    computed_sha_present = computed_sha is not None and len(computed_sha) > 0
    declared_bytes_present = declared_bytes is not None and str(declared_bytes).strip() not in ("unavailable", "N/A", "")
    computed_bytes_present = computed_bytes is not None and computed_bytes > 0

    if declared_sha_present and computed_sha_present and declared_sha == computed_sha:
        if declared_bytes_present and computed_bytes_present and int(declared_bytes) != computed_bytes:
            verdict = "mismatch"
        else:
            verdict = "ok"
    elif declared_sha_present and computed_sha_present and declared_sha != computed_sha:
        verdict = "mismatch"
    elif computed_sha_present and not declared_sha_present:
        verdict = "never-verified"
    elif declared_sha_present and not computed_sha_present:
        verdict = "never-verified"
    else:
        verdict = "never-verified"

    if verdict != "never-verified" and not evidence["downloaded"]:
        verdict = "never-verified"

    return {"key": key_name, "title": title, "url": file_url,
            "declared_sha": declared_sha, "declared_bytes": declared_bytes,
            "declared_pages": declared_pages,
            "computed_sha": computed_sha, "computed_bytes": computed_bytes,
            "computed_pages": computed_pages,
            "verdict": verdict, "evidence": evidence}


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
                m = re.search(r"id\s*:(\S+)", fm)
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
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--only", action="append", default=[])
    parser.add_argument("--cache", default="sources_cache")
    parser.add_argument("--output-state", default=None, help="Path to write verification-state.json")
    global args
    args = parser.parse_args()

    if args.only:
        args.limit = len(args.only)

    keys_to_check = collect_keys(only_keys=args.only if args.only else None, limit=args.limit)

    print(f"Verifying {len(keys_to_check)} source cards...")
    print("=" * 80)

    results = []
    for i, key in enumerate(keys_to_check, 1):
        print(f"\n[{i}/{len(keys_to_check)}] {key}")
        result = verify_key(key)
        results.append(result)
        v = result["verdict"]
        e = result.get("evidence", {})
        downloaded = e.get("downloaded", False)
        print(f"  verdict: {v}", end="")
        if downloaded:
            print(f" (downloaded, status={e.get('http_status')})", end="")
        else:
            print(" (no download, -> never-verified)", end="")
        print()

    counts = {}
    for r in results:
        v = r["verdict"]
        counts[v] = counts.get(v, 0) + 1

    print("\nSUMMARY")
    for v in sorted(counts):
        print(f"  {v}: {counts[v]}")

    print(f"\nOK: {counts.get('ok', 0)}, Mismatch: {counts.get('mismatch', 0)}, "
          f"Unreachable: {counts.get('unreachable', 0)}, Wrong endpoint: {counts.get('wrong-endpoint', 0)}, "
          f"No URL: {counts.get('no-url', 0)}, Never-verified: {counts.get('never-verified', 0)}")

    if args.output_state:
        state_data = {
            "generated": "2026-12-08",
            "source": "verify_sources.py --output-state",
            "cards": results,
        }
        with open(args.output_state, "w", encoding="utf-8") as f:
            json.dump(state_data, f, indent=2, ensure_ascii=False)
        print(f"\nVerification state written to {args.output_state}")

    sys.exit(0)


if __name__ == "__main__":
    main()
