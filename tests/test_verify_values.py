#!/usr/bin/env python3
"""Guard the number normaliser, the page check and the anchor rule of
tools/verify_values.py.

The old check accepted a number anywhere on the page. The anchor rule is the
guard against that: the number must stand near the line that states it in the
source card, or near the workbook locator when the card does not print it.
"""

import os
import sys
import unittest

TOOLS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools")
sys.path.insert(0, TOOLS)

from verify_values import check_value, normalize_number, page_text

TEXT = """===== PDFPAGE 93 =====
Scope 3 total 999,999 tCO2e
===== PDFPAGE 94 =====
Total gross indirect (scope 3) GHG emissions (tCO2eq) 1,137,140 1,011,614 1,097,573
"""

CARD = """# Test card

- Scope 3 totals 1,097,573 tCO2e for 2025, against 1,011,614 for 2024 and 1,137,140 for 2023 (PDF p. 94).
"""

ENTRY = {"id": "x", "value": 1097573, "unit": "tCO2e", "citation_key": "K", "pdf_page": 94}


class NormalizeNumberTest(unittest.TestCase):
    def test_decimal_point_is_kept(self):
        self.assertEqual(normalize_number("0.27"), 0.27)
        self.assertEqual(normalize_number("6.61"), 6.61)

    def test_decimal_comma_is_read_as_decimal(self):
        self.assertEqual(normalize_number("0,27"), 0.27)

    def test_comma_thousands_are_removed(self):
        self.assertEqual(normalize_number("5,710,423"), 5710423)
        self.assertEqual(normalize_number("240,827"), 240827)

    def test_dot_thousands_are_removed(self):
        self.assertEqual(normalize_number("1.097.573"), 1097573)

    def test_thousands_with_decimal_tail(self):
        self.assertEqual(normalize_number("1,706,690.1409"), 1706690.1409)

    def test_bare_integer_is_its_own_value(self):
        self.assertEqual(normalize_number("1097573"), 1097573)

    def test_not_a_number_returns_none(self):
        self.assertIsNone(normalize_number("N/A"))
        self.assertIsNone(normalize_number(""))
        self.assertIsNone(normalize_number(None))


class PageTextTest(unittest.TestCase):
    def test_marked_page_is_isolated(self):
        self.assertIn("1,097,573", page_text(TEXT, 94))
        self.assertNotIn("1,097,573", page_text(TEXT, 93))

    def test_text_without_markers_returns_none(self):
        self.assertIsNone(page_text("plain text", 94))


class CheckValueTest(unittest.TestCase):
    def test_value_on_the_declared_page_is_ok(self):
        self.assertEqual(check_value(ENTRY, TEXT, CARD)["verdict"], "ok")

    def test_value_missing_from_the_declared_page_is_mismatch(self):
        card = "- Scope 3 totals 240,827 tCO2e for 2025 (PDF p. 94).\n"
        entry = dict(ENTRY, value=240827)
        self.assertEqual(check_value(entry, TEXT, card)["verdict"], "mismatch")

    def test_value_is_found_on_another_page_only(self):
        card = "- Scope 3 total 999,999 tCO2e (PDF p. 94).\n"
        entry = dict(ENTRY, value=999999)
        self.assertEqual(check_value(entry, TEXT, card)["verdict"], "mismatch")

    def test_nonexistent_declared_page_is_mismatch(self):
        entry = dict(ENTRY, pdf_page=9999)
        self.assertEqual(check_value(entry, TEXT, CARD)["verdict"], "mismatch")

    def test_substring_of_a_printed_number_is_mismatch(self):
        # 109757 is a prefix of the printed 1,097,573 on page 94; a
        # substring search would wrongly report ok.
        card = "- Scope 3 totals 109,757 tCO2e (PDF p. 94).\n"
        entry = dict(ENTRY, value=109757)
        self.assertEqual(check_value(entry, TEXT, card)["verdict"], "mismatch")
        card = "- Scope 3 totals 97,573 tCO2e (PDF p. 94).\n"
        entry = dict(ENTRY, value=97573)
        self.assertEqual(check_value(entry, TEXT, card)["verdict"], "mismatch")

    def test_no_text_is_never_verified(self):
        self.assertEqual(check_value(ENTRY, None, CARD)["verdict"], "never-verified")

    def test_no_page_is_never_verified(self):
        entry = dict(ENTRY)
        entry.pop("pdf_page")
        self.assertEqual(check_value(entry, TEXT, CARD)["verdict"], "never-verified")

    def test_card_without_an_anchor_is_not_locatable(self):
        result = check_value(ENTRY, TEXT, "# Card\n\nThis card states no number.\n")
        self.assertEqual(result["verdict"], "not-locatable")
        self.assertIn("no line with value", result["detail"])

    def test_missing_card_is_not_locatable(self):
        result = check_value(ENTRY, TEXT, None)
        self.assertEqual(result["verdict"], "not-locatable")
        self.assertIn("source card not found", result["detail"])


