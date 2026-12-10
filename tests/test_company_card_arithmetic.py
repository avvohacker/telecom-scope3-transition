#!/usr/bin/env python3
"""Regression tests for company-card percentages and category arithmetic."""

from __future__ import annotations

import json
import re
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "corpus" / "reference" / "company-data-cards.md"
SOURCES = ROOT / "tests" / "fixtures" / "company_card_sources.json"

YEAR_RE = re.compile(r"(?:FY\d{2}|\d{4})")
PERCENT_RE = re.compile(r"(\d+(?:\.\d+)?)%")
PROSE_RE = re.compile(
    r"Category\s+(\d+)(?:\+(\d+))?\s+(?:\([^)]*\)\s*)?is\s+(\d+(?:\.\d+)?)%"
)
BULLET_RE = re.compile(
    r"Category\s+(\d+)(?:\+(\d+))?(?:\s+(?:share|total))?"
    r"[^.%]{0,60}?(\d+(?:\.\d+)?)%"
)
TABLE_COLUMNS = {
    "1": "Cat. 1",
    "2": "Cat. 2",
    "1+2": "Cat. 1+2",
    "15": "Cat. 15",
}


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def load_sections(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    heading = None
    lines: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            if heading is not None:
                sections[heading] = "\n".join(lines)
            heading = line[3:].strip()
            lines = []
        elif heading is not None:
            lines.append(line)
    if heading is not None:
        sections[heading] = "\n".join(lines)
    return sections


def parse_number(cell: str) -> Decimal:
    match = re.search(r"-?\d[\d,]*(?:\.\d+)?", cell)
    if match is None:
        raise ValueError(f"no number in table cell: {cell!r}")
    return Decimal(match.group(0).replace(",", ""))


def decimal_places(value: Decimal) -> int:
    return max(0, -value.as_tuple().exponent)


def quantize(value: Decimal, places: int) -> Decimal:
    step = Decimal(1).scaleb(-places)
    return value.quantize(step, rounding=ROUND_HALF_UP)


def parse_percent(cell: str) -> tuple[Decimal, int]:
    match = PERCENT_RE.fullmatch(cell.strip())
    if match is None:
        raise ValueError(f"no percentage in table cell: {cell!r}")
    value = Decimal(match.group(1))
    return value, decimal_places(value)


def parse_percentages(cell: str) -> list[tuple[Decimal, int]]:
    values = []
    for match in PERCENT_RE.finditer(cell):
        value = Decimal(match.group(1))
        values.append((value, decimal_places(value)))
    if not values:
        raise ValueError(f"no percentage in table cell: {cell!r}")
    return values


def parse_number_with_places(cell: str) -> tuple[Decimal, int]:
    value = parse_number(cell)
    return value, decimal_places(value)


def parse_year_rows(section: str) -> list[dict[str, Decimal | int]]:
    """Return the three-year rows, keyed by the table header, not position."""
    header: list[str] | None = None
    rows = []
    total_column = None
    for line in section.splitlines():
        if not line.startswith("|"):
            continue
        cells = split_row(line)
        if (
            header is None
            and cells[0] in {"Year", "Fiscal year"}
            and len(cells) > 1
            and cells[1].startswith("Scope 3 (")
        ):
            header = cells
            total_column = next(name for name in header if name.startswith("Total"))
            continue
        if header is None:
            continue
        if all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            continue
        if len(cells) != len(header) or YEAR_RE.fullmatch(cells[0]) is None:
            continue
        record = dict(zip(header, cells))
        share, places = parse_percent(record["Scope 3 share"])
        rows.append(
            {
                "year": cells[0],
                "scope3": parse_number(record[header[1]]),
                "scope1_2": parse_number(record[header[2]]),
                "location": record[
                    next(name for name in header if name.startswith("Scope 2 location"))
                ],
                "total": parse_number(record[total_column]),
                "share": share,
                "places": places,
            }
        )
    return rows


def parse_markdown_table(
    section: str, header_prefix: str
) -> dict[str, dict[str, str]]:
    lines = section.splitlines()
    header_index = next(
        index for index, line in enumerate(lines) if line.startswith(header_prefix)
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
            raise ValueError(f"malformed table row: {line!r}")
        table[cells[0]] = dict(zip(header, cells))
    return table


def parse_comparison_table(section: str) -> dict[str, dict[str, str]]:
    return parse_markdown_table(section, "| Company | Year | Scope 3 (Mt)")


def parse_summary_table(section: str) -> dict[str, dict[str, str]]:
    return parse_markdown_table(
        section, "| Company | Reporting year | Scope 3"
    )


def scope3_to_mt_factor(section: str) -> Decimal:
    for line in section.splitlines():
        if not line.startswith("|"):
            continue
        cells = split_row(line)
        if (
            len(cells) < 2
            or cells[0] not in {"Year", "Fiscal year"}
            or not cells[1].startswith("Scope 3 (")
        ):
            continue
        if "MtCO2e" in cells[1]:
            return Decimal(1)
        if "tCO2e" in cells[1]:
            return Decimal("0.000001")
    raise ValueError("company table has no Scope 3 unit header")


def parse_prose_shares(section: str) -> dict[str, tuple[Decimal, int]]:
    shares = {}
    for match in PROSE_RE.finditer(section):
        category = match.group(1)
        if match.group(2):
            category += f"+{match.group(2)}"
        value = Decimal(match.group(3))
        shares[category] = (value, decimal_places(value))
    return shares


def parse_bullet_shares(
    section: str, company: str
) -> dict[str, tuple[Decimal, int]]:
    line = next(
        line
        for line in section.splitlines()
        if line.startswith(f"- **{company}**")
    )
    shares = {}
    for match in BULLET_RE.finditer(line):
        category = match.group(1)
        if match.group(2):
            category += f"+{match.group(2)}"
        value = Decimal(match.group(3))
        shares[category] = (value, decimal_places(value))
    return shares


def category_value(value: str | list[str]) -> Decimal:
    if isinstance(value, list):
        return sum((Decimal(item) for item in value), Decimal(0))
    return Decimal(value)


def computed_category_shares(company: dict) -> dict[str, Decimal]:
    total = Decimal(company["scope3_reported"])
    shares = {
        category: Decimal(100) * category_value(value) / total
        for category, value in company["categories"].items()
    }
    if "1" in company["categories"] and "2" in company["categories"]:
        cat_1_2 = category_value(company["categories"]["1"]) + category_value(
            company["categories"]["2"]
        )
        shares["1+2"] = Decimal(100) * cat_1_2 / total
    return shares


class CompanyCardArithmeticTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        sections = load_sections(CARDS.read_text(encoding="utf-8"))
        cls.sections = sections
        cls.fixture = json.loads(SOURCES.read_text(encoding="utf-8"))
        cls.companies = cls.fixture["companies"]
        cls.comparison = parse_comparison_table(
            sections["Comparison with the GSMA shares"]
        )
        cls.comparison_companies = set(cls.comparison) - {"GSMA aggregate"}
        cls.summary = parse_summary_table(sections["Summary"])

    def test_scope3_share_matches_every_company_year(self) -> None:
        checked = 0
        for company in self.companies:
            section = self.sections[company]
            rows = parse_year_rows(section)
            self.assertEqual(len(rows), 3, f"{company}: expected three data years")
            for row in rows:
                calculated = (
                    Decimal(100) * row["scope3"] / row["total"]
                )
                self.assertEqual(
                    quantize(calculated, int(row["places"])),
                    row["share"],
                    f"{company} {row['year']}: Scope 3 share does not follow "
                    f"from {row['scope3']} / {row['total']}",
                )
                unit = Decimal(1).scaleb(
                    -max(
                        decimal_places(row["scope3"]),
                        decimal_places(row["scope1_2"]),
                        decimal_places(row["total"]),
                    )
                )
                # Equinix prints the subtotal and the total at tonne precision
                # while each component is rounded, so the printed total can
                # differ from Scope 3 + Scope 1+2 by the rounding of the
                # components. The card states that the page warns of this.
                tolerance = Decimal(100) if company == "Equinix" else unit
                self.assertLessEqual(
                    abs(row["total"] - (row["scope3"] + row["scope1_2"])),
                    tolerance,
                    f"{company} {row['year']}: total does not equal Scope 3 + Scope 1+2",
                )
                checked += 1
        self.assertEqual(checked, 33, "expected 33 company-year rows")

    def test_summary_and_comparison_scope3_values(self) -> None:
        self.assertEqual(
            set(self.summary),
            set(self.companies),
            "the summary table and the source fixture must cover the same companies",
        )
        for company_name, company in self.companies.items():
            year = company["year"]
            section = self.sections[company_name]
            year_rows = {row["year"]: row for row in parse_year_rows(section)}
            card_year = year_rows[year]
            summary_row = self.summary[company_name]
            comparison_row = self.comparison[company_name]

            self.assertEqual(summary_row["Reporting year"], year)
            self.assertEqual(comparison_row["Year"], year)

            factor = scope3_to_mt_factor(section)
            summary_scope3, summary_scope3_places = parse_number_with_places(
                summary_row["Scope 3"]
            )
            summary_scope1_2, summary_scope1_2_places = parse_number_with_places(
                summary_row["Scope 1+2"]
            )
            comparison_scope3, comparison_scope3_places = parse_number_with_places(
                comparison_row["Scope 3 (Mt)"]
            )
            summary_share, summary_share_places = parse_percent(
                summary_row["Scope 3 share"]
            )
            comparison_shares = parse_percentages(
                comparison_row["Scope 3 share*"]
            )

            self.assertEqual(
                summary_scope3,
                quantize(card_year["scope3"] * factor, summary_scope3_places),
                f"{company_name}: summary Scope 3 does not match the company table",
            )
            self.assertEqual(
                summary_scope1_2,
                quantize(card_year["scope1_2"] * factor, summary_scope1_2_places),
                f"{company_name}: summary Scope 1+2 does not match the company table",
            )
            self.assertEqual(
                comparison_scope3,
                quantize(card_year["scope3"] * factor, comparison_scope3_places),
                f"{company_name}: comparison Scope 3 does not match the company table",
            )
            self.assertEqual(
                summary_scope3,
                comparison_scope3,
                f"{company_name}: summary and comparison Scope 3 values differ",
            )

            calculated_share = (
                Decimal(100)
                * card_year["scope3"]
                / (card_year["scope3"] + card_year["scope1_2"])
            )
            self.assertEqual(
                summary_share,
                quantize(calculated_share, summary_share_places),
                f"{company_name}: summary Scope 3 share does not match the company table",
            )
            self.assertEqual(
                comparison_shares[0][0],
                quantize(calculated_share, comparison_shares[0][1]),
                f"{company_name}: comparison Scope 3 share does not match the company table",
            )
            self.assertEqual(
                summary_share,
                comparison_shares[0][0],
                f"{company_name}: summary and comparison Scope 3 shares differ",
            )

            if len(comparison_shares) == 2:
                self.assertIn(
                    "market_scope1_2_tco2e",
                    company,
                    f"{company_name}: market-based share has no source Scope 1+2 value",
                )
                market_scope1_2 = Decimal(company["market_scope1_2_tco2e"])
                market_share = (
                    Decimal(100)
                    * card_year["scope3"]
                    / (card_year["scope3"] + market_scope1_2)
                )
                self.assertEqual(
                    comparison_shares[1][0],
                    quantize(market_share, comparison_shares[1][1]),
                    f"{company_name}: market-based Scope 3 share does not match "
                    "the source Scope 1+2 value",
                )
            else:
                self.assertNotIn(
                    "market_scope1_2_tco2e",
                    company,
                    f"{company_name}: fixture has a market Scope 1+2 value but "
                    "the comparison table has no market-based share",
                )

    def test_category_shares_match_source_values(self) -> None:
        self.assertEqual(
            self.comparison_companies,
            set(self.companies),
            "the fixture and the comparison table must cover the same companies",
        )
        for company_name, company in self.companies.items():
            row = self.comparison[company_name]
            year_rows = {
                item["year"]: item
                for item in parse_year_rows(self.sections[company_name])
            }
            card_year = year_rows[company["year"]]
            source_total = Decimal(company["scope3_reported"])
            total_unit = Decimal(1).scaleb(-decimal_places(card_year["scope3"]))
            self.assertLessEqual(
                abs(card_year["scope3"] - source_total),
                total_unit,
                f"{company_name}: card Scope 3 total does not match the source value",
            )
            calculated = computed_category_shares(company)
            reported = {
                key: Decimal(value)
                for key, value in company.get("reported_shares", {}).items()
            }
            prose = parse_prose_shares(self.sections[company_name])
            bullets = parse_bullet_shares(
                self.sections["Comparison with the GSMA shares"], company_name
            )

            for category, expected in calculated.items():
                column = TABLE_COLUMNS.get(category)
                if column is not None and PERCENT_RE.fullmatch(row[column]):
                    value, places = parse_percent(row[column])
                    self.assertEqual(
                        quantize(expected, places),
                        value,
                        f"{company_name} Category {category}: source values give "
                        f"{quantize(expected, places)}%, card table gives {value}%",
                    )

            for category, expected in reported.items():
                column = TABLE_COLUMNS[category]
                value, places = parse_percent(row[column])
                self.assertEqual(
                    quantize(expected, places),
                    value,
                    f"{company_name} Category {category}: source reports "
                    f"{expected}%, card table gives {value}%",
                )

            for category, (value, places) in prose.items():
                expected = calculated.get(category, reported.get(category))
                self.assertIsNotNone(
                    expected,
                    f"{company_name} Category {category}: no source value in fixture",
                )
                self.assertEqual(
                    quantize(expected, places),
                    value,
                    f"{company_name} Category {category}: source values give "
                    f"{quantize(expected, places)}%, card text gives {value}%",
                )

            for category, (value, places) in bullets.items():
                expected = calculated.get(category, reported.get(category))
                self.assertIsNotNone(
                    expected,
                    f"{company_name} Category {category}: no source value in fixture",
                )
                self.assertEqual(
                    quantize(expected, places),
                    value,
                    f"{company_name} Category {category}: source values give "
                    f"{quantize(expected, places)}%, comparison bullet gives {value}%",
                )

            if company_name == "BT Group":
                # The 2025 category table is not verifiable in this pass, so the
                # card publishes absolute values and no shares. The dedicated
                # test below checks those values.
                continue
            for category in calculated:
                if category in prose or category in TABLE_COLUMNS:
                    continue
                self.fail(
                    f"{company_name} Category {category}: source value has no "
                    "corresponding percentage in the card"
                )

            for category, column in TABLE_COLUMNS.items():
                cell = row[column]
                if PERCENT_RE.fullmatch(cell) is None:
                    continue
                self.assertIn(
                    category,
                    calculated | reported,
                    f"{company_name} Category {category}: card table publishes "
                    f"{cell}, but the fixture has no source value",
                )

    def test_location_column_is_declared_or_not_disclosed(self) -> None:
        located = 0
        not_retrieved = 0
        not_disclosed = 0
        for company in self.companies:
            rows = parse_year_rows(self.sections[company])
            self.assertEqual(len(rows), 3, f"{company}: expected three data years")
            for row in rows:
                cell = row["location"]
                if cell == "n.d.":
                    not_disclosed += 1
                    continue
                if cell == "n.v.":
                    not_retrieved += 1
                    continue
                self.assertIsNotNone(
                    re.fullmatch(r"[0-9][0-9,]*", cell),
                    f"{company} {row['year']}: Scope 2 location is neither a "
                    f"number, n.d. nor n.v.: {cell!r}",
                )
                located += 1
        self.assertEqual(located, 25, "expected 25 located Scope 2 values")
        self.assertEqual(
            not_retrieved, 2, "expected n.v. for T-Mobile US 2023 and 2024"
        )
        self.assertEqual(
            not_disclosed, 6, "expected n.d. for BT and Vodafone, three years each"
        )
        self.assertEqual(located + not_retrieved + not_disclosed, 33)

    def test_bt_category_values_are_absolute_and_flagged(self) -> None:
        section = self.sections["BT Group"]
        self.assertIn("1,862,225 tCO2e", section)
        self.assertIn("225,138 tCO2e", section)
        self.assertIn("2,087,363 tCO2e", section)
        self.assertIn("207,907 tCO2e", section)
        self.assertIn("220,544 tCO2e", section)
        self.assertIn(
            "Category not verifiable: the publisher serves the 2026 edition", section
        )
        self.assertIsNone(
            PROSE_RE.search(section),
            "BT card still publishes a category percentage; only absolute values "
            "are allowed while the 2025 table is unavailable",
        )
        for column in ("Cat. 1", "Cat. 2", "Cat. 1+2", "Cat. 15"):
            self.assertEqual(
                self.comparison["BT Group"][column],
                "n.v.",
                f"BT Group {column}: the comparison table must not publish an "
                "unverifiable share",
            )

    def test_cellnex_category_two_rounds_to_64(self) -> None:
        company = self.companies["Cellnex"]
        total = Decimal(company["scope3_reported"])
        cat_1 = category_value(company["categories"]["1"])
        cat_2 = category_value(company["categories"]["2"])
        cat_1_2 = cat_1 + cat_2

        self.assertEqual(
            quantize(Decimal(100) * cat_2 / total, 1),
            Decimal("64.0"),
        )
        self.assertEqual(
            quantize(Decimal(100) * cat_1_2 / total, 1),
            Decimal("73.0"),
        )
        self.assertEqual(self.comparison["Cellnex"]["Cat. 2"], "64.0%")
        self.assertEqual(self.comparison["Cellnex"]["Cat. 1+2"], "73.0%")


if __name__ == "__main__":
    unittest.main()
