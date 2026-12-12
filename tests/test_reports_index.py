"""Guard ``docs/reports/INDEX.md`` against new, unlisted report files.

Every file committed under ``docs/reports/`` (other than the index
itself) must appear in the index, so the index cannot silently fall
behind the folder. The check is static and offline: it lists the
committed files with git and reads the index text. It accepts a file
list and index text as inputs, so the negative case (a report missing
from the index) is proven on synthetic data, not by breaking the
committed index.

The same rule is checked against the files git does *not* track yet. A
new report is invisible to ``git ls-files`` until someone stages it, so a
run that only lists tracked files passes exactly while the mistake is
still possible, and the build then fails on the commit. The untracked
check closes that window: it sees the file before the commit does.
"""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "docs" / "reports"
INDEX = REPORTS / "INDEX.md"
INDEX_NAME = "docs/reports/INDEX.md"


def find_missing(report_paths, index_text):
    """Return the report paths (repo-relative) absent from the index.

    ``report_paths`` are paths relative to ``docs/reports/``. The index
    itself is not a report and is never required to list itself as a
    data row (it does name the file in its own coverage note, which
    does not count either way).
    """
    missing = []
    for relative in report_paths:
        if relative == "INDEX.md":
            continue
        if f"]({relative})" not in index_text:
            missing.append("docs/reports/" + relative)
    return missing


def committed_report_paths():
    """List files under docs/reports/ as committed (git ls-files)."""
    out = subprocess.run(
        ["git", "ls-files", "docs/reports/"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    prefix = "docs/reports/"
    return sorted(
        line[len(prefix):] for line in out.splitlines() if line.startswith(prefix)
    )


def untracked_report_paths():
    """List files under docs/reports/ that git does not track.

    These are the files a commit can add without the index ever naming
    them: ``git ls-files`` skips them until they are staged, so the
    tracked-file check above cannot see them. ``--others`` lists the
    untracked files and ``--exclude-standard`` respects .gitignore, so a
    deliberately ignored scratch file is not reported.
    """
    out = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard", "docs/reports/"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    prefix = "docs/reports/"
    return sorted(
        line[len(prefix):] for line in out.splitlines() if line.startswith(prefix)
    )


class ReportsIndexTest(unittest.TestCase):
    def test_every_committed_report_is_listed(self):
        self.assertTrue(INDEX.is_file(), f"missing index: {INDEX}")
        missing = find_missing(committed_report_paths(), INDEX.read_text(encoding="utf-8"))
        self.assertEqual(
            missing, [],
            "report files missing from docs/reports/INDEX.md "
            "(add one row per file): " + ", ".join(missing),
        )

    def test_index_itself_is_committed(self):
        # The index guards the folder only once git tracks it; before
        # its first commit this test would pass vacuously on ls-files.
        tracked = committed_report_paths()
        self.assertIn(
            "INDEX.md", tracked,
            f"{INDEX_NAME} is not tracked by git; commit it so the "
            "index guard covers the folder it describes",
        )

    def test_missing_report_is_detected(self):
        # Negative proof on synthetic input: a report that exists but
        # is not linked from the index text must be reported missing.
        index_text = "# Reports index\n\n| [a.md](a.md) | 2026-12-10 |\n"
        missing = find_missing(["a.md", "new-report.md", "INDEX.md"], index_text)
        self.assertEqual(missing, ["docs/reports/new-report.md"])

    def test_no_untracked_report_is_missing_from_the_index(self):
        # The trap: a new report is untracked until it is staged, so the
        # tracked-file check above passes while the commit would fail.
        # This test looks at the untracked files too, so the local run
        # fails in the same case the build does.
        missing = find_missing(
            untracked_report_paths(), INDEX.read_text(encoding="utf-8")
        )
        self.assertEqual(
            missing, [],
            "untracked files under docs/reports/ that INDEX.md does not link "
            "(link them, or remove them before the commit): " + ", ".join(missing),
        )

    def test_untracked_report_is_detected(self):
        # Positive proof on synthetic input: an untracked report that the
        # index does not link is reported by the same function.
        index_text = ("# Reports index\n\n| [a.md](a.md) | 2026-12-10 |\n"
                      "| [a.json](a.json) | 2026-12-10 |\n")
        self.assertEqual(
            find_missing(["a.md", "a.json", "new.json"], index_text),
            ["docs/reports/new.json"],
        )


if __name__ == "__main__":
    unittest.main()
