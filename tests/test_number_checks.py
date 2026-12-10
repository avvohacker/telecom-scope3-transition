#!/usr/bin/env python3
"""Guard the number check that joins a chapter to the files its cards hold.

The tool must refuse a ledger that leaves a quantity unchecked, that quotes a
sentence the chapter does not contain, that records a value different from the
source, or that names a card whose hash is not the evidence file. These tests
are offline: the one workbook they read is built in a temporary directory.
"""

import json
import os
import sys
import tempfile
import unittest
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_numbers

SHA = "b5c4f2f86cdc74707337b2fb013b44ded189a1b528f5e29ea99856ba65ae0205"

# The ledgers committed with the repository, each with the page built from it.
COMMITTED = [
    ("docs/numbers/emission-factors.json", "docs/numbers.html"),
    ("docs/numbers/scope3-totals.json", "docs/numbers-scope3.html"),
    ("docs/numbers/calculation-recipes.json", "docs/numbers-recipes.html"),
    ("docs/numbers/esrs-e1-1.json", "docs/numbers-e1-1.html"),
    ("docs/numbers/data-centres.json", "docs/numbers-data-centres.html"),
    ("docs/numbers/renewables.json", "docs/numbers-renewables.html"),
    ("docs/numbers/company-data-cards.json", "docs/numbers-company-cards.html"),
    ("docs/numbers/cat3.json", "docs/numbers-cat3.html"),
    ("docs/numbers/cat1.json", "docs/numbers-cat1.html"),
    ("docs/numbers/verification.json", "docs/numbers-verification.html"),
    ("docs/numbers/cat2.json", "docs/numbers-cat2.html"),
    ("docs/numbers/cat11.json", "docs/numbers-cat11.html"),
    ("docs/numbers/net12.json", "docs/numbers-net12.html"),
    ("docs/numbers/en21.json", "docs/numbers-en21.html"),
    ("docs/numbers/dn09.json", "docs/numbers-dn09.html"),
    ("docs/numbers/in11.json", "docs/numbers-in11.html"),
    ("docs/numbers/es22.json", "docs/numbers-es22.html"),
    ("docs/numbers/bib.json", "docs/numbers-bib.html"),
]

# A chapter with one source value, from which a second number is derived.
DERIVED_CHAPTER = (
    "the base is 1,895,000 tCO2e on the target boundary\n"
    "the projection is 1,462,000 tCO2e for 2030\n"
)
DERIVED_LEDGER = {
    "schema_version": "1.0",
    "chapter": "corpus/23-esrs-e1-1-transition-plan.md",
    "checked_on": "2026-12-09",
    "rows": [
        {
            "id": "b1",
            "kind": "illustrative",
            "origin": "invented",
            "corpus_text": "the base is 1,895,000 tCO2e on the target boundary",
            "corpus_value": "1895000",
            "unit": "tCO2e",
            "page": "no source: an invented example",
            "verdict": "not verifiable",
            "reason": "the chapter declares these figures invented",
        },
        {
            "id": "b2",
            "kind": "illustrative",
            "origin": "invented",
            "corpus_text": "the projection is 1,462,000 tCO2e for 2030",
            "corpus_value": "433000",
            "unit": "tCO2e",
            "page": "no source: an invented example",
            "verdict": "not verifiable",
            "reason": "the chapter declares these figures invented",
        },
    ],
}


def derived_ledger(corpus_value="1462000", formula="{b1} - {b2}"):
    ledger = json.loads(json.dumps(DERIVED_LEDGER))
    ledger["rows"].append({
        "id": "b3",
        "kind": "arithmetic",
        "origin": "derived",
        "corpus_text": "1,462,000 tCO2e for 2030",
        "corpus_value": corpus_value,
        "unit": "tCO2e",
        "formula": formula,
        "page": "arithmetic of the example",
        "verdict": "matches",
    })
    return ledger

PDF_CHAPTER = '"value": 240827'
PDF_EVIDENCE = {
    "e1": {
        "file": "report.pdf",
        "sha256": SHA,
        "page": 12,
        "text": "2025 2024 2019\nTotal gross indirect (Scope 3) 240,827 244,385 290,483\nTotal GHG emissions 274,468 296,491 338,609",
    }
}
PDF_LEDGER = {
    "schema_version": "1.0",
    "chapter": "docs/values.json",
    "checked_on": "2026-12-09",
    "records_file": "docs/values.json",
    "evidence": "evidence.json",
    "rows": [
        {
            "id": "p1",
            "kind": "source",
            "record": "tele2-2025-s3-total",
            "corpus_text": '"value": 240827',
            "corpus_value": "240827",
            "unit": "tCO2e",
            "card": "card-a",
            "evidence": "e1",
            "pdf_page": 12,
            "page": "PDF page 12",
            "quoted_line": "Total gross indirect (Scope 3) 240,827 244,385 290,483",
            "source_value": "240,827",
            "verdict": "matches",
        }
    ],
}

