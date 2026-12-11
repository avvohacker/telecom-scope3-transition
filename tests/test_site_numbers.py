"""Guard that every published number is registered, declared, shaped or listed.

The tests re-run the census in `tools/check_site_numbers.py` on the committed
HTML pages and compare the result with `docs/reports/site-numbers.json`. They
are offline: they read repository files and use no server, browser or network.

`ShapeRuleTest` exercises every exclusion rule on a block that must match and
on a block that must not, so a rule cannot start hiding a real value silently.
"""

from __future__ import annotations

import json
import os
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_site_numbers as tool  # noqa: E402


def key(item):
    return (item["page"], item["number"], item["unit"], item["sentence"])


def shape_for(block, needle=None, example_page=False):
    needle = needle or re.search(r"\d[\d,]*", block).group(0)
    start = block.index(needle)
    return tool.shape_of(block, start, start + len(needle), example_page)


class SiteNumbersTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = tool.census()
        cls.committed = json.loads(tool.JSON_OUT.read_text(encoding="utf-8"))

    def test_report_is_committed(self):
        self.assertTrue(tool.JSON_OUT.exists(), "docs/reports/site-numbers.json is missing")
        self.assertTrue(tool.MD_OUT.exists(), "docs/reports/site-numbers.md is missing")

    def test_no_new_orphan(self):
        """Fail when a page carries a number that is neither registered, text nor shaped."""
        current = {key(item) for item in self.result["orphans"]}
        known = {key(item) for item in self.committed["orphans"]}
        new = current - known
        self.assertFalse(
            new,
            "a published page carries a number that is not in the register, not "
            "declared text, not a declared shape and not listed in "
            "docs/reports/site-numbers.md: " + repr(sorted(new)[:5]),
        )

    def test_no_stale_orphan(self):
        """Fail when the report lists an orphan that the pages no longer print."""
        current = {key(item) for item in self.result["orphans"]}
        known = {key(item) for item in self.committed["orphans"]}
        stale = known - current
        self.assertFalse(
            stale,
            "docs/reports/site-numbers.md lists an orphan that no page prints any "
            "more; re-run tools/check_site_numbers.py: " + repr(sorted(stale)[:5]),
        )

    def test_no_new_or_stale_shape(self):
        current = {key(item) for item in self.result["shapes"]}
        known = {key(item) for item in self.committed["shapes"]}
        self.assertFalse(current - known, "new shape: " + repr(sorted(current - known)[:5]))
        self.assertFalse(known - current, "stale shape: " + repr(sorted(known - current)[:5]))

    def test_counts_match(self):
        self.assertEqual(self.result["counts"], self.committed["counts"])

    def test_lists_partition_the_numbers(self):
        counts = self.result["counts"]
        self.assertEqual(
            counts["register"] + counts["text"] + counts["declared_structural"]
            + counts["shapes"] + counts["orphans"],
            counts["numbers"],
            "the five lists must hold every number token read",
        )
        self.assertEqual(counts["orphans"], len(self.result["orphans"]))
        self.assertEqual(counts["shapes"], len(self.result["shapes"]))

    def test_every_occurrence_has_a_page_and_a_sentence(self):
        for name in ("orphans", "shapes"):
            for item in self.result[name]:
                self.assertTrue(item["page"].endswith(".html"), item)
                self.assertTrue(item["number"], item)
                self.assertTrue(item["sentence"], item)

    def test_before_after_split_adds_up(self):
        self.assertEqual(sum(tool.RECONCILIATION.values()), 624,
                         "the before/after table must account for every old orphan")

    def test_every_shape_has_a_declared_rule(self):
        names = {item["shape"] for item in self.result["shapes"]}
        self.assertTrue(names <= set(tool.RULE_ORDER), "undeclared shape: "
                        + repr(sorted(names - set(tool.RULE_ORDER))))
        self.assertTrue(set(tool.RULE_ORDER) <= set(tool.SHAPE_RULES),
                        "a rule in RULE_ORDER has no description for the report")


class DeclaredStructuralTest(unittest.TestCase):
    """A declared formula value or definition is counted, never orphaned."""

    def test_a_declared_number_is_recognised(self):
        entry = tool.declared_structural_of("numbers-renewables.html", "1", "MWh")
        self.assertIsNotNone(entry, "the certificate definition must be declared")
        self.assertEqual(entry["kind"], "definition")
        entry = tool.declared_structural_of("numbers-in11.html", "30", "%")
        self.assertIsNotNone(entry, "the formula stake must be declared")
        self.assertEqual(entry["kind"], "formula value")

    def test_a_registered_prose_number_is_scoped_to_its_page(self):
        entry = tool.registered_prose_of("numbers-cat1.html", "37", "%")
        self.assertIsNotNone(entry, "the Category 1 share must be registered")
        self.assertEqual(entry["source"], "GSMA-MNZ-2026")
        self.assertIsNone(tool.registered_prose_of("findings.html", "37", "%"),
                          "the same 37% on another page must not be covered")
        self.assertIsNotNone(
            tool.registered_prose_of("numbers-coverage.html", "29.5", "MtCO2e"))

    def test_a_number_on_another_page_is_not_declared(self):
        self.assertIsNone(tool.declared_structural_of("numbers-en21.html", "30", "%"))

    def test_a_different_number_or_unit_is_not_declared(self):
        self.assertIsNone(tool.declared_structural_of("numbers-in11.html", "31", "%"))
        self.assertIsNone(tool.declared_structural_of("numbers-renewables.html", "1", "kWh"))

    def test_every_declaration_names_its_page_and_kind(self):
        for entry in tool.DECLARED_STRUCTURAL:
            self.assertTrue(entry["page"].endswith(".html"), entry)
            self.assertIn(entry["kind"], ("formula value", "definition"), entry)
            self.assertTrue(entry["note"], entry)


