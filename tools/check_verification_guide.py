#!/usr/bin/env python3
"""Guardian: the verification guide must name only commands that exist.

Reads docs/verification-guide.md and checks that every `tools/<name>.py`
reference in it points to a file that exists in tools/. A guide that names a
renamed or deleted tool fails, so the guide cannot age in silence.

Usage:
    python3 tools/check_verification_guide.py           # exit 1 on a stale name
    python3 tools/check_verification_guide.py --check   # same
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs" / "verification-guide.md"
TOOLS_DIR = ROOT / "tools"

NAME_RE = re.compile(r"\btools/([A-Za-z0-9_.-]+\.py)\b")


def find_stale_names(text, tools_dir=TOOLS_DIR):
    """Return sorted list of tool names named in the guide but missing on disk."""
    names = set(NAME_RE.findall(text))
    stale = sorted(n for n in names if not (tools_dir / n).is_file())
    return stale


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    guide = root / "docs" / "verification-guide.md"
    tools_dir = root / "tools"
    text = guide.read_text(encoding="utf-8")
    stale = find_stale_names(text, tools_dir)
    if stale:
        print("Verification guide names %d tool(s) that do not exist:" % len(stale))
        for name in stale:
            print("  tools/%s" % name)
        return 1
    print("OK: every tool named in the verification guide exists")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
