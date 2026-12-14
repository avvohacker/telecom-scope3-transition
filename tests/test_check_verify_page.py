#!/usr/bin/env python3
"""The verify-page guardian must fail on a missing report or tool."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_verify_page as cvp


class VerifyPageGuardianTest(unittest.TestCase):
    def test_the_tool_runs_clean_on_the_repository(self):
        import subprocess
        run = subprocess.run([sys.executable, str(ROOT / "tools" / "check_verify_page.py"),
                              "--check"], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_the_page_builder_runs_clean_on_the_repository(self):
        import subprocess
        run = subprocess.run([sys.executable, str(ROOT / "tools" / "build_verify_page.py"),
                              "--check"], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
