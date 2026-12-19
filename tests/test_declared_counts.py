#!/usr/bin/env python3
"""Pin the numbers the project declares, read from the files that produce them.

The expected values live in one place only: ``EXPECTED`` below. Each check
reads its value from the file that produces it (the ledger register, the
coverage rows, the manifest, or the source cards) and compares it with the
expected value. A failure names the number, the file it was read from, and
the expected and actual values, so a silent change in a regeneration becomes
a visible decision. See docs/decisions/2026-12-10-pinned-declared-counts.md
for how to update a value.

Offline. The test reads only committed files. It does not regenerate the
ledger register or any page.
"""

import collections
import glob
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_numbers
import verify_sources

# --------------------------------------------------------------------------
# The expected values. Update only after checking by hand why a number
# changed. See the decision note named in the module docstring.
# --------------------------------------------------------------------------
EXPECTED = {
    # Ledger rows, read from the 17 ledgers the register
    # (docs/numbers/ledgers.json) names. The 18th ledger file,
    # docs/numbers/scope3-totals.json, is read by the values page, not by
    # the register, so it is not part of this count.
    "ledger_register_entries": 17,
    "ledger_rows_total": 140,
    "ledger_rows_matches": 134,
    "ledger_rows_differs": 1,
    "ledger_rows_not_verifiable": 5,
    # Quantities and documents with figures, read from the coverage rows
    # (check_numbers.coverage_table over corpus/) and the same values as
    # printed on docs/numbers-coverage.html.
    "quantities_total": 125,
    "quantities_verified": 120,
    "quantities_no_source": 5,
    "documents_with_figures": 10,
    "documents_covered": 6,
    "documents_partial": 4,
    "documents_no_ledger": 0,
    "documents_no_figures": 19,
    "method_documents": 19,
    # Manifest (dist/manifest.json, the current build snapshot).
    "manifest_document_count": 28,
    "manifest_indexed_document_count": 28,
    "manifest_markdown_file_count": 29,
    "manifest_chunk_count": 339,
    "manifest_bibliography_keys": 89,
    # Source register cards, read by verify_sources.collect_keys() over
    # sources/. The same 138 is declared in README.md, in
    # docs/sources.html and in docs/reports/verify-sources.md.
    "source_cards": 337,
}


def read_json(relative):
    with open(os.path.join(ROOT, relative), "r", encoding="utf-8") as handle:
        return json.load(handle)


def ledger_counts():
    """Return (register entries, total rows, Counter of verdicts)."""
    registry = read_json("docs/numbers/ledgers.json")["ledgers"]
    verdicts = collections.Counter()
    total = 0
    for item in registry:
        rows = read_json(item["ledger"]).get("rows", [])
        total += len(rows)
        for row in rows:
            verdicts[row.get("verdict")] += 1
    return len(registry), total, verdicts


def coverage_counts():
    """Return the coverage summary, built as run_coverage builds it."""
    registry = read_json("docs/numbers/ledgers.json")["ledgers"]
    listed = {item["chapter"]: item for item in registry}
    entries = []
    for path in sorted(glob.glob(os.path.join(ROOT, "corpus", "**", "*.md"),
                                  recursive=True)):
        chapter = os.path.relpath(path, ROOT)
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
        item = listed.get(chapter)
        ledger = read_json(item["ledger"]) if item else None
        entries.append({"chapter": chapter, "text": text, "ledger": ledger,
                        "ledger_path": (item or {}).get("ledger"),
                        "page": (item or {}).get("page")})
    rows = check_numbers.coverage_table(entries)
    verdicts = collections.Counter(row["verdict"] for row in rows)
    with_figures = [row for row in rows if row["verdict"] != "no figures"]
    return {
        "quantities_total": sum(row["quantities"] for row in with_figures),
        "quantities_verified": sum(row["verified"] for row in with_figures),
        "quantities_no_source": sum(row["unverifiable"] for row in with_figures),
        "documents_with_figures": len(with_figures),
        "documents_covered": verdicts.get("covered", 0),
        "documents_partial": verdicts.get("partial", 0),
        "documents_no_ledger": verdicts.get("none", 0),
        "documents_no_figures": verdicts.get("no figures", 0),
        "method_documents": len(check_numbers.METHOD_DOCUMENTS),
    }


def manifest_counts():
    """Return the counts stored in dist/manifest.json."""
    manifest = read_json("dist/manifest.json")
    return {
        "manifest_document_count": manifest["document_count"],
        "manifest_indexed_document_count": manifest["indexed_document_count"],
        "manifest_markdown_file_count": manifest["markdown_file_count"],
        "manifest_chunk_count": manifest["chunk_count"],
        "manifest_bibliography_keys": manifest["bibliography_keys"],
    }


