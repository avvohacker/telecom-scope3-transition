#!/usr/bin/env python3
"""Check that every open claim-queue row sits in exactly one review group.

`docs/reports/claim-groups-review.md` lists the 60 `overstated` and
`unsupported` rows of the claim queue in six groups, each with a line

    Rows (N): 26, 33, 77, ...

where N is the count the group declares. This checker reads those lines,
compares them with the queue record, and fails when a row is missing, appears
in two groups, or when a declared count differs from the list after it.

Usage:
    python3 tools/check_claim_groups.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "docs/reports/claim-groups-review.md"
QUEUE = ROOT / "docs/reports/claim-check-queue.json"
OPEN_VERDICTS = ("overstated", "unsupported")
ROW_LINE = re.compile(r"^Rows \((\d+)\): ([0-9, ]+)$", re.M)


def open_rows():
    """Return the queue rows that this review must cover, in queue order."""
    checks = json.loads(QUEUE.read_text(encoding="utf-8"))["checks"]
    return [
        int(check["order"])
        for check in checks
        if check["verdict"] in OPEN_VERDICTS and not check.get("covered_by")
    ]


def main():
    text = REPORT.read_text(encoding="utf-8")
    groups = ROW_LINE.findall(text)
    if not groups:
        sys.stderr.write("check_claim_groups: no 'Rows (N): ...' line in %s\n" % REPORT)
        return 1

    problems = []
    seen = {}
    total = 0
    for index, (declared, listing) in enumerate(groups, start=1):
        ids = [int(value) for value in re.findall(r"[0-9]+", listing)]
        declared = int(declared)
        total += len(ids)
        if declared != len(ids):
            problems.append(
                "group %d declares %d rows and lists %d" % (index, declared, len(ids))
            )
        for row in ids:
            if row in seen:
                problems.append("row %d is in group %d and group %d" % (row, seen[row], index))
            seen[row] = index

    expected = open_rows()
    missing = [row for row in expected if row not in seen]
    extra = [row for row in seen if row not in expected]
    if missing:
        problems.append("rows in no group: %s" % ", ".join(str(r) for r in missing))
    if extra:
        problems.append("rows that are not open: %s" % ", ".join(str(r) for r in sorted(extra)))
    if total != len(expected):
        problems.append("the groups hold %d rows, the queue holds %d" % (total, len(expected)))

    for index, (declared, _) in enumerate(groups, start=1):
        print("group %d: %s rows" % (index, declared))
    print("total: %d rows in %d groups, the queue holds %d open rows"
          % (total, len(groups), len(expected)))
    if problems:
        for problem in problems:
            sys.stderr.write("check_claim_groups: " + problem + "\n")
        return 1
    print("OK: every open row is in exactly one group")
    return 0


if __name__ == "__main__":
    sys.exit(main())
