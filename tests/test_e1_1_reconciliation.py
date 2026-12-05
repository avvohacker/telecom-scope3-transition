#!/usr/bin/env python3
"""Regression tests for the two illustrative reconciliations in the E1-1 document."""

from __future__ import annotations

import re
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = ROOT / "corpus" / "23-esrs-e1-1-transition-plan.md"

NEAR_TERM = (
    "Worked example: a complete E1-8 / E1-6 / E1-1 reconciliation (illustrative)"
)
LONG_TERM = (
    "Worked example: locked-in emissions against a 2040 net-zero target (illustrative)"
)

BASE = "2024 base (tCO2e)"
CURRENT = "2025 current (tCO2e)"
TARGET = "2030 E1-6 target (tCO2e)"
REDUCTION = "Planned reduction vs 2024 (tCO2e)"
CAPEX = "Capex 2025-2030 (EUR million)"
GAP = "Residual gap (tCO2e)"
LOCKED = "2040 locked-in before additional levers (tCO2e)"
FURTHER = "Further reduction (tCO2e)"
PROJECTED = "Projected 2040 (tCO2e)"
ALLOCATED = "2040 target, allocated pro rata (tCO2e)"

SCOPE_3_ROWS = (
    "Scope 3 Category 1",
    "Scope 3 Category 2",
    "Scope 3 Category 3",
    "Scope 3 Category 11",
    "Scope 3 Category 15",
)

NEAR_TERM_ROWS = (
    "Scope 1",
    "Scope 2, market-based",
    "Scope 2, location-based (memo)",
    "Scope 1+2, market-based (subtotal)",
    *SCOPE_3_ROWS,
    "Scope 3 covered (subtotal)",
    "Target boundary total",
    "Other Scope 3 outside target",
    "Total E1-8 inventory (memo)",
)

LONG_TERM_ROWS = (
    "Scope 1",
    "Scope 2, market-based",
    "Scope 1+2, market-based (subtotal)",
    *SCOPE_3_ROWS,
    "Scope 3 covered (subtotal)",
    "Target boundary total",
    "Other Scope 3 outside target (memo)",
    "Total E1-8 inventory (memo)",
)

NUMBER_RE = re.compile(r"[−-]?\d[\d,]*(?:\.\d+)?")
REMOVALS_RE = re.compile(
    r"the plan has ([\d,]+) tCO2e of contracted removals by 2040"
)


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


def parse_table(
    section: str, header_prefix: str
) -> tuple[list[str], dict[str, dict[str, str]]]:
    lines = section.splitlines()
    try:
        header_index = next(
            index
            for index, line in enumerate(lines)
            if line.startswith(header_prefix)
        )
    except StopIteration as error:
        raise ValueError(f"table not found: {header_prefix!r}") from error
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
    return header, table


def optional_number(cell: str) -> Decimal | None:
    if cell.strip().lower() in {"n/a", "—", "-", ""}:
        return None
    match = NUMBER_RE.search(cell)
    if match is None:
        raise ValueError(f"no number in table cell: {cell!r}")
    return Decimal(match.group(0).replace("−", "-").replace(",", ""))


def quantize(value: Decimal, places: int) -> Decimal:
    step = Decimal(1).scaleb(-places)
    return value.quantize(step, rounding=ROUND_HALF_UP)


def prose_only(section: str) -> str:
    """Drop Markdown table rows so prose checks cannot read table cells."""
    return "\n".join(
        line for line in section.splitlines() if not line.lstrip().startswith("|")
    )


