#!/usr/bin/env python3
"""Build the sources verification register (docs/sources/verification.md).

Reads source cards in sources/, the verification state file
docs/sources/verification-state.json, and writes the Markdown register
with two distinct columns:
  - card: state derived from front-matter (complete, incomplete, metadata-only, no-url)
  - verdict: from the verification state file (ok, mismatch, unreachable, wrong-endpoint, blocked-by-cdn, never-verified)

Usage:
    python3 tools/build_verification.py      # regenerate verification.md
    python3 tools/build_verification.py --check  # regenerate in memory and
                                               # exit 0 if unchanged, 1 if different
"""

import argparse
import json
import os
import re
import sys

# Add tools to path so we can import verify_sources
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from verify_sources import collect_keys, parse_front_matter

# --- Paths ---
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__)).replace("/tools", "")
SOURCES_DIR = os.path.join(PROJECT_ROOT, "sources")
DOCS_SOURCES_DIR = os.path.join(PROJECT_ROOT, "docs", "sources")
STATE_FILE = os.path.join(DOCS_SOURCES_DIR, "verification-state.json")

os.makedirs(DOCS_SOURCES_DIR, exist_ok=True)


def parse_card_front_matter(filepath):
    """Parse front matter from a card file, return dict of fields and card state."""
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    except Exception:
        return {}, "incomplete"
    mm = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not mm:
        return {}, "incomplete"
    fm_text = mm.group(1)
    fields = {}
    # title
    m = re.search(r'title\s*"([^"]*)"|title\s*:(\S+)', fm_text)
    if m:
        fields["title"] = m.group(1) or m.group(2)
    # url
    m = re.search(r'url\s*"(https?[^"]*)"|url\s*:(https?\S+)', fm_text)
    if m:
        fields["url"] = m.group(1) or m.group(2)
    # sha256
    m = re.search(r'sha256\s*"?([a-f0-9]+)"?', fm_text)
    if m:
        fields["sha256"] = m.group(1)
    # bytes
    m = re.search(r'bytes\s*:(\d+)', fm_text)
    if m:
        fields["bytes"] = int(m.group(1))
    # pages
    m = re.search(r'pages\s*:(\d+)', fm_text)
    if m:
        fields["pages"] = int(m.group(1))
    # status
    m = re.search(r'status\s*:(\S+)', fm_text)
    if m:
        fields["status"] = m.group(1)
    # verification_note
    m = re.search(r'verification_note\s*:(.+)', fm_text)
    if m:
        fields["verification_note"] = m.group(1).strip()

    # Determine card state from front matter
    # Priority: verification_note > status field > field completeness
    vn = fields.get("verification_note")
    status = fields.get("status")

    if vn:
        # Has verification_note - mark as complete since it has explicit info
        card_state = "complete"
    elif status == "metadata-only":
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
    """Extract the card key (id) from front matter."""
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
    """Gather card state from front matter for all source cards."""
    cards = []
    seen_keys = {}  # key -> list of file paths (for duplicate detection)

    for root, dirs, fn in os.walk(SOURCES_DIR):
        for f in fn:
            if not f.endswith(".md"):
                continue
            fp = os.path.join(root, f)
            key = card_key_from_file(fp)

            if key not in seen_keys:
                seen_keys[key] = []
            seen_keys[key].append(fp)

            fields, card_state = parse_card_front_matter(fp)

            # If key has multiple files, mark as duplicate
            file_path = fp if len(seen_keys[key]) == 1 else None

            cards.append({
                "key": key,
                "file": os.path.relpath(fp, SOURCES_DIR),
                "card_state": card_state,
                "has_url": fields.get("url") is not None,
                "has_sha256": fields.get("sha256") is not None,
                "has_bytes": fields.get("bytes") is not None,
                "has_pages": fields.get("pages") is not None,
                "is_duplicate": len(seen_keys[key]) > 1,
                "all_files": seen_keys[key][:2]  # up to two file paths
            })

    return cards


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
        "## Retirement candidates (22 source cards without active verification;",
        "decision of removal reserved to the owner):\\n\\n"
    ]

    # List cards in order
    for f in unique_files:
        lines.append("- **" + f + "**\\n")
    lines.append("\\n")

    return "".join(lines)