def declared_counts():
    """Return every pinned number with its source file. Pure enough to test."""
    entries, total, verdicts = ledger_counts()
    counts = {
        "ledger_register_entries": (entries, "docs/numbers/ledgers.json"),
        "ledger_rows_total": (total, "docs/numbers/ledgers.json (17 ledgers)"),
        "ledger_rows_matches": (verdicts.get("matches", 0),
                                 "docs/numbers/ledgers.json (17 ledgers)"),
        "ledger_rows_differs": (verdicts.get("differs", 0),
                                 "docs/numbers/ledgers.json (17 ledgers)"),
        "ledger_rows_not_verifiable": (verdicts.get("not verifiable", 0),
                                        "docs/numbers/ledgers.json (17 ledgers)"),
    }
    for name, value in coverage_counts().items():
        counts[name] = (value, "docs/numbers-coverage.html "
                        "(coverage rows from corpus/ and the ledger register)")
    for name, value in manifest_counts().items():
        counts[name] = (value, "dist/manifest.json")
    counts["source_cards"] = (len(verify_sources.collect_keys()), "sources/")
    return counts


def count_problems(counts, expected=None):
    """Return one message per changed number. Pure.

    Each message names the number, the file it was read from, and the
    expected and actual values, so a failure reads as a decision to make,
    not as a broken assertion.
    """
    if expected is None:
        expected = EXPECTED
    problems = []
    for name in sorted(expected):
        if name not in counts:
            problems.append(
                "%s: missing from the files that produce it (expected %d)"
                % (name, expected[name]))
            continue
        actual, source = counts[name]
        if actual != expected[name]:
            problems.append(
                "%s changed in %s: expected %d, got %d"
                % (name, source, expected[name], actual))
    return problems


class DeclaredCountsTest(unittest.TestCase):
    def test_every_declared_count_matches_its_file(self):
        problems = count_problems(declared_counts())
        self.assertEqual(
            problems, [],
            "declared counts changed; check the cause by hand, then update "
            "EXPECTED in tests/test_declared_counts.py (see "
            "docs/decisions/2026-12-10-pinned-declared-counts.md):\n"
            + "\n".join(problems))

    def test_a_changed_count_is_reported_with_file_and_values(self):
        counts = declared_counts()
        name = "ledger_rows_matches"
        actual, source = counts[name]
        counts[name] = (actual + 1, source)
        problems = [p for p in count_problems(counts) if name in p]
        self.assertEqual(len(problems), 1, problems)
        self.assertIn(source, problems[0])
        self.assertIn("expected %d" % EXPECTED[name], problems[0])
        self.assertIn("got %d" % (actual + 1), problems[0])

    def test_the_coverage_page_states_the_same_coverage_numbers(self):
        with open(os.path.join(ROOT, "docs", "numbers-coverage.html"),
                  "r", encoding="utf-8") as handle:
            page = handle.read()
        headline = "<strong>%d covered out of %d with figures</strong>" % (
            EXPECTED["documents_covered"], EXPECTED["documents_with_figures"])
        self.assertIn(headline, page,
                      "the coverage page headline must state %s" % headline)
        quantities = ("%d unit-bearing quantities, %d of them checked, %d "
                      "with no source" % (
                          EXPECTED["quantities_total"],
                          EXPECTED["quantities_verified"],
                          EXPECTED["quantities_no_source"]))
        self.assertIn(quantities, page,
                      "the coverage page must state: %s" % quantities)
        figures, _, method = page.partition('id="method-table"')
        self.assertEqual(figures.count("<tr data-verdict="),
                         EXPECTED["documents_with_figures"],
                         "the figures table row count changed")
        self.assertEqual(method.count("<tr data-verdict="),
                         EXPECTED["method_documents"],
                         "the method table row count changed")

    def test_readme_and_report_declare_the_source_card_count(self):
        number = str(EXPECTED["source_cards"])
        with open(os.path.join(ROOT, "README.md"), "r",
                  encoding="utf-8") as handle:
            readme = handle.read()
        self.assertIn("holds %s cards" % number, readme,
                      "README.md must state the %s source cards" % number)
        with open(os.path.join(ROOT, "docs", "reports", "verify-sources.md"),
                  "r", encoding="utf-8") as handle:
            report = handle.read()
        match = re.search(r"Checked: (\d+) of (\d+) register cards; not checked: (\d+)\.",
                          report)
        self.assertIsNotNone(
            match,
            "docs/reports/verify-sources.md must state 'Checked: X of Y register "
            "cards; not checked: Z.'")
        checked, total, unchecked = (int(group) for group in match.groups())
        self.assertEqual(total, EXPECTED["source_cards"],
                         "the report must name the register's %s cards" % number)
        self.assertEqual(checked + unchecked, total,
                         "the report's checked and not-checked counts must add "
                         "up to %d" % total)
        with open(os.path.join(ROOT, "docs", "sources.html"), "r",
                  encoding="utf-8") as handle:
            sources_page = handle.read()
        match = re.search(r"(\d+) of (\d+) cards reached a verdict", sources_page)
        self.assertIsNotNone(
            match,
            "docs/sources.html must state 'X of Y cards reached a verdict'")
        reached, total = (int(group) for group in match.groups())
        self.assertEqual(total, EXPECTED["source_cards"],
                         "the page must name the register's %s cards" % number)
        with open(os.path.join(ROOT, "docs", "sources", "verification-state.json"),
                  "r", encoding="utf-8") as handle:
            state = json.load(handle)
        self.assertEqual(reached, len(state["cards"]),
                         "the page must state the number of cards the state file "
                         "holds a verdict for")


if __name__ == "__main__":
    unittest.main()
