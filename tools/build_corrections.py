#!/usr/bin/env python3
"""Build a structured correction log from the verification register.

The verification register is the human-readable audit trail. This script turns
its correction tables into a stable JSON export so a machine can audit the
changes without parsing Markdown.

Usage:
    python3 tools/build_corrections.py
    python3 tools/build_corrections.py --check
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "corpus" / "reference" / "verification.md"
DEFAULT_OUT = ROOT / "dist" / "corrections.json"
CORPUS_VERSION = "0.6"
SCHEMA_VERSION = "1.0"


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_corrections(text: str) -> list[dict]:
    start = text.find("## 2. Corrections applied")
    end = text.find("### 2.2 Bibliographic corrections")
    if start == -1 or end == -1:
        raise ValueError("correction section or its end marker is missing")
    section = text[start:end]
    corrections = []
    version = "0.2"
    saw_v06_marker = False
    for line in section.splitlines():
        if line.startswith("### 2.1"):
            version = "0.4/0.5"
            continue
        if line.strip().startswith("**v0.6 corrections.**"):
            version = "0.6"
            saw_v06_marker = True
            continue
        if not line.strip().startswith("|"):
            continue
        cells = split_row(line)
        if len(cells) != 4:
            raise ValueError(f"malformed correction row: {line.strip()!r}")
        if cells[0] == "Item" or all(set(cell) <= {"-", ":", " "} for cell in cells):
            continue
        corrections.append(
            {
                "id": f"COR-{len(corrections) + 1:03d}",
                "version": version,
                "item": cells[0],
                "original": cells[1],
                "correction": cells[2],
                "source_and_locator": cells[3],
            }
        )
    if not saw_v06_marker:
        raise ValueError("v0.6 correction marker is missing")
    if not corrections:
        raise ValueError("no correction rows found")
    return corrections


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate without writing")
    args = parser.parse_args(argv)

    try:
        text = SOURCE.read_text(encoding="utf-8")
        corrections = parse_corrections(text)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    payload = {
        "schema_version": SCHEMA_VERSION,
        "corpus_version": CORPUS_VERSION,
        "source": "corpus/reference/verification.md",
        "license": "All rights reserved.",
        "count": len(corrections),
        "corrections": corrections,
    }
    data = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    if args.check:
        if not DEFAULT_OUT.exists():
            print(f"ERROR: {DEFAULT_OUT} is missing", file=sys.stderr)
            return 1
        if DEFAULT_OUT.read_bytes() != data:
            print(f"ERROR: {DEFAULT_OUT} is stale", file=sys.stderr)
            return 1
        print(f"OK: {len(corrections)} corrections in {DEFAULT_OUT}.")
        return 0

    DEFAULT_OUT.parent.mkdir(parents=True, exist_ok=True)
    DEFAULT_OUT.write_bytes(data)
    print(f"Wrote {DEFAULT_OUT} ({len(corrections)} corrections).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
