#!/usr/bin/env python3
"""Regression tests for the structured correction log."""

from __future__ import annotations

import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import build_corrections  # noqa: E402

SAMPLE = """# Verification register

## 2. Corrections applied

| Item | Original text | Correction | Source and locator |
|---|---|---|---|
| First | old | new | KEY, p. 1 |
| Second | old | new | KEY, p. 2 |

### 2.1 Later corrections

| Item | Original text | Correction | Source and locator |
|---|---|---|---|
| Third | old | new | KEY, p. 3 |

**v0.6 corrections.** The independent check corrected one statement.

| Item | Original text | Correction | Source and locator |
|---|---|---|---|
| Fourth | old | new | KEY, p. 4 |

### 2.2 Bibliographic corrections

- A note.
"""


class CorrectionVersionTest(unittest.TestCase):
    def test_versions_follow_the_register_subsections(self) -> None:
        corrections = build_corrections.parse_corrections(SAMPLE)
        self.assertEqual(
            [correction["version"] for correction in corrections],
            ["0.2", "0.2", "0.4/0.5", "0.6"],
        )

    def test_malformed_row_fails_instead_of_being_dropped(self) -> None:
        malformed = SAMPLE.replace(
            "| Third | old | new | KEY, p. 3 |",
            "| Third | old | KEY, p. 3 |",
        )
        with self.assertRaisesRegex(ValueError, "malformed correction row"):
            build_corrections.parse_corrections(malformed)

    def test_current_register_has_twelve_later_and_eight_v06_corrections(
        self,
    ) -> None:
        text = (
            ROOT / "corpus" / "reference" / "verification.md"
        ).read_text(encoding="utf-8")
        corrections = build_corrections.parse_corrections(text)
        counts = Counter(correction["version"] for correction in corrections)

        self.assertEqual(
            counts,
            Counter({"0.2": 13, "0.4/0.5": 12, "0.6": 8}),
        )
        self.assertEqual(len(corrections), 33)


if __name__ == "__main__":
    unittest.main()
