#!/usr/bin/env python3
"""The claim-queue proof guardian must fail when a recorded verdict lacks proof.

Three cases: a positive verdict without page or source page, a negative verdict
without the sentence that says what the passage treats, and a not-checkable
verdict without the missing document. Rows without a verdict are open work and
never fail.
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_claim_queue_proof as proof


class ClaimQueueProofGuardianTest(unittest.TestCase):
    def test_a_positive_verdict_without_page_or_source_page_fails(self):
        checks = [{"order": 1, "verdict": "supported", "page": "", "source_page": "",
                   "quote": "q", "reason": ""}]
        defects = proof.find_defects(checks)
        self.assertEqual(len(defects), 1)
        self.assertEqual(defects[0][1], "positive-without-page")

    def test_a_positive_verdict_without_quote_fails(self):
        checks = [{"order": 1, "verdict": "supported", "page": "p. 1", "source_page": "",
                   "quote": "", "reason": ""}]
        defects = proof.find_defects(checks)
        self.assertEqual(len(defects), 1)
        self.assertEqual(defects[0][1], "positive-without-quote")

    def test_a_negative_verdict_without_what_the_passage_treats_fails(self):
        checks = [{"order": 1, "verdict": "overstated", "page": "", "source_page": "",
                   "quote": "", "reason": ""}]
        defects = proof.find_defects(checks)
        self.assertEqual(len(defects), 1)
        self.assertEqual(defects[0][1], "negative-without-what-passage-treats")

    def test_a_not_checkable_verdict_without_the_missing_document_fails(self):
        checks = [{"order": 1, "verdict": "not checkable", "page": "", "source_page": "",
                   "quote": "", "reason": ""}]
        defects = proof.find_defects(checks)
        self.assertEqual(len(defects), 1)
        self.assertEqual(defects[0][1], "not-checkable-without-missing-document")

    def test_a_row_with_full_proof_passes(self):
        checks = [{"order": 1, "verdict": "supported", "page": "p. 1",
                   "source_page": "", "quote": "exact quote", "reason": ""}]
        self.assertEqual(proof.find_defects(checks), [])

    def test_a_row_without_a_verdict_does_not_fail(self):
        checks = [{"order": 1, "verdict": "", "page": "", "source_page": "",
                   "quote": "", "reason": ""}]
        self.assertEqual(proof.find_defects(checks), [])

    def test_source_page_alone_satisfies_the_page_requirement(self):
        checks = [{"order": 1, "verdict": "supported", "page": "", "source_page": "p. 2",
                   "quote": "exact quote", "reason": ""}]
        self.assertEqual(proof.find_defects(checks), [])

    def test_the_tool_runs_clean_on_the_repository(self):
        import subprocess
        run = subprocess.run([sys.executable, str(ROOT / "tools" / "check_claim_queue_proof.py"),
                              "--check"], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
