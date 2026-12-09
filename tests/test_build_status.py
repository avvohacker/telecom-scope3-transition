#!/usr/bin/env python3
"""Guard the published source-archive numbers.

README.md, docs/method.html and sources/cycle-index.md carry marker blocks that
tools/build_status.py fills from the cards, the verification state, the
bibliography and dist/corpus.jsonl. This test fails when a committed number no
longer matches the repository.
"""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_status


class PublishedNumbersTest(unittest.TestCase):
    def test_every_marker_block_matches_the_computed_numbers(self):
        for name, text in build_status.build().items():
            with open(os.path.join(ROOT, name), "r", encoding="utf-8") as handle:
                on_disk = handle.read()
            self.assertEqual(
                on_disk, text,
                name + " has a stale number block: run python3 tools/build_status.py",
            )

    def test_status_block_carries_the_computed_counts(self):
        numbers = build_status.archive_numbers()
        block = build_status.render_status_block(numbers)
        self.assertIn(str(numbers["cards"]) + " cards", block)
        self.assertIn(str(numbers["downloaded"]) + " with a downloaded and hashed file", block)
        self.assertIn(str(numbers["backed_keys"]) + " rest on a card with evidence", block)

    def test_metadata_only_verdict_class_is_not_lost(self):
        numbers = build_status.archive_numbers()
        phrase = build_status.verdict_phrase(numbers["verdicts"])
        self.assertEqual(
            sum(numbers["verdicts"].values()), numbers["verdict_total"],
            "every card in the state file must be counted in the verdict phrase",
        )
        self.assertNotIn(" 0 ", phrase, "a zero class must not be printed")


if __name__ == "__main__":
    unittest.main()
