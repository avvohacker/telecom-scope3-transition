#!/usr/bin/env python3
"""Guardian: every citation in the corpus must be covered by a row in the
coverage register.

A citation is covered when it is either checked (it rests on a document
someone read) or listed in the "Uncovered citations" table of
docs/reports/evidence-coverage.md (so its status - no document, not
resolvable, never opened - is recorded). A citation that is neither checked
nor listed has no covering row and fails this check.

The point of the guard is that a new citation cannot enter the corpus without
a row that accounts for it. Adding a citation without regenerating the
coverage page leaves it uncovered and this tool exits 1.

Usage:
    python3 tools/check_coverage.py           # exit 1 if any uncovered citation
    python3 tools/check_coverage.py --check   # same

Wire: check_all.sh runs it, and the validate job of .github/workflows/pages.yml
runs it after the citation lint.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_evidence_coverage as cov


def _identity(item):
    """Return the (chapter, line, key) tuple that identifies a citation."""
    if isinstance(item, dict):
        return (str(item.get("chapter")), int(item.get("line")), str(item.get("key")))
    return (str(item[0]), int(item[1]), str(item[2]))


def find_uncovered(citations, register_rows):
    """Return the citations that have no matching row in the register.

    ``citations`` is a list of mappings or tuples carrying at least
    ``chapter``, ``line`` and ``key`` (and, for the real data, a ``class``
    field). A citation whose class is ``checked`` is covered by definition.
    Every other citation needs an equal (chapter, line, key) row in
    ``register_rows``; without one it is uncovered.

    ``register_rows`` is a list of mappings or tuples with ``chapter``,
    ``line`` and ``key``.
    """
    register = {_identity(row) for row in register_rows}
    uncovered = []
    for citation in citations:
        identity = _identity(citation)
        status = citation.get("class") if isinstance(citation, dict) else None
        if status == "checked":
            continue
        if identity not in register:
            uncovered.append(citation)
    return uncovered


def parse_register(path):
    """Read the uncovered-citations table from evidence-coverage.md."""
    rows = []
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return rows
    in_section = False
    for line in text.splitlines():
        if line.startswith("## Uncovered citations"):
            in_section = True
            continue
        if in_section and line.startswith("## "):
            break
        if not in_section:
            continue
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        if cells[0] in ("", "#") or cells[1].lower() == "chapter":
            continue
        try:
            line_number = int(cells[2])
        except ValueError:
            continue
        chapter = cells[1].strip("`")
        key = cells[3].strip("`")
        if not chapter or not key:
            continue
        rows.append({"chapter": chapter, "line": line_number, "key": key})
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true",
                        help="fail if any citation is uncovered (default behaviour)")
    parser.add_argument("--root", default=str(ROOT),
                        help="repository root to read")
    args = parser.parse_args(argv)

    root = Path(args.root)
    context = cov.build_context()
    citations = cov.citation_rows(context=context)
    register_path = root / "docs" / "reports" / "evidence-coverage.md"
    register_rows = parse_register(register_path)

    uncovered = find_uncovered(citations, register_rows)
    if uncovered:
        print("Uncovered citations (no row in the coverage register): %d"
              % len(uncovered))
        for item in uncovered:
            identity = _identity(item)
            print("  %s:%d [%s]" % (identity[0], identity[1], identity[2]))
        return 1
    print("OK: every citation is covered by a row in the coverage register "
          "(%d citations)" % len(citations))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
