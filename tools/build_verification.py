#!/usr/bin/env python3
"""Build the sources verification register (docs/sources/verification.md).

Reads source cards in sources/, the verification state file
docs/sources/verification-state.json, and writes the Markdown register
with two distinct columns:
  - card: state derived from front-matter (complete, incomplete, metadata-only, no-url)
  - verdict: from the verification state file (ok, mismatch, unreachable,
    wrong-endpoint, blocked-by-cdn, no-url, never-verified)

The retirement list at the end is derived from the corpus on every run: a card
is listed when nothing in the corpus rests on it (see RETIREMENT_RULE). The
only hand-kept input is docs/sources/retirement-decisions.json, which records
the owner's judgement and is dated.

Usage:
    python3 tools/build_verification.py      # regenerate verification.md
    python3 tools/build_verification.py --check  # regenerate in memory and
                                               # exit 0 if unchanged, 1 if different
"""

import argparse
import datetime
import json
import os
import re
import sys

# --- Paths ---
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES_DIR = os.path.join(PROJECT_ROOT, "sources")
DOCS_SOURCES_DIR = os.path.join(PROJECT_ROOT, "docs", "sources")
STATE_FILE = os.path.join(DOCS_SOURCES_DIR, "verification-state.json")
REGISTER_FILE = os.path.join(DOCS_SOURCES_DIR, "verification.md")
REPORT_FILE = os.path.join(PROJECT_ROOT, "docs", "reports", "verify-sources.md")
VALUE_COVERAGE_FILE = os.path.join(PROJECT_ROOT, "docs", "reports", "ledger-values-coverage.json")
CORPUS_DIR = os.path.join(PROJECT_ROOT, "corpus")
BIBLIOGRAPHY_FILE = os.path.join(CORPUS_DIR, "reference", "bibliography.md")
NUMBERS_DIR = os.path.join(PROJECT_ROOT, "docs", "numbers")
DECISIONS_FILE = os.path.join(DOCS_SOURCES_DIR, "retirement-decisions.json")

# The one place the retirement rule is written. The register quotes it word for
# word, so a reader can check the page against this sentence.
RETIREMENT_RULE = (
    "A card is a retirement candidate when nothing in the corpus rests on it: "
    "no `key_sources` list names its key, no citation quotes it, the bibliography "
    "has no entry for it, and no numbers ledger row uses it as its card."
)

# A front-matter field is `name: value` on one line. The value may be quoted.
FIELD_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*?)\s*$", re.MULTILINE)
FRONT_MATTER_RE = re.compile(r"^---\n(.*?)\n---", re.DOTALL)
# A citation names its key as `[KEY, ...]` or `[KEY]`.
CITATION_RE = re.compile(r"\[([A-Z0-9][A-Z0-9-]*[A-Z0-9])(?=[,\]])")
KEY_SOURCES_RE = re.compile(r"^key_sources:\s*\[(.*?)\]", re.MULTILINE)
BIB_ENTRY_RE = re.compile(r"^### ([A-Za-z0-9-]+)\s*$", re.MULTILINE)


def parse_card_front_matter(filepath):
    """Parse front matter from a card file, return dict of fields and card state.

    Every field is read from its own line, so `bytes: 1234`, `sha256: <hex>`
    and `status: downloaded` are read whether the value is quoted or not.
    """
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    except OSError:
        return {}, "incomplete"
    match = FRONT_MATTER_RE.search(content)
    if not match:
        return {}, "incomplete"

    fields = {}
    for line in FIELD_RE.finditer(match.group(1)):
        name, value = line.group(1), line.group(2)
        if len(value) >= 2 and value[0] == value[-1] == '"':
            value = value[1:-1]
        # An empty value is no value at all.
        fields[name] = value if value else None

    # bytes and pages are integers; any other text means the field is absent.
    for name in ("bytes", "pages"):
        value = fields.get(name)
        if value is not None:
            number = re.fullmatch(r"\d+", value)
            # 0 is a real value: the DESNZ workbook declares 0 pages and is
            # complete, not incomplete.
            fields[name] = int(number.group()) if number else None

    # Determine card state from front matter
    # Priority: status field > field completeness
    status = fields.get("status")

    if status == "metadata-only":
        card_state = "metadata-only"
    elif fields.get("sha256") is None or fields.get("bytes") is None or fields.get("pages") is None:
        card_state = "incomplete"
    elif fields.get("url") is None:
        card_state = "no-url"
    else:
        card_state = "complete"

    return fields, card_state