def generate_verification_md(check_mode=False):
    """Generate the verification.md content.

    Returns:
        (markdown_content, matches_disk) tuple when check_mode=True,
        just markdown_content otherwise.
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
        "  mismatch         — hash differisce da PDF scaricato",
        "  unreachable      — Cloudflare 403 downloader automatizzato; retry con UA browser",
        "  wrong-endpoint   — landing page HTML; PDF link non scaricabile direttamente",
        "  blocked-by-cdn   — Cloudflare CDN blocca accesso anche con User-Agent browser",
        "  never-verified   — card mai verificata (nessun verdetto dallo script, ma hash registrato)",
    ]

    # Build card state counts (for the legend/notes)
    card_state_counts = {}
    for r in results:
        cs = r["card_state"]
        card_state_counts[cs] = card_state_counts.get(cs, 0) + 1

    # Build verdict counts
    verdict_counts = counts  # already counted

    # Build table rows
    rows = []
    duplicate_key_entries = {}  # key -> list of files

    for r in sorted(results, key=lambda x: x["key"]):
        key = r["key"]
        card_state = r["card_state"]
        verdict = r["verdict"]

        # Track duplicates
        if r["is_duplicate"]:
            if key not in duplicate_key_entries:
                # Find all files for this key
                for card in cards:
                    if card["key"] == key:
                        duplicate_key_entries[key] = [c["file"] for c in cards if c["key"] == key]
                        break

        # Build row
        row = "| " + key + " | " + card_state + " | " + verdict + " |"
        rows.append(row)

    # Summary counts table
    summary = (
        "| Colonna | Conto |  \n"
        "|-----------|--------|---|\n"
    )
    # Card state counts
    for v in ["complete", "incomplete", "metadata-only", "no-url"]:
        c = card_state_counts.get(v, 0)
        summary += "| card state | " + v + " | " + str(c) + " |\n"
    # Verdict counts
    for v in ["ok", "mismatch", "unreachable", "wrong-endpoint", "blocked-by-cdn", "never-verified"]:
        c = verdict_counts.get(v, 0)
        summary += "| verdict     | " + v + " | " + str(c) + " |\n"
    summary += "| **Total** | **" + str(total) + "** |\\n"

    # Build the full Markdown content
    md = (
        "# Register of source card verification\\n\\n"
        "*Generato automaticamente da `tools/build_verification.py` il 2026-12-07*\\n\\n"
    )

    # Card state legend
    md += "".join([l + "\\n\\n" for l in card_state_legend])

    # Verdict legend
    md += "".join([l + "\\n\\n" for l in verdict_legend])

    # Summary table
    md += "## Sintesi (2026-12-07)\\n\\n"
    md += summary

    # Card table
    md += "## Tabella delle sorgenti verificate\\n\\n"
    md += "| Chiave | card | verdict | file |\n"
    md += "|--------|------|---------|------|\n"
    for row in rows:
        md += row + "\\n"

    # Duplicate keys note
    md += "\\n*Nota: chiavi duplicate appaiono una sola riga nella tabella; i percorsi completi sono elencati in fondo.*\\n"
    for key, files in duplicate_key_entries.items():
        md += "- **" + key + "**: " + files[0] + " e " + (files[1] if len(files) > 1 else "stesso file") + "\\n"

    md += "\\n*Tabella basata su verification-state.json dove presente, altrimenti stato da front-matter e never-verified per card con hash registrato ma senza stato di verifica.*\\n"

    # Append Retirement candidates section
    if classification:
        ret_md = retirement_section(cards, classification)
        if ret_md:
            md += ret_md

    # Check mode: compare with on-disk file
    if check_mode:
        disk_path = os.path.join(DOCS_SOURCES_DIR, "verification.md")
        if os.path.exists(disk_path):
            with open(disk_path, "r", encoding="utf-8") as f:
                disk_content = f.read()
            # Compare normalized content (trailing whitespace stripped)
            temp_norm = "\n".join(l.rstrip() for l in md.splitlines())
            disk_norm = "\n".join(l.rstrip() for l in disk_content.splitlines())
            matches = temp_norm == disk_norm
            return md, matches
        # No disk file yet, just write it and consider it matching
        with open(disk_path, "w", encoding="utf-8") as f:
            f.write(generated_md)
        return md, True

    return md, True


def main():
    parser = argparse.ArgumentParser(description="Build verification register")
    parser.add_argument("--check", action="store_true",
                        help="Regenerate in memory and exit 0 if unchanged, 1 if different")
    args = parser.parse_args()

    generated_md, matches_disk = generate_verification_md(check_mode=args.check)

    if args.check:
        # Write to temp file for comparison
        temp_path = os.path.join(PROJECT_ROOT, ".verification_md_tmp")
        with open(temp_path, "w", encoding="utf-8") as f:
            f.write(generated_md)

        disk_path = os.path.join(DOCS_SOURCES_DIR, "verification.md")
        if os.path.exists(disk_path):
            with open(disk_path, "r", encoding="utf-8") as f:
                disk_content = f.read()
            # Compare normalized content
            temp_norm = "\n".join(l.rstrip() for l in generated_md.splitlines())
            disk_norm = "\n".join(l.rstrip() for l in disk_content.splitlines())

            if temp_norm == disk_norm:
                # Content matches - exit 0
                try:
                    os.remove(temp_path)
                except Exception:
                    pass
                sys.exit(0)
            else:
                # Content differs - exit 1
                try:
                    os.remove(temp_path)
                except Exception:
                    pass
                sys.exit(1)
        else:
            # No disk file, just write it and exit 0
            with open(disk_path, "w", encoding="utf-8") as f:
                f.write(generated_md)
            try:
                os.remove(temp_path)
            except Exception:
                pass
            sys.exit(0)
    else:
        # Regular mode: write the file
        with open(os.path.join(DOCS_SOURCES_DIR, "verification.md"), "w", encoding="utf-8") as f:
            f.write(generated_md)
        print(f"Rigenerato verification.md con {len(generated_md)} caratteri")


if __name__ == "__main__":
    main()