#!/usr/bin/env python3
"""Regression tests for the company target table and its derived percentages."""

from __future__ import annotations

import json
import re
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "corpus" / "reference" / "company-data-cards.md"
SOURCES = ROOT / "tests" / "fixtures" / "tim_target_sources.json"

TABLE_HEADER = "| Company | Target | Base year | Target year |"
YEAR_RE = re.compile(r"\b(?:FY)?(\d{2}|\d{4})\b")
EXPECTED_COMPANIES = {
    "Deutsche Telekom",
    "Vodafone",
    "Telefónica",
    "Orange",
    "BT Group",
    "TIM",
    "AT&T",
    "Verizon",
    "T-Mobile US",
    "Cellnex",
    "Equinix",
}


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_target_table(
    text: str,
) -> tuple[list[str], dict[str, dict[str, str]]]:
    lines = text.splitlines()
    header_index = next(
        index for index, line in enumerate(lines) if line.startswith(TABLE_HEADER)
    )
    header = split_row(lines[header_index])
    table: dict[str, dict[str, str]] = {}
    for line in lines[header_index + 1 :]:
        if not line.startswith("|"):
            break
        cells = split_row(line)
        if all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            continue
        if len(cells) != len(header):
            raise ValueError(f"malformed target row: {line!r}")
        table[cells[0]] = dict(zip(header, cells))
    return header, table


def parse_years(value: str) -> list[int]:
    years = []
    for match in YEAR_RE.finditer(value):
        year = int(match.group(1))
        years.append(year + 2000 if year < 100 else year)
    return years


def quantize(value: Decimal, places: int) -> Decimal:
    return value.quantize(
        Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP
    )


class TargetTableTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        text = CARDS.read_text(encoding="utf-8")
        cls.header, cls.rows = parse_target_table(text)
        cls.text = text
        cls.plan = json.loads(SOURCES.read_text(encoding="utf-8"))

    def test_target_rows_have_source_year_and_locator(self) -> None:
        self.assertEqual(set(self.rows), EXPECTED_COMPANIES)
        for company, row in self.rows.items():
            self.assertEqual(
                set(row), set(self.header), f"{company}: malformed target row"
            )
            for column in self.header:
                self.assertTrue(
                    row[column], f"{company}: empty target-table cell {column}"
                )
            self.assertRegex(
                row["Source and page"],
                r"\[[A-Z0-9-]+, pp?\.",
                f"{company}: source has no page or section locator",
            )
            base_years = parse_years(row["Base year"])
            target_years = parse_years(row["Target year"])
            self.assertTrue(base_years, f"{company}: no base year")
            self.assertTrue(target_years, f"{company}: no target year")
            self.assertGreaterEqual(
                min(target_years),
                max(base_years),
                f"{company}: target year precedes the base year",
            )

    def test_tim_derived_total_reduction(self) -> None:
        plan = self.plan
        row = self.rows[plan["company"]]
        source = f"[{plan['source']}, {plan['source_pages']}]"

        self.assertEqual(row["Base year"], str(plan["base_year"]))
        self.assertEqual(
            row["Target year"],
            " / ".join(str(year) for year in plan["target_years"]),
        )
        self.assertEqual(row["Source and page"], source)
        self.assertNotIn("TIM-AR-2025", row["Source and page"])
        self.assertIn(
            f"{plan['scope3_categories']} categories "
            f"({', '.join(str(value) for value in plan['excluded_categories'])} excluded)",
            row["Scope 3 coverage"],
        )
        self.assertIn("target covers total reported Scope 3", row["Scope 3 coverage"])
        for phrase in plan["target_phrases"]:
            self.assertIn(phrase, row["Target"])

        base = Decimal(plan["base_total_ktco2e"])
        latest = Decimal(plan["latest_total_ktco2e"])
        scope3 = Decimal(plan["latest_scope3_ktco2e"])
        reduction = (latest / base - Decimal(1)) * Decimal(100)
        expected = quantize(reduction, 1)

        self.assertEqual(expected, Decimal("-3.4"))
        expected_text = f"−{abs(expected):.1f}%"
        self.assertIn(expected_text, row["Latest data"])
        self.assertIn("(D)", row["Latest data"])
        self.assertIn("slightly up vs 2024", row["Latest data"])
        self.assertIn(
            f"{quantize(scope3 / Decimal(1000), 3)} MtCO2e",
            row["Latest data"],
        )
        self.assertIn(
            f"total {quantize(latest / Decimal(1000), 3)} MtCO2e",
            row["Latest data"],
        )
        self.assertIn(str(plan["latest_year"]), row["Latest data"])

    def test_tim_plan_perimeter_is_not_mixed_with_annual_report(self) -> None:
        narrative = next(
            line
            for line in self.text.splitlines()
            if line.startswith("The TIM target row uses")
        )
        self.assertIn("2026 plan's 2024 base and 2025 inventory", narrative)
        self.assertIn("exclude the Sparkle Group", narrative)
        self.assertIn("Annual Report 2025 perimeter", narrative)
        self.assertIn("Do not mix the two series", narrative)
        self.assertIn(
            "2,223.5 ktCO2e 2025 total and 2,302.8 ktCO2e 2024 base",
            narrative,
        )
        self.assertNotIn("2,202,376", narrative)


if __name__ == "__main__":
    unittest.main()