def load_verification_state():
    """Load the verification-state.json file.

    Returns dict with card entries, or None if file doesn't exist.
    """
    if not os.path.exists(STATE_FILE):
        return None
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except Exception:
        return None


def load_report_verdicts():
    """Read the latest source-address report.

    Returns ({key: verdict}, report_date). The report is the newest verdict
    set and takes precedence over the 2026-12-09 state snapshot.
    """
    try:
        with open(REPORT_FILE, "r", encoding="utf-8") as handle:
            lines = handle.read().splitlines()
    except OSError:
        return {}, None
    report = {}
    report_date = None
    for line in lines:
        match = re.match(r"^# Source address check — (\d{4}-\d{2}-\d{2})", line)
        if match:
            report_date = match.group(1)
        if not line.startswith("| "):
            continue
        parts = [part.strip() for part in line.strip().strip("|").split("|")]
        if len(parts) != 4:
            continue
        key, _url, verdict, _reason = parts
        if key in ("Key", "---") or set(key) <= set("-"):
            continue
        if verdict not in ("ok", "ok-external", "ok-page", "ok-value",
                           "mismatch", "unreachable", "wrong-endpoint",
                           "blocked-by-cdn", "no-file", "no-url",
                           "never-verified"):
            continue
        report[key] = verdict
    return report, report_date


def card_key_from_file(filepath):
    """Extract the card key (id) from front matter, else the file name."""
    fields, _ = parse_card_front_matter(filepath)
    return fields.get("id", os.path.splitext(os.path.basename(filepath))[0])


def corpus_named_keys(corpus_dir=CORPUS_DIR, bibliography_file=BIBLIOGRAPHY_FILE):
    """Return every citation key the corpus names.

    The three places a key can be named: a `key_sources` list in a chapter or a
    reference page, a citation `[KEY, ...]` or `[KEY]` in the text, and a
    `### KEY` entry in the bibliography. Nothing is typed; the files decide.
    """
    named = set()
    for root, dirs, files in os.walk(corpus_dir):
        dirs.sort()
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            try:
                with open(os.path.join(root, name), "r", encoding="utf-8", errors="replace") as handle:
                    text = handle.read()
            except OSError:
                continue
            body = text
            front = FRONT_MATTER_RE.search(text)
            if front:
                listed = KEY_SOURCES_RE.search(front.group(1))
                if listed:
                    named.update(part.strip().strip('"').upper()
                                 for part in listed.group(1).split(",") if part.strip())
                body = text[front.end():]
            named.update(key.upper() for key in CITATION_RE.findall(body))
    try:
        with open(bibliography_file, "r", encoding="utf-8", errors="replace") as handle:
            named.update(key.upper() for key in BIB_ENTRY_RE.findall(handle.read()))
    except OSError:
        pass
    return named


def ledger_card_keys(numbers_dir=NUMBERS_DIR):
    """Return the card keys that numbers ledger rows use as their card."""
    cards = set()
    for root, dirs, files in os.walk(numbers_dir):
        dirs.sort()
        for name in sorted(files):
            if not name.endswith(".json"):
                continue
            try:
                with open(os.path.join(root, name), "r", encoding="utf-8") as handle:
                    data = json.load(handle)
            except (OSError, ValueError):
                continue
            rows = data.get("rows", []) if isinstance(data, dict) else []
            for row in rows:
                if isinstance(row, dict) and row.get("card"):
                    cards.add(row["card"])
    return cards