CHAPTER = (
    "The UK set gives grid electricity generated 0.13096 kgCO2e per kWh\n"
    "and an average diesel car 0.17265 kgCO2e per vehicle-kilometre.\n"
)

LEDGER = {
    "schema_version": "1.0",
    "chapter": "corpus/04-emission-factors.md",
    "checked_on": "2026-12-09",
    "source_file": "evidence.xlsx",
    "source_file_sha256": SHA,
    "rows": [
        {
            "id": "r1",
            "kind": "source",
            "corpus_text": "grid electricity generated 0.13096 kgCO2e per kWh",
            "corpus_value": "0.13096",
            "unit": "kgCO2e per kWh",
            "card": "card-a",
            "file": "evidence.xlsx",
            "sheet": "UK electricity",
            "cell": "E25",
            "page": "worksheet 'UK electricity', cell E25",
            "source_value": "0.13096",
            "verdict": "matches",
        },
        {
            "id": "r2",
            "kind": "source",
            "corpus_text": "an average diesel car 0.17265 kgCO2e per vehicle-kilometre",
            "corpus_value": "0.17265",
            "unit": "kgCO2e per vehicle-kilometre",
            "card": "card-a",
            "page": "worksheet 'Passenger vehicles', cell D54",
            "source_value": "0.17265",
            "verdict": "matches",
        },
    ],
}


def copy_ledger():
    return json.loads(json.dumps(LEDGER))


def workbook_bytes(cell_value="0.13095999999999999"):
    """Build the smallest .xlsx the cell reader accepts, with one sheet and one cell."""
    workbook = (
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
        ' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<sheets><sheet name="UK electricity" sheetId="1" r:id="rId1"/></sheets></workbook>'
    )
    rels = (
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet"'
        ' Target="worksheets/sheet1.xml"/></Relationships>'
    )
    sheet = (
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>'
        '<row r="25"><c r="A25" t="inlineStr"><is><t>Electricity generated</t></is></c>'
        '<c r="E25"><v>' + cell_value + '</v></c></row></sheetData></worksheet>'
    )
    shared = '<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"/>'
    buffer = tempfile.SpooledTemporaryFile()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("xl/workbook.xml", workbook)
        archive.writestr("xl/_rels/workbook.xml.rels", rels)
        archive.writestr("xl/sharedStrings.xml", shared)
        archive.writestr("xl/worksheets/sheet1.xml", sheet)
    buffer.seek(0)
    data = buffer.read()
    buffer.close()
    return data


