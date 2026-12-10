"""Prove that every published number on a number page comes from its ledger.

The tests read the generated HTML and the committed ledgers. They are
offline: no server, browser, network or external package is used.

The eight pages that carry the 75 published numbers are selected by the same
rule as ``docs/numbers/verification-summary.md``: a row counts when its card
is a verified card and the card is not a separate value card. The tests also
parse the other number pages so a stray table value cannot hide there.
"""

from __future__ import annotations

import copy
import html
import json
import os
import re
import sys
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.path.join(ROOT, "tools"))

import check_numbers  # noqa: E402
import verify_ledger_values as ledger_tool  # noqa: E402

REGISTRY_PATH = ROOT / "docs" / "numbers" / "ledgers.json"
EXTRA_PAGE = (
    ROOT / "docs" / "numbers" / "scope3-totals.json",
    ROOT / "docs" / "numbers-scope3.html",
)


def page_pairs():
    """Return every committed number page and its ledger."""
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))["ledgers"]
    pairs = [(ROOT / item["ledger"], ROOT / item["page"]) for item in registry]
    pairs.append(EXTRA_PAGE)
    return pairs


def clean(fragment):
    """Turn one HTML fragment into readable cell text.

    The summary note is a superscript link beside a published value. It is
    not part of the value, so it is removed before the text is compared.
    """
    without_sup = re.sub(r"<sup\b.*?</sup>", " ", fragment, flags=re.DOTALL)
    without_tags = re.sub(r"<[^>]+>", " ", without_sup)
    return " ".join(html.unescape(without_tags).split())


def table_rows(page_text):
    """Return the data rows of the page's ``numbers-table``.

    Each row is a dict with the page value, unit, source cell, verdict and the
    ledger row id declared by ``data-ledger-row``. The header row is skipped.
    """
    table = re.search(
        r'<table[^>]*id="numbers-table"[^>]*>(.*?)</table>',
        page_text,
        re.DOTALL,
    )
    if not table:
        return []
    rows = []
    for row_html in re.findall(r"<tr[^>]*>.*?</tr>", table.group(1), re.DOTALL):
        if "<td" not in row_html:
            continue
        cells = [
            clean(cell)
            for cell in re.findall(r"<td[^>]*>.*?</td>", row_html, re.DOTALL)
        ]
        row_id = re.search(r'data-ledger-row="([^"]*)"', row_html)
        rows.append(
            {
                "id": row_id.group(1) if row_id else None,
                "value": cells[0] if cells else None,
                "unit": cells[1] if len(cells) > 1 else None,
                "source": cells[2] if len(cells) > 2 else None,
                "verdict": cells[5] if len(cells) > 5 else None,
            }
        )
    return rows


def all_ledger_values(pairs):
    """Return every corpus and source value present in any ledger."""
    values = set()
    for ledger_path, _ in pairs:
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        for row in ledger.get("rows", []):
            for key in ("corpus_value", "source_value"):
                normalized = check_numbers.canonical_number(row.get(key))
                if normalized is not None:
                    values.add(normalized)
    return values


def published_pages(pairs):
    """Return the page paths that carry the 75 published rows."""
    ok_cards = set(ledger_tool.ok_cards())
    value_cards = ledger_tool.value_cards()
    pages = {}
    for ledger_path, page_path in pairs:
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        rows = [
            row
            for row in ledger.get("rows", [])
            if row.get("card") in ok_cards and row.get("card") not in value_cards
        ]
        if rows:
            pages[page_path] = rows
    return pages


