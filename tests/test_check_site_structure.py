#!/usr/bin/env python3
"""Integration tests for the static-site structure check."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "check_site_structure.py"

INDEX = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Fixture index</title>
  <script type="application/ld+json">{"@context": </script>
</head>
<body>
  <div id="duplicate"></div>
  <div id="duplicate"></div>
  <a href="missing.html">broken page</a>
  <a href="#absent">missing fragment</a>
  <a href="other.html#present">valid fragment</a>
</body>
</html>
"""

OTHER = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Fixture other page</title>
  <script type="application/ld+json">{"@context": "https://schema.org"}</script>
</head>
<body>
  <div id="present"></div>
</body>
</html>
"""


class SiteStructureCheckTest(unittest.TestCase):
    def test_reports_each_structural_defect(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.html").write_text(INDEX, encoding="utf-8")
            (root / "other.html").write_text(OTHER, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(TOOL), "--root", str(root)],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )

        self.assertEqual(result.returncode, 1)
        self.assertIn("index.html: JSON-LD block 1: invalid JSON", result.stderr)
        self.assertIn("index.html: duplicate id 'duplicate' appears 2 times", result.stderr)
        self.assertIn(
            "index.html: href 'missing.html': target 'missing.html' does not exist",
            result.stderr,
        )
        self.assertIn(
            "index.html: href '#absent': fragment #absent not found in index.html",
            result.stderr,
        )
        self.assertNotIn("other.html#present", result.stderr)
        self.assertIn("Site structure check failed with 4 error(s).", result.stderr)


if __name__ == "__main__":
    unittest.main()