class RuleTest(unittest.TestCase):
    def problems(self, ledger=None, chapter=CHAPTER, digests=None, root=None):
        return check_numbers.validate(ledger or copy_ledger(), chapter,
                                      digests if digests is not None else {"card-a": SHA}, root)

    def test_a_consistent_ledger_passes(self):
        self.assertEqual(self.problems(), [], "the fixture ledger must pass")

    def test_unchecked_quantity_fails(self):
        chapter = CHAPTER + "diesel is 2.58354 kgCO2e per litre.\n"
        problems = self.problems(chapter=chapter)
        self.assertEqual(len(problems), 1, "a quantity with no row must fail")
        self.assertIn("2.58354", problems[0])

    def test_row_must_quote_the_chapter(self):
        ledger = copy_ledger()
        ledger["rows"][0]["corpus_text"] = "a sentence the chapter does not contain"
        problems = self.problems(ledger)
        self.assertTrue(any("not in the chapter" in problem for problem in problems),
                        "a row that invents its sentence must fail")

    def test_matches_row_must_agree_with_the_source(self):
        ledger = copy_ledger()
        ledger["rows"][0]["source_value"] = "0.13095"
        problems = self.problems(ledger)
        self.assertTrue(any("does not match source value" in problem for problem in problems),
                        "a matches row with another value must fail")

    def test_arithmetic_formula_is_evaluated(self):
        ledger = copy_ledger()
        ledger["rows"].append({
            "id": "r3", "kind": "arithmetic", "corpus_text": "an average diesel car 0.17265",
            "corpus_value": "17265", "unit": "kgCO2e", "card": "card-a",
            "formula": "10000 * 0.17265", "page": "arithmetic", "verdict": "matches",
        })
        problems = self.problems(ledger, chapter=CHAPTER + "")
        self.assertTrue(any("gives" in problem for problem in problems),
                        "a formula that does not produce the number must fail")

    def test_differs_row_needs_a_note(self):
        ledger = copy_ledger()
        ledger["rows"][1]["verdict"] = "differs"
        problems = self.problems(ledger)
        self.assertTrue(any("must say what the source states" in problem for problem in problems),
                        "a differs row without a note must fail")

    def test_not_verifiable_row_needs_a_reason(self):
        ledger = copy_ledger()
        ledger["rows"][1]["verdict"] = "not verifiable"
        ledger["rows"][1]["card"] = None
        problems = self.problems(ledger)
        self.assertTrue(any("must say why" in problem for problem in problems),
                        "a not verifiable row without a reason must fail")

    def test_card_digest_must_match_the_evidence_file(self):
        problems = self.problems(digests={"card-a": "a" * 64})
        self.assertTrue(any("declares" in problem for problem in problems),
                        "a card with another hash must fail")

    def test_row_needs_a_card(self):
        ledger = copy_ledger()
        ledger["rows"][1]["card"] = None
        problems = self.problems(ledger)
        self.assertTrue(any("needs a card" in problem for problem in problems),
                        "a source row with no card must fail")

    def test_arithmetic_on_invented_inputs_says_so(self):
        ledger = copy_ledger()
        ledger["rows"].append({
            "id": "r4", "kind": "arithmetic", "corpus_text": "an average diesel car 0.17265",
            "corpus_value": "0.17265", "unit": "kgCO2e per vehicle-kilometre", "basis": "illustrative",
            "formula": "0.17265", "page": "arithmetic on an invented factor", "verdict": "matches",
        })
        problems = self.problems(ledger)
        self.assertTrue(any("must say so in its note" in problem for problem in problems),
                        "an arithmetic row on invented inputs must explain itself")

    def test_derived_value_is_rebuilt_from_the_rows_it_names(self):
        ledger = derived_ledger()
        self.assertEqual(self.problems(ledger, chapter=DERIVED_CHAPTER), [])

    def test_a_wrong_derived_value_fails(self):
        ledger = derived_ledger(corpus_value="1463000")
        problems = self.problems(ledger, chapter=DERIVED_CHAPTER)
        self.assertTrue(any("the rows it names give 1462000" in problem for problem in problems),
                        problems)

    def test_a_derived_formula_must_name_rows(self):
        ledger = derived_ledger(formula="1895000 - 433000")
        problems = self.problems(ledger, chapter=DERIVED_CHAPTER)
        self.assertTrue(any("must name the rows it uses" in problem for problem in problems),
                        problems)

    def test_a_derived_formula_cannot_name_a_missing_row(self):
        ledger = derived_ledger(formula="{b1} - {b9}")
        problems = self.problems(ledger, chapter=DERIVED_CHAPTER)
        self.assertTrue(any("which is not in the ledger" in problem for problem in problems),
                        problems)

    def test_an_autonomous_row_needs_a_source(self):
        ledger = derived_ledger()
        ledger["rows"].append({
            "id": "b4", "kind": "source", "origin": "autonomous",
            "corpus_text": "the base is 1,895,000 tCO2e on the target boundary",
            "corpus_value": "1895000", "unit": "tCO2e", "page": "a page",
            "verdict": "matches", "source_value": "1895000",
        })
        problems = self.problems(ledger, chapter=DERIVED_CHAPTER)
        self.assertTrue(any("must name the source it was read in" in problem for problem in problems),
                        problems)

    def test_duplicate_ids_fail(self):
        ledger = copy_ledger()
        ledger["rows"][1]["id"] = "r1"
        problems = self.problems(ledger)
        self.assertTrue(any("duplicate id" in problem for problem in problems),
                        "two rows with the same id must fail")


