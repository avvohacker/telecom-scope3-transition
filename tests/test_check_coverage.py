#!/usr/bin/env python3
"""The coverage guardian must fail on a citation that no register row covers.

The guard compares the citations of the corpus with the rows of the coverage
register. A citation is covered when it is checked, or when a row in the
register records it (including a row that marks it not verifiable). A citation
with neither is uncovered and the guard fails. Three cases prove the rule:
a covered citation, an uncovered citation, and a citation on a missing document
that is marked not verifiable.
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_coverage as guard


class CoverageGuardianTest(unittest.TestCase):
    def test_a_covered_citation_passes(self):
        citations = [{"chapter": "corpus/01.md", "line": 10, "key": "GHGP-S3",
                      "class": "no-document"}]
        register = [{"chapter": "corpus/01.md", "line": 10, "key": "GHGP-S3"}]
        self.assertEqual(guard.find_uncovered(citations, register), [])

    def test_an_uncovered_citation_fails(self):
        citations = [{"chapter": "corpus/01.md", "line": 10, "key": "GHGP-S3",
                      "class": "no-document"}]
        register = []
        uncovered = guard.find_uncovered(citations, register)
        self.assertEqual(len(uncovered), 1)
        self.assertEqual(guard._identity(uncovered[0]),
                         ("corpus/01.md", 10, "GHGP-S3"))

    def test_a_citation_on_a_missing_document_marked_not_verifiable_passes(self):
        citations = [{"chapter": "corpus/01.md", "line": 10, "key": "IEA",
                      "class": "no-document"}]
        register = [{"chapter": "corpus/01.md", "line": 10, "key": "IEA"}]
        self.assertEqual(guard.find_uncovered(citations, register), [])

    def test_a_checked_citation_needs_no_register_row(self):
        citations = [{"chapter": "corpus/01.md", "line": 10, "key": "GHGP-S3",
                      "class": "checked"}]
        register = []
        self.assertEqual(guard.find_uncovered(citations, register), [])

    def test_the_tool_runs_clean_on_the_repository(self):
        import subprocess
        run = subprocess.run([sys.executable, str(ROOT / "tools" / "check_coverage.py"),
                              "--check"], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
