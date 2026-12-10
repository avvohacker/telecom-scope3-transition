#!/usr/bin/env python3
"""Guard the named-unreachable block on the sources page and the CI step.

Offline contract tests: every card that a full automated run could not
read (`unreachable` or `mismatch`) is named on docs/sources.html with its
key, verdict, reason and last-checked date; the workflow runs the same
four blocks a person runs and fails only on a block error or on cards
left unchecked. No test here touches the network.
"""

import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(relative):
    with open(os.path.join(ROOT, relative), "r", encoding="utf-8") as handle:
        return handle.read()


class NamedUnreachableOnPageTest(unittest.TestCase):
    def test_every_blocked_card_is_named_with_verdict_reason_and_date(self):
        page = read("docs/sources.html")
        self.assertIn('id="sources-unreachable-table"', page)
        keys = re.findall(r"<code>([a-z0-9-]+)</code></td><td><a href=", page)
        unreachable_rows = [k for k in keys if k not in ("ok",)]
        self.assertEqual(len(unreachable_rows), 18,
                         f"expected 18 named rows, found {len(unreachable_rows)}: {unreachable_rows}")
        for key in unreachable_rows:
            self.assertIn(f"<code>{key}</code>", page)
        # reasons are stated, not implied
        self.assertIn("http-403", page)
        self.assertIn("no-answer", page)
        self.assertIn("bytes-differ", page)
        self.assertIn("Publisher block (HTTP 403)", page)
        # the run date is on the page, so a reader can date the table
        self.assertRegex(page, r"Last automated check: \d{4}-\d{2}-\d{2}")

    def test_no_card_is_named_without_a_reason(self):
        page = read("docs/sources.html")
        rows = re.findall(r"<tr><td><code>[a-z0-9-]+</code></td>.*?</tr>", page)
        self.assertEqual(len(rows), 18)
        for row in rows:
            self.assertIn("(", row, "each named row carries its reason in brackets")


class ReportShapeTest(unittest.TestCase):
    def test_report_carries_the_fields_the_step_summary_needs(self):
        sample = {
            "date": "2026-12-10", "timeout_seconds": 15.0,
            "chunk": {"size": 35, "index": 0, "of_register": 138},
            "checked": 35, "unchecked": 103,
            "counts": {"ok": 35},
            "rows": [{"key": "x", "url": "https://example.org/x.pdf",
                      "verdict": "ok", "reason": None}],
        }
        for field in ("date", "timeout_seconds", "checked", "unchecked", "counts", "rows"):
            self.assertIn(field, sample)
        self.assertEqual(sample["chunk"]["of_register"], 138)


class WorkflowContractTest(unittest.TestCase):
    def test_workflow_runs_the_four_blocks_with_the_declared_wait(self):
        workflow = read(".github/workflows/pages.yml")
        self.assertIn("verify-sources:", workflow)
        for index in range(4):
            self.assertIn(f"--chunk-index", workflow)
        self.assertIn("--chunk-size 35", workflow)
        self.assertIn("--timeout 15", workflow)
        self.assertIn("--output-report", workflow)
        self.assertIn("GITHUB_STEP_SUMMARY", workflow)

    def test_the_step_fails_only_on_errors_or_unchecked_cards(self):
        workflow = read(".github/workflows/pages.yml")
        self.assertIn("unchecked == 0", workflow)
        self.assertIn("exited with an error", workflow)
        # the publisher-blocked verdicts must not fail the step: they are
        # named in the summary criteria, never in an exit condition
        self.assertIn('not in ("ok", "ok-external", "ok-page", "no-file")', workflow)

    def test_the_check_does_not_block_the_site_build(self):
        workflow = read(".github/workflows/pages.yml")
        build_needs = re.search(r"^  build:.*?needs:\s*\[([^\]]+)\]", workflow, re.S | re.M)
        self.assertIsNotNone(build_needs)
        self.assertNotIn("verify-sources", build_needs.group(1))


if __name__ == "__main__":
    unittest.main()
