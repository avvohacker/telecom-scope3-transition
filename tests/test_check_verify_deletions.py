#!/usr/bin/env python3
"""Guard `tools/check_verify_deletions.py`, the staged-deletion guard.

The guard exists because `.verify/` is tracked by accident and its fate is not
decided. These tests are offline and fast: the parsing and the HEAD filter run
on strings, and the whole-corpus case is not needed, because the guard reads the
index and the HEAD tree through git and a clean checkout has no staged change.

The wiring test reads `.verify/run-suite.sh` and fails if the step disappears,
so the guard cannot be dropped from the suite by an edit that looks harmless.
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_verify_deletions as guard  # noqa: E402


class ParseTest(unittest.TestCase):
    def test_a_deletion_under_verify_is_found(self):
        status = "D\t.verify/venv/bin/python\nM\tREADME.md\n"
        self.assertEqual(guard.parse_deletions(status), [".verify/venv/bin/python"])

    def test_an_addition_modification_or_delete_elsewhere_is_ignored(self):
        status = ("A\t.verify/new.txt\nM\t.verify/text/a.txt\nD\tdocs/reports/x.md\n"
                  "D\t.verify.txt\n")
        self.assertEqual(guard.parse_deletions(status), [])

    def test_a_rename_is_not_a_deletion(self):
        status = "R100\t.verify/old.txt\t.verify/new.txt\n"
        self.assertEqual(guard.parse_deletions(status), [])

    def test_only_paths_head_still_tracks_are_reported(self):
        found = guard.still_in_head(
            [".verify/a.txt", ".verify/gone.txt"],
            {".verify/a.txt", ".verify/b.txt"},
        )
        self.assertEqual(found, [".verify/a.txt"],
                         "a path HEAD no longer tracks is not a deletion of tracked content")


class WiringTest(unittest.TestCase):
    def test_the_local_suite_runs_the_guard(self):
        runner = ROOT / ".verify/run-suite.sh"
        if not runner.exists():
            self.skipTest("the suite runner is a local helper and is not tracked in the repository")
        text = runner.read_text(encoding="utf-8")
        self.assertIn("tools/check_verify_deletions.py", text,
                      "the local suite must run the staged-deletion guard")


if __name__ == "__main__":
    unittest.main()
