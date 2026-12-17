#!/usr/bin/env python3
"""Pin the counts stated in README.md and in the prose of the site pages.

The ledgers and the generated exports are the source of truth.  This test
reads them, compares a small set of current declarations with the values they
produce, and checks that the same numbers appear in the prose.  Historical
notes that describe an earlier run are not rewritten or tested here; the
current pages and the generated status block are.

The shape follows tests/test_declared_counts.py: one ``EXPECTED`` table, one
reader per source, and a problem list that names the changed value and file.
"""

from __future__ import annotations

import collections
import json
import os
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "tests"))

import verify_sources  # noqa: E402
from test_declared_counts import coverage_counts, ledger_counts, manifest_counts  # noqa: E402
from test_page_ledger_provenance import page_pairs, published_pages, table_rows  # noqa: E402


EXPECTED = {
    "manifest_documents": 28,
    "manifest_chunks": 339,
    "bibliography_keys": 89,
    "table_count": 12,
    "table_rows": 153,
    "ledger_rows": 140,
    "published_rows": 75,
    "published_pages": 8,
    "number_pages": 18,
    "page_rows": 136,
    "all_number_page_rows": 163,
    "coverage_quantities": 125,
    "coverage_verified": 120,
    "coverage_no_source": 5,
    "documents_covered": 6,
    "documents_partial": 4,
    "documents_no_figures": 19,
    "method_documents": 19,
    "source_cards": 257,
    "source_ok": 96,
    "source_ok_external": 26,
    "source_ok_page": 4,
    "source_mismatch": 1,
    "source_unreachable": 9,
    "source_no_file": 3,
    "substitution_candidates": 3,
    "substitution_workbook": 2,
    "substitution_register": 1,
    "substitution_without": 2,
    "substitution_no_value": 2,
    "substitution_unregistered": 0,
    "corrections": 33,
    "declared_cases": 12,
    "workflow_jobs": 6,
    "company_count": 11,
    "company_card_rows": 33,
}


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


def company_count():
    lines = read("corpus/reference/company-data-cards.md").splitlines()
    return sum(1 for line in lines if "Locator" in line and "|" in line)


def company_card_rows():
    tables = json.loads(read("dist/tables.json"))["tables"]
    for table in tables:
        if table.get("table_id") == "COMP-1":
            return len(table.get("rows", []))
    return 0


def workflow_jobs():
    lines = read(".github/workflows/pages.yml").splitlines()
    start = next(index for index, line in enumerate(lines) if line.strip() == "jobs:")
    jobs = []
    for line in lines[start + 1:]:
        match = re.match(r"^  ([a-z0-9_-]+):\s*$", line)
        if match:
            jobs.append(match.group(1))
    return len(jobs)


def source_verdicts():
    counts = collections.Counter()
    for line in read("docs/reports/verify-sources.md").splitlines():
        if not line.startswith("| "):
            continue
        parts = [part.strip() for part in line.strip().strip("|").split("|")]
        if len(parts) != 4:
            continue
        key, _url, verdict, _reason = parts
        if key in ("Key", "---") or set(key) <= set("-"):
            continue
        counts[verdict] += 1
    return counts


