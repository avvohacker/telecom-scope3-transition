#!/usr/bin/env python3
"""Guard the front matter reader that title, url and file_url share.

The reader must accept a quoted value and an unquoted one, with or without a
space after the colon, and it must not read the `file_url` line as `url`: that
mistake once reported fifteen cards as having no address. These tests are
offline and write only to a temporary directory.
"""

import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import verify_sources

CARD = """---
id: sample
title: "A title with spaces"
url: "https://example.org/page"
file_url: "https://example.org/file.pdf"
file_status: no-public-document
bytes: 12
pages: 3
---

Body text.
"""

CARD_BARE = """---
id: sample
title: Bare
url: https://example.org/page
file_url: https://example.org/file.pdf?a=1&b=2
bytes: 12
pages: 3
---
"""


def parse(text):
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "card.md")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return verify_sources.parse_front_matter(path)


class SharedReaderTest(unittest.TestCase):
    def test_quoted_values_are_read(self):
        fields = parse(CARD)
        self.assertEqual(fields["title"], "A title with spaces", "a quoted title keeps its spaces")
        self.assertEqual(fields["url"], "https://example.org/page", "a quoted url must be read")
        self.assertEqual(fields["file_url"], "https://example.org/file.pdf", "a quoted file_url must be read")

    def test_unquoted_values_are_read(self):
        fields = parse(CARD_BARE)
        self.assertEqual(fields["title"], "Bare", "an unquoted title is one token")
        self.assertEqual(fields["url"], "https://example.org/page", "an unquoted url must be read")
        self.assertEqual(
            fields["file_url"],
            "https://example.org/file.pdf?a=1&b=2",
            "an unquoted file_url keeps its query string",
        )

    def test_file_url_is_not_read_as_url(self):
        text = CARD.replace('url: "https://example.org/page"\n', "")
        fields = parse(text)
        self.assertIsNone(fields.get("url"), "url must stay empty when only file_url is present")
        self.assertEqual(fields["file_url"], "https://example.org/file.pdf", "file_url must still be read")

    def test_file_status_marker_is_read(self):
        self.assertEqual(parse(CARD)["file_status"], "no-public-document", "the marker must be read")
        self.assertNotIn("file_status", parse(CARD_BARE), "a card without the marker must not gain one")


if __name__ == "__main__":
    unittest.main()
