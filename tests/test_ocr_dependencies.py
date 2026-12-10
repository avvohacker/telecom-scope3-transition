"""Guard the pinned OCR dependency manifest and its loud failures.

Three facts from the clean-clone proof
(docs/reports/clean-clone-reproduction.md):

* the committed ledger report claims ``ok-ocr 7 / mismatch-ocr 0``,
  which needs the OCR stack at exact versions;
* ``tools/ocr_image_pages.py`` imported numpy, pypdfium2 and
  rapidocr_onnxruntime unguarded, so a machine without them died
  with a bare ModuleNotFoundError trace;
* ``tools/verify_ledger_values.py`` counted the 7 OCR rows as
  mismatch-ocr when the OCR texts were absent, silently.

These tests are static and offline (no package installs, no network):
they read the committed manifest and source files, and they exercise
the missing-text guard on a synthetic tree through the tool's own
path constants. The OCR import itself is guarded in CI, not here:
the unit suite must also run on machines without the OCR stack.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "requirements.txt"
OCR_TOOL = ROOT / "tools" / "ocr_image_pages.py"
LEDGER_TOOL = ROOT / "tools" / "verify_ledger_values.py"


def manifest_pins():
    pins = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, sep, version = line.partition("==")
        pins[name.strip().lower()] = version.strip() if sep else ""
    return pins


class OcrDependencyManifestTest(unittest.TestCase):
    def test_manifest_pins_the_ocr_stack_exactly(self):
        self.assertTrue(MANIFEST.is_file(), "missing requirements.txt")
        pins = manifest_pins()
        # Exact versions (==), never ranges: the committed ledger
        # report's ok-ocr counts reproduce only at these versions.
        self.assertEqual(pins.get("rapidocr-onnxruntime"), "1.4.4")
        self.assertEqual(pins.get("pypdfium2"), "5.15.2")
        self.assertEqual(pins.get("numpy"), "2.5.5")
        for name, version in pins.items():
            self.assertTrue(
                version and version[0].isdigit(),
                f"{name} is not pinned to an exact version: {version!r}",
            )

    def test_ocr_tool_fails_loudly_without_the_packages(self):
        text = OCR_TOOL.read_text(encoding="utf-8")
        self.assertIn("pip install -r requirements.txt", text)
        self.assertIn("except ImportError", text)

    def test_ledger_tool_stops_when_ocr_texts_are_missing(self):
        text = LEDGER_TOOL.read_text(encoding="utf-8")
        self.assertIn("OCR_TEXT_DIR", text)
        self.assertIn("pip install -r requirements.txt", text)
        self.assertIn("sys.exit(2)", text)


class LedgerGuardBehaviourTest(unittest.TestCase):
    def test_missing_ocr_texts_stop_the_run_with_instructions(self):
        # Point the tool at a synthetic tree whose coverage file names
        # an OCR card with no text: it must exit 2 and say what to
        # install, instead of printing mismatch-ocr counts.
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / "docs" / "reports").mkdir(parents=True)
            (work / "docs" / "reports"
             / "ledger-values-coverage.json").write_text(
                '{"value_cards": [], "ocr_cards": ["not-present-card"]}\n',
                encoding="utf-8")
            (work / "docs" / "numbers").mkdir(parents=True)
            (work / "docs" / "numbers" / "ledgers.json").write_text(
                '{"ledgers": []}\n', encoding="utf-8")
            (work / "docs" / "numbers"
             / "declared-arith.json").write_text("{}\n", encoding="utf-8")
            (work / "docs" / "sources").mkdir(parents=True)
            (work / "docs" / "sources" / "verification.md").write_text(
                "", encoding="utf-8")
            (work / "docs" / "values.json").write_text("{}\n", encoding="utf-8")
            (work / ".verify" / "text").mkdir(parents=True)
            import shutil
            shutil.copytree(ROOT / "tools", work / "tools",
                            ignore=shutil.ignore_patterns("__pycache__"))
            proc = subprocess.run(
                [sys.executable, str(work / "tools"
                                     / "verify_ledger_values.py"),
                 "--text-dir", str(work / ".verify" / "text")],
                capture_output=True, text=True, cwd=work)
            self.assertEqual(
                proc.returncode, 2,
                proc.stdout + proc.stderr)
            self.assertIn("pip install -r requirements.txt", proc.stderr)
            self.assertIn("not-present-card", proc.stderr)
            self.assertNotIn("mismatch-ocr:", proc.stdout)


if __name__ == "__main__":
    unittest.main()
