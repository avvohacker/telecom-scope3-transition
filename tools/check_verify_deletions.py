#!/usr/bin/env python3
"""Fail when a staged change would delete a file that HEAD tracks under `.verify/`.

Three thousand nine hundred files are tracked under `.verify/`, and 3,610 of
them are two Python virtual environments that were committed by accident. The
decision to keep or untrack that directory belongs to the owner of the
repository and has not been made. Until it is made, nobody should remove those
files by habit, and `git add -A` in a workspace that holds only part of the
directory does exactly that.

The guard reads the index and the HEAD tree, and nothing else: it never opens a
file in the working tree, so a workspace that downloaded only part of `.verify/`
does not trip it. A path is reported when the index stages its deletion and HEAD
still tracks it.

Usage:
    python3 tools/check_verify_deletions.py      # exit 1 on a staged deletion

Wire: `.verify/run-suite.sh` runs it after the snapshot comparison, so a local
suite stops a deletion before it is committed.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = ".verify/"


def parse_deletions(name_status: str) -> list[str]:
    """Return the paths the index deletes under the prefix, in the order given.

    ``name_status`` is the output of ``git diff --cached --name-status``. A
    deletion is a line whose status is exactly ``D``; a rename carries an old
    and a new path and is not a deletion of the directory's content.
    """

    paths: list[str] = []
    for line in name_status.splitlines():
        fields = [field for field in line.split("\t") if field]
        if len(fields) < 2:
            continue
        status, path = fields[0], fields[1]
        if status == "D" and path.startswith(PREFIX):
            paths.append(path)
    return paths


def still_in_head(paths: list[str], head_paths: set[str]) -> list[str]:
    """Return the paths that HEAD still tracks, so a real deletion is reported."""

    return sorted(path for path in paths if path in head_paths)


def git_lines(arguments: list[str], root: str) -> list[str]:
    result = subprocess.run(
        ["git"] + arguments, cwd=root, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise SystemExit("git %s failed: %s" % (" ".join(arguments), result.stderr.strip()))
    return result.stdout.splitlines()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=str(ROOT), help="git checkout to read")
    args = parser.parse_args(argv)

    status = "\n".join(git_lines(
        ["diff", "--cached", "--name-status", "--diff-filter=D", "--", PREFIX], args.root))
    head = set(git_lines(["ls-tree", "-r", "--name-only", "HEAD", "--", PREFIX], args.root))

    found = still_in_head(parse_deletions(status), head)
    if found:
        for path in found:
            print("%s: staged for deletion and still tracked by HEAD" % path)
        print("FAIL: %d staged deletion(s) under %s; HEAD tracks %d files there and "
              "this turn keeps them. Unstage the deletion with: git reset -- %s"
              % (len(found), PREFIX, len(head), PREFIX))
        return 1

    print("OK: no staged deletion under %s; HEAD tracks %d files there." % (PREFIX, len(head)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