def declared_counts():
    """Return every count with the file that produces it."""
    _entries, ledger_rows, _verdicts = ledger_counts()
    manifest = manifest_counts()
    coverage = coverage_counts()
    tables = json.loads(read("dist/tables.json"))
    pages = published_pages(page_pairs())
    substitutions = json.loads(read("docs/numbers/substitutions.json"))
    correction_log = json.loads(read("dist/corrections.json"))
    arithmetic = json.loads(read("docs/numbers/declared-arith.json"))
    verdicts = source_verdicts()

    return {
        "manifest_documents": (manifest["manifest_document_count"], "dist/manifest.json"),
        "manifest_chunks": (manifest["manifest_chunk_count"], "dist/manifest.json"),
        "bibliography_keys": (manifest["manifest_bibliography_keys"], "dist/manifest.json"),
        "table_count": (tables["table_count"], "dist/tables.json"),
        "table_rows": (tables["row_count"], "dist/tables.json"),
        "ledger_rows": (ledger_rows, "docs/numbers/ledgers.json"),
        "published_rows": (sum(len(rows) for rows in pages.values()),
                           "the 8 number pages and their ledgers"),
        "published_pages": (len(pages), "the 8 number pages and their ledgers"),
        "number_pages": (len(page_pairs()), "the 18 number pages"),
        "page_rows": (sum(len(table_rows(path.read_text(encoding="utf-8"))) for path in pages),
                      "the 8 published number pages"),
        "all_number_page_rows": (sum(len(table_rows(path.read_text(encoding="utf-8")))
                                     for _ledger, path in page_pairs()),
                                  "the 18 number pages"),
        "coverage_quantities": (coverage["quantities_total"], "corpus/ and docs/numbers/ledgers.json"),
        "coverage_verified": (coverage["quantities_verified"], "corpus/ and docs/numbers/ledgers.json"),
        "coverage_no_source": (coverage["quantities_no_source"], "corpus/ and docs/numbers/ledgers.json"),
        "documents_covered": (coverage["documents_covered"], "docs/numbers-coverage.html"),
        "documents_partial": (coverage["documents_partial"], "docs/numbers-coverage.html"),
        "documents_no_figures": (coverage["documents_no_figures"], "docs/numbers-coverage.html"),
        "method_documents": (coverage["method_documents"], "docs/numbers-coverage.html"),
        "source_cards": (len(verify_sources.collect_keys()), "sources/"),
        "source_ok": (verdicts["ok"], "docs/reports/verify-sources.md"),
        "source_ok_external": (verdicts["ok-external"], "docs/reports/verify-sources.md"),
        "source_ok_page": (verdicts["ok-page"], "docs/reports/verify-sources.md"),
        "source_mismatch": (verdicts["mismatch"], "docs/reports/verify-sources.md"),
        "source_unreachable": (verdicts["unreachable"], "docs/reports/verify-sources.md"),
        "source_no_file": (verdicts["no-file"], "docs/reports/verify-sources.md"),
        "substitution_candidates": (len(substitutions["candidates"]), "docs/numbers/substitutions.json"),
        "substitution_workbook": (sum(bool(candidate["real"].get("sheet"))
                                      for candidate in substitutions["candidates"]),
                                  "docs/numbers/substitutions.json"),
        "substitution_register": (sum(not candidate["real"].get("sheet")
                                      for candidate in substitutions["candidates"]),
                                  "docs/numbers/substitutions.json"),
        "substitution_without": (len(substitutions["without"]), "docs/numbers/substitutions.json"),
        "substitution_no_value": (sum(gap["status"] == "no published value"
                                      for gap in substitutions["without"]),
                                  "docs/numbers/substitutions.json"),
        "substitution_unregistered": (sum(gap["status"] == "published, not registered"
                                          for gap in substitutions["without"]),
                                      "docs/numbers/substitutions.json"),
        "corrections": (len(correction_log["corrections"]), "dist/corrections.json"),
        "declared_cases": (len(arithmetic["cases"]), "docs/numbers/declared-arith.json"),
        "workflow_jobs": (workflow_jobs(), ".github/workflows/pages.yml"),
        "company_count": (company_count(), "corpus/reference/company-data-cards.md"),
        "company_card_rows": (company_card_rows(), "dist/tables.json"),
    }


def count_problems(counts, expected=None):
    if expected is None:
        expected = EXPECTED
    problems = []
    for name in sorted(expected):
        if name not in counts:
            problems.append("%s: missing from the files that produce it" % name)
            continue
        actual, source = counts[name]
        if actual != expected[name]:
            problems.append("%s changed in %s: expected %d, got %d"
                            % (name, source, expected[name], actual))
    return problems


def prose_problems(fragments, reader=read):
    """Return one message for every expected fragment missing from its file."""
    problems = []
    for relative, label, fragment in fragments:
        text = reader(relative)
        if fragment not in text:
            problems.append("%s: %s does not state %r" % (relative, label, fragment))
    return problems


