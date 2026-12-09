#!/usr/bin/env python3
"""Guard the link between the bibliography and the source register.

Every entry of corpus/reference/bibliography.md must rest on a card whose
verdict says the source was seen, or must name its access condition in the
entry itself. A negative card with no explanation leaves the reader with a
citation and no way to reach the document. These tests read files only.
"""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_bibliography_access as check


class RuleTest(unittest.TestCase):
    def test_positive_card_needs_nothing(self):
        problems = check.find_problems({"A": None}, {"A": "card-a"}, {"card-a": "ok"})
        self.assertEqual(problems, [], "an ok card settles the entry")

    def test_page_card_is_evidence(self):
        problems = check.find_problems({"A": None}, {"A": "card-a"}, {"card-a": "ok-page"})
        self.assertEqual(problems, [], "a verified page settles the entry")

    def test_negative_card_without_condition_fails(self):
        problems = check.find_problems({"A": None}, {"A": "card-a"}, {"card-a": "unreachable"})
        self.assertEqual(len(problems), 1, "an unreachable card must be explained")
        self.assertIn("unreachable", problems[0])

    def test_negative_card_with_condition_passes(self):
        problems = check.find_problems({"A": "paywall — the publisher sells access"},
                                       {"A": "card-a"}, {"card-a": "wrong-endpoint"})
        self.assertEqual(problems, [], "a declared condition allows a negative card")

    def test_missing_card_fails_without_condition(self):
        problems = check.find_problems({"A": None}, {}, {})
        self.assertEqual(len(problems), 1, "a citation with no card must be explained")
        self.assertIn("no card", problems[0])

    def test_missing_card_passes_with_condition(self):
        problems = check.find_problems({"A": "not public — the report is internal"},
                                       {}, {})
        self.assertEqual(problems, [], "an entry may name a condition for a source with no card")

    def test_stale_condition_fails(self):
        problems = check.find_problems({"A": "paywall — the publisher sells access"},
                                       {"A": "card-a"}, {"card-a": "ok"})
        self.assertEqual(len(problems), 1, "a condition on a positive card misleads the reader")
        self.assertIn("stale", problems[0])

    def test_unknown_verdict_fails(self):
        problems = check.find_problems({"A": None}, {"A": "card-a"}, {"card-a": "looks-fine"})
        self.assertEqual(len(problems), 1, "the check must not accept a verdict it does not know")


class RepositoryTest(unittest.TestCase):
    def test_every_bibliography_entry_is_backed(self):
        entries = check.load_bibliography(os.path.join(ROOT, check.BIBLIOGRAPHY))
        self.assertGreater(len(entries), 80, "the bibliography must be read in full")
        problems = check.find_problems(entries, check.load_cards(ROOT), check.load_verdicts(ROOT))
        self.assertEqual(problems, [], "each problem line names the entry and the reason")

    def test_bibliography_keys_are_read(self):
        entries = check.load_bibliography(os.path.join(ROOT, check.BIBLIOGRAPHY))
        self.assertIn("CSRD-2022-2464", entries, "the nine cited keys must be among the entries")


if __name__ == "__main__":
    unittest.main()
