"""Guard that every published number is registered, declared text or listed.

The tests re-run the census in `tools/check_site_numbers.py` on the committed
HTML pages and compare the result with `docs/reports/site-numbers.json`. They
are offline: they read repository files and use no server, browser or network.
"""

from __future__ import annotations

import json
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_site_numbers as tool  # noqa: E402


def key(item):
    return (item["page"], item["number"], item["unit"], item["sentence"])


class SiteNumbersTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = tool.census()
        cls.committed = json.loads(tool.JSON_OUT.read_text(encoding="utf-8"))

    def test_report_is_committed(self):
        self.assertTrue(tool.JSON_OUT.exists(), "docs/reports/site-numbers.json is missing")
        self.assertTrue(tool.MD_OUT.exists(), "docs/reports/site-numbers.md is missing")

    def test_no_new_orphan(self):
        """Fail when a page carries a number that is neither registered nor text."""
        current = {key(item) for item in self.result["orphans"]}
        known = {key(item) for item in self.committed["orphans"]}
        new = current - known
        self.assertFalse(
            new,
            "a published page carries a number that is not in the register, not "
            "declared text and not listed in docs/reports/site-numbers.md: "
            + repr(sorted(new)[:5]),
        )

    def test_no_stale_orphan(self):
        """Fail when the report lists an orphan that the pages no longer print."""
        current = {key(item) for item in self.result["orphans"]}
        known = {key(item) for item in self.committed["orphans"]}
        stale = known - current
        self.assertFalse(
            stale,
            "docs/reports/site-numbers.md lists an orphan that no page prints any "
            "more; re-run tools/check_site_numbers.py: " + repr(sorted(stale)[:5]),
        )

    def test_counts_match(self):
        self.assertEqual(self.result["counts"], self.committed["counts"])

    def test_lists_partition_the_numbers(self):
        counts = self.result["counts"]
        self.assertEqual(
            counts["register"] + counts["text"] + counts["orphans"],
            counts["numbers"],
            "the three lists must hold every number token read",
        )
        self.assertEqual(counts["orphans"], len(self.result["orphans"]))

    def test_every_occurrence_has_a_page_and_a_sentence(self):
        for item in self.result["orphans"]:
            self.assertTrue(item["page"].endswith(".html"), item)
            self.assertTrue(item["number"], item)
            self.assertTrue(item["sentence"], item)


if __name__ == "__main__":
    unittest.main()