PAGE_74 = """===== PDFPAGE 74 =====
Total Gross indirect (Scope 3) GHG emissions 2) 240,827 244,385 290,483 -1% -99.5%

E1-5 Energy consumption and mix
MWh 2025 2024 2019
Fossil sources
Fuel consumption from coal and coal products 0 0 0
Fuel consumption from crude oil and petroleum products 3,939 4,863 16,717
Fuel consumption from natural gas 157 152 376
Fuel consumption from other fossil sources 0 0 0
Consumption of purchased or acquired electricity,
heat, steam, and cooling from fossil sources 624 764 109,495
1. Total fossil energy consumption 4,720 5,779 126,588
Total energy consumption (1+2+3) 314,249 296,744 278,043
"""

CARD_240 = "- Scope 3 totals 240,827 tCO2e for 2025 (PDF p. 74).\n"


class NumberElsewhereTest(unittest.TestCase):
    """A number on the page away from the entry must never be ok.

    314,249 is printed on page 74 as total energy consumption. It is a real
    number on the page, but it is not the Scope 3 total. A card that states it
    as the Scope 3 total must fail.
    """

    def test_number_elsewhere_on_the_page_is_not_ok(self):
        card = "- Scope 3 totals 314,249 tCO2e for 2025 (PDF p. 74).\n"
        entry = {"id": "wrong", "value": 314249, "unit": "tCO2e",
                 "citation_key": "TELE2-2025", "pdf_page": 74}
        result = check_value(entry, PAGE_74, card)
        self.assertNotEqual(result["verdict"], "ok")
        self.assertEqual(result["verdict"], "mismatch")
        self.assertIn("not near the anchor", result["detail"])

    def test_correct_number_near_the_anchor_is_ok(self):
        entry = {"id": "right", "value": 240827, "unit": "tCO2e",
                 "citation_key": "TELE2-2025", "pdf_page": 74}
        self.assertEqual(check_value(entry, PAGE_74, CARD_240)["verdict"], "ok")


ROUNDING_TEXT = """===== PDFPAGE 52 =====
Waste disposal I52 520.58023
"""
ROUNDING_CARD = "- Waste disposal I52 is 520.58 kgCO2e per tonne (workbook row 52).\n"
ROUNDING_ENTRY = {
    "id": "desnz-2026-cr-42-i52", "value": 520.58, "unit": "kgCO2e per tonne",
    "citation_key": "DESNZ-2026", "pdf_page": 52,
    "rounding": {"source_decimals": 5, "declared_decimals": 2},
}