class E11ReconciliationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        text = DOCUMENT.read_text(encoding="utf-8")
        sections = load_sections(text)
        cls.near_term_text = sections[NEAR_TERM]
        cls.long_term_text = sections[LONG_TERM]
        _, cls.near_term = parse_table(
            cls.near_term_text, "| E1-8 line | 2024 base (tCO2e) |"
        )
        _, cls.long_term = parse_table(
            cls.long_term_text,
            "| E1-8 line | 2040 locked-in before additional levers (tCO2e) |",
        )
        _, cls.uncovered = parse_table(
            cls.long_term_text, "| What remains uncovered in 2040 |"
        )

    def number(
        self,
        table: dict[str, dict[str, str]],
        row: str,
        column: str,
    ) -> Decimal:
        cell = table[row][column]
        value = optional_number(cell)
        if value is None:
            self.fail(f"{row}: {column} is not numeric: {cell!r}")
        return value

    def assert_columns_sum(
        self,
        table: dict[str, dict[str, str]],
        rows: tuple[str, ...],
        total_row: str,
        columns: tuple[str, ...],
    ) -> None:
        for column in columns:
            expected = sum(
                (self.number(table, row, column) for row in rows), Decimal(0)
            )
            self.assertEqual(
                self.number(table, total_row, column),
                expected,
                f"{total_row}: {column} is not the sum of its components",
            )

    def test_near_term_rows_project_and_gap(self) -> None:
        self.assertEqual(set(self.near_term), set(NEAR_TERM_ROWS))
        for row in ("Scope 1", "Scope 2, market-based", *SCOPE_3_ROWS):
            base = self.number(self.near_term, row, BASE)
            reduction = self.number(self.near_term, row, REDUCTION)
            target = self.number(self.near_term, row, TARGET)
            gap = self.number(self.near_term, row, GAP)
            self.assertEqual(
                gap,
                (base - reduction) - target,
                f"{row}: gap is not projected emissions minus the target",
            )

    def test_near_term_subtotals_and_total(self) -> None:
        columns = (BASE, CURRENT, TARGET, REDUCTION, CAPEX, GAP)
        self.assert_columns_sum(
            self.near_term,
            ("Scope 1", "Scope 2, market-based"),
            "Scope 1+2, market-based (subtotal)",
            columns,
        )
        self.assert_columns_sum(
            self.near_term,
            SCOPE_3_ROWS,
            "Scope 3 covered (subtotal)",
            columns,
        )
        self.assert_columns_sum(
            self.near_term,
            ("Scope 1+2, market-based (subtotal)", "Scope 3 covered (subtotal)"),
            "Target boundary total",
            columns,
        )
        boundary = self.number(self.near_term, "Target boundary total", BASE)
        outside = self.number(
            self.near_term, "Other Scope 3 outside target", BASE
        )
        memo = self.number(
            self.near_term, "Total E1-8 inventory (memo)", BASE
        )
        self.assertEqual(
            memo,
            boundary + outside,
            "the memo total does not add Scope 3 outside the target boundary",
        )
        for column in (TARGET, GAP):
            self.assertIsNone(
                optional_number(
                    self.near_term["Total E1-8 inventory (memo)"][column]
                ),
                f"the memo total must not publish a value in {column}",
            )

    def test_near_term_target_allocation_and_coverage(self) -> None:
        boundary_base = self.number(self.near_term, "Target boundary total", BASE)
        self.assertEqual(boundary_base, Decimal(1895000))

        for row in (
            "Scope 1",
            "Scope 2, market-based",
            "Scope 1+2, market-based (subtotal)",
        ):
            self.assertEqual(
                self.number(self.near_term, row, TARGET),
                self.number(self.near_term, row, BASE) / 2,
                f"{row}: target is not a 50% reduction against 2024",
            )
        for row in (*SCOPE_3_ROWS, "Scope 3 covered (subtotal)"):
            self.assertEqual(
                self.number(self.near_term, row, TARGET),
                self.number(self.near_term, row, BASE) * Decimal("0.7"),
                f"{row}: target is not a 30% reduction against 2024",
            )

        target = self.number(self.near_term, "Target boundary total", TARGET)
        self.assertEqual(
            target,
            self.number(
                self.near_term, "Scope 1+2, market-based (subtotal)", TARGET
            )
            + self.number(self.near_term, "Scope 3 covered (subtotal)", TARGET),
            "the boundary target is not Scope 1+2 plus covered Scope 3",
        )

        projection = boundary_base - self.number(
            self.near_term, "Target boundary total", REDUCTION
        )
        self.assertEqual(projection, Decimal(1462000))
        gap = self.number(self.near_term, "Target boundary total", GAP)
        self.assertEqual(gap, projection - target)
        self.assertEqual(gap, Decimal(201500))
        self.assertEqual(
            quantize(gap / boundary_base * 100, 1), Decimal("10.6")
        )
        self.assertEqual(quantize(gap / target * 100, 1), Decimal("16.0"))

        reduction = self.number(
            self.near_term, "Target boundary total", REDUCTION
        )
        required = boundary_base - target
        self.assertEqual(required, Decimal(634500))
        self.assertEqual(
            quantize(reduction / required * 100, 1), Decimal("68.2")
        )
        self.assertEqual(
            quantize(
                self.number(self.near_term, "Scope 3 Category 1", GAP)
                / gap
                * 100,
                1,
            ),
            Decimal("67.0"),
        )

        covered_scope3 = self.number(
            self.near_term, "Scope 3 covered (subtotal)", BASE
        )
        outside = self.number(
            self.near_term, "Other Scope 3 outside target", BASE
        )
        inventory = self.number(
            self.near_term, "Total E1-8 inventory (memo)", BASE
        )
        self.assertEqual(inventory, Decimal(2015000))
        self.assertEqual(
            quantize(boundary_base / inventory * 100, 1), Decimal("94.0")
        )
        self.assertEqual(
            quantize(covered_scope3 / (covered_scope3 + outside) * 100, 1),
            Decimal("92.9"),
        )

        location = self.number(
            self.near_term, "Scope 2, location-based (memo)", BASE
        )
        market = self.number(self.near_term, "Scope 2, market-based", BASE)
        self.assertEqual(location - market, Decimal(70000))
        self.assertIsNone(
            optional_number(
                self.near_term["Scope 2, location-based (memo)"][TARGET]
            ),
            "the location-based memo row must not carry a 2030 target",
        )

        capex = self.number(self.near_term, "Target boundary total", CAPEX)
        self.assertEqual(capex, Decimal(385))
        self.assertEqual(
            quantize(capex * Decimal(1000000) / reduction, 0), Decimal(889)
        )

    def test_long_term_rows_project_and_gap(self) -> None:
        self.assertEqual(set(self.long_term), set(LONG_TERM_ROWS))
        for row in ("Scope 1", "Scope 2, market-based", *SCOPE_3_ROWS):
            locked = self.number(self.long_term, row, LOCKED)
            further = self.number(self.long_term, row, FURTHER)
            projected = self.number(self.long_term, row, PROJECTED)
            allocated = self.number(self.long_term, row, ALLOCATED)
            gap = self.number(self.long_term, row, GAP)
            self.assertEqual(
                projected,
                locked - further,
                f"{row}: projection is not locked-in emissions minus further levers",
            )
            self.assertEqual(
                gap,
                projected - allocated,
                f"{row}: gap is not projected emissions minus the allocated target",
            )

    def test_long_term_subtotals_and_total(self) -> None:
        columns = (LOCKED, FURTHER, PROJECTED, ALLOCATED, GAP)
        self.assert_columns_sum(
            self.long_term,
            ("Scope 1", "Scope 2, market-based"),
            "Scope 1+2, market-based (subtotal)",
            columns,
        )
        self.assert_columns_sum(
            self.long_term,
            SCOPE_3_ROWS,
            "Scope 3 covered (subtotal)",
            columns,
        )
        self.assert_columns_sum(
            self.long_term,
            ("Scope 1+2, market-based (subtotal)", "Scope 3 covered (subtotal)"),
            "Target boundary total",
            columns,
        )
        boundary = self.number(self.long_term, "Target boundary total", LOCKED)
        outside = self.number(
            self.long_term, "Other Scope 3 outside target (memo)", LOCKED
        )
        memo = self.number(
            self.long_term, "Total E1-8 inventory (memo)", LOCKED
        )
        self.assertEqual(
            memo,
            boundary + outside,
            "the memo total does not add Scope 3 outside the target boundary",
        )
        for column in (ALLOCATED, GAP):
            self.assertIsNone(
                optional_number(
                    self.long_term["Total E1-8 inventory (memo)"][column]
                ),
                f"the memo total must not publish a value in {column}",
            )

    def test_long_term_allocation_is_five_percent_of_the_base(self) -> None:
        boundary_base = self.number(self.near_term, "Target boundary total", BASE)
        ceiling = self.number(self.long_term, "Target boundary total", ALLOCATED)
        self.assertEqual(ceiling, boundary_base * Decimal("0.05"))
        self.assertEqual(ceiling, Decimal(94750))
        for row in ("Scope 1", "Scope 2, market-based", *SCOPE_3_ROWS):
            self.assertEqual(
                self.number(self.long_term, row, ALLOCATED),
                self.number(self.near_term, row, BASE) * Decimal("0.05"),
                f"{row}: 2040 allocation is not 5% of the 2024 base",
            )
        self.assertEqual(
            ceiling,
            sum(
                (
                    self.number(self.long_term, row, ALLOCATED)
                    for row in ("Scope 1", "Scope 2, market-based", *SCOPE_3_ROWS)
                ),
                Decimal(0),
            ),
        )

        locked = self.number(self.long_term, "Target boundary total", LOCKED)
        reduction = self.number(self.long_term, "Target boundary total", FURTHER)
        projected = self.number(
            self.long_term, "Target boundary total", PROJECTED
        )
        gap = self.number(self.long_term, "Target boundary total", GAP)
        self.assertEqual(locked, Decimal(970000))
        self.assertEqual(reduction, Decimal(773000))
        self.assertEqual(projected, Decimal(197000))
        self.assertEqual(projected, locked - reduction)
        self.assertEqual(gap, projected - ceiling)
        self.assertEqual(gap, Decimal(102250))
        self.assertEqual(
            quantize(reduction / locked * 100, 1), Decimal("79.7")
        )
        self.assertEqual(
            quantize((boundary_base - projected) / boundary_base * 100, 1),
            Decimal("89.6"),
        )
        self.assertEqual(
            quantize(
                self.number(self.long_term, "Scope 3 Category 1", GAP)
                / gap
                * 100,
                1,
            ),
            Decimal("95.4"),
        )

    def test_removals_gap_and_uncovered_items(self) -> None:
        match = REMOVALS_RE.search(self.long_term_text)
        self.assertIsNotNone(match, "the contracted removals figure is missing")
        removals = Decimal(match.group(1).replace(",", ""))
        self.assertEqual(removals, Decimal(25000))

        ceiling = self.number(self.long_term, "Target boundary total", ALLOCATED)
        gap = self.number(self.long_term, "Target boundary total", GAP)
        outside = self.number(
            self.long_term, "Other Scope 3 outside target (memo)", LOCKED
        )
        residual_gap = self.number(
            self.uncovered,
            "Residual emissions without a removal contract",
            "tCO2e",
        )
        self.assertEqual(residual_gap, ceiling - removals)
        self.assertEqual(residual_gap, Decimal(69750))
        self.assertEqual(
            self.number(
                self.uncovered,
                "Locked-in emissions above the 2040 ceiling",
                "tCO2e",
            ),
            gap,
        )
        self.assertEqual(
            self.number(
                self.uncovered, "Scope 3 outside the target boundary", "tCO2e"
            ),
            outside,
        )
        uncovered_total = self.number(
            self.uncovered,
            "Gross emissions not matched by the 2040 target",
            "tCO2e",
        )
        self.assertEqual(uncovered_total, gap + outside)
        self.assertEqual(uncovered_total, Decimal(222250))

    def test_narrative_reports_the_computed_figures(self) -> None:
        near_term_prose = prose_only(self.near_term_text)
        long_term_prose = prose_only(self.long_term_text)
        for figure in (
            "1,462,000",
            "1,260,500",
            "201,500",
            "634,500",
            "68.2%",
            "10.6%",
            "16.0%",
            "67.0%",
            "EUR 889",
            "94.0%",
            "92.9%",
            "70,000",
        ):
            self.assertIn(figure, near_term_prose)
        for figure in (
            "970,000",
            "773,000",
            "197,000",
            "94,750",
            "102,250",
            "79.7%",
            "89.6%",
            "95.4%",
            "25,000",
            "69,750",
            "222,250",
        ):
            self.assertIn(figure, long_term_prose)


if __name__ == "__main__":
    unittest.main()
