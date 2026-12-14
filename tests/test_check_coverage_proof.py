#!/usr/bin/env python3
"""The coverage-proof guardian must fail when a row lacks the proof for its outcome.

Three cases: a positive row without page and quote, a negative row without the
sentence that says what the passage treats, and a not-verifiable row without the
missing document. Rows without an outcome are open work and never fail.
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_coverage_proof as proof


class CoverageProofGuardianTest(unittest.TestCase):
    def test_a_positive_row_without_page_and_quote_fails(self):
        rows = [{"chapter": "c.md", "line": 1, "key": "K", "cls": "no-document",
                 "why": "supported"}]
        defects = proof.find_defects(rows)
        self.assertEqual(len(defects), 1)
        self.assertEqual(defects[0][1], "positive-without-page-and-quote")

    def test_a_negative_row_without_what_the_passage_treats_fails(self):
        rows = [{"chapter": "c.md", "line": 1, "key": "K", "cls": "no-document",
                 "why": "unsupported"}]
        defects = proof.find_defects(rows)
        self.assertEqual(len(defects), 1)
        self.assertEqual(defects[0][1], "negative-without-what-passage-treats")

    def test_a_not_verifiable_row_without_the_missing_document_fails(self):
        rows = [{"chapter": "c.md", "line": 1, "key": "K", "cls": "no-document",
                 "why": "not verifiable"}]
        defects = proof.find_defects(rows)
        self.assertEqual(len(defects), 1)
        self.assertEqual(defects[0][1], "not-verifiable-without-missing-document")

    def test_a_row_with_full_proof_passes(self):
        rows = [{"chapter": "c.md", "line": 1, "key": "K", "cls": "no-document",
                 "why": 'supported at p. 1: "exact quote"'}]
        self.assertEqual(proof.find_defects(rows), [])

    def test_a_row_without_an_outcome_does_not_fail(self):
        rows = [{"chapter": "c.md", "line": 1, "key": "K", "cls": "no-document",
                 "why": "open work, not yet checked"}]
        # classify_outcome returns None (no supported/unsupported/not-verifiable signal)
        # but cls is no-document -> not-verifiable -> needs missing doc -> defect.
        # Use a row with no class/outcome signal instead:
        rows = [{"chapter": "c.md", "line": 1, "key": "K", "cls": "checked",
                 "why": "open work"}]
        self.assertEqual(proof.find_defects(rows), [])

    def test_the_tool_runs_clean_on_the_repository(self):
        import subprocess
        run = subprocess.run([sys.executable, str(ROOT / "tools" / "check_coverage_proof.py"),
                              "--check"], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