README_FRAGMENTS = [
    ("README.md", "source cards", "257 source cards with card state, verdict and file"),
    ("README.md", "table count", "The table exporter covers the 11 quantitative tables"),
    ("README.md", "company data cards", "the eleven company data cards"),
    ("README.md", "company card rows", "one 33-row table"),
    ("README.md", "table sections", "sections 3.1-3.8 and 4.1-4.3"),
    ("README.md", "export rows", "The export contains 149 rows across 12 tables."),
    ("README.md", "emission factor rows", "covers S3-TEL-04: 11 rows, 11 matches, 0 differ, 0 not verifiable."),
    ("README.md", "scope 3 records", "covers the 23 operator Scope 3 records"),
    ("README.md", "scope 3 rows", "23 rows, all matching."),
    ("README.md", "renewables rows", "covers S3-TEL-13 (1 unit-bearing figure): 1 row, 1 match"),
    ("README.md", "data centre rows", "covers S3-TEL-24 (3 unit-bearing figures): 3 rows, 3 matches"),
    ("README.md", "company card rows", "68 rows, 67 matches, 0 differs, 1 not verifiable"),
    ("README.md", "verification ledger rows", "S3-TEL-REF-03, S3-TEL-07 and S3-TEL-05: 24, 3 and 0 rows."),
    ("README.md", "category ledger rows", "S3-TEL-06, S3-TEL-10 and S3-TEL-12 (0, 1 and 2 rows)"),
    ("README.md", "empty ledger rows", "S3-TEL-21, S3-TEL-09 and S3-TEL-11 (0, 0 and 0 rows)"),
    ("README.md", "bibliography ledger rows", "S3-TEL-22 and the bibliography (0 and 2 rows)"),
    ("README.md", "coverage result", "6 documents are `covered`, 4 are `partial`, 19 have `no figures`"),
    ("README.md", "e1-1 rows", "covers S3-TEL-23: 0 rows, 0 matches, 0 differs, 0 not verifiable."),
    ("README.md", "recipe rows", "covers S3-TEL-20: 17 rows, 17 matches, 0 differs, 0 not verifiable."),
    ("README.md", "substitution candidates", "3 have a published value (2 workbook cells and 1 printed in a registered report)"),
    ("README.md", "substitution gaps", "2 have a reason"),
    ("README.md", "substitution unregistered", "0 are published but not registered"),
    ("README.md", "workflow jobs", "The workflow has six jobs."),
    ("README.md", "source status date", "The verification state of 2026-12-12 records 96 ok"),
    ("README.md", "source status counts", "1 mismatch, 9 unreachable, 3 no-file and 118 never-verified"),
    ("docs/index.html", "retrieval chunks", '<span class="stat-value">339</span><span class="stat-label">Retrieval chunks</span>'),
    ("docs/data.html", "retrieval chunks", "339 retrieval chunks"),
    ("docs/data.html", "table rows", "149 quantitative rows across 12 tables"),
    ("docs/data.html", "snapshot chunks", "refreshes the exports with 339 chunks and 33 corrections"),
    ("docs/corpus.html", "metadata rows", "149 quantitative rows"),
    ("docs/corpus.html", "json-ld rows", "149 rows across 12 tables"),
    ("docs/reports/verify-values-backlog.md", "published dependency",
     "75 rows of the 17 number ledgers"),
    ("docs/reports/verify-values.md", "published dependency",
     "75 rows of the 17 number ledgers"),
    ("docs/reports/site-page-ledger-audit.md", "number pages and published values",
     "The site has 18 number pages; the 8 pages below carry all 75 published values."),
    ("docs/reports/site-page-ledger-audit.md", "ambiguous row counts",
     "| Rows in the 8 pages that carry published values | 128 |"),
]


class DeclaredProseCountsTest(unittest.TestCase):
    def test_every_declared_count_matches_its_data(self):
        problems = count_problems(declared_counts())
        self.assertEqual(
            problems, [],
            "a count changed; check the cause by hand, then update EXPECTED in "
            "tests/test_declared_prose_counts.py:\n" + "\n".join(problems))

    def test_readme_and_page_prose_state_the_same_counts(self):
        problems = prose_problems(README_FRAGMENTS)
        self.assertEqual(problems, [], "\n".join(problems))

    def test_a_wrong_declared_count_is_reported(self):
        counts = declared_counts()
        actual, source = counts["table_rows"]
        counts["table_rows"] = (actual + 1, source)
        problems = [problem for problem in count_problems(counts) if "table_rows" in problem]
        self.assertEqual(len(problems), 1, problems)
        self.assertIn(source, problems[0])
        self.assertIn("expected %d" % EXPECTED["table_rows"], problems[0])
        self.assertIn("got %d" % (actual + 1), problems[0])

    def test_a_wrong_prose_number_is_rejected(self):
        text = read("README.md").replace("149 rows across 12 tables",
                                         "162 rows across 13 tables")
        fragments = [("README.md", "export rows", "149 rows across 12 tables")]

        def fake_read(relative):
            return text if relative == "README.md" else read(relative)

        problems = prose_problems(fragments, fake_read)
        self.assertTrue(problems, "the prose check must reject the stale export count")


if __name__ == "__main__":
    unittest.main()
