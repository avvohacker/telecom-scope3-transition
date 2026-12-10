"""Guard page references in the research documents.

A research citation must name a card, or a corpus key declared by a card, and a
page that exists in that card. The parser accepts the forms `[CARD, p. 12]`,
`[CARD, pp. 12-13]` and `[CARD, PDF p. 12]`.

The committed research file currently has no page citation. The tests still
prove the guard works with fixtures, so a future citation cannot point to a
missing card or a page beyond the end of the card.

The tests are offline: they read the committed Markdown cards only.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH_DIR = ROOT / "docs" / "research"
SOURCES_DIR = ROOT / "sources"

CITATION_RE = re.compile(
    r"\[([A-Za-z0-9][A-Za-z0-9._-]*)\s*,\s*"
    r"(?:PDF\s+)?pp?\.\s*(\d+)(?:\s*[\-–—]\s*(\d+))?\]",
    re.IGNORECASE,
)
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def parse_cards():
    """Return {card id or corpus key: page count} for the source cards."""
    cards = {}
    for path in SOURCES_DIR.rglob("*.md"):
        text = path.read_text(encoding="utf-8", errors="replace")
        match = FRONTMATTER_RE.match(text)
        if not match:
            continue
        front = match.group(1)
        card_id = re.search(r"^id:\s*(\S+)\s*$", front, re.MULTILINE)
        pages = re.search(r"^pages:\s*(\d+)\s*$", front, re.MULTILINE)
        if not card_id or not pages:
            continue
        count = int(pages.group(1))
        cards[card_id.group(1).lower()] = count
        keys = re.search(r"^corpus_keys:\s*\[([^\]]*)\]", front, re.MULTILINE)
        if keys:
            for key in keys.group(1).split(","):
                key = key.strip().strip('"').strip("'")
                if key:
                    cards[key.lower()] = count
    return cards


def citations(text):
    """Return (source, first page, last page) for each research citation."""
    found = []
    for match in CITATION_RE.finditer(text):
        first = int(match.group(2))
        last = int(match.group(3)) if match.group(3) else first
        found.append((match.group(1), first, last))
    return found


def citation_problems(text, cards):
    """Return citation errors with the file text and the card page counts."""
    problems = []
    for source, first, last in citations(text):
        count = cards.get(source.lower())
        if count is None:
            problems.append("source %r is not a card or corpus key" % source)
            continue
        for page in (first, last):
            if page < 1:
                problems.append("%s: page %d is not positive" % (source, page))
            elif page > count:
                problems.append(
                    "%s: page %d is beyond the %d pages of the card"
                    % (source, page, count)
                )
    return problems


class ResearchCitationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards = parse_cards()

    def test_the_committed_research_documents_cite_only_existing_pages(self):
        problems = []
        for path in sorted(RESEARCH_DIR.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            for problem in citation_problems(text, self.cards):
                problems.append("%s: %s" % (path.name, problem))
        self.assertEqual(problems, [], "\n".join(problems))

    def test_the_scanner_reads_a_page_citation(self):
        self.assertEqual(
            citations("The total is printed [TELENOR-2025, PDF p. 94]."),
            [("TELENOR-2025", 94, 94)],
        )

    def test_a_missing_card_is_rejected(self):
        problems = citation_problems("[NO-SUCH-CARD, p. 1]", self.cards)
        self.assertTrue(
            any("is not a card" in problem for problem in problems),
            problems,
        )

    def test_a_page_beyond_the_card_is_rejected(self):
        page = self.cards["telenor-2025"] + 1
        problems = citation_problems("[TELENOR-2025, p. %d]" % page, self.cards)
        self.assertTrue(
            any("beyond" in problem for problem in problems),
            problems,
        )

    def test_a_range_beyond_the_card_is_rejected(self):
        last = self.cards["telenor-2025"] + 1
        problems = citation_problems(
            "[TELENOR-2025, pp. %d-%d]" % (last - 2, last), self.cards
        )
        self.assertTrue(
            any("page %d is beyond" % last in problem for problem in problems),
            problems,
        )

    def test_a_valid_citation_passes(self):
        self.assertEqual(
            citation_problems("[TELENOR-2025, pp. 94-95]", self.cards),
            [],
        )


if __name__ == "__main__":
    unittest.main()