class RoundingTest(unittest.TestCase):
    """A declared rounding may bridge 520.58023 -> 520.58, and nothing else."""

    def test_declared_rounding_is_ok(self):
        result = check_value(ROUNDING_ENTRY, ROUNDING_TEXT, ROUNDING_CARD)
        self.assertEqual(result["verdict"], "ok")
        self.assertEqual(result["matched_numbers"], [520.58023])

    def test_same_entry_without_declaration_is_mismatch(self):
        entry = dict(ROUNDING_ENTRY)
        entry.pop("rounding")
        self.assertEqual(check_value(entry, ROUNDING_TEXT, ROUNDING_CARD)["verdict"],
                         "mismatch")

    def test_negative_control_altered_value_is_mismatch(self):
        # Deliberately altered: 521.9 is not the rounding of 520.58023.
        card = ROUNDING_CARD.replace("520.58", "521.9")
        entry = dict(ROUNDING_ENTRY, value=521.9)
        self.assertEqual(check_value(entry, ROUNDING_TEXT, card)["verdict"], "mismatch")

    def test_negative_control_other_rounding_is_mismatch(self):
        # 520.59 would need a different source number; the page holds
        # 520.58023, which rounds to 520.58 and to nothing else at 2 places.
        card = ROUNDING_CARD.replace("520.58", "520.59")
        entry = dict(ROUNDING_ENTRY, value=520.59)
        self.assertEqual(check_value(entry, ROUNDING_TEXT, card)["verdict"], "mismatch")

    def test_wrong_decimal_count_never_matches_by_rounding(self):
        # The page number has 5 decimals; a declaration claiming the
        # source prints 2 (or 3, 4, 6) must not bridge it.
        for source_places in (2, 3, 4, 6):
            entry = dict(ROUNDING_ENTRY,
                         rounding={"source_decimals": source_places,
                                   "declared_decimals": 2})
            self.assertEqual(check_value(entry, ROUNDING_TEXT, ROUNDING_CARD)["verdict"],
                             "mismatch", "source_decimals=%s must not match" % source_places)

    def test_malformed_rounding_is_ignored(self):
        for spec in ({"source_decimals": 2, "declared_decimals": 5},
                     {"source_decimals": "5", "declared_decimals": 2},
                     {"declared_decimals": 2}, "5->2", None):
            entry = dict(ROUNDING_ENTRY, rounding=spec)
            self.assertEqual(check_value(entry, ROUNDING_TEXT, ROUNDING_CARD)["verdict"],
                             "mismatch", "rounding=%r must not match" % (spec,))

    def test_rounding_does_not_cross_pages(self):
        entry = dict(ROUNDING_ENTRY, pdf_page=53)
        self.assertEqual(check_value(entry, ROUNDING_TEXT, ROUNDING_CARD)["verdict"],
                         "mismatch")


WORKBOOK_ENTRY = {
    "id": "desnz-2026-cr-78-i59", "value": 9.00687, "unit": "kgCO2e per tonne",
    "citation_key": "DESNZ-2026", "pdf_page": 59,
    "workbook_sheet": "Waste disposal",
    "workbook_line": "row 59, WEEE - mixed, column I (Landfill)",
}
WORKBOOK_CARD = "# DESNZ card\n\nThe card does not print this value as a line.\n"
WORKBOOK_TEXT = """===== PDFPAGE 59 =====
Waste disposal | row 59 | WEEE - mixed | Landfill | 9.00687 | kgCO2e per tonne
"""


class WorkbookAnchorTest(unittest.TestCase):
    def test_workbook_locator_is_an_anchor(self):
        self.assertEqual(check_value(WORKBOOK_ENTRY, WORKBOOK_TEXT, WORKBOOK_CARD)["verdict"],
                         "ok")

    def test_workbook_value_away_from_its_row_is_mismatch(self):
        text = """===== PDFPAGE 59 =====
Business travel | row 27 | Long-haul | 9.00687 | kgCO2e per passenger-kilometre
"""
        result = check_value(WORKBOOK_ENTRY, text, WORKBOOK_CARD)
        self.assertEqual(result["verdict"], "mismatch")
        self.assertIn("not near the anchor", result["detail"])


CARD_TABLE_ENTRY = {
    "id": "desnz-table",
    "citation_key": "DESNZ-2026",
    "value": 0.13096,
    "unit": "kgCO2e per kWh",
    "pdf_page": 25,
    "workbook_sheet": "UK electricity",
    "workbook_line": "row 25, UK electricity, column E",
    "workbook_cell": "E25",
}

CARD_TABLE_TEXT = """===== PDFPAGE 25 =====
UK electricity | row 25 | Electricity generated | kg CO2e: 0.13096 | cell E25
"""

CARD_TABLE_CARD = """---
id: desnz-2026
---

| Worksheet | Row | Value | Unit |
|---|---|---|---|
| UK electricity | Electricity generated | 1.3096 | kgCO2e per kWh |
"""


class CardTableConflictTest(unittest.TestCase):
    def test_card_table_must_state_the_expected_value(self):
        result = check_value(CARD_TABLE_ENTRY, CARD_TABLE_TEXT, CARD_TABLE_CARD)
        self.assertEqual(result["verdict"], "mismatch")
        self.assertIn("1.3096", result["detail"])