class CoverageTest(unittest.TestCase):
    """The coverage table must show every chapter, and must not overclaim."""

    def row(self, text, rows):
        entries = [{"chapter": "corpus/x.md", "text": text,
                    "ledger": None if rows is None else {"rows": rows}}]
        return check_numbers.coverage_table(entries)[0]

    @staticmethod
    def item(value, verdict="matches"):
        return {"id": "r" + value, "kind": "source", "corpus_text": "x",
                "corpus_value": value, "unit": "kWh", "verdict": verdict}

    def test_a_document_without_a_ledger_is_visible(self):
        row = self.row("1,200 kWh here", None)
        self.assertEqual(row["verdict"], "none")
        self.assertEqual(row["quantities"], 1)
        self.assertEqual(row["verified"], 0)

    def test_every_quantity_checked_is_covered(self):
        row = self.row("1,200 kWh here", [self.item("1200")])
        self.assertEqual(row["verdict"], "covered")
        self.assertEqual(row["verified"], 1)

    def test_an_unsourced_quantity_keeps_the_chapter_partial(self):
        row = self.row("1,200 kWh here", [self.item("1200", "not verifiable")])
        self.assertEqual(row["verdict"], "partial")
        self.assertEqual(row["unverifiable"], 1)
        self.assertEqual(row["unsourced_rows"], 1)

    def test_a_quantity_without_a_row_keeps_the_chapter_partial(self):
        row = self.row("1,200 kWh here", [self.item("999")])
        self.assertEqual(row["verdict"], "partial")
        self.assertEqual(row["missing"], 1)

    def test_a_document_with_no_quantity_is_not_waiting_for_a_ledger(self):
        row = self.row("No figure with a unit appears here.", None)
        self.assertEqual(row["verdict"], "no figures")
        self.assertEqual(row["reason"], "")

    def test_an_illustrative_row_counts_as_invented(self):
        row = self.row("1,200 kWh here",
                       [dict(self.item("1200", "not verifiable"), kind="illustrative")])
        self.assertEqual(row["reason"], "invented factors")

    def test_reason_names_invented_figures(self):
        row = self.row("1,200 kWh here",
                       [dict(self.item("1200", "not verifiable"), origin="invented")])
        self.assertEqual(row["reason"], "invented factors")

    def test_reason_names_an_unread_source(self):
        row = self.row("1,200 kWh here",
                       [dict(self.item("1200", "not verifiable"), origin="autonomous")])
        self.assertEqual(row["reason"], "unread source")

    def test_reason_says_mixed_when_both_occur(self):
        rows = [dict(self.item("1200", "not verifiable"), origin="invented"),
                dict(self.item("1200", "not verifiable"), origin="autonomous")]
        self.assertEqual(self.row("1,200 kWh here", rows)["reason"], "mixed")

    def test_reason_names_a_quantity_with_no_row(self):
        self.assertEqual(self.row("1,200 kWh here", [self.item("999")])["reason"], "no row")

    def test_the_committed_coverage_page_matches_the_register(self):
        import contextlib
        import io
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = check_numbers.main(["--coverage", "docs/numbers-coverage.html", "--check"])
        self.assertEqual(code, 0, buffer.getvalue())

    # The 19 chapters the coverage page shows as `no figures` were read on
    # 2026-12-10 for an operator total for 2025
    # (docs/decisions/2026-12-10-nineteen-without-figures-operator-totals.md).
    # None prints one, so none may carry a quantity the scanner counts
    # without a ledger row behind it.
    NO_FIGURE_CHAPTERS = (
        "corpus/00-telecom-value-chain.md",
        "corpus/01-scopes-boundaries-consolidation.md",
        "corpus/02-scope3-categories.md",
        "corpus/03-data-quality-uncertainty.md",
        "corpus/05-cat1-purchased-goods-services.md",
        "corpus/06-cat2-capital-goods.md",
        "corpus/08-other-upstream.md",
        "corpus/09-downstream-non-use.md",
        "corpus/11-cat15-investments.md",
        "corpus/14-circular-economy.md",
        "corpus/15-supplier-engagement.md",
        "corpus/16-target-setting-sbti.md",
        "corpus/17-transition-plan-frameworks.md",
        "corpus/18-transition-plan-components.md",
        "corpus/19-measurement-workflow.md",
        "corpus/21-enablement-avoided-emissions.md",
        "corpus/22-csrd-esrs-2026.md",
        "corpus/23-esrs-e1-1-transition-plan.md",
        "corpus/reference/glossary.md",
    )

    def test_each_no_figures_chapter_carries_no_scanner_quantity(self):
        for chapter in self.NO_FIGURE_CHAPTERS:
            with open(chapter, encoding="utf-8") as handle:
                tokens = check_numbers.scan_tokens(handle.read())
            self.assertEqual(tokens, {},
                             "%s holds a scanner quantity; read it for an "
                             "operator total and add a ledger row, or remove it" % chapter)

    def test_the_method_list_names_exactly_the_no_figures_chapters(self):
        self.assertEqual(set(check_numbers.METHOD_DOCUMENTS),
                         set(self.NO_FIGURE_CHAPTERS),
                         "the method list in tools/check_numbers.py and the "
                         "no-figures chapters here must name the same documents")

    def test_a_method_document_with_a_quantity_is_flagged(self):
        entries = [{"chapter": "corpus/01-scopes-boundaries-consolidation.md",
                    "text": "1,200 kWh here", "ledger": None}]
        problems = check_numbers.method_document_problems(
            check_numbers.coverage_table(entries))
        self.assertTrue(
            any("corpus/01-scopes-boundaries-consolidation.md" in problem
                and "method document" in problem for problem in problems),
            "a method document that gains a quantity must fail: %r" % problems)

    def test_an_unlisted_no_figures_document_is_flagged(self):
        entries = [{"chapter": "corpus/99-a-new-method-document.md",
                    "text": "No figure with a unit appears here.", "ledger": None}]
        problems = check_numbers.method_document_problems(
            check_numbers.coverage_table(entries))
        self.assertTrue(
            any("corpus/99-a-new-method-document.md" in problem
                and "not in the method list" in problem for problem in problems),
            "a document with no figures must join the method list: %r" % problems)

    def test_the_headline_counts_only_documents_with_figures(self):
        entries = [
            {"chapter": "corpus/04-emission-factors.md", "text": "1,200 kWh here",
             "ledger": {"rows": [self.item("1200")]},
             "ledger_path": "docs/numbers/x.json", "page": None},
            {"chapter": "corpus/01-scopes-boundaries-consolidation.md",
             "text": "No figure with a unit appears here.", "ledger": None},
        ]
        rendered = check_numbers.render_coverage(check_numbers.coverage_table(entries))
        self.assertIn("<strong>1 covered out of 1 with figures</strong>", rendered)
        figures, _, method = rendered.partition('id="method-table"')
        self.assertNotIn("corpus/01-scopes-boundaries-consolidation.md", figures,
                         "a method document must not appear in the figures table")
        self.assertIn("corpus/01-scopes-boundaries-consolidation.md", method)
        self.assertIn("Definitions of Scopes 1 to 3", method)

    def test_the_committed_page_separates_figures_from_method_documents(self):
        with open("docs/numbers-coverage.html", encoding="utf-8") as handle:
            page = handle.read()
        self.assertIn("<strong>6 covered out of 10 with figures</strong>", page)
        figures, _, method = page.partition('id="method-table"')
        self.assertEqual(figures.count("<tr data-verdict="), 10,
                         "the figures table must hold the 10 documents with figures")
        self.assertEqual(method.count("<tr data-verdict="), 19,
                         "the method table must hold the 19 documents with no figures")
        for chapter in self.NO_FIGURE_CHAPTERS:
            self.assertNotIn(chapter, figures,
                             "%s is a method document and must not be counted "
                             "among the documents with figures" % chapter)
            self.assertIn(chapter, method,
                          "%s must be listed among the method documents" % chapter)


