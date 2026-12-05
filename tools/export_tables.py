#!/usr/bin/env python3
"""Export the quantitative tables in the verification register and company cards.

The verification source is corpus/reference/verification.md. Its export covers
sections 3.1-3.8 and 4.1-4.4: verified figures, sector estimates, derived
arithmetic, illustrative inputs and rules. The company source is
corpus/reference/company-data-cards.md; its eleven three-year tables become one
normalised table with one row per company and year.

Each row carries the table's year, perimeter and method, plus a source key and
page parsed from the source where present. Every row also has a year_basis:
data for an explicit data year, target for a target year, rule for a rule or
standard year, and default when the table default is used. source_year is the
publication year stated in each bibliography entry's own "Published: YYYY."
line, so it never depends on a reading of the entry text.

Outputs, written to dist/ by default:
    tables.csv      one row per quantitative table or company-year row
    tables.json     the same rows, nested by table, with source and scope metadata
    tables.sha256   SHA-256 checksums for the CSV, JSON and three source files

The JSON names dist/tables.schema.json in its top-level $schema field;
tools/check_tables.py validates it against that schema and cross-checks the CSV.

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
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFICATION = ROOT / "corpus/reference/verification.md"
COMPANY_CARDS = ROOT / "corpus/reference/company-data-cards.md"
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
PUBLISHED_PATTERN = re.compile(
    r"^Published:\s+((?:19|20)\d{2})\.?$", re.MULTILINE
)
TOKEN_PATTERN = re.compile(r"[A-Z][A-Z0-9-]+")
COMPANY_HEADING = re.compile(r"^##\s+(.+?)\s*$")
COMPANY_METADATA = re.compile(r"^\*\*(Perimeter|Method)\.\*\*\s+(.+?)\s*$", re.MULTILINE)
COMPANY_TABLE_ID = "COMP-1"
COMPANY_ORDER = [
    "Deutsche Telekom",
    "Vodafone",
    "Telefónica",
    "Orange",
    "BT Group",
    "TIM",
    "AT&T",
    "Verizon",
    "T-Mobile US",
    "Cellnex",
    "Equinix",
]
COMPANY_NOTES = {
    "Deutsche Telekom": (
        "2024 restated in the 2025 report; 2023 is the 2024-report value."
    ),
    "Vodafone": (
        "Continuing operations; Spain and Italy are excluded; fiscal years end on "
        "31 March."
    ),
    "Telefónica": (
        "2023 uses operational control and five categories; 2025 uses financial "
        "control and nine categories; the series is not like-for-like."
    ),
    "Orange": (
        "2023 and 2024 restated for the deconsolidation of Orange Energia at the "
        "end of June 2025."
    ),
    "BT Group": (
        "FY25 report vintage; the FY26 report restates FY25 Scope 3 to "
        "2,691,172 tCO2e. Scope 1+2 is location-based."
    ),
    "TIM": (
        "2023 covers three categories and the pre-NetCo perimeter; 2024 is "
        "the 2025-report restatement to 13 categories; 2025 covers 13 "
        "categories and excludes 8 and 10. The series is not like-for-like."
    ),
    "AT&T": (
        "2024 restated for a methodology adjustment; the exact 2023-2025 "
        "values are in the KPI table linked from ATT-2025, while the PDF "
        "prints the series at million precision."
    ),
    "Verizon": (
        "2023-2024 from the 2024 report; 2025 from the 2025 assurance "
        "schedule; the 2019 baseline was recalculated in 2025 but 2023-2024 "
        "were not restated; Frontier is excluded."
    ),
    "T-Mobile US": (
        "All years recast for 2025 acquisitions; 2025 market-based Scope 2 is "
        "zero after renewable procurement was extended to consolidated "
        "subsidiaries; the 2023 reported total is 1 tCO2e below the component "
        "sum."
    ),
    "Cellnex": (
        "2023 is the 2024-report value and was not restated; 2024 is the "
        "2025-report restatement; the series is not like-for-like."
    ),
    "Equinix": (
        "Values are rounded to the nearest 100 tCO2e; the 2024 total is "
        "derived from the printed components; the 2025 report gives slightly "
        "more precise 2025 figures."
    ),
}

# Table layout: which column is the item, value, locator and status. The
# status for the non-3.x tables is implied by the section, not a column.
TABLES = {
    "3.1": {
        "table_id": "VER-3.1",
        "family": "verification",
        "row_type": "verified_figure",
        "year": "2024",
        "year_basis": "data",
        "perimeter": "Mobile network operators; 116 operators representing 85% of mobile connections",
        "method": "Sector model from operator disclosures",
        "source": "GSMA-MNZ-2026",
        "header": ["Figure", "Value", "Locator", "Status"],
    },
    "3.2": {
        "table_id": "VER-3.2",
        "family": "verification",
        "row_type": "verified_figure",
        "year": "2023",
        "year_basis": "data",
        "perimeter": "Mobile network operators; 2023 data",
        "method": "Sector model from CDP disclosures",
        "source": "GSMA-MNZ-2025",
        "header": ["Figure", "Value", "Locator", "Status"],
    },
    "3.3": {
        "table_id": "VER-3.3",
        "family": "verification",
        "row_type": "verified_figure",
        "year": "2011/2015",
        "year_basis": "rule",
        "perimeter": "Corporate GHG inventory",
        "method": "Accounting rule or definition",
        "source": None,
        "header": ["Figure or rule", "Value", "Locator", "Status"],
    },
    "3.4": {
        "table_id": "VER-3.4",
        "family": "verification",
        "row_type": "verified_figure",
        "year": "2026",
        "year_basis": "rule",
        "perimeter": "Corporate target setting",
        "method": "Target-setting rule",
        "source": None,
        "header": ["Figure or rule", "Value", "Locator", "Status"],
    },
    "3.5": {
        "table_id": "VER-3.5",
        "family": "verification",
        "row_type": "verified_figure",
        "year": "2022-2026",
        "year_basis": "default",
        "perimeter": "ICT and telecom sector; source-specific",
        "method": "Mixed: verified data, sector model and rule",
        "source": None,
        "header": ["Figure", "Value", "Locator", "Status"],
    },
    "3.6": {
        "table_id": "VER-3.6",
        "family": "verification",
        "row_type": "verified_figure",
        "year": "2025/2026",
        "year_basis": "default",
        "perimeter": "UK emission factors and financed emissions",
        "method": "Emission factor or finance method",
        "source": None,
        "header": ["Figure", "Value", "Locator", "Status"],
    },
    "3.7": {
        "table_id": "VER-3.7",
        "family": "verification",
        "row_type": "verified_figure",
        "year": "2024-2030",
        "year_basis": "default",
        "perimeter": "Global data centres and EU reporting",
        "method": "Scenario model, rule and definition",
        "source": None,
        "header": ["Figure", "Value", "Locator", "Status"],
    },
    "3.8": {
        "table_id": "VER-3.8",
        "family": "verification",
        "row_type": "verified_figure",
        "year": "2026",
        "year_basis": "rule",
        "perimeter": "EU corporate sustainability reporting",
        "method": "Rule, threshold or definition",
        "source": None,
        "header": ["Figure or rule", "Value", "Locator", "Status"],
    },
    "4.1": {
        "table_id": "VER-4.1",
        "family": "verification",
        "row_type": "sector_estimate",
        "year": "2022-2026",
        "year_basis": "default",
        "perimeter": "Sector and country estimates; source-specific",
        "method": "Source model or sector estimate",
        "source": "multiple",
        "header": ["Number", "Where it appears", "Why it remains an estimate"],
    },
    "4.2": {
        "table_id": "VER-4.2",
        "family": "verification",
        "row_type": "derived_arithmetic",
        "year": "n/a",
        "year_basis": "default",
        "perimeter": "Corporate Scope 3 inventory; derived arithmetic",
        "method": "Derived arithmetic",
        "source": "derived",
        "header": ["Derivation", "Result", "Where"],
    },
    "4.3": {
        "table_id": "VER-4.3",
        "family": "verification",
        "row_type": "illustrative_input",
        "year": "n/a",
        "year_basis": "default",
        "perimeter": "Illustrative calculation; not a company inventory",
        "method": "Illustrative input",
        "source": "illustrative",
        "header": ["Illustrative input", "Where"],
    },
    "4.4": {
        "table_id": "VER-4.4",
        "family": "verification",
        "row_type": "rule",
        "year": "2026",
        "year_basis": "rule",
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

YEAR_BASES = {"data", "target", "rule", "default"}
TARGET_YEARS = {"2030", "2035", "2040", "2050"}

# Rows whose data year is stated outside the table's item/value cells. A source
# publication year in the note must not be mistaken for the data year.
YEAR_OVERRIDES = {
    (
        "4.1",
        "37% renewable electricity; 54 TWh; 16 MtCO2e avoided; 12 operators at 100%",
    ): "2023",
    (
        "4.1",
        "France 29.5 MtCO2e; 50% devices / 46% data centres / 4% networks",
    ): "2022",
}

# Rows whose year is not a data year even when a number appears in the cell, or
# whose explicit year is a target rather than a reported year.
YEAR_BASIS_OVERRIDES = {
    ("3.1", "2030 trajectory"): "target",
    ("3.1", "Required annual reduction"): "rule",
    ("3.5", "Sup57 priority categories"): "rule",
    ("3.5", "Sup57 Category 11"): "rule",
    ("3.5", "Sup57 Category 12"): "rule",
    ("3.5", "Sup64 allocation"): "rule",
    ("3.5", "TPT framework"): "rule",
    ("3.5", "IFRS S2 transition plan"): "rule",
    ("3.5", "CK Hutchison tower treatment"): "rule",
    ("3.6", "PCAF attribution factor"): "rule",
    ("3.6", "PCAF data quality score"): "rule",
    ("3.7", "Data-centre electricity consumption, 2030"): "target",
    ("3.7", "EU data-centre reporting threshold"): "rule",
    ("3.7", "PUE definition"): "rule",
    ("4.1", "-33% by 2030 vs -45% SBT pathway; around 7%/yr"): "target",
    ("4.4", "Paris-aligned global reduction"): "target",
}

EXCLUDED_TABLES = [
    {
        "source": "corpus/reference/verification.md",
        "section": "1. Method and status codes",
        "reason": "Status-code legend, not a quantitative observation.",
    },
    {
        "source": "corpus/reference/verification.md",
        "section": "2. Corrections applied",
        "reason": "Correction log and audit trail, not a data table.",
    },
    {
        "source": "corpus/reference/verification.md",
        "section": "4.5 Figures with a known evidence limitation",
        "reason": "Qualitative limitation register, not a row-level estimate.",
    },
    {
        "source": "corpus/reference/company-data-cards.md",
        "section": "Summary",
        "reason": (
            "Latest-year summary; duplicating it would create a second, rounded "
            "row for the same company-year observations."
        ),
    },
    {
        "source": "corpus/reference/company-data-cards.md",
        "section": "Comparison with the GSMA shares",
        "reason": (
            "Derived comparison view of the 33 company-year rows and the GSMA "
            "aggregate, not independent observations."
        ),
    },
    {
        "source": "corpus/*.md",
        "section": "All other Markdown tables",
        "reason": (
            "Teaching, category, recipe and qualitative tables outside the "
            "quantitative register; they supply no independent company-year rows."
        ),
    },
]

CSV_FIELDS = [
    "table_id",
    "section",
    "row_type",
    "row_number",
    "company",
    "item",
    "value",
    "reported_scope3",
    "scope3_tco2e",
    "scope3_share_pct",
    "scope1_2_tco2e",
    "scope2_location_tco2e",
    "scope2_location_reported",
    "total_tco2e",
    "scope2_basis",
    "year",
    "year_basis",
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
        if key in entries:
            raise ExportError(f"duplicate bibliography entry {key!r}")
        body = match.group(2).strip()
        published = PUBLISHED_PATTERN.findall(body)
        if not published:
            raise ExportError(
                f'bibliography entry {key!r} has no explicit "Published: YYYY." line'
            )
        if len(published) > 1:
            raise ExportError(
                f'bibliography entry {key!r} has {len(published)} "Published:" '
                "lines, expected one"
            )
        citation = PUBLISHED_PATTERN.sub("", body).strip()
        first_line = citation.splitlines()[0].strip() if citation else ""
        if not first_line:
            raise ExportError(f"bibliography entry {key!r} has no citation text")
        url = re.search(r"<(https?://[^>]+)>", citation)
        entries[key] = {
            "title": first_line,
            "url": url.group(1) if url else "",
            "year": published[0],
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


def year_basis_for(
    section: str,
    item: str,
    config: dict[str, object],
    year: str,
) -> str:
    """Classify how the row's effective year was obtained."""
    override = YEAR_BASIS_OVERRIDES.get((section, item))
    if override:
        return override
    if config["year_basis"] == "rule":
        return "rule"
    if year != str(config["year"]):
        return "data"
    return str(config["year_basis"])


