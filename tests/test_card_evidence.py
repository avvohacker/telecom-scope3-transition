"""A quotation must say where it prints, and a downloaded card must name its file.

The rule lives in `sources/README.md`, section "Writing a card: three fields per
sentence": a sentence about a document is written only with its page and the
hash of the file it was read in. This test makes two parts of that mechanical.

- A card with `status: downloaded` must declare a `sha256` of 64 hex characters.
- A `## Quotation` block must carry a locator: a page (`p. 12`, `p. ii`,
  `page 12`), the name of a part of the document (`section`, `chapter`,
  `appendix`, `table`, `figure`, `abstract`, `highlights`, `disclaimer`,
  `title`, `introduction`, `clause`, `category`, `part`), or the words
  "no page" for a source that prints no page numbers.

The page number in a locator is checked against the file only by a person: the
test proves that a locator exists, not that it is the right one. That check is
the one that has to be done while the page is open.

The functions take a mapping of path to text, so the negative cases are proven
on synthetic input rather than by breaking a committed card.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources"

FRONT_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)
STATUS_RE = re.compile(r"^status:[ \t]*(\S*)", re.M)
SHA_RE = re.compile(r"^sha256:[ \t]*(\S*)", re.M)
QUOTATION_RE = re.compile(r"^## Quotation[ \t]*$(.*?)(?=^## |\Z)", re.M | re.S)

LOCATOR_RE = re.compile(
    r"\bpp?\.\s*(?:\d+|[ivxlcdm]+)\b"
    r"|\bpage\s+\d"
    r"|\b(?:section|chapter|appendix|table|figure|abstract|highlights?|disclaimer"
    r"|title|introduction|clause|category|part)\b"
    r"|\bno page\b",
    re.I,
)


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


def is_downloaded(front):
    """True when the card says it holds a file."""
    match = STATUS_RE.search(front)
    return bool(match) and match.group(1).strip().strip('"').strip("'") == "downloaded"


def downloaded_without_hash(texts):
    """Return the paths that say downloaded but declare no usable hash."""
    missing = []
    for path, text in texts.items():
        front, _ = split_card(text)
        if is_downloaded(front) and not re.fullmatch(r"[0-9a-f]{64}", declared_hash(front)):
            missing.append(path)
    return sorted(missing)


def quotation_without_locator(texts):
    """Return the paths whose quotation block names neither a page nor a part."""
    missing = []
    for path, text in texts.items():
        _, body = split_card(text)
        match = QUOTATION_RE.search(body)
        if not match:
            continue
        lines = [
            line for line in match.group(1).splitlines()
            if line.strip() and not line.lstrip().startswith(">")
        ]
        if not any(LOCATOR_RE.search(line) for line in lines):
            missing.append(path)
    return sorted(missing)


def card_texts():
    """Return {repo-relative path: text} for every card under sources/."""
    return {
        str(path.relative_to(ROOT)): path.read_text(encoding="utf-8")
        for path in sorted(SOURCES.rglob("*.md"))
    }


class CardEvidenceTest(unittest.TestCase):
    def test_every_downloaded_card_declares_a_hash(self):
        found = downloaded_without_hash(card_texts())
        self.assertEqual(
            found, [],
            "cards that say downloaded without a 64-hex sha256: " + ", ".join(found),
        )

    def test_every_quotation_says_where_it_prints(self):
        found = quotation_without_locator(card_texts())
        self.assertEqual(
            found, [],
            "cards whose quotation names neither a page nor a part of the "
            "document: " + ", ".join(found),
        )

    def test_a_downloaded_card_without_a_hash_is_detected(self):
        texts = {
            "sources/a.md": "---\nstatus: downloaded\n---\n\nbody\n",
            "sources/b.md": "---\nstatus: downloaded\nsha256: " + "a" * 64 + "\n---\n\nbody\n",
            "sources/c.md": "---\nstatus: metadata-only\n---\n\nno file\n",
        }
        self.assertEqual(downloaded_without_hash(texts), ["sources/a.md"])

    def test_a_quotation_without_a_locator_is_detected(self):
        texts = {
            "sources/a.md": "---\nstatus: downloaded\n---\n\n## Quotation\n\n> \"A sentence.\"\n\nNo locator here.\n",
            "sources/b.md": "---\nstatus: downloaded\n---\n\n## Quotation\n\n> \"A sentence.\"\n\nSection 4.2.1, p. 15.\n",
            "sources/c.md": "---\nstatus: metadata-only\n---\n\n## Quotation\n\n> \"A sentence.\"\n\nWeb page, no page numbers.\n",
        }
        self.assertEqual(quotation_without_locator(texts), ["sources/a.md"])

    def test_a_located_quotation_passes(self):
        texts = {
            "sources/a.md": "---\nstatus: downloaded\n---\n\n## Quotation\n\n> \"A sentence.\"\n\nTable 7, printed p. 113.\n",
            "sources/b.md": "---\nstatus: downloaded\n---\n\n## Quotation\n\n> \"A sentence.\"\n\nTitle, p. i.\n",
        }
        self.assertEqual(quotation_without_locator(texts), [])


if __name__ == "__main__":
    unittest.main()
