#!/usr/bin/env python3
"""Regression test for the illustrative E1-8 table in the ESRS document."""

from __future__ import annotations

import re
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = ROOT / "corpus" / "22-csrd-esrs-2026.md"
HEADING = "## Worked example: reading E1-6 and E1-8 together"
TABLE_HEADER = "| E1-8 line | Illustrative value (tCO2e) | Note |"
NUMBER_RE = re.compile(r"-?\d[\d,]*(?:\.\d+)?")

SCOPE_3_ROWS = (
    "Scope 3 Category 1",
    "Scope 3 Category 2",
    "Scope 3 Category 3",
    "Scope 3 Category 11",
    "Scope 3 Category 15",
)


def load_section(text: str, heading: str) -> str:
    lines = text.splitlines()
    try:
        start = lines.index(heading)
    except ValueError as error:
        raise ValueError(f"section not found: {heading!r}") from error
    end = next(
        (index for index in range(start + 1, len(lines)) if lines[index].startswith("## ")),
        len(lines),
    )
    return "\n".join(lines[start:end])


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_table(section: str) -> dict[str, str]:
    lines = section.splitlines()
    try:
        header_index = lines.index(TABLE_HEADER)
    except ValueError as error:
        raise ValueError(f"table not found: {TABLE_HEADER!r}") from error
    table: dict[str, str] = {}
    for line in lines[header_index + 1 :]:
        if not line.startswith("|"):
            break
        cells = split_row(line)
        if all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            continue
        if len(cells) != 3:
            raise ValueError(f"malformed table row: {line!r}")
        table[cells[0]] = cells[1]
    return table


def number(cell: str) -> Decimal:
    match = NUMBER_RE.search(cell)
    if match is None:
        raise ValueError(f"no number in table cell: {cell!r}")
    return Decimal(match.group(0).replace(",", ""))


class EsrsE18TableTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        section = load_section(
            DOCUMENT.read_text(encoding="utf-8"), HEADING
        )
        cls.table = parse_table(section)

    def test_scope_3_total_is_the_sum_of_its_rows(self) -> None:
        total = number(self.table["Total Scope 3, significant categories"])
        components = sum(
            (number(self.table[row]) for row in SCOPE_3_ROWS), Decimal(0)
        )
        self.assertEqual(
            total,
            components,
            "the illustrative Scope 3 total is not the sum of Categories 1, 2, 3, 11 and 15",
        )
        self.assertEqual(total, Decimal(1565000))

    def test_scope_2_bases_differ_by_70_000(self) -> None:
        location = number(self.table["Scope 2, location-based"])
        market = number(self.table["Scope 2, market-based"])
        self.assertEqual(location, Decimal(310000))
        self.assertEqual(market, Decimal(240000))
        self.assertEqual(location - market, Decimal(70000))


if __name__ == "__main__":
    unittest.main()
