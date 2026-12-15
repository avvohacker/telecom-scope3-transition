#!/usr/bin/env python3
"""Guardian: the published verification page agrees with the committed run status.

Reads docs/reports/external-checks-status.json (date, run id) and
docs/how-to-verify.html, and fails when the date or run id printed on the page
differs from the file. This keeps the observed-run record on the page from
aging in silence: a workflow that re-runs the external checks commits a new
status file, and the page must be regenerated to match.

Usage:
    python3 tools/check_external_status.py           # exit 1 on a mismatch
    python3 tools/check_external_status.py --check   # same
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "docs" / "reports" / "external-checks-status.json"
PAGE = ROOT / "docs" / "how-to-verify.html"

DATE_RE = re.compile(r"<!-- external-checks-date: ([^ ]+) -->")
RUNID_RE = re.compile(r"<!-- external-checks-run-id: ([^ ]+) -->")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    status_path = root / "docs" / "reports" / "external-checks-status.json"
    page_path = root / "docs" / "how-to-verify.html"

    if not status_path.is_file():
        print("external-checks status file missing: %s" % status_path, file=sys.stderr)
        return 1
    try:
        status = json.loads(status_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print("cannot read status file: %s" % exc, file=sys.stderr)
        return 1

    if not page_path.is_file():
        print("verification page missing: %s" % page_path, file=sys.stderr)
        return 1
    page = page_path.read_text(encoding="utf-8")

    file_date = str(status.get("date", ""))
    file_run_id = str(status.get("run_id", ""))

    date_match = DATE_RE.search(page)
    runid_match = RUNID_RE.search(page)

    defects = []
    if not date_match:
        defects.append("page carries no external-checks date marker")
    elif date_match.group(1) != file_date:
        defects.append("page date %s != status file date %s"
                       % (date_match.group(1), file_date))
    if not runid_match:
        defects.append("page carries no external-checks run id marker")
    elif runid_match.group(1) != file_run_id:
        defects.append("page run id %s != status file run id %s"
                       % (runid_match.group(1), file_run_id))

    if defects:
        print("External check status mismatch:")
        for d in defects:
            print("  %s" % d)
        return 1
    print("OK: verification page matches the committed external-check status "
          "(date %s, run id %s)" % (file_date, file_run_id))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