class SubstitutionTest(unittest.TestCase):
    """A substitution row pairs a sourced figure with its published value."""

    LEDGER = {
        "chapter_key": "S3-TEL-04",
        "rows": [
            {"id": "f1", "kind": "source", "corpus_text": "A factor of 0.13 kgCO2e/kWh",
             "corpus_value": "0.13", "unit": "kgCO2e per kWh",
             "verdict": "matches", "card": "c"},
            {"id": "f2", "kind": "illustrative", "origin": "invented",
             "corpus_text": "0.5 tCO2e/t", "corpus_value": "0.5",
             "unit": "tCO2e per tonne", "verdict": "not verifiable", "reason": "an example"},
        ],
    }
    SOURCE = {"id": "w", "kind": "workbook", "card": "c", "file": "w.xlsx",
              "title": "a workbook", "sha256": "0" * 64}

    @classmethod
    def data(cls, **overrides):
        entry = {
            "ledger": "led.json", "row": "f1", "quantity": "grid electricity, per kWh",
            "example": "a sourced factor",
            "real": {"source": "w", "sheet": "UK electricity", "cell": "E25",
                     "value": "0.13096", "unit": "kgCO2e per kWh", "line": "row 25"},
        }
        entry.update(overrides)
        return {"sources": [dict(cls.SOURCE)], "candidates": [entry], "without": []}

    def build(self, data=None):
        return check_numbers.substitution_rows(data or self.data(), {"led.json": self.LEDGER}, {})

    def test_the_row_gives_the_ratio_and_the_published_value(self):
        rows, gaps, problems = self.build()
        self.assertEqual(problems, [])
        self.assertEqual(gaps, [])
        self.assertEqual(rows[0]["printed"], "0.13")
        self.assertEqual(rows[0]["real"], "0.13096")
        self.assertEqual(rows[0]["source_kind"], "Workbook")
        self.assertEqual(rows[0]["expression"], "value in place")

    def test_an_invented_row_cannot_be_a_candidate(self):
        data = self.data(row="f2", real={"source": "w", "sheet": "S", "cell": "A1",
                                          "value": "0.5", "unit": "tCO2e per tonne",
                                          "line": "row 1"})
        rows, gaps, problems = self.build(data)
        self.assertEqual(rows, [])
        self.assertTrue(any("not a sourced figure" in problem for problem in problems), problems)

    def test_a_value_that_measures_another_quantity_fails(self):
        data = self.data(real={"source": "w", "sheet": "S", "cell": "A1", "value": "0.13096",
                               "unit": "kgCO2e per tonne", "line": "row 1"})
        rows, gaps, problems = self.build(data)
        self.assertEqual(rows, [])
        self.assertTrue(any("another quantity" in problem for problem in problems), problems)

    def test_a_row_cannot_be_both_a_candidate_and_a_gap(self):
        data = self.data()
        data["without"] = [{"ledger": "led.json", "row": "f1",
                            "status": "no published value", "reason": "an example"}]
        rows, gaps, problems = self.build(data)
        self.assertTrue(any("and a line with no candidate" in problem for problem in problems),
                        problems)

    def test_a_status_outside_the_list_fails(self):
        data = self.data()
        data["candidates"] = []
        data["without"] = [{"ledger": "led.json", "row": "f1",
                            "status": "invented", "reason": "an example"}]
        rows, gaps, problems = self.build(data)
        self.assertTrue(any("unknown status" in problem for problem in problems), problems)


