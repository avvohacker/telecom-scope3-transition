#!/usr/bin/env python3
"""Regression tests for the audited UK emission factors and WTT examples."""

from __future__ import annotations

import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FACTORS = ROOT / "corpus" / "04-emission-factors.md"
CATEGORY_3 = ROOT / "corpus" / "07-cat3-fuel-energy-related.md"
RECIPES = ROOT / "corpus" / "20-calculation-recipes.md"

GENERATED = Decimal("0.13096")
T_AND_D = Decimal("0.01299")
CONSUMED = Decimal("0.14396")
WTT_ELECTRICITY = Decimal("0.03682")
WTT_DIESEL = Decimal("0.61101")


def quantize(value: Decimal, places: int) -> Decimal:
    return value.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)


class EmissionFactorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.factors = FACTORS.read_text(encoding="utf-8")
        cls.category_3 = CATEGORY_3.read_text(encoding="utf-8")
        cls.recipes = RECIPES.read_text(encoding="utf-8")

    def test_consumed_electricity_factor_is_generated_plus_losses(self) -> None:
        self.assertLessEqual(
            abs(GENERATED + T_AND_D - CONSUMED),
            Decimal("0.00001"),
            "the consumed factor is no longer the sum of generation and T&D",
        )
        for value in (GENERATED, T_AND_D, CONSUMED):
            self.assertIn(
                f"{value} kgCO2e per kWh",
                self.factors,
                f"the UK electricity factor {value} is missing from Doc 04",
            )

    def test_category_3_example_uses_current_wtt_factors(self) -> None:
        for value in ("0.03682", "0.61101", "62,030.2", "62.0"):
            self.assertIn(
                value,
                self.category_3,
                f"the Category 3 example is missing {value}",
            )
        for stale in ("0.0311", "0.548"):
            self.assertNotIn(
                stale,
                self.category_3,
                f"the Category 3 example still contains stale factor {stale}",
            )

        total_kg = (
            Decimal(1_000_000) * (WTT_ELECTRICITY + T_AND_D)
            + Decimal(20_000) * WTT_DIESEL
        )
        self.assertEqual(
            quantize(total_kg, 1),
            Decimal("62030.2"),
            "the Category 3 example total does not follow from its factors",
        )
        self.assertEqual(
            quantize(total_kg / 1000, 1),
            Decimal("62.0"),
            "the Category 3 example total is not 62.0 tCO2e",
        )

    def test_recipes_use_current_diesel_and_electricity_wtt_factors(self) -> None:
        for value in ("0.61101", "0.03682", "12,220.2", "44,184", "59.8"):
            self.assertIn(
                value,
                self.recipes,
                f"the calculation recipes are missing {value}",
            )
        for stale in ("0.0311", "0.548"):
            self.assertNotIn(
                stale,
                self.recipes,
                f"the calculation recipes still contain stale factor {stale}",
            )


if __name__ == "__main__":
    unittest.main()
