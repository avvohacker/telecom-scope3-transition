#!/usr/bin/env python3
"""Guardian: every row in the coverage register must carry the proof for its
outcome.

Reads docs/reports/evidence-coverage.md. For each row of the "Uncovered
citations" table:

- a row that declares a positive outcome (its Why says "supported") must
  carry a page reference and the exact quote of the source;
- a row that declares a negative outcome (its Why says "unsupported" or
  "overstated") must carry a sentence saying what the cited passage actually
  treats;
- a row that declares "not verifiable" (class no-document / unresolvable /
  unopened) must say which document is missing.

A row with no outcome is open work and does not fail.

Usage:
    python3 tools/check_coverage_proof.py           # exit 1 if any defect
    python3 tools/check_coverage_proof.py --check   # same
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def parse_rows(text):
    """Return list of dicts: chapter, line, key, cls, why."""
    rows = []
    in_section = False
    for line in text.splitlines():
        if line.startswith("## Uncovered citations"):
            in_section = True
            continue
        if in_section and line.startswith("## "):
            break
        if not in_section or not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6:
            continue
        if cells[0] in ("", "#") or cells[1].lower() == "chapter":
            continue
        try:
            line_number = int(cells[2])
        except ValueError:
            continue
        rows.append({
            "chapter": cells[1].strip("`"),
            "line": line_number,
            "key": cells[3].strip("`"),
            "cls": cells[4].strip().lower().replace(" ", "-"),
            "why": cells[5],
        })
    return rows


def classify_outcome(row):
    """Return 'positive', 'negative', 'not-verifiable' or None (no outcome)."""
    why = row["why"].lower()
    if "unsupported" in why or "overstated" in why:
        return "negative"
    if "supported" in why:
        return "positive"
    cls = row["cls"]
    if cls in ("no-document", "unresolvable", "unopened", "never-opened"):
        return "not-verifiable"
    return None


def find_defects(rows):
    """Return list of (row, defect_type) for rows missing required proof."""
    defects = []
    for row in rows:
        outcome = classify_outcome(row)
        if outcome is None:
            continue  # open work, not an error
        why = row["why"]
        if outcome == "positive":
            has_page = bool(re.search(r"\bpp?\.?\s*\d", why))
            has_quote = ('"' in why) or ("\u201c" in why) or ("\u2018" in why) or ("'" in why and "p." in why)
            if not (has_page and has_quote):
                defects.append((row, "positive-without-page-and-quote"))
        elif outcome == "negative":
            # needs a sentence saying what the cited passage actually treats
            if len(why.split()) < 8:
                defects.append((row, "negative-without-what-passage-treats"))
        elif outcome == "not-verifiable":
            low = why.lower()
            mentions_doc = any(tok in low for tok in (
                "no file", "metadata", "403", "sold", "account", "sha-256",
                "no tracked", "no card", "unreachable", "blocked",
            ))
            if not mentions_doc:
                defects.append((row, "not-verifiable-without-missing-document"))
    return defects


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    path = root / "docs" / "reports" / "evidence-coverage.md"
    text = path.read_text(encoding="utf-8")
    rows = parse_rows(text)
    defects = find_defects(rows)

    by_type = {}
    for _row, dtype in defects:
        by_type[dtype] = by_type.get(dtype, 0) + 1
    if defects:
        print("Coverage-proof defects: %d" % len(defects))
        for dtype, count in sorted(by_type.items()):
            print("  %s: %d" % (dtype, count))
        for row, dtype in defects:
            print("  %s:%d [%s] %s" % (row["chapter"], row["line"], row["key"], dtype))
        return 1
    print("OK: every row with an outcome carries its proof (%d rows)" % len(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
