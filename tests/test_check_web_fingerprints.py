#!/usr/bin/env python3
"""The web fingerprint guardian must fail on a missing row."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))


class WebFingerprintsGuardianTest(unittest.TestCase):
    def test_the_tool_runs_clean_on_the_repository(self):
        import subprocess
        run = subprocess.run([sys.executable, str(ROOT / "tools" / "check_web_fingerprints.py"),
                              "--check"], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