def company_sections(text: str) -> dict[str, str]:
    """Return the Markdown section for each configured company heading."""
    lines = text.splitlines()
    headings: list[tuple[int, str]] = []
    for index, line in enumerate(lines):
        match = COMPANY_HEADING.match(line)
        if match:
            headings.append((index, match.group(1).strip()))

    sections: dict[str, str] = {}
    for position, (start, name) in enumerate(headings):
        if name not in COMPANY_ORDER:
            continue
        end = headings[position + 1][0] if position + 1 < len(headings) else len(lines)
        sections[name] = "\n".join(lines[start:end])

    missing = [company for company in COMPANY_ORDER if company not in sections]
    if missing:
        raise ExportError(f"company section(s) not found: {', '.join(missing)}")
    return sections


def parse_company_tables(
    text: str,
) -> dict[str, tuple[list[str], list[list[str]]]]:
    """Return the first Markdown table in each company section."""
    sections = company_sections(text)
    parsed: dict[str, tuple[list[str], list[list[str]]]] = {}

    for company, section in sections.items():
        lines = section.splitlines()
        for index in range(len(lines) - 1):
            line = lines[index]
            if not line.strip().startswith("|"):
                continue
            if not TABLE_SEPARATOR.match(lines[index + 1]):
                continue
            header = split_row(line)
            rows: list[list[str]] = []
            row_index = index + 2
            while row_index < len(lines) and lines[row_index].strip().startswith("|"):
                rows.append(split_row(lines[row_index]))
                row_index += 1
            parsed[company] = (header, rows)
            break
        if company not in parsed:
            raise ExportError(f"company table not found for {company}")

    return parsed


