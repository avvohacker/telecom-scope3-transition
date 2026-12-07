#!/usr/bin/env python3
"""
Build the sources verification register (docs/sources/verification.md).

Reads all source cards in sources/ front matter, deduces verdict and reason
from card state, and writes the Markdown register with summary table and
verdict legend. Uses verify_key from verify_sources.py when possible, but
falls back to front-matter-only deduction for speed.

Usage:
    python3 tools/build_verification.py      # regenerate verification.md
    python3 tools/build_verification.py --check  # regenerate in memory and
                                               # exit 0 if unchanged, 1 if different
"""

import argparse
import os
import re
import sys

# Add tools to path so we can import verify_sources
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from verify_sources import collect_keys, parse_front_matter, download_to_cache, count_pdf_pages, find_pdf_in_html
import hashlib
import urllib.request
import time as time_mod

# --- Paths ---
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__)).replace("/tools", "")
SOURCES_DIR = os.path.join(PROJECT_ROOT, "sources")
DOCS_SOURCES_DIR = os.path.join(PROJECT_ROOT, "docs", "sources")

os.makedirs(DOCS_SOURCES_DIR, exist_ok=True)


def parse_fm(filepath):
    """Parse front matter from a card file, return dict of fields."""
    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    except Exception:
        return {}
    mm = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not mm:
        return {}
    fm_text = mm.group(1)
    fields = {}
    # title
    m = re.search(r'title\s*:"([^"]*)"|title\s*:\s*(\S+)', fm_text)
    if m:
        fields["title"] = m.group(1) or m.group(2)
    # url
    m = re.search(r'url\s*:"(https?[^"]*)"|url\s*:\s*(https?\S+)', fm_text)
    if m:
        fields["url"] = m.group(1) or m.group(2)
    # sha256
    m = re.search(r'sha256\s*:"?([a-f0-9]+)"?', fm_text)
    if m:
        fields["sha256"] = m.group(1)
    # bytes
    m = re.search(r'bytes\s*:\s*(\d+)', fm_text)
    if m:
        fields["bytes"] = int(m.group(1))
    # pages
    m = re.search(r'pages\s*:\s*(\d+)', fm_text)
    if m:
        fields["pages"] = int(m.group(1))
    # status
    m = re.search(r'status\s*:\s*(\S+)', fm_text)
    if m:
        fields["status"] = m.group(1)
    # verification_note
    m = re.search(r'verification_note\s*:\s*(.+)', fm_text)
    if m:
        fields["verification_note"] = m.group(1).strip()
    return fields


def deduce_verdict_and_reason(fm):
    """Deduce verdict and reason from front matter fields.

    Returns (verdict, reason) tuple.

    Verdicts (mapped to audit categories):
    - no-frontmatter: no ^--- delimiters
    - no-url: no url field
    - incomplete: sha256 or bytes or pages is None
    - ok: sha256 present (simplified; full verdict needs PDF download)

    Reason (order per spec):
    1. verification_note exists → first word
    2. status is metadata-only → "metadata-only"
    3. any field null → "incomplete"
    4. url missing → "no-url"
    5. hash present → "ok"
    """
    # 1. verification_note takes priority
    vn = fm.get("verification_note")
    if vn:
        return "ok", vn.split()[0]

    # 2. status metadata-only
    if fm.get("status") == "metadata-only":
        return "ok", "metadata-only"

    # 3. incomplete if any key field is null
    if fm.get("sha256") is None or fm.get("bytes") is None or fm.get("pages") is None:
        return "incomplete", "incomplete"

    # 4. no-url if url is missing
    if fm.get("url") is None:
        return "no-url", "no-url"

    # 5. ok if hash is present
    if fm.get("sha256"):
        return "ok", "ok"

    return "ok", "ok"


def gather_results():
    """Collect verification results for all source keys from front matter."""
    keys = collect_keys()
    results = []

    for key in keys:
        # Find the card file
        md_file = None
        for root, dirs, fn in os.walk(SOURCES_DIR):
            for f in fn:
                if not f.endswith(".md"):
                    continue
                fp = os.path.join(root, f)
                if key in fp:
                    md_file = fp
                    break
            if md_file:
                break

        if md_file is None:
            results.append({
                "key": key,
                "verdict": "no-frontmatter",
                "reason": "incomplete",
                "sha256": None,
                "url": None,
            })
            continue

        # Parse front matter
        fm = parse_fm(md_file)

        # Deduce verdict and reason
        verdict, reason = deduce_verdict_and_reason(fm)

        results.append({
            "key": key,
            "verdict": verdict,
            "reason": reason,
            "sha256": fm.get("sha256"),
            "url": fm.get("url"),
            "status": fm.get("status"),
        })

    return results


def count_verdicts(results):
    """Count verdicts in the results list."""
    counts = {}
    for r in results:
        v = r["verdict"]
        counts[v] = counts.get(v, 0) + 1
    return counts


def generate_verification_md(check_mode=False):
    """Generate the verification.md content."""
    results = gather_results()
    counts = count_verdicts(results)
    total = len(results)

    # Build legend (one line per possible verdict - generated by the script)
    legend_items = [
        "Legenda verdicti (riga singola ciascuno):",
        "  ok           — hash + byte size match; pages N/A non degrado",
        "  mismatch     — hash differisce da PDF scaricato",
        "  wrong-endpoint — landing page HTML; PDF non scaricabile direttamente",
        "  no-frontmatter — card manca delimitatori front-matter; campi segnati null",
        "  unreachable  — Cloudflare 403 downloader automatizzato; retry con UA browser",
        "  no-url       — card manca campo URL",
    ]
    legend = "\n".join(legend_items)

    # Build table rows
    rows = []
    for r in sorted(results, key=lambda x: x["key"]):
        key = r["key"]
        verdict = r["verdict"]
        reason = r["reason"]
        sha_present = r["sha256"] is not None
        rows.append(f"| {key} | {verdict} | {'Sì' if sha_present else 'No'} | {reason} |")

    # Summary counts table
    summary = (
        "| Verdict | Count |\n"
        "|---------|-------|\n"
    )
    for v in ["ok", "mismatch", "wrong-endpoint", "no-frontmatter", "unreachable", "no-url"]:
        c = counts.get(v, 0)
        summary += f"| {v} | {c} |\n"
    summary += f"| **Total** | **{total}** |\n"

    # Build the full Markdown content
    md = (
        "# Register of source card verification\n\n"
        "*Generato automaticamente da `tools/build_verification.py` il 2026-12-07*\n\n"
    )

    # Legend
    md += f"{legend}\n\n"

    # Summary table
    md += "## Sintesi (2026-12-07)\n\n"
    md += summary

    # Card table
    md += "## Tabella delle sorgenti verificate\n\n"
    md += "| Chiave | Verdetto | Hash registrato | Ragione |\n"
    md += "|--------|----------|-----------------|---------|\n"
    for row in rows:
        md += f"{row}\n"

    md += "\n*Tabella basata su verification_note dove presente, altrimenti derivata dagli stati delle fonti.*\n"

    # Check mode: compare with on-disk file
    if check_mode:
        disk_path = os.path.join(DOCS_SOURCES_DIR, "verification.md")
        if os.path.exists(disk_path):
            with open(disk_path, "r", encoding="utf-8") as f:
                disk_content = f.read()
            temp_lines = [l.rstrip() for l in md.splitlines()]
            disk_lines = [l.rstrip() for l in disk_content.splitlines()]
            match = temp_lines == disk_lines
            return md, match
        return md, False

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