def load_retirement_decisions(path=DECISIONS_FILE):
    """Read the owner's recorded decisions on the retirement list, or None.

    The file is a judgement, not a computation. It records `recorded_on` (the
    day the decisions were read against the verdicts), `kept_by` (who keeps
    them) and `entries`, one per card that a judgement keeps off the list.
    """
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def retirement_candidates(results, named_keys, ledger_cards):
    """Return the card rows that nothing in the corpus rests on."""
    candidates = []
    for result in results:
        keys = set(result.get("corpus_keys") or []) | {result["key"].upper()}
        if keys & named_keys:
            continue
        if result["key"] in ledger_cards:
            continue
        candidates.append(result)
    return candidates


def parse_corpus_keys(value):
    """Read the keys of a `corpus_keys: [A, B]` front-matter field."""
    if not value:
        return []
    inner = value.strip()
    if inner.startswith("[") and inner.endswith("]"):
        inner = inner[1:-1]
    return [part.strip().strip('"').upper() for part in inner.split(",") if part.strip()]


def gather_card_data():
    """Gather card state from front matter for all source cards.

    A card is a Markdown file under sources/ whose front matter declares an
    `id`. Index files without front matter are not cards and are skipped.
    """
    cards = {}
    for root, dirs, files in os.walk(SOURCES_DIR):
        dirs.sort()
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            filepath = os.path.join(root, name)
            fields, card_state = parse_card_front_matter(filepath)
            key = fields.get("id")
            if not key:
                continue
            relative = os.path.relpath(filepath, SOURCES_DIR)
            if key not in cards:
                cards[key] = {
                    "key": key,
                    "file": relative,
                    "card_state": card_state,
                    "files": [],
                    "has_url": fields.get("url") is not None,
                    "has_sha256": fields.get("sha256") is not None,
                    "has_bytes": fields.get("bytes") is not None,
                    "has_pages": fields.get("pages") is not None,
                    "corpus_keys": parse_corpus_keys(fields.get("corpus_keys")),
                    "status": fields.get("status"),
                }
            cards[key]["files"].append(relative)

    ordered = [cards[key] for key in sorted(cards)]
    for card in ordered:
        card["is_duplicate"] = len(card["files"]) > 1
    return ordered


def resolve_verdict(key, state_data, report_verdicts=None):
    """Resolve the verdict for a card key.

    Returns (verdict, is_never_verified). Precedence:
    1. the latest `docs/reports/verify-sources.md` report;
    2. the `verification-state.json` snapshot;
    3. `never-verified`.
    """
    if report_verdicts and key in report_verdicts:
        return report_verdicts[key], False
    if state_data and "cards" in state_data:
        for entry in state_data["cards"]:
            if entry["key"] == key:
                return entry["verdict"], False
    return "never-verified", True


