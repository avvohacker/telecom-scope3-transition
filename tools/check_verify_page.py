#!/usr/bin/env python3
"""Guardian: the published verification page must name only real reports and tools.

Reads docs/how-to-verify.html (generated from docs/verification-guide.md) and
fails when it names a report under docs/reports/ that does not exist, or a tool
under tools/ that does not exist. This keeps the public page from aging in
silence.

Usage:
    python3 tools/check_verify_page.py           # exit 1 on a stale name
    python3 tools/check_verify_page.py --check   # same
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "docs" / "how-to-verify.html"

REPORT_RE = re.compile(r"docs/reports/([A-Za-z0-9_.-]+)")
TOOL_RE = re.compile(r"tools/([A-Za-z0-9_.-]+\.py)")


def find_stale(text, reports_dir, tools_dir):
    stale = []
    for name in set(REPORT_RE.findall(text)):
        if not (reports_dir / name).is_file():
            stale.append("report: %s" % name)
    for name in set(TOOL_RE.findall(text)):
        if not (tools_dir / name).is_file():
            stale.append("tool: %s" % name)
    return sorted(stale)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    page = root / "docs" / "how-to-verify.html"
    text = page.read_text(encoding="utf-8")
    stale = find_stale(text, root / "docs" / "reports", root / "tools")
    if stale:
        print("Verification page names %d missing file(s):" % len(stale))
        for s in stale:
            print("  %s" % s)
        return 1
    print("OK: every report and tool named on the verification page exists")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
