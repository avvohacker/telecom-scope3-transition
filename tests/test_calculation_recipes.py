#!/usr/bin/env python3
"""Regression tests for the worked examples in the calculation recipes."""

from __future__ import annotations

import re
import unittest
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = ROOT / "corpus" / "20-calculation-recipes.md"

RECIPE_HEADING_RE = re.compile(r"^Recipe (\d+):")
FENCE_RE = re.compile(r"```text\n(.*?)```", re.DOTALL)
NUMBER_RE = re.compile(r"\d[\d,]*(?:\.\d+)?")
UNIT_RE = re.compile(r"\b(?:kgCO2e|tCO2e|kWh|kW|kg|km|h|t)\b")
EXPRESSION_RE = re.compile(r"^[\d,.\s x×]+$")
RESULT_RE = re.compile(r"([\d,.]+)\s*(.*)")
TOTAL_RE = re.compile(r"^Total\s*=\s*([\d,.]+)\s*(\S.*)?$")
PERCENT_LABEL_RE = re.compile(r"^(?:Car|Rail)\s+(\d+)%$")

CALCULATION_COUNTS = {
    1: 1,
    2: 2,
    3: 2,
    4: 1,
    5: 1,
    6: 2,
    7: 1,
    8: 1,
    9: 1,
    10: 3,
    11: 1,
    12: 4,
    13: 2,
    14: 1,
}
TOTAL_RECIPES = (3, 6, 10)


@dataclass(frozen=True)
class Calculation:
    label: str | None
    expression: str
    results: tuple[tuple[Decimal, str], ...]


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


def decimal_places(value: Decimal) -> int:
    return max(0, -value.as_tuple().exponent)


def quantize(value: Decimal, places: int) -> Decimal:
    step = Decimal(1).scaleb(-places)
    return value.quantize(step, rounding=ROUND_HALF_UP)


def is_arithmetic(text: str) -> bool:
    stripped = UNIT_RE.sub("", text)
    return bool(
        EXPRESSION_RE.fullmatch(stripped) and "x" in stripped and NUMBER_RE.search(stripped)
    )


def parse_calculation(line: str) -> Calculation | None:
    parts = [part.strip() for part in line.strip().split("=")]
    if len(parts) < 2:
        return None
    if is_arithmetic(parts[0]):
        label = None
        expression = parts[0]
        published = parts[1:]
    elif is_arithmetic(parts[1]):
        label = parts[0]
        expression = parts[1]
        published = parts[2:]
    else:
        return None
    results = []
    for part in published:
        match = RESULT_RE.fullmatch(part)
        if match is None:
            return None
        results.append(
            (Decimal(match.group(1).replace(",", "")), match.group(2).strip())
        )
    if not results:
        return None
    return Calculation(label, expression, tuple(results))


def product(expression: str) -> Decimal:
    value = Decimal(1)
    for number in NUMBER_RE.findall(expression):
        value *= Decimal(number.replace(",", ""))
    return value


def tonnes(calculation: Calculation) -> Decimal:
    for value, unit in calculation.results:
        if unit.startswith("t"):
            return value
    raise ValueError(f"no tonnes result in {calculation.expression!r}")


class CalculationRecipeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        text = DOCUMENT.read_text(encoding="utf-8")
        cls.sections = load_sections(text)
        cls.recipes: dict[int, str] = {}
        for heading, section in cls.sections.items():
            match = RECIPE_HEADING_RE.match(heading)
            if match:
                cls.recipes[int(match.group(1))] = section
        cls.calculations = {
            number: cls.parse_calculations(section)
            for number, section in cls.recipes.items()
        }
        cls.totals = {
            number: cls.parse_total(cls.recipes[number]) for number in TOTAL_RECIPES
        }

    @staticmethod
    def parse_calculations(section: str) -> list[Calculation]:
        calculations = []
        for block in FENCE_RE.findall(section):
            for line in block.splitlines():
                calculation = parse_calculation(line)
                if calculation is not None:
                    calculations.append(calculation)
        return calculations

    @staticmethod
    def parse_total(section: str) -> Decimal:
        totals = []
        for block in FENCE_RE.findall(section):
            for line in block.splitlines():
                match = TOTAL_RE.match(line.strip())
                if match:
                    totals.append(Decimal(match.group(1).replace(",", "")))
        if len(totals) != 1:
            raise ValueError(f"expected one total line, found {len(totals)}")
        return totals[0]

    def calculation(self, recipe: int, label: str) -> Calculation:
        for calculation in self.calculations[recipe]:
            if calculation.label == label:
                return calculation
        self.fail(f"recipe {recipe}: no calculation labelled {label!r}")

    def test_all_recipes_and_examples_are_present(self) -> None:
        self.assertEqual(
            set(self.recipes), set(range(1, 15)), "recipe numbering changed"
        )
        self.assertEqual(
            {number: len(items) for number, items in self.calculations.items()},
            CALCULATION_COUNTS,
            "a worked-example line was added, removed or failed to parse",
        )

    def test_worked_examples_recompute(self) -> None:
        checked = 0
        for number, calculations in self.calculations.items():
            for calculation in calculations:
                computed = product(calculation.expression)
                published, _ = calculation.results[0]
                self.assertEqual(
                    quantize(computed, decimal_places(published)),
                    published,
                    f"recipe {number}: {calculation.expression} "
                    f"does not give {published}",
                )
                checked += 1
                if len(calculation.results) > 1:
                    first_value, first_unit = calculation.results[0]
                    second_value, second_unit = calculation.results[1]
                    self.assertTrue(
                        first_unit.startswith("kg") and second_unit.startswith("t"),
                        f"recipe {number}: unexpected conversion "
                        f"{first_unit!r} to {second_unit!r}",
                    )
                    self.assertEqual(
                        quantize(
                            first_value / 1000, decimal_places(second_value)
                        ),
                        second_value,
                        f"recipe {number}: {first_value} kg is not "
                        f"{second_value} t",
                    )
        self.assertEqual(checked, sum(CALCULATION_COUNTS.values()))

    def test_recipe_totals_match_their_components(self) -> None:
        water_treatment = self.calculation(3, "WTT")
        losses = self.calculation(3, "T&D")
        self.assertEqual(
            self.totals[3],
            quantize(
                tonnes(water_treatment) + tonnes(losses),
                decimal_places(self.totals[3]),
            ),
        )
        self.assertEqual(
            self.totals[3],
            quantize(
                (water_treatment.results[0][0] + losses.results[0][0]) / 1000,
                decimal_places(self.totals[3]),
            ),
            "the Category 3 total does not follow from the unrounded kg values",
        )

        self.assertEqual(
            self.totals[6],
            quantize(
                tonnes(self.calculation(6, "Sites"))
                + tonnes(self.calculation(6, "Fibre")),
                decimal_places(self.totals[6]),
            ),
        )

        self.assertEqual(
            self.totals[10],
            quantize(
                tonnes(self.calculation(10, "Car 60%"))
                + tonnes(self.calculation(10, "Rail 40%")),
                decimal_places(self.totals[10]),
            ),
        )

    def test_commuting_split_uses_the_stated_percentages(self) -> None:
        total = self.calculation(10, "Total distance").results[0][0]
        self.assertEqual(total, Decimal(33000000))
        car = self.calculation(10, "Car 60%")
        rail = self.calculation(10, "Rail 40%")
        car_km = Decimal(NUMBER_RE.search(car.expression).group(0).replace(",", ""))
        rail_km = Decimal(NUMBER_RE.search(rail.expression).group(0).replace(",", ""))
        self.assertEqual(car_km + rail_km, total)
        for calculation, distance in ((car, car_km), (rail, rail_km)):
            match = PERCENT_LABEL_RE.match(calculation.label or "")
            self.assertIsNotNone(match, "the commuting label lost its percentage")
            share = Decimal(match.group(1)) / 100
            self.assertEqual(
                distance / total,
                share,
                f"{calculation.label}: distance does not match the stated share",
            )

    def test_unit_conversion_factors(self) -> None:
        table = parse_markdown_table(
            self.sections["Unit conversions"], "| From | To |"
        )
        expected = {
            ("kWh", "MWh"): Decimal("0.001"),
            ("MWh", "GWh"): Decimal("0.001"),
            ("GWh", "TWh"): Decimal("0.001"),
            ("GB", "TB"): Decimal("0.001"),
            ("TB", "PB"): Decimal("0.001"),
            ("kg", "tonnes"): Decimal("0.001"),
            ("km", "miles"): Decimal("0.6214"),
            ("litres diesel", "kWh (approx.)"): Decimal("10.0"),
        }
        self.assertEqual(set(table), {source for source, _ in expected})
        for (source, target), factor in expected.items():
            row = table[source]
            self.assertEqual(row["To"], target)
            number = NUMBER_RE.search(row["Multiply by"])
            self.assertIsNotNone(number, f"{source}: no conversion factor")
            self.assertEqual(
                Decimal(number.group(0).replace(",", "")),
                factor,
                f"{source} to {target}: conversion factor changed",
            )


if __name__ == "__main__":
    unittest.main()
