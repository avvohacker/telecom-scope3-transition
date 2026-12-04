#!/usr/bin/env python3
"""Regression tests for public category labels."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import build_corpus  # noqa: E402

DOCUMENTS = (
    "04-emission-factors.md",
    "14-circular-economy.md",
    "20-calculation-recipes.md",
)


def category_label(values: list[int]) -> str:
    """Format sorted category numbers as compressed runs."""
    numbers = sorted(int(value) for value in values)
    if not numbers:
        return ""
    parts = []
    start = previous = numbers[0]
    for value in numbers[1:] + [None]:
        if value is not None and value == previous + 1:
            previous = value
            continue
        if previous - start >= 2:
            parts.append(f"{start}-{previous}")
        else:
            parts.append(", ".join(str(number) for number in range(start, previous + 1)))
        if value is not None:
            start = previous = value
    return ", ".join(parts)


def frontmatter_categories(document: str) -> list[int]:
    text = (ROOT / "corpus" / document).read_text(encoding="utf-8")
    meta, _body = build_corpus.split_frontmatter(text)
    return meta["scope3_categories"]


class PublicCategoryLabelTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        cls.index = (ROOT / "index.md").read_text(encoding="utf-8")
        cls.corpus_page = (ROOT / "docs" / "corpus.html").read_text(
            encoding="utf-8"
        ).splitlines()

    def test_public_labels_match_frontmatter(self) -> None:
        for document in DOCUMENTS:
            label = category_label(frontmatter_categories(document))
            with self.subTest(document=document):
                readme_rows = [
                    line
                    for line in self.readme
                    if f"(corpus/{document})" in line
                ]
                self.assertEqual(len(readme_rows), 1)
                self.assertIn(f"| {label} |", readme_rows[0])

                index_blocks = [
                    block
                    for block in self.index.split("\n### ")
                    if f"`corpus/{document}`" in block
                ]
                self.assertEqual(len(index_blocks), 1)
                self.assertIn(f"Categories: {label}.", index_blocks[0])

                corpus_rows = [
                    line
                    for line in self.corpus_page
                    if f"corpus/{document}" in line
                ]
                self.assertEqual(len(corpus_rows), 1)
                html_label = label.replace("-", "–")
                self.assertIn(f"<td>{html_label}</td>", corpus_rows[0])


if __name__ == "__main__":
    unittest.main()