class CellTest(unittest.TestCase):
    def test_cell_is_read_from_the_workbook(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "evidence.xlsx"), "wb") as handle:
                handle.write(workbook_bytes())
            problems = check_numbers.validate(copy_ledger(), CHAPTER, {"card-a": SHA}, tmp)
        self.assertEqual(problems, [], "the stored 0.13095999999999999 must equal the printed 0.13096")

    def test_another_value_in_the_cell_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "evidence.xlsx"), "wb") as handle:
                handle.write(workbook_bytes("0.14000"))
            problems = check_numbers.validate(copy_ledger(), CHAPTER, {"card-a": SHA}, tmp)
        self.assertTrue(any("holds" in problem for problem in problems),
                        "a cell holding another value must fail")

    def test_printed_precision_comparison(self):
        self.assertTrue(check_numbers.same_at_printed_precision("1.299E-2", "0.01299"))
        self.assertFalse(check_numbers.same_at_printed_precision("0.01298", "0.01299"))
        self.assertEqual(check_numbers.decimals_of("0.13096"), 5)


class ScanTest(unittest.TestCase):
    def test_quantities_are_found_with_their_units(self):
        tokens = check_numbers.scan_tokens(CHAPTER)
        self.assertEqual(tokens[("0.13096", "kgco2e per kwh")], 1)
        self.assertEqual(tokens[("0.17265", "kgco2e per vehicle-kilometre")], 1)

    def test_years_and_section_numbers_are_not_quantities(self):
        self.assertEqual(check_numbers.scan_tokens("DESNZ 2026, §7.4, AR5 and AR6."), {})

    def test_compact_and_long_units_share_one_key(self):
        short = check_numbers.scan_tokens("0.13 kgCO2e/kWh")
        long_form = check_numbers.scan_tokens("0.13 kgCO2e per kWh")
        self.assertEqual(short, long_form)


class EvidenceTest(unittest.TestCase):
    def problems(self, ledger=None):
        return check_numbers.validate(
            ledger or json.loads(json.dumps(PDF_LEDGER)), PDF_CHAPTER, {"card-a": SHA},
            evidence=PDF_EVIDENCE, records=["tele2-2025-s3-total"])

    def test_a_page_quotation_passes(self):
        self.assertEqual(self.problems(), [], "the fixture ledger must pass")

    def test_the_quoted_line_must_be_on_the_page(self):
        ledger = json.loads(json.dumps(PDF_LEDGER))
        ledger["rows"][0]["quoted_line"] = "Total gross indirect (Scope 3) 240,828 244,385 290,483"
        problems = self.problems(ledger)
        self.assertTrue(any("quoted line is not in the recorded page text" in problem for problem in problems),
                        "a line that is not on the page must fail")

    def test_the_row_page_must_be_the_evidence_page(self):
        ledger = json.loads(json.dumps(PDF_LEDGER))
        ledger["rows"][0]["pdf_page"] = 13
        problems = self.problems(ledger)
        self.assertTrue(any("names page 13" in problem for problem in problems),
                        "a page number that differs from the evidence must fail")

    def test_the_evidence_hash_must_be_the_card_hash(self):
        evidence = {"e1": dict(PDF_EVIDENCE["e1"], sha256="b" * 64)}
        problems = check_numbers.validate(json.loads(json.dumps(PDF_LEDGER)), PDF_CHAPTER,
                                          {"card-a": SHA}, evidence=evidence,
                                          records=["tele2-2025-s3-total"])
        self.assertTrue(any("the evidence page comes from" in problem for problem in problems),
                        "page text from another file must fail")

    def test_every_record_needs_a_row(self):
        problems = check_numbers.validate(json.loads(json.dumps(PDF_LEDGER)), PDF_CHAPTER,
                                          {"card-a": SHA}, evidence=PDF_EVIDENCE,
                                          records=["tele2-2025-s3-total", "another-record"])
        self.assertTrue(any("another-record has no row" in problem for problem in problems),
                        "a record with no row must fail")

    def test_a_row_cannot_name_an_unknown_record(self):
        ledger = json.loads(json.dumps(PDF_LEDGER))
        ledger["rows"][0]["record"] = "not-there"
        problems = self.problems(ledger)
        self.assertTrue(any("not-there" in problem for problem in problems),
                        "a row naming a record that does not exist must fail")


