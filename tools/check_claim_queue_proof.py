#!/usr/bin/env python3
"""Guardian: every row of the claim-check queue must carry the proof for its
verdict.

Reads docs/reports/claim-check-queue.json. For each recorded check:

- a positive verdict (supported, locator wrong) needs a page and the exact
  quote of the source;
- a negative verdict (overstated, unsupported) needs the sentence that says
  what the cited passage actually treats;
- a not-checkable verdict needs the document that is missing.

A row with no verdict is open work and does not fail.

Usage:
    python3 tools/check_claim_queue_proof.py           # exit 1 if any defect
    python3 tools/check_claim_queue_proof.py --check   # same
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "docs" / "reports" / "claim-check-queue.json"

POSITIVE = {"supported", "locator wrong"}
NEGATIVE = {"overstated", "unsupported"}
NOT_CHECKABLE = {"not checkable"}


def find_defects(checks):
    """Return list of (check, defect_type) for rows missing required proof."""
    defects = []
    for check in checks:
        verdict = (check.get("verdict") or "").strip().lower()
        if not verdict:
            continue  # open work
        page = (check.get("page") or "").strip()
        source_page = (check.get("source_page") or "").strip()
        quote = (check.get("quote") or "").strip()
        reason = (check.get("reason") or "").strip()
        if verdict in POSITIVE:
            if not (page or source_page):
                defects.append((check, "positive-without-page"))
            elif not quote:
                defects.append((check, "positive-without-quote"))
        elif verdict in NEGATIVE:
            if not reason:
                defects.append((check, "negative-without-what-passage-treats"))
        elif verdict in NOT_CHECKABLE:
            if not reason:
                defects.append((check, "not-checkable-without-missing-document"))
    return defects


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    path = root / "docs" / "reports" / "claim-check-queue.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    checks = data.get("checks", [])
    defects = find_defects(checks)

    by_type = {}
    for _c, dtype in defects:
        by_type[dtype] = by_type.get(dtype, 0) + 1
    if defects:
        print("Claim-queue proof defects: %d" % len(defects))
        for dtype, count in sorted(by_type.items()):
            print("  %s: %d" % (dtype, count))
        for check, dtype in defects[:20]:
            print("  order %s %s" % (check.get("order"), dtype))
        return 1
    print("OK: every recorded verdict carries its proof (%d rows)" % len(checks))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
