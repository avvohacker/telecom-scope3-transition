#!/usr/bin/env python3
"""Contract tests for the corpus Markdown tables and dist/tables.json.

The exporter in ``tools/export_tables.py`` is checked separately by the build
workflow. These tests re-parse the sources independently so a table and its
export cannot drift apart silently:

- every table that feeds the quantitative export is compared with the export
  cell by cell (header, row count and every row);
- every other table must be declared in the export's ``scope.excluded`` block,
  either by name or, outside the reference files, through the "All other
  Markdown tables" wildcard;
- a table with a total row must reconcile against the component rows declared
  for it in ``TOTALS``; an undeclared total row fails the test instead of
  passing unchecked, so a broken figure cannot reconcile by coincidence;
- tables in the verification register and the company cards must be exported or
  named in ``scope.excluded``; the "All other Markdown tables" wildcard does
  not cover them;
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
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "corpus"
EXPORT = ROOT / "dist" / "tables.json"

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
SEPARATOR_CELL_RE = re.compile(r":?-+:?")
NUMBER_RE = re.compile(r"[−-]?\d[\d,]*(?:\.\d+)?")
WILDCARD_SECTION = "All other Markdown tables"
REFERENCE_FILES = ("verification.md", "company-data-cards.md")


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


@dataclass(frozen=True)
class TotalSpec:
    """A total row and the rows whose values must add up to it.

    Row numbers are 1-based positions within the table body. Naming the
    components, rather than searching for any combination that reaches the
    total, keeps the check tied to the rows the table means to add up: a figure
    broken in a detail row no longer finds a different, accidental sum.
    """

    total_row: int
    total_label: str
    component_rows: tuple[int, ...]


TOTALS: dict[tuple[str, int], TotalSpec] = {
    # The total adds the five significant Scope 3 categories and excludes the
    # Scope 1 and Scope 2 rows above them.
    ("corpus/22-csrd-esrs-2026.md", 165): TotalSpec(
        total_row=9,
        total_label="Total Scope 3, significant categories",
        component_rows=(4, 5, 6, 7, 8),
    ),
    # The memo total is the target boundary plus the inventory outside it; the
    # subtotals and the memo rows inside the boundary are part of those two.
    ("corpus/23-esrs-e1-1-transition-plan.md", 102): TotalSpec(
        total_row=13,
        total_label="Total E1-8 inventory (memo)",
        component_rows=(11, 12),
    ),
    ("corpus/23-esrs-e1-1-transition-plan.md", 138): TotalSpec(
        total_row=12,
        total_label="Total E1-8 inventory (memo)",
        component_rows=(10, 11),
    ),
}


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

        reference_tables = [
            table for table in self.tables if table.path.name in REFERENCE_FILES
        ]
        self.assertEqual(
            len(reference_tables),
            32,
            "expected seventeen verification-register tables and fifteen "
            "company-card tables",
        )

        named_only = declared & named_matches
        wildcard_only = declared & wildcard_matches - named_only
        wildcard_dependent = [
            table for table in reference_tables if id(table) in wildcard_only
        ]
        self.assertFalse(
            wildcard_dependent,
            "table(s) in the verification register or company cards rely on the "
            "wildcard instead of being exported or named in scope.excluded: "
            + ", ".join(table.label for table in wildcard_dependent),
        )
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

    def test_total_rows_reconcile_with_their_declared_components(self) -> None:
        tables_with_total = 0
        total_rows = 0
        checked_columns = 0
        without_total = 0
        discovered: set[tuple[str, int]] = set()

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

            key = (str(table.path.relative_to(ROOT)), table.line)
            for index in totals:
                total_rows += 1
                discovered.add(key)
                spec = TOTALS.get(key)
                self.assertIsNotNone(
                    spec,
                    f"{table.label}: total row {index + 1} "
                    f"({table.rows[index][0]!r}) is not declared in TOTALS, so its "
                    "component rows are unchecked; declare it in "
                    "tests/test_table_exports.py",
                )
                self.assertEqual(
                    index + 1,
                    spec.total_row,
                    f"{table.label}: total row {index + 1} is declared at row "
                    f"{spec.total_row}; the table changed",
                )
                self.assertEqual(
                    table.rows[index][0],
                    spec.total_label,
                    f"{table.label}: total row label differs from the declared "
                    f"{spec.total_label!r}",
                )
                self.assertTrue(
                    spec.component_rows,
                    f"{table.label}: total row {index + 1} declares no component row",
                )
                self.assertEqual(
                    len(set(spec.component_rows)),
                    len(spec.component_rows),
                    f"{table.label}: total row {index + 1} repeats a component row",
                )
                self.assertLess(
                    max(spec.component_rows),
                    spec.total_row,
                    f"{table.label}: a component row follows the total row it feeds",
                )
                self.assertLessEqual(
                    spec.total_row,
                    len(table.rows),
                    f"{table.label}: declared total row {spec.total_row} does not "
                    f"exist; the table has {len(table.rows)} rows",
                )

                cells = table.rows[index]
                numeric_columns = 0
                for column in range(1, len(table.header)):
                    target = number(cells[column])
                    if target is None:
                        continue
                    numeric_columns += 1
                    values: list[tuple[int, Decimal]] = []
                    for row_number in spec.component_rows:
                        component = table.rows[row_number - 1]
                        value = number(component[column])
                        self.assertIsNotNone(
                            value,
                            f"{table.label}: component row {row_number} "
                            f"({component[0]!r}) has no number in column "
                            f"{table.header[column]!r}",
                        )
                        values.append((row_number, value))
                    total = sum((value for _, value in values), Decimal(0))
                    breakdown = " + ".join(
                        f"row {row_number} ({table.rows[row_number - 1][0]!r}) "
                        f"{value}"
                        for row_number, value in values
                    )
                    self.assertEqual(
                        total,
                        target,
                        f"{table.label}: total row {index + 1}, column "
                        f"{table.header[column]!r} is {target}, but its declared "
                        f"components sum to {total}: {breakdown}",
                    )
                    checked_columns += 1
                self.assertGreater(
                    numeric_columns,
                    0,
                    f"{table.label}: total row {index + 1} has no numeric column",
                )

        self.assertEqual(
            discovered,
            set(TOTALS),
            "declared totals do not match the total rows in the corpus: "
            f"undeclared {sorted(discovered - set(TOTALS))}, "
            f"missing {sorted(set(TOTALS) - discovered)}",
        )
        self.assertEqual(
            total_rows, len(TOTALS), "expected three declared total rows"
        )
        self.assertEqual(tables_with_total, 3, "expected three tables with a total")
        print(
            f"Total rows: {total_rows} in {tables_with_total} tables reconciled "
            f"against declared component rows across {checked_columns} numeric "
            f"columns; {without_total} tables have no total row and are declared "
            "exempt from the sum check."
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