def row_problems(ledger, page_text, known_values):
    """Return mismatches between a page table and its ledger.

    The check is independent of the renderer: it reads the committed HTML and
    the committed ledger. A value must equal its own ledger row and must occur
    in at least one ledger. The second rule is deliberate: a copied number
    that exists in no ledger is exactly the defect this test guards against.
    """
    problems = []
    ledger_rows = ledger.get("rows", [])
    rows_by_id = {row.get("id"): row for row in ledger_rows}
    page_rows = table_rows(page_text)
    if len(page_rows) != len(ledger_rows):
        problems.append(
            "table has %d data rows, ledger has %d"
            % (len(page_rows), len(ledger_rows))
        )
    for index, page_row in enumerate(page_rows):
        row_id = page_row["id"]
        if not row_id or row_id not in rows_by_id:
            problems.append("row %d has no ledger row id: %r" % (index, row_id))
            continue
        ledger_row = rows_by_id[row_id]
        value = check_numbers.canonical_number(page_row["value"])
        expected = check_numbers.canonical_number(ledger_row.get("corpus_value"))
        if value is None:
            problems.append("%s: page value is not numeric: %r" % (row_id, page_row["value"]))
        elif value not in known_values:
            problems.append(
                "%s: page value %r occurs in no ledger" % (row_id, page_row["value"])
            )
        elif value != expected:
            problems.append(
                "%s: page value %r differs from ledger value %r"
                % (row_id, page_row["value"], ledger_row.get("corpus_value"))
            )
        source = check_numbers.canonical_number(page_row["source"])
        source_expected = check_numbers.canonical_number(ledger_row.get("source_value"))
        if source is not None and source_expected is not None and source != source_expected:
            problems.append(
                "%s: page source %r differs from ledger source %r"
                % (row_id, page_row["source"], ledger_row.get("source_value"))
            )
        if page_row["verdict"] != ledger_row.get("verdict"):
            problems.append(
                "%s: page verdict %r differs from ledger verdict %r"
                % (row_id, page_row["verdict"], ledger_row.get("verdict"))
            )
    return problems


def aggregate_problems(ledger):
    """Return derived rows whose displayed value is not their formula result."""
    problems = []
    rows = ledger.get("rows", [])
    rows_by_id = {row.get("id"): row for row in rows}
    for row in rows:
        formula = row.get("formula")
        if not formula or row.get("corpus_value") is None:
            continue
        try:
            computed = check_numbers.evaluate_formula(
                check_numbers.resolve_references(formula, rows_by_id)
            )
            if row.get("round") is not None:
                computed = check_numbers.round_to(computed, row["round"])
        except (ValueError, SyntaxError, ArithmeticError) as exc:
            problems.append("%s: cannot calculate %r: %s" % (row.get("id"), formula, exc))
            continue
        shown = Decimal(check_numbers.canonical_number(row.get("corpus_value")))
        if computed != shown:
            problems.append(
                "%s: formula %r gives %s, page shows %s"
                % (row.get("id"), formula, computed, row.get("corpus_value"))
            )
    return problems


def summary_problems(page_path, ledger):
    """Return summary counts that differ from the ledger's row counts."""
    text = page_path.read_text(encoding="utf-8")
    match = re.search(
        r"(\d+) rows: (\d+) match the source, (\d+) differ, "
        r"(\d+) cannot be verified\.",
        text,
    )
    if not match:
        return ["%s: no result summary found" % page_path.name]
    rows = ledger.get("rows", [])
    actual = (
        len(rows),
        sum(row.get("verdict") == "matches" for row in rows),
        sum(row.get("verdict") == "differs" for row in rows),
        sum(row.get("verdict") == "not verifiable" for row in rows),
    )
    shown = tuple(int(value) for value in match.groups())
    problems = []
    if shown != actual:
        problems.append(
            "%s: summary %r differs from ledger counts %r"
            % (page_path.name, shown, actual)
        )
    for match in re.finditer(r"the ledger has (\d+) rows", text):
        stated = int(match.group(1))
        if stated != len(rows):
            problems.append(
                "%s: note says the ledger has %d rows, but it has %d"
                % (page_path.name, stated, len(rows))
            )
    return problems


