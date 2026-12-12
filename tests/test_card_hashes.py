"""A card's printed hash must be the hash of the file it describes.

Two rules, both about a check that cannot fail:

- The SHA-256 of the empty string must never appear in a card. A printed
  hash of nothing matches nothing, so it reads as a check while proving
  nothing at all.
- A card that declares ``sha256`` in its front matter must print that same
  hash in its body, so a reader can compare the two without a tool. A body
  that says "SHA-256 computed" and prints no hash is the same defect in a
  quieter form.

The functions take a mapping of path to text, so the negative cases are
proven on synthetic input rather than by breaking a committed card.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"

EMPTY_SHA256 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
FRONT_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)
SHA_RE = re.compile(r"^sha256:[ \t]*(\S*)", re.M)


def split_card(text):
    """Return (front matter, body) for a card, or ("", text) without one."""
    match = FRONT_RE.match(text)
    if not match:
        return "", text
    return match.group(1), text[match.end():]


def declared_hash(front):
    """Return the sha256 the front matter declares, without quotes."""
    match = SHA_RE.search(front)
    if not match:
        return ""
    return match.group(1).strip().strip('"').strip("'")


def empty_hash_cards(texts):
    """Return the paths whose text prints the SHA-256 of the empty string."""
    return sorted(path for path, text in texts.items() if EMPTY_SHA256 in text)


def cards_without_body_hash(texts):
    """Return the paths that declare a sha256 but never print it in the body."""
    missing = []
    for path, text in texts.items():
        front, body = split_card(text)
        sha = declared_hash(front)
        if sha and sha not in body:
            missing.append(path)
    return sorted(missing)


def card_texts():
    """Return {repo-relative path: text} for every card under sources/."""
    return {
        str(path.relative_to(ROOT)): path.read_text(encoding="utf-8")
        for path in sorted(SOURCES.rglob("*.md"))
    }


class CardHashTest(unittest.TestCase):
    def test_no_card_prints_the_empty_string_hash(self):
        found = empty_hash_cards(card_texts())
        self.assertEqual(
            found, [],
            "cards that print the SHA-256 of the empty string, which can never "
            "fail a check: " + ", ".join(found),
        )

    def test_every_declared_hash_is_printed_in_the_body(self):
        found = cards_without_body_hash(card_texts())
        self.assertEqual(
            found, [],
            "cards whose front matter declares a sha256 the body never prints: "
            + ", ".join(found),
        )

    def test_the_empty_string_hash_is_detected(self):
        texts = {
            "sources/a.md": "---\nsha256: " + EMPTY_SHA256 + "\n---\n\nbody\n",
            "sources/b.md": "---\nsha256: " + "a" * 64 + "\n---\n\nbody " + "a" * 64 + "\n",
        }
        self.assertEqual(empty_hash_cards(texts), ["sources/a.md"])

    def test_a_missing_body_hash_is_detected(self):
        texts = {
            "sources/a.md": "---\nsha256: " + "b" * 64 + "\n---\n\nSHA-256 computed.\n",
            "sources/b.md": "---\nsha256: " + "c" * 64 + "\n---\n\nSHA-256 `" + "c" * 64 + "`\n",
            "sources/c.md": "---\nstatus: metadata-only\n---\n\nNo file.\n",
        }
        self.assertEqual(cards_without_body_hash(texts), ["sources/a.md"])


if __name__ == "__main__":
    unittest.main()