class ShapeRuleTest(unittest.TestCase):
    def test_structure_corpus_path(self):
        self.assertEqual(tool.mask_structure("The ledger is corpus/20-calculation-recipes.md."),
                         "The ledger is" + " " * (len(" corpus/20-calculation-recipes.md.") - 1) + ".")
        self.assertIn("20", tool.mask_structure("The ledger has 20 rows."))

    def test_structure_section_locator(self):
        self.assertIsNone(re.search(r"\d", tool.mask_structure("GHG Protocol, \u00a77.5")))
        self.assertIn("7.5", tool.mask_structure("The share is 7.5%."))

    def test_build_summary(self):
        self.assertEqual(shape_for("24 rows: 22 match the source, 1 differ, 1 cannot be verified."),
                         "build summary")
        self.assertEqual(shape_for("The table holds 22 values and 24 measurements."), "")

    def test_build_count(self):
        self.assertEqual(shape_for("The 28 indexed documents keep their editorial order."),
                         "build count")
        self.assertEqual(shape_for("The report covers 28 countries."), "")

    def test_coverage_row_counts(self):
        row = "corpus/04-emission-factors.md 11 11 0 0 \u2014 covered"
        self.assertEqual(shape_for(row, "11"), "build count")
        self.assertEqual(shape_for("corpus/04-emission-factors.md holds 11 rows \u2014 covered"), "")

    def test_quoted_claim(self):
        self.assertEqual(shape_for("The earlier \u201cover 90%\u201d claim was dropped."),
                         "quoted earlier claim")
        self.assertEqual(shape_for("The share is about 90%."), "")

    def test_retracted_claim(self):
        self.assertEqual(
            shape_for("Removed the statement that cooling can be up to 40% of RAN energy."),
            "quoted earlier claim")
        self.assertEqual(shape_for("Cooling uses about 40% of RAN energy."), "")

    def test_version_history(self):
        self.assertEqual(shape_for("Version 0.3 added the 139-row table export."),
                         "version history")
        self.assertEqual(shape_for("The policy applies from 2035."), "")

    def test_category_ordinal(self):
        self.assertEqual(shape_for("The ledger holds 13 categories in total."), "category ordinal")
        self.assertEqual(shape_for("The category accounts for 13% of emissions."), "")

    def test_category_list_is_structure(self):
        self.assertIsNone(
            re.search(r"\d", tool.mask_structure("Categories 1\u201314 and Recipes 4 to 14 are reported.")))
        self.assertIn("13", tool.mask_structure("The category accounts for 13% of emissions."))

    def test_ordinal_cell(self):
        self.assertEqual(shape_for("1\u20137, 11"), "category ordinal")
        self.assertEqual(shape_for("310"), "")

    def test_ordinal_tail_of_a_table_row(self):
        self.assertEqual(shape_for("04. Emission factors Factor hierarchies. 1\u20137, 11", "7,"),
                         "category ordinal")
        self.assertEqual(shape_for("Emission factors 2019 and 2020 values"), "")

    def test_worked_example_input(self):
        block = "45 kgCO2e per router; 100,000 routers Category 1 worked example"
        self.assertEqual(shape_for(block, example_page=True), "worked-example input")
        self.assertEqual(shape_for(block, example_page=False), "")

    def test_attribution_locator(self):
        self.assertEqual(tool.attribution_reason("The figure is on p. 11."),
                         "a page, section or table locator in the block")
        self.assertEqual(tool.attribution_reason("The figure is 11."), "")

    def test_attribution_publisher(self):
        self.assertEqual(tool.attribution_reason("GSMA models the sector from disclosures."),
                         "a publisher name in the block")
        self.assertEqual(tool.attribution_reason("The sector model uses disclosures."), "")

    def test_attribution_card_key(self):
        self.assertEqual(tool.attribution_reason("The workbook desnz-2026 states the factor."),
                         "a source-card or workbook key in the block")
        self.assertEqual(tool.attribution_reason("The workbook states the factor."), "")


if __name__ == "__main__":
    unittest.main()
