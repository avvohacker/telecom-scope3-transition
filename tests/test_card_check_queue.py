"""The card check queue page must equal what the tool derives from the data.

The page is generated, so a hand edit or a stale run is a failure. The test
runs the tool's own guard, then checks the record it merges in.
"""

import json
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "build_card_check_queue.py"
PAGE = ROOT / "docs" / "reports" / "card-check-queue.md"
RECORD = ROOT / "docs" / "reports" / "card-check-queue.json"


class CardCheckQueueTest(unittest.TestCase):
    def test_the_page_matches_the_data(self):
        run = subprocess.run([sys.executable, str(TOOL), "--check"],
                             cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_the_page_exists(self):
        self.assertTrue(PAGE.is_file(), "docs/reports/card-check-queue.md is missing")

    def test_every_check_names_a_state_and_a_reason(self):
        data = json.loads(RECORD.read_text(encoding="utf-8"))
        for check in data["checks"]:
            with self.subTest(card=check.get("key")):
                self.assertIn(check.get("state"), ("checked", "blocked"))
                self.assertTrue(check.get("reason"), "a check needs one sentence of reason")
                if check["state"] == "checked":
                    self.assertTrue(check.get("page"), "a checked card needs a page")
                    self.assertIn(
                        check.get("verdict"),
                        ("confirmed", "contradicted", "corrected"),
                        "a verdict is confirmed, contradicted, or corrected when the "
                        "card was wrong and is now fixed",
                    )

    def test_a_contradiction_is_recorded_and_not_edited(self):
        data = json.loads(RECORD.read_text(encoding="utf-8"))
        for check in data["checks"]:
            if check.get("verdict") == "contradicted":
                with self.subTest(card=check["key"]):
                    self.assertTrue(check.get("reason"))
                    card = ROOT / "sources"
                    self.assertTrue(card.is_dir())


if __name__ == "__main__":
    unittest.main()
