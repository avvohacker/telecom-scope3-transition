#!/usr/bin/env python3
"""Export the quantitative tables in the verification register.

The source is corpus/reference/verification.md. The export covers sections
3.1-3.6 and 4.1-4.4: verified figures, sector estimates, derived arithmetic,
illustrative inputs and rules. Each row carries the table's year, perimeter
and method, plus a source key and page parsed from the register where present.

Outputs, written to dist/ by default:
    tables.csv      one row per quantitative table row
    tables.json     the same rows, nested by table, with source metadata
    tables.sha256   SHA-256 checksums for the CSV, JSON and two source files

The output is deterministic. Use --check to fail when the committed exports or
their checksums are stale; use no flag to regenerate them.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFICATION = ROOT / "corpus/reference/verification.md"
BIBLIOGRAPHY = ROOT / "corpus/reference/bibliography.md"
DIST = ROOT / "dist"

H3_PATTERN = re.compile(r"^###\s+(\d+\.\d+)\s+(.+?)\s*$")
TABLE_SEPARATOR = re.compile(r"^\s*\|?[\s:|-]+\|?\s*$")
YEAR_PATTERN = re.compile(
    r"(?<!\d)((?:19|20)\d{2}(?:\s*[–-]\s*(?:19|20)\d{2})?)(?!\d)"
)
PAGE_PATTERN = re.compile(
    r"\bpp?\.\s*([0-9][0-9]*(?:\s*[–-]\s*[0-9]+)?"
    r"(?:,\s*[0-9]+(?:\s*[–-]\s*[0-9]+)?)*)"
)
BIB_ENTRY_PATTERN = re.compile(
    r"^###\s+([A-Z][A-Z0-9-]+)\s*$\n(.*?)(?=^###\s+|\Z)",
    re.MULTILINE | re.DOTALL,
)
TOKEN_PATTERN = re.compile(r"[A-Z][A-Z0-9-]+")

# Table layout: which column is the item, value, locator and status. The
# status for the non-3.x tables is implied by the section, not a column.
TABLES = {
    "3.1": {
        "table_id": "VER-3.1",
        "row_type": "verified_figure",
        "year": "2024",
        "perimeter": "Mobile network operators; 116 operators representing 85% of mobile connections",
        "method": "Sector model from operator disclosures",
        "source": "GSMA-MNZ-2026",
        "header": ["Figure", "Value", "Locator", "Status"],
    },
    "3.2": {
        "table_id": "VER-3.2",
        "row_type": "verified_figure",
        "year": "2023",
        "perimeter": "Mobile network operators; 2023 data",
        "method": "Sector model from CDP disclosures",
        "source": "GSMA-MNZ-2025",
        "header": ["Figure", "Value", "Locator", "Status"],
    },
    "3.3": {
        "table_id": "VER-3.3",
        "row_type": "verified_figure",
        "year": "2011/2015",
        "perimeter": "Corporate GHG inventory",
        "method": "Accounting rule or definition",
        "source": None,
        "header": ["Figure or rule", "Value", "Locator", "Status"],
    },
    "3.4": {
        "table_id": "VER-3.4",
        "row_type": "verified_figure",
        "year": "2026",
        "perimeter": "Corporate target setting",
        "method": "Target-setting rule",
        "source": None,
        "header": ["Figure or rule", "Value", "Locator", "Status"],
    },
    "3.5": {
        "table_id": "VER-3.5",
        "row_type": "verified_figure",
        "year": "2022-2026",
        "perimeter": "ICT and telecom sector; source-specific",
        "method": "Mixed: verified data, sector model and rule",
        "source": None,
        "header": ["Figure", "Value", "Locator", "Status"],
    },
    "3.6": {
        "table_id": "VER-3.6",
        "row_type": "verified_figure",
        "year": "2025/2026",
        "perimeter": "UK emission factors and financed emissions",
        "method": "Emission factor or finance method",
        "source": None,
        "header": ["Figure", "Value", "Locator", "Status"],
    },
    "4.1": {
        "table_id": "VER-4.1",
        "row_type": "sector_estimate",
        "year": "2022-2026",
        "perimeter": "Sector and country estimates; source-specific",
        "method": "Source model or sector estimate",
        "source": "multiple",
        "header": ["Number", "Where it appears", "Why it remains an estimate"],
    },
    "4.2": {
        "table_id": "VER-4.2",
        "row_type": "derived_arithmetic",
        "year": "n/a",
        "perimeter": "Corporate Scope 3 inventory; derived arithmetic",
        "method": "Derived arithmetic",
        "source": "derived",
        "header": ["Derivation", "Result", "Where"],
    },
    "4.3": {
        "table_id": "VER-4.3",
        "row_type": "illustrative_input",
        "year": "n/a",
        "perimeter": "Illustrative calculation; not a company inventory",
        "method": "Illustrative input",
        "source": "illustrative",
        "header": ["Illustrative input", "Where"],
    },
    "4.4": {
        "table_id": "VER-4.4",
        "row_type": "rule",
        "year": "2026",
        "perimeter": "Corporate target and accounting rules",
        "method": "Rule or threshold",
        "source": None,
        "header": ["Rule", "Value", "Source"],
    },
}

# Section 4.1 does not have a source column. These are the exact row labels and
# their locators, including page overrides for rows that cite more than one page.
SECTOR_ESTIMATE_SOURCES = {
    "115 MtCO2e operational emissions; 310 MtCO2e Scope 3; 27%/73% split": (
        'GSMA-MNZ-2026, "Emissions from mobile operators", p. 14; '
        '"Emissions from supply chains and customers", p. 33',
        "14, 33",
    ),
    "37% Category 1; 15% Category 2; 92% across six categories; 60% disclosure depth": (
        'GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33',
        "33",
    ),
    "300 TWh; 1% of global electricity; 15%/yr intensity improvement; 0.13 kWh/GB; 87% RAN share": (
        'GSMA-MNZ-2026, "Emissions from mobile operators", p. 22; '
        '"Emissions from mobile operators", p. 25',
        "22, 25",
    ),
    "37% renewable electricity; 54 TWh; 16 MtCO2e avoided; 12 operators at 100%": (
        "GSMA-MNZ-2025, Executive summary",
        "",
    ),
    "57% devices / 26% networks / 16% data centres; France 79/16/5": (
        "OECD-NETWORKS, p. 17",
        "17",
    ),
    "France 29.5 MtCO2e; 50% devices / 46% data centres / 4% networks": (
        "ADEME-ARCEP, p. 4",
        "4",
    ),
    "80% of smartphone impact from manufacturing; 4% of electricity and 1.4% of GHG for ICT": (
        "UNCTAD-DER-2024, ch. III, p. 72",
        "72",
    ),
    "74/19/6/1 lifecycle profile": (
        "ECO-RATING, p. 21",
        "21",
    ),
    "77.2 kgCO2e per smartphone; 76% materials and manufacturing; 11% use": (
        "CORDELLA-2021, §3.1.1, Figure 2",
        "",
    ),
    "80-160 MtCO2e and 10-20 MtCO2e from lifetime extension": (
        "ITU-L1024, Tables 29-30",
        "",
    ),
    "Up to 25% e-waste collection": (
        "ITU-EWASTE-2025, p. 2",
        "2",
    ),
    "-33% by 2030 vs -45% SBT pathway; around 7%/yr": (
        "GSMA-MNZ-2026, Executive summary, p. 3; SBTI-CNZS, p. 18",
        "3, 18",
    ),
}

CSV_FIELDS = [
    "table_id",
    "section",
    "row_type",
    "row_number",
    "item",
    "value",
    "year",
    "perimeter",
    "method",
    "source",
    "page",
    "status",
    "source_year",
    "source_title",
    "source_url",
    "locator",
    "note",
    "cells_json",
]


class ExportError(Exception):
    """Raised when the source tables do not match the expected schema."""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_tables(text: str) -> dict[str, tuple[str, list[str], list[list[str]]]]:
    """Return configured H3 sections and their first Markdown table."""
    lines = text.splitlines()
    tables: dict[str, tuple[str, list[str], list[list[str]]]] = {}
    current_id = ""
    current_title = ""
    index = 0

    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            current_id = ""
            current_title = ""

        heading = H3_PATTERN.match(line)
        if heading:
            current_id = heading.group(1)
            current_title = heading.group(2).strip()

        is_header = line.strip().startswith("|")
        is_separator = (
            index + 1 < len(lines) and TABLE_SEPARATOR.match(lines[index + 1])
        )
        if is_header and is_separator and current_id in TABLES:
            if current_id in tables:
                raise ExportError(f"multiple tables found for section {current_id}")
            header = split_row(line)
            rows: list[list[str]] = []
            row_index = index + 2
            while row_index < len(lines) and lines[row_index].strip().startswith("|"):
                rows.append(split_row(lines[row_index]))
                row_index += 1
            tables[current_id] = (current_title, header, rows)
            index = row_index
            continue

        index += 1

    return tables


def parse_bibliography(text: str) -> dict[str, dict[str, str]]:
    entries: dict[str, dict[str, str]] = {}
    for match in BIB_ENTRY_PATTERN.finditer(text):
        key = match.group(1)
        body = match.group(2).strip()
        first_line = body.splitlines()[0].strip() if body else ""
        url = re.search(r"<(https?://[^>]+)>", body)
        year = YEAR_PATTERN.search(body)
        entries[key] = {
            "title": first_line,
            "url": url.group(1) if url else "",
            "year": year.group(1) if year else "",
        }
    return entries


def source_keys(locator: str, known_keys: set[str]) -> list[str]:
    found: list[str] = []
    for token in TOKEN_PATTERN.findall(locator):
        if token in known_keys and token not in found:
            found.append(token)
    return found


def page_from_locator(locator: str) -> str:
    match = PAGE_PATTERN.search(locator)
    if not match:
        return ""
    return re.sub(r"\s+", " ", match.group(1)).strip(" ,;")


def year_from_text(item: str, value: str, note: str, default: str) -> str:
    for text in (item, value, note):
        match = YEAR_PATTERN.search(text)
        if match:
            return re.sub(r"\s*[–-]\s*", "-", match.group(1))
    return default


def row_source(
    section: str,
    item: str,
    locator: str,
    default_source: str | None,
    known_keys: set[str],
) -> tuple[str, str, str]:
    """Return source key(s), page and the original locator for a row."""
    if section == "4.1":
        try:
            mapped_locator, mapped_page = SECTOR_ESTIMATE_SOURCES[item]
        except KeyError as exc:
            raise ExportError(
                f"section 4.1 has no source mapping for row {item!r}"
            ) from exc
        keys = source_keys(mapped_locator, known_keys)
        if not keys:
            raise ExportError(
                f"section 4.1 source mapping has no bibliography key: {mapped_locator!r}"
            )
        return "; ".join(keys), mapped_page, mapped_locator

    if section == "4.2":
        return "derived", "", locator
    if section == "4.3":
        return "illustrative", "", locator

    keys = source_keys(locator, known_keys)
    if not keys and default_source:
        keys = [default_source]
    if not keys:
        raise ExportError(
            f"section {section} row {item!r} has no resolvable source key"
        )
    for key in keys:
        if key not in known_keys:
            raise ExportError(f"source key {key!r} is not in the bibliography")
    return "; ".join(keys), page_from_locator(locator), locator


def build_export() -> tuple[bytes, bytes, bytes, int, int]:
    verification_bytes = VERIFICATION.read_bytes()
    bibliography_bytes = BIBLIOGRAPHY.read_bytes()
    verification_text = verification_bytes.decode("utf-8")
    bibliography_text = bibliography_bytes.decode("utf-8")

    entries = parse_bibliography(bibliography_text)
    known_keys = set(entries)
    parsed = parse_tables(verification_text)

    tables = []
    csv_rows = []
    total_rows = 0

    for section, config in TABLES.items():
        if section not in parsed:
            raise ExportError(f"table not found for section {section}")
        section_title, header, rows = parsed[section]
        if header != config["header"]:
            raise ExportError(
                f"section {section} header is {header!r}, expected {config['header']!r}"
            )
        if not rows:
            raise ExportError(f"section {section} has no data rows")

        table_rows = []
        for row_number, cells in enumerate(rows, start=1):
            if len(cells) != len(header):
                raise ExportError(
                    f"section {section} row {row_number} has {len(cells)} cells, "
                    f"expected {len(header)}"
                )

            row_type = config["row_type"]
            if row_type == "verified_figure":
                item, value, locator, status = cells
                note = ""
            elif row_type == "sector_estimate":
                item = cells[0]
                value = cells[0]
                locator = cells[1]
                note = cells[2]
                status = "M"
            elif row_type == "derived_arithmetic":
                item, value, locator = cells
                note = ""
                status = "D"
            elif row_type == "illustrative_input":
                item = cells[0]
                value = cells[0]
                locator = cells[1]
                note = ""
                status = "I"
            elif row_type == "rule":
                item, value, locator = cells
                note = ""
                status = "R"
            else:
                raise ExportError(f"unknown row type {row_type!r}")

            source, page, source_locator = row_source(
                section, item, locator, config.get("source"), known_keys
            )
            source_key = source.split("; ")[0]
            entry = entries.get(source_key, {})
            if row_type in {"derived_arithmetic", "illustrative_input"}:
                year = config["year"]
            else:
                year = year_from_text(item, value, note, config["year"])

            record = {
                "table_id": config["table_id"],
                "section": f"{section} {section_title}",
                "row_type": row_type,
                "row_number": row_number,
                "item": item,
                "value": value,
                "year": year,
                "perimeter": config["perimeter"],
                "method": config["method"],
                "source": source,
                "page": page,
                "status": status,
                "source_year": entry.get("year", ""),
                "source_title": entry.get("title", ""),
                "source_url": entry.get("url", ""),
                "locator": source_locator,
                "note": note,
                "cells": dict(zip(header, cells)),
            }
            table_rows.append(record)
            total_rows += 1

        tables.append(
            {
                "table_id": config["table_id"],
                "section": f"{section} {section_title}",
                "row_type": row_type,
                "year": config["year"],
                "perimeter": config["perimeter"],
                "method": config["method"],
                "source": config["source"] or "multiple",
                "columns": header,
                "rows": table_rows,
            }
        )
        csv_rows.extend(table_rows)

    csv_buffer = io.StringIO(newline="")
    writer = csv.DictWriter(csv_buffer, fieldnames=CSV_FIELDS, lineterminator="\n")
    writer.writeheader()
    for record in csv_rows:
        csv_record = {
            field: (
                json.dumps(
                    record["cells"], ensure_ascii=False, separators=(",", ":")
                )
                if field == "cells_json"
                else record[field]
            )
            for field in CSV_FIELDS
        }
        writer.writerow(csv_record)

    csv_bytes = csv_buffer.getvalue().encode("utf-8")
    csv_hash = sha256(csv_bytes)

    payload = {
        "schema_version": "1.0",
        "source": {
            "path": "corpus/reference/verification.md",
            "sha256": sha256(verification_bytes),
        },
        "bibliography": {
            "path": "corpus/reference/bibliography.md",
            "sha256": sha256(bibliography_bytes),
        },
        "csv": {
            "path": "dist/tables.csv",
            "sha256": csv_hash,
            "row_count": total_rows,
        },
        "table_count": len(tables),
        "row_count": total_rows,
        "tables": tables,
    }
    json_bytes = (
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    ).encode("utf-8")
    json_hash = sha256(json_bytes)

    hash_lines = [
        f"{csv_hash}  dist/tables.csv",
        f"{json_hash}  dist/tables.json",
        f"{sha256(verification_bytes)}  corpus/reference/verification.md",
        f"{sha256(bibliography_bytes)}  corpus/reference/bibliography.md",
    ]
    hash_bytes = ("\n".join(hash_lines) + "\n").encode("utf-8")

    return csv_bytes, json_bytes, hash_bytes, total_rows, len(tables)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify that the committed exports and checksums are current",
    )
    args = parser.parse_args(argv)

    try:
        csv_bytes, json_bytes, hash_bytes, row_count, table_count = build_export()
    except ExportError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    paths = {
        "tables.csv": csv_bytes,
        "tables.json": json_bytes,
        "tables.sha256": hash_bytes,
    }

    if args.check:
        errors = []
        for name, expected in paths.items():
            path = DIST / name
            if not path.exists():
                errors.append(f"{path}: missing")
            elif path.read_bytes() != expected:
                errors.append(f"{path}: stale; run python3 tools/export_tables.py")
        if errors:
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
            return 1
        print(
            f"OK: {row_count} rows across {table_count} tables; "
            "CSV, JSON and SHA-256 checksums match."
        )
        return 0

    DIST.mkdir(parents=True, exist_ok=True)
    for name, data in paths.items():
        (DIST / name).write_bytes(data)
    print(
        f"Wrote dist/tables.csv ({row_count} rows), dist/tables.json "
        f"({table_count} tables) and dist/tables.sha256."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