class PageLedgerProvenanceTest(unittest.TestCase):
    """The committed pages must be a view of the committed ledgers."""

    @classmethod
    def setUpClass(cls):
        cls.pairs = page_pairs()
        cls.known = all_ledger_values(cls.pairs)
        cls.published = published_pages(cls.pairs)
        cls.summary_ids = check_numbers.verification_summary_ids()

    def test_eight_pages_carry_the_75_published_values(self):
        self.assertEqual(len(self.published), 8, sorted(str(p) for p in self.published))
        self.assertEqual(
            sum(len(rows) for rows in self.published.values()),
            75,
            "the published set must stay at 75 rows",
        )

    def test_every_table_value_comes_from_its_ledger_row(self):
        problems = []
        for ledger_path, page_path in self.pairs:
            ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
            page_text = page_path.read_text(encoding="utf-8")
            for problem in row_problems(ledger, page_text, self.known):
                problems.append("%s: %s" % (page_path.name, problem))
        self.assertEqual(problems, [], "\n".join(problems))

    def test_no_table_value_is_absent_from_every_ledger(self):
        absent = []
        for ledger_path, page_path in self.pairs:
            ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
            for page_row in table_rows(page_path.read_text(encoding="utf-8")):
                value = check_numbers.canonical_number(page_row["value"])
                if value is not None and value not in self.known:
                    absent.append("%s: %s" % (page_path.name, page_row["value"]))
        self.assertEqual(
            absent,
            [],
            "these page numbers occur in no ledger:\n" + "\n".join(absent),
        )

    def test_every_published_page_changes_with_its_ledger(self):
        for page_path, published_rows in self.published.items():
            with self.subTest(page=page_path.name):
                ledger_path = next(
                    path for path, page in self.pairs if page == page_path
                )
                ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
                page_text = page_path.read_text(encoding="utf-8")
                self.assertEqual(
                    page_text,
                    check_numbers.render(ledger, self.summary_ids),
                    "%s is not the current render of %s" % (page_path.name, ledger_path.name),
                )
                changed = copy.deepcopy(ledger)
                row = next(
                    item
                    for item in changed["rows"]
                    if item.get("id") == published_rows[0].get("id")
                )
                row["corpus_value"] = format(
                    Decimal(row["corpus_value"]) + 1, "f"
                )
                self.assertNotEqual(
                    page_text,
                    check_numbers.render(changed, self.summary_ids),
                    "%s did not change after its ledger value changed" % page_path.name,
                )

    def test_every_derived_value_is_its_formula_result(self):
        problems = []
        for ledger_path, page_path in self.pairs:
            ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
            for problem in aggregate_problems(ledger):
                problems.append("%s: %s" % (page_path.name, problem))
        self.assertEqual(problems, [], "\n".join(problems))

    def test_page_summary_counts_are_the_ledger_counts(self):
        problems = []
        for page_path, _ in self.published.items():
            ledger_path = next(
                path for path, page in self.pairs if page == page_path
            )
            ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
            problems.extend(summary_problems(page_path, ledger))
        self.assertEqual(problems, [], "\n".join(problems))

    def test_a_page_value_outside_the_ledgers_is_rejected(self):
        page_path = ROOT / "docs" / "numbers.html"
        ledger_path = ROOT / "docs" / "numbers" / "emission-factors.json"
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        page_text = page_path.read_text(encoding="utf-8")
        first_value = table_rows(page_text)[0]["value"]
        corrupted = page_text.replace(
            '<td class="value-cell"><code>%s</code></td>' % first_value,
            '<td class="value-cell"><code>999999</code></td>',
            1,
        )
        problems = row_problems(ledger, corrupted, self.known)
        self.assertTrue(
            any("999999" in problem for problem in problems),
            "the checker must reject a page number in no ledger: %r" % problems,
        )

    def test_a_wrong_aggregate_is_rejected(self):
        ledger = {
            "rows": [
                {
                    "id": "a",
                    "origin": "autonomous",
                    "source_value": "2",
                    "corpus_value": "2",
                    "verdict": "matches",
                },
                {
                    "id": "b",
                    "origin": "autonomous",
                    "source_value": "3",
                    "corpus_value": "3",
                    "verdict": "matches",
                },
                {
                    "id": "total",
                    "origin": "derived",
                    "formula": "{a} + {b}",
                    "corpus_value": "6",
                    "verdict": "matches",
                },
            ]
        }
        problems = aggregate_problems(ledger)
        self.assertTrue(
            any("total" in problem and "gives 5" in problem for problem in problems),
            "the checker must reject an aggregate that is not its row sum: %r" % problems,
        )


if __name__ == "__main__":
    unittest.main()