SUM_ENTRY = {
    "id": "sum-case", "value": 100, "unit": "tCO2e",
    "citation_key": "TEST", "pdf_page": 1,
    "workbook_line": "Reported total from components",
}
SUM_TEXT = """===== PDFPAGE 1 =====
Reported total from components
Component A 60 tCO2e
Component B 40 tCO2e
"""
SUM_CASE = {
    "kind": "sum", "result": 100,
    "components": [
        {"value": 60, "source": "p. 1", "line": "Component A 60"},
        {"value": 40, "source": "p. 1", "line": "Component B 40"},
    ],
}

ROUND_ENTRY = {
    "id": "round-case", "value": 100, "unit": "tCO2e",
    "citation_key": "TEST", "pdf_page": 1,
    "workbook_line": "Reported emissions",
}
ROUND_CASE = {
    "kind": "rounding", "result": 100, "source_value": 100.4,
    "tolerance": 0.5,
}


RATIO_ENTRY = {
    "id": "ratio-case", "value": 12.5, "unit": "MWh per site",
}
RATIO_CASE = {
    "kind": "ratio", "result": 12.5, "tolerance": 0.05,
    "numerator": {"value": 1421442, "source": "p. 100", "line": "Total energy"},
    "denominator": {"value": 113801, "source": "p. 12", "line": "sites"},
}


class DeclaredArithmeticTest(unittest.TestCase):
    def test_ocr_match_never_returns_plain_ok(self):
        result = check_value(ENTRY, TEXT, CARD, ocr=True)
        self.assertEqual(result["verdict"], "ok-ocr")

    def test_declared_sum_with_all_components_is_ok(self):
        result = check_value(SUM_ENTRY, SUM_TEXT, None, {"sum-case": SUM_CASE})
        self.assertEqual(result["verdict"], "ok")
        self.assertEqual(result["arithmetic"], "sum-case")

    def test_removing_a_component_from_a_declared_sum_is_mismatch(self):
        case = dict(SUM_CASE, components=SUM_CASE["components"][:1])
        result = check_value(SUM_ENTRY, SUM_TEXT, None, {"sum-case": case})
        self.assertEqual(result["verdict"], "mismatch")
        self.assertIn("remainder 40", result["detail"])

    def test_declared_ratio_without_a_page_is_ok(self):
        result = check_value(RATIO_ENTRY, None, None, {"ratio-case": RATIO_CASE})
        self.assertEqual(result["verdict"], "ok")
        self.assertEqual(result["arithmetic"], "ratio-case")

    def test_declared_ratio_with_a_wrong_denominator_is_mismatch(self):
        case = dict(RATIO_CASE, denominator={"value": 100000})
        result = check_value(RATIO_ENTRY, None, None, {"ratio-case": case})
        self.assertEqual(result["verdict"], "mismatch")
        self.assertIn("outside 0.05", result["detail"])

    def test_declared_rounding_inside_tolerance_is_ok(self):
        text = "===== PDFPAGE 1 =====\nReported emissions 100.4\n"
        result = check_value(ROUND_ENTRY, text, None, {"round-case": ROUND_CASE})
        self.assertEqual(result["verdict"], "ok")

    def test_rounding_shifted_by_one_tonne_is_mismatch(self):
        case = dict(ROUND_CASE, source_value=99.0)
        text = "===== PDFPAGE 1 =====\nReported emissions 99.0\n"
        result = check_value(ROUND_ENTRY, text, None, {"round-case": case})
        self.assertEqual(result["verdict"], "mismatch")
        self.assertIn("outside 0.5", result["detail"])


class AnchorLineTest(unittest.TestCase):
    def test_anchor_line_beats_card_summary(self):
        card = """---
id: desnz-2026-methodology
---

- Page 35, historical table, prints the consumed total as 0.14396 kgCO2e per kWh.
"""
        entry = {
            "value": 0.14396,
            "unit": "kgCO2e per kWh",
            "citation_key": "desnz-2026-methodology",
            "pdf_page": 35,
            "anchor_line": ("2025** 0.12943 0.00067 0.00086 0.13096 0.01284 "
                            "0.00007 0.00009 0.01299 0.14227 0.00074 0.00095 "
                            "0.14396 15.5%"),
        }
        text = ("===== PDFPAGE 35 =====\n"
                "2025** 0.12943 0.00067 0.00086 0.13096 0.01284 0.00007 "
                "0.00009 0.01299 0.14227 0.00074 0.00095 0.14396 15.5%\n")
        self.assertEqual(check_value(entry, text, card)["verdict"], "ok")


if __name__ == "__main__":
    unittest.main()
