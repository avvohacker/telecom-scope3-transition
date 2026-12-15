"""The claim-check queue page must equal what the tool derives from the data.

The page is generated, so a hand edit or a stale run is a failure. The test
runs the tool's own guard, then checks the two hundred and seventy-two recorded checks and
the summary line the next turn depends on.
"""

import json
import pathlib
import re
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "build_claim_check_queue.py"
PAGE = ROOT / "docs" / "reports" / "claim-check-queue.md"
RECORD = ROOT / "docs" / "reports" / "claim-check-queue.json"
VERDICTS = ("supported", "overstated", "unsupported", "not checkable", "locator wrong")


class ClaimCheckQueueTest(unittest.TestCase):
    def test_the_page_matches_the_data(self):
        run = subprocess.run([sys.executable, str(TOOL), "--check"],
                             cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_the_page_exists(self):
        self.assertTrue(PAGE.is_file(), "docs/reports/claim-check-queue.md is missing")

    def test_the_record_holds_all_two_hundred_and_seventy_two_rows(self):
        data = json.loads(RECORD.read_text(encoding="utf-8"))
        self.assertEqual(data["queue_size"], 286)
        orders = [check["order"] for check in data["checks"]]
        self.assertEqual(len(orders), 272)
        self.assertEqual(len(set(orders)), 272)
        self.assertTrue(all(1 <= order <= 286 for order in orders))

    def test_every_check_keeps_the_three_fields(self):
        data = json.loads(RECORD.read_text(encoding="utf-8"))
        for check in data["checks"]:
            with self.subTest(order=check["order"]):
                self.assertTrue(check.get("sentence"))
                self.assertTrue(check.get("source_page"))
                self.assertRegex(check.get("sha256", ""), r"^[0-9a-f]{64}$")
                self.assertTrue(check.get("read_from"))
                self.assertIn(check.get("verdict"), VERDICTS)
                self.assertTrue(check.get("reason"))
                if check["verdict"] != "not checkable":
                    self.assertTrue(check.get("quote"), "a checked verdict needs the document's words")

    def test_the_duplicates_are_covered_by_section_31(self):
        data = json.loads(RECORD.read_text(encoding="utf-8"))
        for order in (74, 106, 135):
            with self.subTest(order=order):
                check = next(item for item in data["checks"] if item["order"] == order)
                self.assertEqual(check.get("covered_by"), 31)
        page = PAGE.read_text(encoding="utf-8")
        self.assertEqual(page.count("covered by 31"), 3)
        self.assertIn("covered 3", page)

    def test_the_summary_names_the_next_row(self):
        page = PAGE.read_text(encoding="utf-8")
        self.assertIn(
            "**Queue:** 286 sentences; **checked:** 272; **verdicts:** "
            "supported 191, overstated 42, unsupported 18, not checkable 4, locator wrong 14, covered 3; "
            "**next row:** 273.",
            page,
        )


if __name__ == "__main__":
    unittest.main()
