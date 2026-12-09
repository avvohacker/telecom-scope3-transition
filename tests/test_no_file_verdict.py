#!/usr/bin/env python3
"""Guard the verdict for a card that asserts no public document exists.

A card can record that a publisher serves the source only to a customer or an
account holder. Such a card carries `file_status: no-public-document`. The
verification script must then report `no-file`, not `mismatch`: it compared a
PDF it found on a landing page with a hash the card never declared, and called
the source wrong. These tests are offline and read committed files only.
"""

import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_verification
import verify_sources

STATE = os.path.join(ROOT, "docs", "sources", "verification-state.json")

CARD = """---
id: sample-no-file
title: "Sample"
url: https://example.org/page
file_status: no-public-document
status: metadata-only
sha256: ""
bytes: 0
pages: 0
---
"""

CARD_WITH_FILE = """---
id: sample-with-file
title: "Sample"
url: https://example.org/page
file_url: https://example.org/file.pdf
status: downloaded
sha256: "{sha}"
bytes: 12
pages: 1
---
"""


def write(tmpdir, name, text):
    path = os.path.join(tmpdir, name)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


class NoFileMarkerTest(unittest.TestCase):
    def test_marker_is_read_from_the_front_matter(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "sample-no-file.md", CARD)
            fields = verify_sources.parse_front_matter(path)
        self.assertEqual(fields["file_status"], "no-public-document", "the marker must be parsed")

    def test_marker_is_absent_when_the_card_declares_no_marker(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "sample-with-file.md", CARD_WITH_FILE.format(sha="a" * 64))
            fields = verify_sources.parse_front_matter(path)
        self.assertNotIn("file_status", fields, "a card with a file must not carry the marker")


class RecordedNoFileCardsTest(unittest.TestCase):
    def test_every_no_file_card_is_marked_in_its_front_matter(self):
        with open(STATE, "r", encoding="utf-8") as handle:
            verdicts = {card["key"]: card["verdict"] for card in json.load(handle)["cards"]}
        files = {
            card["key"]: card["file"]
            for card in build_verification.gather_card_data()
            if card["key"] is not None
        }
        no_file = [key for key, verdict in verdicts.items() if verdict == "no-file"]
        self.assertTrue(no_file, "the state must record at least one no-file card")
        for key in no_file:
            self.assertIn(key, files, key + " must have a card")
            fields = verify_sources.parse_front_matter(os.path.join(ROOT, "sources", files[key]))
            self.assertEqual(
                fields.get("file_status"),
                "no-public-document",
                key + " is no-file and must carry the marker",
            )
            self.assertIsNone(fields.get("sha256"), key + " must not declare a hash")


if __name__ == "__main__":
    unittest.main()
