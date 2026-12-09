#!/usr/bin/env python3
"""Guard the number normaliser and the page check of tools/verify_values.py.

A decimal must stay a decimal (0.27, 6.61) and a thousands separator must be
removed (5,710,423; 1.097.573), or a check compares the wrong numbers.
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
        self.assertEqual(check_value(ENTRY, TEXT)["verdict"], "ok")

    def test_value_missing_from_the_declared_page_is_mismatch(self):
        entry = dict(ENTRY, value=240827)
        self.assertEqual(check_value(entry, TEXT)["verdict"], "mismatch")

    def test_value_is_found_on_another_page_only(self):
        entry = dict(ENTRY, value=999999)
        self.assertEqual(check_value(entry, TEXT)["verdict"], "mismatch")

    def test_nonexistent_declared_page_is_mismatch(self):
        entry = dict(ENTRY, pdf_page=9999)
        self.assertEqual(check_value(entry, TEXT)["verdict"], "mismatch")

    def test_substring_of_a_printed_number_is_mismatch(self):
        # 109757 is a prefix of the printed 1,097,573 on page 94; a
        # substring search would wrongly report ok.
        entry = dict(ENTRY, value=109757)
        self.assertEqual(check_value(entry, TEXT)["verdict"], "mismatch")
        entry = dict(ENTRY, value=97573)
        self.assertEqual(check_value(entry, TEXT)["verdict"], "mismatch")

    def test_no_text_is_never_verified(self):
        self.assertEqual(check_value(ENTRY, None)["verdict"], "never-verified")

    def test_no_page_is_never_verified(self):
        entry = dict(ENTRY)
        entry.pop("pdf_page")
        self.assertEqual(check_value(entry, TEXT)["verdict"], "never-verified")


if __name__ == "__main__":
    unittest.main()
