#!/usr/bin/env python3
"""Contract tests for the corpus Markdown tables and dist/tables.json.

The exporter in ``tools/export_tables.py`` is checked separately by the build
workflow. These tests re-parse the sources independently so a table and its
export cannot drift apart silently:

- every table that feeds the quantitative export is compared with the export
  cell by cell (header, row count and every row);
- every other table must be declared in the export's ``scope.excluded`` block,
  either by name or through the "All other Markdown tables" wildcard;
- a table with a total row must reconcile, meaning that some combination of its
  preceding rows sums to each numeric total;
- a table without a total row is counted and declared exempt; it does not fail.

The tests read only committed files: no network, no clock and no third-party
package. The three total rows in the corpus are the illustrative E1-8 tables in
``corpus/22-csrd-esrs-2026.md`` and ``corpus/23-esrs-e1-1-transition-plan.md``.
"""

from __future__ import annotations

import fnmatch
import json
import re
import unittest
from dataclasses import dataclass
from decimal import Decimal
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "corpus"
EXPORT = ROOT / "dist" / "tables.json"

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
SEPARATOR_CELL_RE = re.compile(r":?-+:?")
NUMBER_RE = re.compile(r"[−-]?\d[\d,]*(?:\.\d+)?")
WILDCARD_SECTION = "All other Markdown tables"


@dataclass
class Table:
    """One Markdown table with the headings that contain it."""

    path: Path
    line: int
    headings: list[str]
    header: list[str]
    rows: list[list[str]]

    @property
    def label(self) -> str:
        return f"{self.path.relative_to(ROOT)}:{self.line}"


def split_row(line: str) -> list[str]:
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|"):
        text = text[:-1]
    return [cell.strip() for cell in text.split("|")]


def is_separator(cells: list[str]) -> bool:
    return bool(cells) and all(SEPARATOR_CELL_RE.fullmatch(cell) for cell in cells)


def parse_tables(path: Path, lines: list[str]) -> list[Table]:
    """Return every Markdown table in one file, skipping fenced code."""
    tables: list[Table] = []
    headings: list[tuple[int, str]] = []
    in_fence = False
    index = 0

    while index < len(lines):
        line = lines[index]
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            index += 1
            continue
        if in_fence:
            index += 1
            continue

        heading = HEADING_RE.match(line)
        if heading:
            level = len(heading.group(1))
            headings = [entry for entry in headings if entry[0] < level]
            headings.append((level, heading.group(2)))
            index += 1
            continue

        if "|" in line and index + 1 < len(lines):
            header = split_row(line)
            separator = split_row(lines[index + 1])
            if (
                len(header) >= 2
                and len(separator) == len(header)
                and is_separator(separator)
            ):
                rows: list[list[str]] = []
                row_index = index + 2
                while row_index < len(lines) and lines[row_index].strip().startswith(
                    "|"
                ):
                    rows.append(split_row(lines[row_index]))
                    row_index += 1
                tables.append(
                    Table(
                        path=path,
                        line=index + 1,
                        headings=[text for _, text in headings],
                        header=header,
                        rows=rows,
                    )
                )
                index = row_index
                continue

        index += 1

    return tables


def number(cell: str) -> Decimal | None:
    """Return a plain decimal cell, or None for text such as n/a or a dash."""
    match = NUMBER_RE.fullmatch(cell.strip())
    if match is None:
        return None
    return Decimal(match.group(0).replace("−", "-").replace(",", ""))


def components(
    values: list[tuple[str, Decimal]], target: Decimal
) -> list[str] | None:
    """Return labels of a smallest combination that sums exactly to target.

    A total row does not mark its components, and some tables carry subtotal
    rows between the detail rows and the total. Trying combinations by
    increasing size recovers the intended detail rows for the corpus tables and
    fails cleanly when a figure no longer reconciles.
    """
    for size in range(1, len(values) + 1):
        for choice in combinations(range(len(values)), size):
            if sum((values[position][1] for position in choice), Decimal(0)) == target:
                return [values[position][0] for position in choice]
    return None


class TableExportContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tables: list[Table] = []
        for path in sorted(CORPUS.rglob("*.md")):
            cls.tables.extend(
                parse_tables(path, path.read_text(encoding="utf-8").splitlines())
            )
        cls.export = json.loads(EXPORT.read_text(encoding="utf-8"))

        cls.register_sources: dict[str, Table] = {}
        for export_table in cls.export["tables"]:
            if export_table["table_id"] == "COMP-1":
                continue
            section = export_table["section"].split(" ", 1)[0]
            matches = [
                table
                for table in cls.tables
                if table.path.name == "verification.md"
                and any(heading.startswith(section + " ") for heading in table.headings)
            ]
            if len(matches) != 1:
                raise AssertionError(
                    f"{export_table['table_id']}: expected one verification table "
                    f"under section {section}, found {len(matches)}"
                )
            cls.register_sources[export_table["table_id"]] = matches[0]

        company_export = next(
            table for table in cls.export["tables"] if table["table_id"] == "COMP-1"
        )
        cls.company_sources: dict[str, Table] = {}
        for company in dict.fromkeys(row["company"] for row in company_export["rows"]):
            matches = [
                table
                for table in cls.tables
                if table.path.name == "company-data-cards.md"
                and company in table.headings
            ]
            if len(matches) != 1:
                raise AssertionError(
                    f"{company}: expected one company table, found {len(matches)}"
                )
            cls.company_sources[company] = matches[0]

    def test_register_tables_match_the_export(self) -> None:
        exported = [
            table
            for table in self.export["tables"]
            if table["table_id"].startswith("VER-")
        ]
        self.assertEqual(len(exported), 12, "expected twelve register exports")

        for export_table in exported:
            source = self.register_sources[export_table["table_id"]]
            self.assertEqual(
                export_table["columns"],
                source.header,
                f"{export_table['table_id']}: exported columns differ from "
                f"{source.label}",
            )
            self.assertEqual(
                len(export_table["rows"]),
                len(source.rows),
                f"{export_table['table_id']}: export has "
                f"{len(export_table['rows'])} rows, source has {len(source.rows)}",
            )
            for row_number, (record, cells) in enumerate(
                zip(export_table["rows"], source.rows), start=1
            ):
                self.assertEqual(
                    record["row_number"],
                    row_number,
                    f"{export_table['table_id']}: row order differs at {row_number}",
                )
                self.assertEqual(
                    record["cells"],
                    dict(zip(source.header, cells)),
                    f"{source.label}: row {row_number} differs from "
                    f"{export_table['table_id']}",
                )

    def test_company_tables_match_the_export(self) -> None:
        export_table = next(
            table for table in self.export["tables"] if table["table_id"] == "COMP-1"
        )
        rows = export_table["rows"]
        self.assertEqual(len(rows), 33, "expected eleven companies x three years")
        self.assertEqual(len(self.company_sources), 11)

        by_company: dict[str, list[dict[str, object]]] = {}
        for row in rows:
            by_company.setdefault(str(row["company"]), []).append(row)

        for company, source in self.company_sources.items():
            company_rows = by_company[company]
            self.assertEqual(
                len(company_rows), 3, f"{company}: expected three company-year rows"
            )
            self.assertEqual(
                len(source.rows), 3, f"{source.label}: expected three year rows"
            )
            self.assertEqual(
                list(company_rows[0]["cells"]),
                source.header,
                f"{company}: exported cell keys differ from {source.label}",
            )

            by_year = {str(row["year"]): row for row in company_rows}
            self.assertEqual(len(by_year), 3, f"{company}: repeated year labels")
            for cells in source.rows:
                year = cells[0]
                self.assertIn(
                    year,
                    by_year,
                    f"{source.label}: year {year} is missing from COMP-1",
                )
                self.assertEqual(
                    by_year[year]["cells"],
                    dict(zip(source.header, cells)),
                    f"{source.label}: {year} differs from COMP-1",
                )

    def test_every_table_is_exported_or_declared(self) -> None:
        exported_sources = set(map(id, self.register_sources.values())) | set(
            map(id, self.company_sources.values())
        )
        self.assertEqual(
            len(exported_sources),
            23,
            "twelve register sections and eleven company tables feed the export",
        )

        wildcard_matches: set[int] = set()
        named_matches: set[int] = set()
        for entry in self.export["scope"]["excluded"]:
            matches = [
                table for table in self.tables if self._exclusion_matches(entry, table)
            ]
            if entry["section"] == WILDCARD_SECTION:
                self.assertTrue(
                    matches,
                    f"scope.excluded wildcard {entry['source']!r} matches no table",
                )
                wildcard_matches.update(map(id, matches))
            else:
                self.assertTrue(
                    matches,
                    f"scope.excluded names {entry['section']!r} in "
                    f"{entry['source']!r}, but no table matches it",
                )
                named_matches.update(map(id, matches))

        declared = {id(table) for table in self.tables} - exported_sources
        uncovered = [
            table
            for table in self.tables
            if id(table) in declared
            and id(table) not in wildcard_matches
            and id(table) not in named_matches
        ]
        self.assertFalse(
            uncovered,
            "table(s) neither exported nor declared in scope.excluded: "
            + ", ".join(table.label for table in uncovered),
        )

        named_only = declared & named_matches
        wildcard_only = declared & wildcard_matches - named_only
        print(
            f"{len(self.tables)} Markdown tables: {len(exported_sources)} source "
            f"tables feed {len(self.export['tables'])} exports; {len(declared)} "
            f"tables are outside the export ({len(named_only)} named in "
            f"scope.excluded, {len(wildcard_only)} covered by the wildcard)."
        )

    def test_export_scope_counts_match_the_tables(self) -> None:
        self.assertEqual(
            self.export["table_count"],
            len(self.export["tables"]),
            "table_count does not match the tables array",
        )
        self.assertEqual(
            self.export["row_count"],
            sum(len(table["rows"]) for table in self.export["tables"]),
            "row_count does not match the rows",
        )
        self.assertEqual(
            len(self.export["scope"]["included"]),
            self.export["table_count"],
            "scope.included does not list every exported table",
        )
        for included, table in zip(
            self.export["scope"]["included"], self.export["tables"]
        ):
            self.assertEqual(included["table_id"], table["table_id"])
            self.assertEqual(
                included["row_count"],
                len(table["rows"]),
                f"{table['table_id']}: scope row_count is stale",
            )

    def test_every_row_has_the_header_width(self) -> None:
        for table in self.tables:
            for row_number, cells in enumerate(table.rows, start=1):
                self.assertEqual(
                    len(cells),
                    len(table.header),
                    f"{table.label}: data row {row_number} has {len(cells)} cells, "
                    f"the header has {len(table.header)}",
                )

    def test_total_rows_reconcile_with_their_components(self) -> None:
        tables_with_total = 0
        total_rows = 0
        checked_columns = 0
        without_total = 0

        for table in self.tables:
            totals = [
                index
                for index, cells in enumerate(table.rows)
                if cells and cells[0].strip().lower().startswith("total")
            ]
            if not totals:
                without_total += 1
                continue
            tables_with_total += 1

            for index in totals:
                total_rows += 1
                cells = table.rows[index]
                preceding = table.rows[:index]
                numeric_columns = 0
                for column in range(1, len(table.header)):
                    target = number(cells[column])
                    if target is None:
                        continue
                    numeric_columns += 1
                    candidates = [
                        (row[0], value)
                        for row in preceding
                        if (value := number(row[column])) is not None
                    ]
                    found = components(candidates, target)
                    self.assertIsNotNone(
                        found,
                        f"{table.label}: total row {index + 1}, column "
                        f"{table.header[column]!r} is {target}, but no combination "
                        f"of the {len(candidates)} preceding rows sums to it (all "
                        f"of them sum to "
                        f"{sum((value for _, value in candidates), Decimal(0))}).",
                    )
                    checked_columns += 1
                self.assertGreater(
                    numeric_columns,
                    0,
                    f"{table.label}: total row {index + 1} has no numeric column",
                )

        self.assertGreater(tables_with_total, 0, "no total row was checked")
        print(
            f"Total rows: {total_rows} in {tables_with_total} tables reconciled "
            f"across {checked_columns} numeric columns; {without_total} tables "
            "have no total row and are declared exempt from the sum check."
        )

    @staticmethod
    def _exclusion_matches(entry: dict[str, str], table: Table) -> bool:
        relative = str(table.path.relative_to(ROOT))
        if not fnmatch.fnmatch(relative, entry["source"]):
            return False
        if entry["section"] == WILDCARD_SECTION:
            return True
        return entry["section"] in table.headings


if __name__ == "__main__":
    unittest.main()
