#!/usr/bin/env python3
"""Guard the verdict rule and the front-matter parser of tools/verify_sources.py.

The verdict is decided by decide_verdict(): ok only when both the declared
SHA-256 and the declared byte count match the downloaded file.
"""

import os
import sys
import tempfile
import unittest

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools")
sys.path.insert(0, TOOLS)

from verify_sources import decide_verdict, parse_front_matter

SHA = "3e6bd8df548a456832b7b7ffce98781c6667a5c984cc8ef557c2666d06b29e2e"

CARD = """---
id: test-card
title: "Test Card"
publisher: "Test"
year: 2024
url: https://example.com
file_url: https://example.com/report.pdf
domain: test
accessed: 2026-12-07
status: downloaded
sha256: {sha}
bytes: 11710078
pages: 31
---
"""


def write_card(text):
    handle = tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8")
    with handle:
        handle.write(text)
    return handle.name


class VerdictTest(unittest.TestCase):
    def test_matching_hash_and_bytes_is_ok(self):
        self.assertEqual(decide_verdict(SHA, 11710078, SHA, 11710078), "ok")

    def test_wrong_hash_is_mismatch(self):
        other = "0" * 64
        self.assertEqual(decide_verdict(SHA, 11710078, other, 11710078), "mismatch")

    def test_wrong_byte_count_is_mismatch(self):
        self.assertEqual(decide_verdict(SHA, 11710078, SHA, 11710079), "mismatch")

    def test_missing_declared_values_is_mismatch(self):
        self.assertEqual(decide_verdict(None, None, SHA, 11710078), "mismatch")
        self.assertEqual(decide_verdict(SHA, None, SHA, 11710078), "mismatch")


class FrontMatterTest(unittest.TestCase):
    def test_unquoted_hash_bytes_and_pages_are_read(self):
        path = write_card(CARD.format(sha=SHA))
        try:
            fields = parse_front_matter(path)
            self.assertIsNotNone(fields, "front matter should parse")
            self.assertEqual(fields["sha256"], SHA)
            self.assertEqual(fields["bytes"], 11710078)
            self.assertEqual(fields["pages"], 31)
        finally:
            os.unlink(path)

    def test_quoted_values_are_read(self):
        text = CARD.format(sha=SHA).replace(f"sha256: {SHA}", f'sha256: "{SHA}"')
        path = write_card(text)
        try:
            fields = parse_front_matter(path)
            self.assertEqual(fields["sha256"], SHA)
        finally:
            os.unlink(path)

    def test_missing_pages_still_yields_ok_verdict(self):
        text = CARD.format(sha=SHA).replace("pages: 31\n", "")
        path = write_card(text)
        try:
            fields = parse_front_matter(path)
            self.assertIsNone(fields.get("pages"), "card has no pages field")
            self.assertEqual(decide_verdict(fields["sha256"], fields["bytes"], SHA, 11710078), "ok")
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