class ViaTest(unittest.TestCase):
    """A value may be read in a worksheet cell or printed on a page; the row says which."""

    TEXT = "Header\nTotal consumed 0.14396 kgCO2e per kWh\n"

    def ledger(self, **overrides):
        row = {"id": "v1", "kind": "source", "origin": "autonomous",
               "corpus_text": "0.14396 kgCO2e per kWh", "corpus_value": "0.14396",
               "unit": "kgCO2e per kWh", "card": "card-a", "page": "PDF page 35",
               "evidence": "e1", "pdf_page": 35, "via": "page",
               "quoted_line": "Total consumed 0.14396 kgCO2e per kWh",
               "source_value": "0.14396", "verdict": "matches"}
        row.update(overrides)
        return {"schema_version": "1.0", "chapter": "chapter.md", "checked_on": "2026-12-09",
                "evidence": "evidence.json", "rows": [row]}

    def problems(self, ledger=None, text=None, chapter=None):
        evidence = {"e1": {"page": 35, "sha256": SHA, "text": text or self.TEXT}}
        return check_numbers.validate(ledger or self.ledger(),
                                      chapter or "the sum is 0.14396 kgCO2e per kWh",
                                      {"card-a": SHA}, evidence=evidence)

    def test_a_page_reading_that_carries_its_value_passes(self):
        self.assertEqual(self.problems(), [])

    def test_a_quoted_line_without_the_value_fails(self):
        problems = self.problems(text="Header\nTotal consumed something else\n")
        self.assertTrue(any("does not carry the source value" in problem for problem in problems),
                        problems)

    def test_a_page_printing_kilograms_carries_a_tonne_value(self):
        # TIM SR 2023 prints 408,430,773 kgCO2eq; the corpus keeps the same
        # quantity in tonnes, 408430.773 tCO2e. The page carries the value.
        ledger = self.ledger(unit="tCO2e", corpus_text="408,430.773 tCO2e",
                             corpus_value="408430.773", source_value="408430.773",
                             quoted_line="Location Based 408,430,773 kgCO2 eq")
        problems = self.problems(ledger, text="Header\nLocation Based 408,430,773 kgCO2 eq\n",
                                 chapter="the total is 408,430.773 tCO2e")
        self.assertEqual(problems, [], problems)

    def test_a_page_printing_kilograms_does_not_carry_a_wrong_tonne_value(self):
        ledger = self.ledger(unit="tCO2e", corpus_text="409,000 tCO2e",
                             corpus_value="409000", source_value="409000",
                             quoted_line="Location Based 408,430,773 kgCO2 eq")
        problems = self.problems(ledger, text="Header\nLocation Based 408,430,773 kgCO2 eq\n",
                                 chapter="the total is 409,000 tCO2e")
        self.assertTrue(any("does not match source value" in problem or "does not carry" in problem
                            for problem in problems), problems)

    def test_a_page_row_without_a_page_fails(self):
        problems = self.problems(self.ledger(evidence=None))
        self.assertTrue(any("a page row names the recorded page" in problem for problem in problems),
                        problems)

    def test_a_cell_row_with_a_page_fails(self):
        problems = self.problems(self.ledger(via="cell", sheet="UK electricity", cell="E25"))
        self.assertTrue(any("a cell row is checked in the workbook" in problem for problem in problems),
                        problems)

    def test_an_unknown_via_fails(self):
        problems = self.problems(self.ledger(via="footnote"))
        self.assertTrue(any("unknown via" in problem for problem in problems), problems)

    def test_a_differs_page_reading_carries_the_printed_value(self):
        ledger = self.ledger(verdict="differs", source_value="0.15000",
                             quoted_line="Total consumed 0.15000 kgCO2e per kWh",
                             note="The page prints 0.15000; the corpus keeps 0.14396.")
        problems = self.problems(ledger, text="Header\nTotal consumed 0.15000 kgCO2e per kWh\n")
        self.assertEqual(problems, [], problems)

    def test_a_differs_row_without_the_printed_value_fails(self):
        ledger = self.ledger(verdict="differs", source_value=None,
                             note="The page prints another value.")
        problems = self.problems(ledger)
        self.assertTrue(any("must record the printed value" in problem for problem in problems), problems)

    def test_a_differs_row_cannot_print_the_corpus_value(self):
        ledger = self.ledger(verdict="differs", source_value="0.14396",
                             note="The page prints the same value.")
        problems = self.problems(ledger)
        self.assertTrue(any("cannot print the corpus value" in problem for problem in problems), problems)

    def test_a_page_value_under_a_wrong_label_fails(self):
        # The wrong-label case: the value is on the page, but under another
        # row. A matches verdict promises value and label, so the label
        # Scope 1+2 market-based must fail when the page prints Scope 1
        # alone; correcting the label to the printed row passes.
        text = "Gross Scope 1 GHG emissions\ntCO2eq\n31,853.30\n"
        ledger = self.ledger(unit="tCO2e", corpus_text="31,853 tCO2e",
                             corpus_value="31853", source_value="31853.3",
                             row_label="TIM - Scope 1+2 market-based, 2025 column",
                             quoted_line="31,853.30", round=0)
        problems = self.problems(ledger, text=text, chapter="the value is 31,853 tCO2e")
        self.assertTrue(any("the label names" in problem for problem in problems), problems)
        ledger["rows"][0]["row_label"] = "TIM - Scope 1, 2025 column"
        self.assertEqual(self.problems(ledger, text=text,
                                       chapter="the value is 31,853 tCO2e"), [])

    def test_the_spaced_combined_label_passes_on_the_spaced_printed_row(self):
        # The printed row reads 'Subtotal Scope 1 + Scope 2 (market-based)'.
        # The combined token must reach across the repeated word Scope, or
        # this row reads as two single scopes and fails the label check.
        text = "Subtotal Scope 1 + Scope 2 (market-based) 348,314 273,970\n"
        ledger = self.ledger(unit="tCO2e", corpus_text="273,970 tCO2e",
                             corpus_value="273970", source_value="273970",
                             row_label="Equinix - Subtotal Scope 1 + Scope 2 market-based, 2023",
                             quoted_line="Subtotal Scope 1 + Scope 2 (market-based) 348,314 273,970")
        self.assertEqual(self.problems(ledger, text=text,
                                       chapter="the value is 273,970 tCO2e"), [])

    def test_a_not_verifiable_page_names_the_page_that_was_read(self):
        ledger = self.ledger(verdict="not verifiable", source_value=None, evidence=None,
                             quoted_line=None, pdf_page=None, cloud_page="PDF page 35",
                             reason="page 35 was read; the value is not on it")
        self.assertEqual(self.problems(ledger), [], self.problems(ledger))

    def test_a_not_verifiable_page_without_the_page_fails(self):
        ledger = self.ledger(verdict="not verifiable", source_value=None, evidence=None,
                             quoted_line=None, pdf_page=None,
                             reason="page 35 was read; the value is not on it")
        problems = self.problems(ledger)
        self.assertTrue(any("names the page that was read" in problem for problem in problems), problems)


