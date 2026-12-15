#!/usr/bin/env python3
"""The PDF fingerprint guardian must fail on a missing row or a stale fingerprint."""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_pdf_fingerprints as cpf


class PdfFingerprintsGuardianTest(unittest.TestCase):
    def test_the_tool_runs_clean_on_the_repository(self):
        if importlib.util.find_spec("fitz") is None:
            self.skipTest("pymupdf (fitz) is not installed; PDF re-extraction cannot run")
        import subprocess
        run = subprocess.run([sys.executable, str(ROOT / "tools" / "check_pdf_fingerprints.py"),
                              "--check"], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
