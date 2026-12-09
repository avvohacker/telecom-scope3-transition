#!/usr/bin/env python3
"""Build the sources verification register (docs/sources/verification.md).

Reads source cards in sources/, the verification state file
docs/sources/verification-state.json, and writes the Markdown register
with two distinct columns:
  - card: state derived from front-matter (complete, incomplete, metadata-only, no-url)
  - verdict: from the verification state file (ok, mismatch, unreachable,
    wrong-endpoint, blocked-by-cdn, no-url, never-verified)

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

# A front-matter field is `name: value` on one line. The value may be quoted.
FIELD_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*?)\s*$", re.MULTILINE)
FRONT_MATTER_RE = re.compile(r"^---\n(.*?)\n---", re.DOTALL)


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
            fields[name] = int(number.group()) or None if number else None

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


def card_key_from_file(filepath):
    """Extract the card key (id) from front matter, else the file name."""
    fields, _ = parse_card_front_matter(filepath)
    return fields.get("id", os.path.splitext(os.path.basename(filepath))[0])


def load_classification():
    """Load the card-classification.json file.

    Returns dict with retirement_candidates list, or None if file doesn't exist.
    """
    cls_path = os.path.join(PROJECT_ROOT, "docs", "sources", "card-classification.json")
    if not os.path.exists(cls_path):
        return None
    try:
        with open(cls_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except Exception:
        return None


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
                }
            cards[key]["files"].append(relative)

    ordered = [cards[key] for key in sorted(cards)]
    for card in ordered:
        card["is_duplicate"] = len(card["files"]) > 1
    return ordered


def resolve_verdict(key, state_data):
    """Resolve the verdict for a card key from the state file.

    Returns (verdict, is_never_verified).

    Order of precedence:
    1. If state file has entry for this key -> use its verdict
    2. If card has hash registered but no verdict in state file -> never-verified
    3. If card has no hash and no URL -> incomplete (but verdict depends)
    4. Default: ok (if hash present) or no-url
    """
    # 1. Check state file
    if state_data and "cards" in state_data:
        for entry in state_data["cards"]:
            if entry["key"] == key:
                return entry["verdict"], False

    # 2. If card has hash registered but no verdict in state file -> never-verified
    # We'll check this in the caller with card data

    return "never-verified", True


def gather_verdicts(cards, state_data):
    """Resolve verdicts for all cards.

    Returns list of dicts with key, card_state, verdict, and duplicate info.
    """
    results = []

    for card in cards:
        key = card["key"]
        card_state = card["card_state"]

        # Resolve verdict from state file
        verdict, is_never = resolve_verdict(key, state_data)

        results.append({
            "key": key,
            "card_state": card_state,
            "verdict": verdict,
            "is_never_verified": is_never,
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


def retirement_section(cards, classification):
    """Generate the Retirement candidates section from classification JSON.

    Args:
        cards: list of card dicts from gather_card_data()
        classification: dict loaded from card-classification.json

    Returns:
        Markdown section string for ## Retirement candidates
    """
    retirement_cands = classification.get("retirement_candidates", [])
    # Find cards whose key is in retirement_candidates
    cand_set = set(retirement_cands)
    retirement_files = []
    for card in cards:
        if card["key"] in cand_set:
            retirement_files.append(card["file"])

    # Deduplicate while preserving order
    seen = set()
    unique_files = []
    for f in retirement_files:
        if f not in seen:
            seen.add(f)
            unique_files.append(f)

    # Build the section markdown
    lines = [
        "## Retirement candidates (" + str(len(unique_files))
        + " source cards without active verification; ",
        "decision of removal reserved to the owner):\n\n"
    ]

    # List cards in order
    for f in unique_files:
        lines.append("- **" + f + "**\n")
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
    # Load verification state
    state_data = load_verification_state()

    # Load classification
    classification = load_classification()

    # Gather card data from front matter
    cards = gather_card_data()

    # Resolve verdicts
    results = gather_verdicts(cards, state_data)

    # Count verdicts
    counts = count_verdicts(results)
    total = len(results)

    # Build legend - two separate legends for card state and verdict
    card_state_legend = [
        "Legenda colonna 'card' (stato da front-matter):",
        "  complete         — card completa: ha sha256, bytes e pagine",
        "  incomplete       — card incompleta: manca almeno uno di sha256/bytes/pages",
        "  metadata-only    — stato: metadata-only",
        "  no-url           — card manca campo URL",
    ]

    verdict_legend = [
        "Legenda colonna 'verdict' (dalla stato verifica):",
        "  ok               — hash + byte size match re-download PDF; pages N/A non degrado",
        "  ok-external      — hash + byte size match a download recorded in external-observations.json (a browser session, or a fetch the host later answers with 403)",
        "  ok-page          — la scheda dichiara source_type: web-page: la fonte è la pagina, il tool la legge e ne registra i byte; nessun hash",
        "  mismatch         — hash differisce da PDF scaricato",
        "  unreachable      — Cloudflare 403 downloader automatizzato; retry con UA browser",
        "  wrong-endpoint   — landing page HTML; PDF link non scaricabile direttamente",
        "  no-file          — la scheda dichiara file_status: no-public-document: nessun file pubblico, nessun download tentato",
        "  blocked-by-cdn   — Cloudflare CDN blocca accesso anche con User-Agent browser",
        "  no-url           — card senza URL: nessun download tentato",
        "  never-verified   — card mai verificata (nessun verdetto dallo script, ma hash registrato)",
    ]

    # Build card state counts (for the legend/notes)
    card_state_counts = {}
    for r in results:
        cs = r["card_state"]
        card_state_counts[cs] = card_state_counts.get(cs, 0) + 1

    # Build verdict counts
    verdict_counts = counts

    # Build table rows and the duplicate note
    rows = []
    duplicate_key_entries = {}

    for r in results:
        key = r["key"]
        if r["is_duplicate"]:
            duplicate_key_entries[key] = r["files"]

        row = "| " + key + " | " + r["card_state"] + " | " + r["verdict"] + " | " + r["file"] + " |"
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
    summary += "| **Total** | **" + str(total) + "** |\n"

    # Build the full Markdown content; the date is the day of the run
    today = datetime.date.today().isoformat()
    md = (
        "# Register of source card verification\n\n"
        "*Generato automaticamente da `tools/build_verification.py` il " + today + "*\n\n"
    )

    # Card state legend
    md += "\n\n".join(card_state_legend) + "\n\n"

    # Verdict legend
    md += "\n\n".join(verdict_legend) + "\n\n"

    # Summary table
    md += "## Sintesi (" + today + ")\n\n"
    md += summary

    # Recorded browser downloads, before the card table
    external = external_observations_section()
    if external:
        md += "\n" + external

    # Card table
    md += "\n## Tabella delle sorgenti verificate\n\n"
    md += "| Chiave | card | verdict | file |\n"
    md += "|--------|------|---------|------|\n"
    for row in rows:
        md += row + "\n"

    # Duplicate keys note
    md += "\n*Nota: una chiave duplicata appare una sola riga nella tabella; i percorsi completi sono elencati qui.*\n"
    for key, files in duplicate_key_entries.items():
        md += "- **" + key + "**: " + " e ".join(files) + "\n"

    md += "\n*Tabella basata su verification-state.json dove presente, altrimenti stato da front-matter e never-verified per card con hash registrato ma senza stato di verifica.*\n"

    # Append Retirement candidates section
    if classification:
        ret_md = retirement_section(cards, classification)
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
    print(f"Rigenerato verification.md con {len(generated_md)} caratteri")


if __name__ == "__main__":
    main()