class PageLineTest(unittest.TestCase):
    """A quotation must name the line of the recorded page text that carries it."""

    TEXT = "Header of the page\r\nTotal emissions 1,200 tCO2e for the year\r\nAnother line\r\n"

    def ledger(self, **overrides):
        row = {"id": "p1", "kind": "source", "origin": "autonomous",
               "corpus_text": "1,200 tCO2e", "corpus_value": "1200", "unit": "tCO2e",
               "card": "card-a", "page": "p. 1", "evidence": "e1", "pdf_page": 1,
               "quoted_line": "Total emissions 1,200 tCO2e for the year",
               "source_value": "1200", "verdict": "matches"}
        row.update(overrides)
        return {"schema_version": "1.0", "chapter": "chapter.md", "checked_on": "2026-12-09",
                "rows": [row]}

    def problems(self, **overrides):
        evidence = {"e1": {"page": 1, "sha256": SHA, "text": self.TEXT}}
        return check_numbers.validate(self.ledger(**overrides), "here 1,200 tCO2e",
                                      {"card-a": SHA}, evidence=evidence)

    def test_the_line_that_carries_the_quotation_passes(self):
        self.assertEqual(self.problems(page_line=2), [])

    def test_another_line_fails(self):
        problems = self.problems(page_line=1)
        self.assertTrue(any("quotation is on line 2" in problem for problem in problems), problems)

    def test_a_ledger_can_require_the_line_of_every_quotation(self):
        ledger = self.ledger()
        ledger["require_page_line"] = True
        evidence = {"e1": {"page": 1, "sha256": SHA, "text": self.TEXT}}
        problems = check_numbers.validate(ledger, "here 1,200 tCO2e", {"card-a": SHA},
                                          evidence=evidence)
        self.assertTrue(any("page line of every quotation" in problem for problem in problems),
                        problems)

    def test_a_line_without_a_page_fails(self):
        problems = self.problems(evidence=None, page_line=2)
        self.assertTrue(any("needs a page of recorded text" in problem for problem in problems),
                        problems)


class RepositoryTest(unittest.TestCase):
    def test_the_committed_ledgers_pass(self):
        for ledger_name, _ in COMMITTED:
            with self.subTest(ledger=ledger_name):
                ledger = check_numbers.load_json(os.path.join(ROOT, ledger_name))
                with open(os.path.join(ROOT, ledger["chapter"]), "r", encoding="utf-8") as handle:
                    chapter = handle.read()
                evidence = (check_numbers.load_evidence(os.path.join(ROOT, ledger["evidence"]))
                            if ledger.get("evidence") else None)
                records = (check_numbers.load_record_ids(os.path.join(ROOT, ledger["records_file"]))
                           if ledger.get("records_file") else None)
                problems = check_numbers.validate(ledger, chapter,
                                                  check_numbers.load_card_digests(ROOT), ROOT,
                                                  evidence=evidence, records=records)
                self.assertEqual(problems, [], ledger_name + " must be consistent")

    def test_the_pages_are_generated_from_the_ledgers(self):
        for ledger_name, page_name in COMMITTED:
            with self.subTest(page=page_name):
                ledger = check_numbers.load_json(os.path.join(ROOT, ledger_name))
                with open(os.path.join(ROOT, page_name), "r", encoding="utf-8") as handle:
                    page = handle.read()
                self.assertEqual(page,
                                 check_numbers.render(ledger, check_numbers.verification_summary_ids()),
                                 page_name + " is stale: run python3 tools/check_numbers.py")


if __name__ == "__main__":
    unittest.main()
