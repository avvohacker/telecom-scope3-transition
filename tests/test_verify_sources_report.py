#!/usr/bin/env python3
"""Guard the versioned Markdown report the source check must leave behind.

Offline and pure: the Markdown lines are built from a report dict, and the\nworkflow text is read as a contract. The file docs/reports/verify-sources.md\nmust name the run date, the checked and not-checked totals, and one row per\nregister card so a reader without credentials can check the run.
"""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import verify_sources


def sample_report():
    return {
        "date": "2026-12-10",
        "timeout_seconds": 15.0,
        "checked": 3,
        "unchecked": 135,
        "counts": {"ok": 2, "unreachable": 1},
        "rows": [
            {"key": "alpha", "url": "https://example.org/a.pdf",
             "verdict": "ok", "reason": None},
            {"key": "bravo", "url": "https://example.org/b.pdf",
             "verdict": "unreachable", "reason": "http-403"},
            {"key": "charlie", "url": "",
             "verdict": "no-file", "reason": None},
        ],
    }


class MarkdownReportLinesTest(unittest.TestCase):
    def test_the_lines_name_the_date_totals_and_one_row_per_card(self):
        lines = verify_sources.markdown_report_lines(sample_report())
        text = "\n".join(lines)
        self.assertIn("2026-12-10", text)
        self.assertIn("checked", text.lower())
        self.assertIn("not checked: 135", text)
        self.assertIn("| alpha | https://example.org/a.pdf | ok | ok |", text)
        self.assertIn("| bravo | https://example.org/b.pdf | unreachable | http-403 |", text)
        self.assertIn("| charlie |  | no-file | ok |", text)
        pipe_lines = [ln for ln in lines if ln.startswith("|")]
        self.assertEqual(len(pipe_lines), 5,
                         "table header, separator and one row per card")

    def test_the_merged_file_in_the_repository_is_present(self):
        path = os.path.join(ROOT, "docs", "reports", "verify-sources.md")
        self.assertTrue(os.path.exists(path),
                        "docs/reports/verify-sources.md must exist as the versioned proof")
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        self.assertRegex(text, r"Checked: \d+ of \d+ register cards; not checked: \d+")
        self.assertRegex(text, r"(?m)^\| [a-z0-9-]+ \| ")


class WorkflowKeepsTheProofTest(unittest.TestCase):
    def _workflow(self):
        with open(os.path.join(ROOT, ".github", "workflows", "pages.yml"),
                  encoding="utf-8") as handle:
            return handle.read()

    def test_each_block_writes_a_markdown_report(self):
        self.assertIn("--output-markdown", self._workflow())

    def test_the_step_writes_the_merged_file_before_it_exits(self):
        workflow = self._workflow()
        self.assertIn("docs/reports/verify-sources.md", workflow)
        self.assertIn("/tmp/verify-sources-merged.md", workflow)
        # the copy happens in a step that runs even on failure, so a red
        # block still leaves its proof in the working tree of the run
        self.assertIn("Keep the merged source check report in the repository", workflow)


if __name__ == "__main__":
    unittest.main()