def company_metadata(company: str, section: str) -> tuple[str, str]:
    """Extract the card's perimeter and method paragraphs without citations."""
    values: dict[str, str] = {}
    for match in COMPANY_METADATA.finditer(section):
        text = re.sub(r"\s*\[[^\]]+\]", "", match.group(2))
        text = re.sub(r"\s+", " ", text).strip()
        if not text:
            raise ExportError(f"{company} has an empty {match.group(1)} paragraph")
        values[match.group(1).lower()] = text

    for label in ("perimeter", "method"):
        if label not in values:
            raise ExportError(f"{company} has no {label} paragraph")
    return values["perimeter"], values["method"]


def company_table_config(company: str, header: list[str]) -> tuple[int, str, str]:
    """Validate a company table header and return its scale and labels."""
    if len(header) != 7:
        raise ExportError(f"{company} table has {len(header)} columns, expected 7")
    if header[0] not in {"Year", "Fiscal year"}:
        raise ExportError(f"{company} has unexpected year column {header[0]!r}")
    if not header[1].startswith("Scope 3 ("):
        raise ExportError(f"{company} has unexpected Scope 3 column {header[1]!r}")
    if not header[2].startswith("Scope 1+2 "):
        raise ExportError(f"{company} has unexpected Scope 1+2 column {header[2]!r}")
    if not header[4].startswith("Total"):
        raise ExportError(f"{company} has unexpected total column {header[4]!r}")
    if header[5] != "Scope 3 share" or header[6] != "Locator":
        raise ExportError(f"{company} has unexpected share or locator column: {header!r}")

    unit_match = re.search(r"\((M?tCO2e)\)", header[1])
    if not unit_match:
        raise ExportError(f"{company} has no recognised unit in {header[1]!r}")
    unit = unit_match.group(1)
    if header[3] != f"Scope 2 location ({unit})":
        raise ExportError(f"{company} has unexpected location column {header[3]!r}")
    for column in header[1:5]:
        if f"({unit})" not in column:
            raise ExportError(
                f"{company} mixes units: {column!r} does not contain ({unit})"
            )

    scope2 = header[2].lower()
    if "market" in scope2:
        scope2_basis = "market-based"
    elif "location" in scope2:
        scope2_basis = "location-based"
    else:
        raise ExportError(f"{company} has no Scope 2 basis in {header[2]!r}")

    scale = 1_000_000 if unit == "MtCO2e" else 1
    return scale, unit, scope2_basis


