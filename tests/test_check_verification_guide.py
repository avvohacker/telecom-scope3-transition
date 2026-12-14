#!/usr/bin/env python3
"""The verification-guide guardian must fail when the guide names a missing tool."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_verification_guide as guide


class VerificationGuideGuardianTest(unittest.TestCase):
    def test_a_stale_tool_name_fails(self):
        with tempfile.TemporaryDirectory() as d:
            td = Path(d)
            tools = td / "tools"
            tools.mkdir()
            (tools / "real.py").write_text("# ok\n", encoding="utf-8")
            guide_path = td / "docs" / "verification-guide.md"
            guide_path.parent.mkdir()
            guide_path.write_text("run python3 tools/real.py and tools/ghost.py\n",
                                  encoding="utf-8")
            stale = guide.find_stale_names(guide_path.read_text(encoding="utf-8"), tools)
            self.assertEqual(stale, ["ghost.py"])

    def test_all_named_tools_present_passes(self):
        stale = guide.find_stale_names(
            (ROOT / "docs" / "verification-guide.md").read_text(encoding="utf-8"),
            ROOT / "tools")
        self.assertEqual(stale, [])

    def test_the_tool_runs_clean_on_the_repository(self):
        import subprocess
        run = subprocess.run([sys.executable, str(ROOT / "tools" / "check_verification_guide.py"),
                              "--check"], cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


if __name__ == "__main__":
    unittest.main()