def load_value_coverage():
    """Read the value and OCR coverage map, or return an empty map."""
    try:
        with open(VALUE_COVERAGE_FILE, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def evidence_for(verdict, key=None, coverage=None):
    """Say what a verdict rests on: a file, a value, an OCR read, a page or nothing."""
    if coverage:
        if key in coverage.get("ocr_cards", []):
            return "ocr"
        if key in coverage.get("value_cards", []):
            return "value"
    if verdict in ("ok", "ok-external"):
        return "hash+bytes"
    if verdict == "ok-value":
        return "value"
    if verdict == "ok-page":
        return "page"
    return "none"


def gather_verdicts(cards, state_data, report_verdicts=None):
    """Resolve verdicts for all cards.

    Returns list of dicts with key, card_state, verdict, evidence and duplicate
    info.
    """
    results = []
    coverage = load_value_coverage()

    for card in cards:
        key = card["key"]
        card_state = card["card_state"]

        verdict, is_never = resolve_verdict(key, state_data, report_verdicts)

        evidence = evidence_for(verdict, key, coverage)
        if (evidence == "hash+bytes" and verdict == "ok"
                and key not in coverage.get("value_cards", [])
                and key not in coverage.get("ocr_cards", [])):
            evidence = "archive only"
        results.append({
            "key": key,
            "card_state": card_state,
            "verdict": verdict,
            "evidence": evidence,
            "is_never_verified": is_never,
            "corpus_keys": card["corpus_keys"],
            "status": card["status"],
            "file": card["file"],
            "files": card["files"],
            "is_duplicate": card["is_duplicate"],
        })

    return results


def count_verdicts(results):
    """Count verdicts in the results list."""
    counts = {}
    for r in results:
        v = r["verdict"]
        counts[v] = counts.get(v, 0) + 1
    return counts


def retirement_section(results, decisions, named_keys=None, ledger_cards=None):
    """Generate the retirement section from the corpus, never from a typed list.

    Args:
        results: card rows from gather_verdicts()
        decisions: dict from load_retirement_decisions(), or None
        named_keys: keys the corpus names, computed when omitted
        ledger_cards: card keys a numbers ledger row uses, computed when omitted

    Returns:
        Markdown section string for ## Cards the corpus never names
    """
    if named_keys is None:
        named_keys = corpus_named_keys()
    if ledger_cards is None:
        ledger_cards = ledger_card_keys()
    candidates = retirement_candidates(results, named_keys, ledger_cards)

    entries = (decisions or {}).get("entries") or []
    kept = {entry.get("key"): entry for entry in entries if isinstance(entry, dict)}
    shown = [card for card in candidates if card["key"] not in kept]

    today = datetime.date.today().isoformat()
    lines = [
        "## Cards the corpus never names (" + str(len(shown))
        + ", computed on " + today + ")\n\n",
        RETIREMENT_RULE + "\n\n",
        "Removal is the owner's decision; this tool only computes the list.\n\n",
    ]
    for card in shown:
        held = "no file" if card.get("status") == "metadata-only" else "file held"
        lines.append("- **" + card["file"] + "** — " + held + "\n")

    recorded_on = (decisions or {}).get("recorded_on", "an unrecorded date")
    kept_by = (decisions or {}).get("kept_by", "the repository owner")
    if kept:
        lines.append("\n### Recorded judgement (" + str(len(kept)) + ")\n\n")
        lines.append(
            "These entries are a judgement, not a computation: "
            + kept_by + " recorded them on " + str(recorded_on)
            + " in `docs/sources/retirement-decisions.json`, and they keep the "
            "cards below off the list above.\n\n")
        for key, entry in kept.items():
            path = next((card["file"] for card in results if card["key"] == key), key)
            lines.append("- **" + str(path) + "** — " + str(entry.get("reason", "no reason recorded")) + "\n")
    else:
        lines.append(
            "\n*Recorded judgement: none. `docs/sources/retirement-decisions.json` "
            "was read against these verdicts on " + str(recorded_on) + " and holds no "
            "entry. The file is kept by " + kept_by + "; an entry there is a "
            "judgement, not a computation.*\n")
    lines.append("\n")

    return "".join(lines)


def external_observations_section():
    """List the downloads recorded outside the automated fetcher.

    Returns an empty string when no observation file exists.
    """
    path = os.path.join(DOCS_SOURCES_DIR, "external-observations.json")
    if not os.path.exists(path):
        return ""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return ""
    observations = data.get("observations", [])
    if not observations:
        return ""

    lines = [
        "## Downloads recorded outside the automated fetcher (" + str(len(observations)) + ")\n\n",
        "The publishers below answer a scripted client with HTTP 403 and serve the "
        "file to a real browser session. The file was downloaded that way, and the "
        "hash, byte count and page count were measured on it. The card is "
        "`ok-external` when it declares the same hash and byte count: the tools in "
        "this repository can check that match, but cannot repeat the download.\n\n",
        "| Chiave | Data | Metodo | Byte | Pagine | SHA-256 |\n",
        "|---|---|---|---:|---:|---|\n",
    ]
    for entry in sorted(observations, key=lambda item: item.get("key", "")):
        lines.append(
            "| " + str(entry.get("key", ""))
            + " | " + str(entry.get("observed", ""))
            + " | " + str(entry.get("method", ""))
            + " | " + str(entry.get("bytes", ""))
            + " | " + str(entry.get("pages", ""))
            + " | `" + str(entry.get("sha256", "")) + "` |\n"
        )
    return "".join(lines)


def mask_date(text):
    """Replace ISO dates with a placeholder, for the --check comparison."""
    return re.sub(r"\d{4}-\d{2}-\d{2}", "DATE", text)


def generate_verification_md(check_mode=False):
    """Generate the verification.md content.

    Returns:
        (markdown_content, matches_disk) tuple.
    """
    # Load verification state and the latest report
    state_data = load_verification_state()
    report_verdicts, report_date = load_report_verdicts()

    # Load the recorded decisions; the candidate list itself is derived below
    decisions = load_retirement_decisions()

    # Gather card data from front matter
    cards = gather_card_data()

    # Resolve verdicts: the latest report first, then the state snapshot
    results = gather_verdicts(cards, state_data, report_verdicts)

    # Count verdicts
    counts = count_verdicts(results)
    total = len(results)

    # Build legend - two separate legends for card state and verdict
    card_state_legend = [
        "Column `card` legend (state from the front matter):",
        "  complete         — complete card: it has sha256, bytes and pages",
        "  incomplete       — incomplete card: at least one of sha256/bytes/pages is missing",
        "  metadata-only    — state: metadata-only",
        "  no-url           — the card has no URL field",
    ]

    verdict_legend = [
        "Column `verdict` legend (from the verification state):",
        "  ok               — hash and byte size match a re-downloaded PDF; pages N/A is not a downgrade",
        "  ok-external      — hash + byte size match a download recorded in external-observations.json (a browser session, or a fetch the host later answers with 403)",
        "  ok-page          — the card declares source_type: web-page: the source is the page, the tool reads it and records its bytes; no hash",
        "  mismatch         — the hash differs from the downloaded PDF",
        "  unreachable      — Cloudflare answered 403 to the automated downloader; retry with a browser user agent",
        "  wrong-endpoint   — HTML landing page; the PDF link cannot be downloaded directly",
        "  no-file          — the card declares file_status: no-public-document: no public file, no download attempted",
        "  blocked-by-cdn   — the Cloudflare CDN blocks access even with a browser user agent",
        "  no-url           — card without a URL: no download attempted",
        "  never-verified   — card never verified (no verdict from the script, but a hash is recorded)",
    ]

    evidence_legend = [
        "Column `evidence` legend (what the verdict rests on):",
        "  hash+bytes       — the declared SHA-256 and bytes match a downloaded file (or a download recorded for ok-external)",
        "  value            — the number appears near the card's anchor in the extracted text (tools/verify_values.py)",
        "  ocr              — the number was read by OCR from an image page; it can confuse one digit",
        "  archive only     — the file is intact (hash and bytes), but the card feeds no published number: it is not a verified number",
        "  page             — the source is a web page that answered; no value was read",
        "  none             — no evidence of a file or of a value",
    ]

    # Build card state counts (for the legend/notes)
    card_state_counts = {}
    for r in results:
        cs = r["card_state"]
        card_state_counts[cs] = card_state_counts.get(cs, 0) + 1

    # Build verdict counts
    verdict_counts = counts

    # Build evidence counts
    evidence_counts = {}
    for r in results:
        evidence = r["evidence"]
        evidence_counts[evidence] = evidence_counts.get(evidence, 0) + 1

    # Build table rows and the duplicate note
    rows = []
    duplicate_key_entries = {}

    for r in results:
        key = r["key"]
        if r["is_duplicate"]:
            duplicate_key_entries[key] = r["files"]

        row = ("| " + key + " | " + r["card_state"] + " | " + r["verdict"]
               + " | " + r["evidence"] + " | " + r["file"] + " |")
        rows.append(row)

    # Summary counts table
    summary = (
        "| Colonna | Valore | Conto |\n"
        "|-----------|--------|---|\n"
    )
    # Card state counts
    for v in ["complete", "incomplete", "metadata-only", "no-url"]:
        c = card_state_counts.get(v, 0)
        summary += "| card state | " + v + " | " + str(c) + " |\n"
    # Verdict counts
    for v in ["ok", "ok-external", "ok-page", "mismatch", "unreachable", "wrong-endpoint", "blocked-by-cdn", "no-file", "no-url", "never-verified"]:
        c = verdict_counts.get(v, 0)
        summary += "| verdict     | " + v + " | " + str(c) + " |\n"
    for v in ["hash+bytes", "value", "ocr", "archive only", "page", "none"]:
        c = evidence_counts.get(v, 0)
        summary += "| evidence    | " + v + " | " + str(c) + " |\n"
    summary += "| **Total** | **" + str(total) + "** |\n"

    # Build the full Markdown content; the date is the day of the run
    today = datetime.date.today().isoformat()
    md = (
        "# Register of source card verification\n\n"
        "*Generated automatically by `tools/build_verification.py` on " + today + "*\n\n"
    )

    # Card state legend
    md += "\n\n".join(card_state_legend) + "\n\n"

    # Verdict legend
    md += "\n\n".join(verdict_legend) + "\n\n"

    # Evidence legend
    md += "\n\n".join(evidence_legend) + "\n\n"

    # Summary table
    md += "## Summary (" + today + ")\n\n"
    md += summary

    # Recorded browser downloads, before the card table
    external = external_observations_section()
    if external:
        md += "\n" + external

    # Card table
    md += "\n## Table of verified sources\n\n"
    md += "| Key | card | verdict | evidence | file |\n"
    md += "|--------|------|---------|----------|------|\n"
    for row in rows:
        md += row + "\n"

    # Duplicate keys note
    md += "\n*Note: a duplicate key appears as one row in the table; the full paths are listed here.*\n"
    for key, files in duplicate_key_entries.items():
        md += "- **" + key + "**: " + " and ".join(files) + "\n"

    md += ("\n*Verdicts from the report `docs/reports/verify-sources.md`"
           + (" of " + report_date if report_date else "")
           + ", where the key appears; otherwise from `verification-state.json` ("
           + str((state_data or {}).get("generated", "an earlier run")) + "). "
           + "The `evidence` column says what each verdict rests on: `hash+bytes` is a file comparison, "
           + "`value` is the reading of the number near the anchor (`tools/verify_values.py`), "
           + "`ocr` is an OCR reading, `archive only` marks "
           + str(evidence_counts.get("archive only", 0)) + " of the "
           + str(verdict_counts.get("ok", 0)) + " `ok` cards that hold an intact file "
           + "but feed no published number, `page` is a web page that answered, "
           + "`none` is no evidence at all.*\n")

    # Append the derived retirement section
    ret_md = retirement_section(results, decisions)
    if ret_md:
        md += "\n" + ret_md

    # Check mode: compare with on-disk file
    if check_mode:
        if os.path.exists(REGISTER_FILE):
            with open(REGISTER_FILE, "r", encoding="utf-8") as f:
                disk_content = f.read()
            # Compare normalized content: trailing whitespace stripped and the
            # run date masked, so the check does not fail the day after a build.
            temp_norm = "\n".join(l.rstrip() for l in md.splitlines())
            disk_norm = "\n".join(l.rstrip() for l in disk_content.splitlines())
            return md, mask_date(temp_norm) == mask_date(disk_norm)
        return md, False

    return md, True


def main():
    parser = argparse.ArgumentParser(description="Build verification register")
    parser.add_argument("--check", action="store_true",
                        help="Regenerate in memory and exit 0 if unchanged, 1 if different")
    args = parser.parse_args()

    generated_md, matches_disk = generate_verification_md(check_mode=args.check)

    if args.check:
        if matches_disk:
            print("verification.md is up to date")
            sys.exit(0)
        print("verification.md is out of date: run python3 tools/build_verification.py")
        sys.exit(1)

    with open(REGISTER_FILE, "w", encoding="utf-8") as f:
        f.write(generated_md)
    print(f"Regenerated verification.md with {len(generated_md)} characters")


if __name__ == "__main__":
    main()