def company_number(text: str, scale: int = 1) -> int:
    """Parse a reported company value, removing commas and a derived marker."""
    cleaned = re.sub(r"\s*\([A-Z]\)\s*$", "", text.strip()).replace(",", "")
    try:
        value = Decimal(cleaned)
    except InvalidOperation as exc:
        raise ExportError(f"cannot parse company value {text!r}") from exc
    if value < 0:
        raise ExportError(f"negative company value {text!r}")
    return int(value * scale)


def company_share(text: str) -> float:
    match = re.fullmatch(r"\s*([0-9]+(?:\.[0-9]+)?)\s*%\s*", text)
    if not match:
        raise ExportError(f"cannot parse company share {text!r}")
    return float(Decimal(match.group(1)))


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


def build_company_table(
    entries: dict[str, dict[str, str]],
    known_keys: set[str],
    company_text: str,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    """Build the normalised company-year table and its flat CSV rows."""
    parsed = parse_company_tables(company_text)
    sections = company_sections(company_text)
    section_name = (
        "Company data cards: eleven telecom and digital infrastructure "
        "companies, 2023-2025"
    )
    table_rows: list[dict[str, object]] = []
    row_number = 0

    for company in COMPANY_ORDER:
        header, raw_rows = parsed[company]
        if len(raw_rows) != 3:
            raise ExportError(
                f"{company} has {len(raw_rows)} year rows, expected three (2023-2025)"
            )
        scale, _unit, scope2_basis = company_table_config(company, header)
        perimeter, method = company_metadata(company, sections[company])
        seen_years: set[str] = set()

        for cells in raw_rows:
            if len(cells) != len(header):
                raise ExportError(
                    f"{company} row has {len(cells)} cells, expected {len(header)}"
                )
            year = cells[0].strip()
            if not re.fullmatch(r"(?:19|20)\d{2}|FY\d{2}", year):
                raise ExportError(f"{company} has unexpected year label {year!r}")
            if year in seen_years:
                raise ExportError(f"{company} repeats year label {year!r}")
            seen_years.add(year)

            reported_scope3 = cells[1].strip()
            scope3 = company_number(reported_scope3, scale)
            scope1_2 = company_number(cells[2], scale)
            reported_location = cells[3].strip()
            location = (
                None
                if reported_location in ("n.d.", "n.v.")
                else company_number(reported_location, scale)
            )
            total = company_number(cells[4], scale)
            share = company_share(cells[5])
            if abs(scope3 + scope1_2 - total) > 2:
                raise ExportError(
                    f"{company} {year}: Scope 3 + Scope 1+2 does not equal total"
                )
            calculated_share = 100 * scope3 / total
            if abs(calculated_share - share) > 0.1:
                raise ExportError(
                    f"{company} {year}: reported share {share}% does not match "
                    f"calculated {calculated_share:.3f}%"
                )

            locator = cells[6].strip()
            if locator.startswith("[") and locator.endswith("]"):
                locator = locator[1:-1].strip()
            keys = source_keys(locator, known_keys)
            if not keys:
                raise ExportError(
                    f"{company} {year} has no resolvable source key: {locator!r}"
                )
            source = "; ".join(keys)
            page = page_from_locator(locator)
            if not page:
                raise ExportError(f"{company} {year} has no printed page: {locator!r}")
            entry = entries[keys[0]]

            row_number += 1
            note = (
                COMPANY_NOTES[company]
                + " Scope 3 share is arithmetic on the reported values."
            )
            record: dict[str, object] = {
                "table_id": COMPANY_TABLE_ID,
                "section": section_name,
                "row_type": "company_year",
                "row_number": row_number,
                "company": company,
                "item": f"{company} Scope 3, {year}",
                "value": f"{scope3:,} tCO2e",
                "reported_scope3": reported_scope3,
                "scope3_tco2e": scope3,
                "scope3_share_pct": share,
                "scope1_2_tco2e": scope1_2,
                "scope2_location_tco2e": location,
                "scope2_location_reported": reported_location,
                "total_tco2e": total,
                "scope2_basis": scope2_basis,
                "year": year,
                "year_basis": "data",
                "perimeter": perimeter,
                "method": method,
                "source": source,
                "page": page,
                "status": "V",
                "source_year": entry.get("year", ""),
                "source_title": entry.get("title", ""),
                "source_url": entry.get("url", ""),
                "locator": locator,
                "note": note,
                "cells": dict(zip(header, cells)),
            }
            table_rows.append(record)

    expected_rows = len(COMPANY_ORDER) * 3
    if len(table_rows) != expected_rows:
        raise ExportError(
            f"company export has {len(table_rows)} rows, expected {expected_rows} "
            f"({len(COMPANY_ORDER)} companies x 3 years)"
        )

    table: dict[str, object] = {
        "table_id": COMPANY_TABLE_ID,
        "section": section_name,
        "family": "company_data_cards",
        "row_type": "company_year",
        "year": "2023-2025",
        "year_basis_default": "data",
        "perimeter": (
            "Eleven telecom and digital-infrastructure companies; "
            "company-specific perimeters (see row)"
        ),
        "method": "Reported company inventories; company-specific methods (see row)",
        "source": "multiple",
        "columns": [
            "Company",
            "Year",
            "Scope 3 (tCO2e, normalised)",
            "Scope 1+2 (tCO2e, normalised)",
            "Scope 2 location (tCO2e, normalised)",
            "Total (tCO2e, normalised)",
            "Scope 2 basis",
            "Scope 3 share (%)",
            "Locator",
        ],
        "company_count": len(COMPANY_ORDER),
        "rows": table_rows,
    }
    return table, table_rows


def build_export() -> tuple[bytes, bytes, bytes, int, int]:
    verification_bytes = VERIFICATION.read_bytes()
    company_bytes = COMPANY_CARDS.read_bytes()
    bibliography_bytes = BIBLIOGRAPHY.read_bytes()
    verification_text = verification_bytes.decode("utf-8")
    company_text = company_bytes.decode("utf-8")
    bibliography_text = bibliography_bytes.decode("utf-8")

    entries = parse_bibliography(bibliography_text)
    known_keys = set(entries)
    parsed = parse_tables(verification_text)

    tables = []
    csv_rows = []
    total_rows = 0
    used_year_basis_overrides: set[tuple[str, str]] = set()
    used_year_overrides: set[tuple[str, str]] = set()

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
            if (section, item) in YEAR_OVERRIDES:
                year = YEAR_OVERRIDES[(section, item)]
                used_year_overrides.add((section, item))

            if (section, item) in YEAR_BASIS_OVERRIDES:
                used_year_basis_overrides.add((section, item))
            year_basis = year_basis_for(section, item, config, year)
            if year_basis not in YEAR_BASES:
                raise ExportError(
                    f"section {section} row {row_number} has invalid year_basis "
                    f"{year_basis!r}"
                )
            if year in TARGET_YEARS and year_basis != "target":
                raise ExportError(
                    f"section {section} row {row_number} uses target year {year} "
                    f"with year_basis {year_basis!r}"
                )

            record = {
                "table_id": config["table_id"],
                "section": f"{section} {section_title}",
                "row_type": row_type,
                "row_number": row_number,
                "company": "",
                "item": item,
                "value": value,
                "reported_scope3": "",
                "scope3_tco2e": None,
                "scope3_share_pct": None,
                "scope1_2_tco2e": None,
                "total_tco2e": None,
                "scope2_basis": "",
                "year": year,
                "year_basis": year_basis,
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
                "family": config["family"],
                "row_type": row_type,
                "year": config["year"],
                "year_basis_default": config["year_basis"],
                "perimeter": config["perimeter"],
                "method": config["method"],
                "source": config["source"] or "multiple",
                "columns": header,
                "rows": table_rows,
            }
        )
        csv_rows.extend(table_rows)

    unused_overrides = set(YEAR_BASIS_OVERRIDES) - used_year_basis_overrides
    if unused_overrides:
        raise ExportError(
            "year_basis override(s) did not match any row: "
            + ", ".join(f"{section}:{item}" for section, item in sorted(unused_overrides))
        )
    unused_year_overrides = set(YEAR_OVERRIDES) - used_year_overrides
    if unused_year_overrides:
        raise ExportError(
            "year override(s) did not match any row: "
            + ", ".join(
                f"{section}:{item}" for section, item in sorted(unused_year_overrides)
            )
        )

    company_table, company_rows = build_company_table(
        entries, known_keys, company_text
    )
    tables.append(company_table)
    csv_rows.extend(company_rows)
    total_rows += len(company_rows)

    canonical_keys = [
        "cells" if name == "cells_json" else name for name in CSV_FIELDS
    ]
    for record in csv_rows:
        record.setdefault("scope2_location_tco2e", None)
        record.setdefault("scope2_location_reported", "")
        ordered = {key: record[key] for key in canonical_keys}
        record.clear()
        record.update(ordered)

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
                else record.get(field, "")
            )
            for field in CSV_FIELDS
        }
        writer.writerow(csv_record)

    csv_bytes = csv_buffer.getvalue().encode("utf-8")
    csv_hash = sha256(csv_bytes)

    scope = {
        "included": [
            {
                "table_id": table["table_id"],
                "section": table["section"],
                "family": table["family"],
                "row_count": len(table["rows"]),
            }
            for table in tables
        ],
        "excluded": EXCLUDED_TABLES,
        "notes": (
            "Included tables supply independent quantitative rows. The eleven "
            "company tables are merged into one normalised table because they "
            "share a company-year schema; each row retains its company, year, "
            "perimeter and method. Excluded tables are views, correction logs, "
            "legends, limitation registers or teaching tables."
        ),
    }

    payload = {
        "$schema": "tables.schema.json",
        "schema_version": "1.3",
        "source": {
            "path": "corpus/reference/verification.md",
            "sha256": sha256(verification_bytes),
        },
        "company_data_cards": {
            "path": "corpus/reference/company-data-cards.md",
            "sha256": sha256(company_bytes),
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
        "scope": scope,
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
        f"{sha256(company_bytes)}  corpus/reference/company-data-cards.md",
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
