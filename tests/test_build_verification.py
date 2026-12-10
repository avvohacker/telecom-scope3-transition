#!/usr/bin/env python3
"""Guard the card parser and the summary of tools/build_verification.py.

The register reads `bytes: 1234`, `sha256: <hex>` and `status: downloaded` from
the cards; the summary must count every card row once.
"""

import os
import sys
import tempfile
import unittest

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools")
sys.path.insert(0, TOOLS)

import build_verification

SHA = "4bcd1269c0f8f1b1a4f53a4f0d1f3cd5c1a2b3d4e5f6a7b8c9d0e1f2a11bb"

CARD = """---
id: {id}
title: "Test Card"
publisher: "Test"
domain: test
year: 2025
url: https://example.com
accessed: 2026-12-07
status: {status}
sha256: {sha}
bytes: {bytes}
pages: {pages}
licence: "All rights reserved"
---
"""


def write_card(text, name="card.md"):
    directory = tempfile.mkdtemp()
    path = os.path.join(directory, name)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


class CardFrontMatterTest(unittest.TestCase):
    def test_unquoted_hash_bytes_and_pages_are_read(self):
        path = write_card(CARD.format(id="card", status="downloaded", sha=SHA, bytes=5710423, pages=497))
        fields, state = build_verification.parse_card_front_matter(path)
        self.assertEqual(fields["sha256"], SHA)
        self.assertEqual(fields["bytes"], 5710423)
        self.assertEqual(fields["pages"], 497)
        self.assertEqual(state, "complete")

    def test_metadata_only_status_is_detected(self):
        path = write_card(CARD.format(id="card", status="metadata-only", sha="", bytes="N/A", pages="N/A"))
        fields, state = build_verification.parse_card_front_matter(path)
        self.assertEqual(fields["status"], "metadata-only")
        self.assertEqual(state, "metadata-only")

    def test_key_comes_from_front_matter_id(self):
        path = write_card(
            CARD.format(id="real-id", status="downloaded", sha=SHA, bytes=10, pages=1),
            name="different-name.md",
        )
        self.assertEqual(build_verification.card_key_from_file(path), "real-id")


class RegisterSummaryTest(unittest.TestCase):
    def test_summary_totals_match_the_card_count(self):
        markdown, _ = build_verification.generate_verification_md(check_mode=False)
        lines = markdown.splitlines()
        total = None
        counted = 0
        for line in lines:
            stripped = line.strip()
            if not stripped.startswith("|"):
                continue
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if len(cells) == 3 and cells[0] == "verdict":
                counted += int(cells[2])
            elif len(cells) == 2 and cells[0] == "**Total**":
                total = int(cells[1].strip("*"))
        self.assertIsNotNone(total, "the summary must print a Total row")
        self.assertEqual(counted, total, "every verdict must be counted in the total")

    def test_register_does_not_list_non_card_files(self):
        markdown, _ = build_verification.generate_verification_md(check_mode=False)
        self.assertIn("## Tabella delle sorgenti verificate", markdown)
        rows = [line for line in markdown.splitlines() if line.startswith("| ") and line.count("|") == 6]
        self.assertTrue(rows, "the register must list card rows")
        keys = {row.split("|")[1].strip() for row in rows}
        self.assertNotIn("cycle-index", keys, "cycle-index.md has no front matter and is not a card")
        self.assertNotIn("README", keys, "sources/README.md has no front matter and is not a card")


if __name__ == "__main__":
    unittest.main()
