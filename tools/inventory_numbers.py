#!/usr/bin/env python3
"""Census of every numeric value printed in the corpus and the exported tables.

The script reads `corpus/*.md`, `corpus/reference/*.md` and `dist/tables.csv`,
extracts each numeric token together with its position, the unit printed beside
it and a one-word meaning, and writes `reports/numbers-inventory.json` and
`reports/numbers-inventory.md`. It changes no source file and normalises no
value: a value is reported exactly as printed, and an ambiguous one is reported
as printed with a note.

Run from anywhere:

    python3 tools/inventory_numbers.py           # write the two reports
    python3 tools/inventory_numbers.py --check   # fail if they are stale
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS_PATTERNS = ("corpus/*.md", "corpus/reference/*.md")
TABLE_CSV = "dist/tables.csv"
MANIFEST = "dist/manifest.json"
JSON_OUT = "reports/numbers-inventory.json"
MD_OUT = "reports/numbers-inventory.md"

SCHEMA_VERSION = 1

MEANINGS = OrderedDict(
    [
        ("emission", "A mass of greenhouse gas, in a CO2e unit (tCO2e, ktCO2e, MtCO2e, kgCO2e)."),
        ("share", "A proportion of a stated whole (a share of a total, in per cent)."),
        ("percentage", "A percentage that is not a share of a stated whole: a rate, a change or a target."),
        ("year", "A calendar year, a fiscal year, a date or a target year."),
        ("count", "A number of things: operators, sites, categories, countries, units of equipment."),
        ("intensity", "A quantity per unit: energy per data volume, emissions per connection or per kilometre."),
        ("temperature", "A temperature, in practice a climate threshold such as 1.5 C or 2 C."),
        ("energy", "An amount of energy or power (kWh, MWh, GWh, TWh, kW, MW)."),
        ("data", "A data volume (GB, TB, PB)."),
        ("factor", "A factor used to convert one quantity into another, including emission factors and currency amounts."),
        ("reference", "An ordinal or identifier: a category number, a scope number, a standard edition, a version."),
        ("other", "A value the rules could not place; read the printed text."),
    ]
)

# The columns of the exported table that hold observations, with the unit the
# export declares for them. Every other column is metadata, a label or a
# locator: see the method section of the Markdown report.
CSV_NUMERIC_COLUMNS = OrderedDict(
    [
        ("scope3_tco2e", "tCO2e"),
        ("scope3_share_pct", "%"),
        ("scope1_2_tco2e", "tCO2e"),
        ("scope2_location_tco2e", "tCO2e"),
        ("total_tco2e", "tCO2e"),
    ]
)
CSV_TEXT_COLUMNS = ("value", "reported_scope3", "scope2_location_reported")

# --- masking -----------------------------------------------------------------

INLINE_CODE = re.compile(r"`[^`]*`")
CITATION = re.compile(r"\[[A-Z][A-Z0-9-]{1,}(?:,[^\]]*)?\]")
CITATION_KEY = re.compile(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+){2,}\b")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
URL = re.compile(r"https?://\S+")
HTML_TAG = re.compile(r"<[^>]+>")
LIST_MARKER = re.compile(r"^(\s{0,3})(\d+)([.)])(\s)")
LOCATOR_FORMS = (
    re.compile(r"§\s*\d+(?:\.\d+)*"),
    re.compile(r"\b(?:pp?|pages?)\.\s*\d+(?:\s*[-\u2013]\s*\d+)?"),
    re.compile(r"\b(?:Tables?|Tab\.|Figures?|Fig\.)\s+\d+(?:\.\d+)?"),
    re.compile(r"\bArt\.\s*\d+"),
    re.compile(r"\bfootnotes?\s+\d+"),
    re.compile(r"\bDocs?\s+\d+"),
    re.compile(r"\b\d{4}/\d{1,4}\b"),
    re.compile(r"\b[A-Z]\d+(?:-\d+)+\b"),
    re.compile(r"\bISO(?:/IEC)?\s+\d+(?:-\d+)*"),
)

# --- numbers -----------------------------------------------------------------

ISO_DATE = re.compile(r"(?<![\w.])\d{4}-\d{2}-\d{2}(?![\w])")
FISCAL_YEAR = re.compile(r"(?<![\w.])FY(\d{2,4})(?![\w])")
NUMBER = re.compile(r"(?<![\w.])(\d+(?:[.,]\d+)*)(?![\w])")
RANGE_TAIL = re.compile(r"\s*[-\u2013\u2014]\s*(\d+(?:[.,]\d+)*)(?![\w])")

UNIT_START = re.compile(r"\s?([A-Za-z%°µ€$][A-Za-z0-9%°µ€]*(?:/[A-Za-z][A-Za-z0-9]*)?)")
UNIT_PER_TAIL = re.compile(r"\s+per\s+([A-Za-z][A-Za-z-]*)")

UNITS = {
    "%": "%",
    "pp": "pp",
    "tco2e": "tCO2e",
    "ktco2e": "ktCO2e",
    "mtco2e": "MtCO2e",
    "gtco2e": "GtCO2e",
    "kgco2e": "kgCO2e",
    "gco2e": "gCO2e",
    "tco2": "tCO2",
    "co2e": "CO2e",
    "kwh": "kWh",
    "mwh": "MWh",
    "gwh": "GWh",
    "twh": "TWh",
    "wh": "Wh",
    "kw": "kW",
    "mw": "MW",
    "gw": "GW",
    "tw": "TW",
    "gb": "GB",
    "tb": "TB",
    "pb": "PB",
    "mb": "MB",
    "kg": "kg",
    "t": "t",
    "mt": "Mt",
    "gt": "Gt",
    "km": "km",
    "miles": "miles",
    "litres": "litres",
    "eur": "EUR",
    "usd": "USD",
    "gbp": "GBP",
    "°c": "°C",
    "years": "years",
    "year": "year",
    "months": "months",
    "days": "days",
    "weeks": "weeks",
    "hours": "hours",
    "gbps": "Gbps",
    "mbps": "Mbps",
    "ghz": "GHz",
    "mhz": "MHz",
    "bn": "bn",
    "million": "million",
    "billion": "billion",
    "trillion": "trillion",
    "thousand": "thousand",
}

EMISSION_UNITS = {"tCO2e", "ktCO2e", "MtCO2e", "GtCO2e", "kgCO2e", "gCO2e", "tCO2", "CO2e"}
ENERGY_UNITS = {"kWh", "MWh", "GWh", "TWh", "Wh", "kW", "MW", "GW", "TW"}
DATA_UNITS = {"GB", "TB", "PB", "MB"}

APPROXIMATION = re.compile(
    r"\b(?:about|around|approximately|approx\.?|roughly|nearly|almost|some|over|under|"
    r"more than|less than|fewer than|at least|at most|up to|above|below)\s*$",
    re.IGNORECASE,
)
SHARE_CONTEXT = re.compile(r"^(?:\s*of\b|\s*share\b|\s*split\b|\s*proportion\b|%)", re.IGNORECASE)
REFERENCE_CONTEXT = re.compile(
    r"\b(?:Categor(?:y|ies)|Scope|Scopes|ESRS|CRITERI\w*|Criterion|criteria|version|v)\s*$"
)


def mask_line(line: str) -> str:
    """Return `line` with citation, code, link and locator forms blanked out.

    Each removal keeps the character count, so an offset into the masked string
    still points at the same place in the original line.
    """

    def blank(match: re.Match[str]) -> str:
        return " " * (match.end() - match.start())

    masked = line
    for pattern in (INLINE_CODE, CITATION, CITATION_KEY, LINK_TARGET, URL, HTML_TAG):
        masked = pattern.sub(blank, masked)
    for pattern in LOCATOR_FORMS:
        masked = pattern.sub(blank, masked)
    marker = LIST_MARKER.match(masked)
    if marker:
        start = marker.start(2)
        masked = masked[:start] + " " * (marker.end(3) - start) + masked[marker.end(3) :]
    return masked


def read_unit(text: str, end: int) -> tuple[str, int]:
    """Return the unit printed just after offset `end`, or an empty string."""

    match = UNIT_START.match(text, end)
    if not match:
        return "", end
    token = match.group(1)
    base = token.split("/")[0].rstrip(",.;:")
    if token.lower() in UNITS:
        unit = UNITS[token.lower()]
    elif base.lower() in UNITS:
        unit = UNITS[base.lower()] + token[len(base) :]
    else:
        return "", end
    unit = unit.rstrip(",.;:")
    consumed = match.start(1) + len(unit)
    per = UNIT_PER_TAIL.match(text, consumed)
    if per and ("/" in unit or unit in EMISSION_UNITS or unit in ENERGY_UNITS):
        unit = f"{unit} per {per.group(1)}"
        consumed = per.end()
    return unit, consumed


def is_year_shape(value: str) -> bool:
    return bool(re.fullmatch(r"(?:1[89]|20)\d{2}", value))


def classify(unit: str, column: str, before: str, after: str, value: str) -> tuple[str, str]:
    """Return (meaning, meaning_source) for one value."""

    column_lower = column.lower()
    if not unit and (
        "co2e" in column_lower
        or "scope3" in column_lower
        or column_lower in {"reported_scope3", "scope2_location_reported"}
    ):
        return "emission", "column"
    if unit in EMISSION_UNITS:
        return "emission", "unit"
    if " per " in unit or "/" in unit:
        base = unit.split(" per ")[0].split("/")[0]
        if base in EMISSION_UNITS or base in ENERGY_UNITS or base in DATA_UNITS:
            return "intensity", "unit"
        return "factor", "unit"
    if unit == "°C":
        return "temperature", "unit"
    if unit in ENERGY_UNITS:
        return "energy", "unit"
    if unit in DATA_UNITS:
        return "data", "unit"
    if unit in {"%", "pp"}:
        if "share" in column_lower:
            return "share", "column"
        if SHARE_CONTEXT.match(after):
            return "share", "context"
        return "percentage", "context"
    if unit and unit not in {"x", "years", "year", "months", "days", "weeks", "hours"}:
        return "factor", "unit"
    if is_year_shape(value) or re.fullmatch(r"\d{4}\s*[-\u2013]\s*\d{4}", value):
        return "year", "shape"
    if REFERENCE_CONTEXT.search(before) or re.search(
        r"\b(?:categor(?:y|ies)|scopes?)\b", before[-80:], re.IGNORECASE
    ):
        return "reference", "context"
    if column_lower and any(word in column_lower for word in ("year", "period", "date")):
        return "year", "column"
    return "count", "default"


def notes_for(value: str, before: str, after: str, unit: str, window: str) -> list[str]:
    notes: list[str] = []
    if re.search(r"\d\s*[-\u2013\u2014]\s*\d", value):
        notes.append("printed as a range")
    if re.fullmatch(r"\d+,\d{1,2}", value):
        notes.append("comma used as decimal separator")
    if re.fullmatch(r"[1-9]\d*\.\d{3}", value) and unit not in {"MtCO2e", "GtCO2e"}:
        notes.append("dot and three decimals: could be a thousands separator, read as printed")
    if APPROXIMATION.search(before):
        notes.append("stated approximately (" + APPROXIMATION.search(before).group(0).strip() + ")")
    if unit == "pp":
        notes.append("percentage points, not per cent")
    if re.search(r"\(\s*D\s*\)", window):
        notes.append("marked (D) derived")
    return notes


def scan_text(
    text: str,
    original: str,
    *,
    source_kind: str,
    path: str,
    line: int,
    placement: str,
    column: int | None = None,
    column_name: str = "",
    offset: int = 0,
    unit_hint: str = "",
) -> list[dict]:
    """Extract the values from one masked text fragment."""

    rows: list[dict] = []
    masked = mask_line(text)
    taken: list[tuple[int, int]] = []

    for match in ISO_DATE.finditer(masked):
        taken.append((match.start(), match.end()))
    for match in FISCAL_YEAR.finditer(masked):
        taken.append((match.start(), match.end()))

    for match in NUMBER.finditer(masked):
        start, end = match.start(), match.end()
        if any(s <= start < e for s, e in taken):
            continue
        start, end, value = absorb_sign(masked, start, end)
        tail = RANGE_TAIL.match(masked, end)
        if tail:
            end = tail.end()
            value = masked[start : end].strip()
        taken.append((start, end))
        unit, consumed = read_unit(masked, end)
        if not unit:
            unit = unit_hint
        before = masked[max(0, start - 40) : start]
        after = masked[consumed : consumed + 40]
        window = masked[max(0, start - 6) : consumed + 6]
        meaning, source = classify(unit, column_name, before, after, value)
        rows.append(
            {
                "source_kind": source_kind,
                "file": path,
                "line": line,
                "placement": placement,
                "column": column,
                "column_name": column_name,
                "value": value,
                "unit": unit,
                "meaning": meaning,
                "meaning_source": source,
                "text": excerpt(original, offset + start, offset + end),
                "note": "; ".join(notes_for(value, before, after, unit, window)),
            }
        )
    return rows


def absorb_sign(text: str, start: int, end: int) -> tuple[int, int, str]:
    if start >= 1 and text[start - 1] in "-\u2212":
        if start == 1 or not text[start - 2].isalnum():
            return start - 1, end, text[start - 1 : end]
    return start, end, text[start:end]


def excerpt(original: str, start: int, end: int, width: int = 120) -> str:
    left = max(0, start - width // 2)
    right = min(len(original), end + width // 2)
    piece = original[left:right].replace("\n", " ")
    piece = re.sub(r"\s+", " ", piece).strip()
    return ("..." if left > 0 else "") + piece + ("..." if right < len(original) else "")


def split_cells(line: str) -> list[tuple[int, str]]:
    """Split a Markdown table row into (start offset, cell text) pairs."""

    cells: list[tuple[int, str]] = []
    start = 0
    escaped = False
    for index, char in enumerate(line):
        if escaped:
            escaped = False
            continue
        if char == "\\":
            escaped = True
        elif char == "|":
            cells.append((start, line[start:index]))
            start = index + 1
    cells.append((start, line[start:]))
    return cells


SEPARATOR = re.compile(r"^\s*\|?[\s:|-]*-[\s:|-]*\|[\s:|-]*$")


def table_headers(lines: list[str]) -> dict[int, list[str]]:
    """Map the line number of each header row to its cell texts."""

    headers: dict[int, list[str]] = {}
    for index, line in enumerate(lines):
        if index == 0 or not SEPARATOR.match(line):
            continue
        header_line = lines[index - 1]
        if not header_line.lstrip().startswith("|"):
            continue
        cells = split_cells(header_line)
        headers[index] = [clean_cell(text) for _, text in cells]
    return headers


def clean_cell(text: str) -> str:
    text = INLINE_CODE.sub("", text)
    text = CITATION.sub("", text)
    text = re.sub(r"[*_`]", "", text)
    return text.strip()


def scan_markdown(path: Path, relative: str) -> list[dict]:
    lines = path.read_text(encoding="utf-8").splitlines()
    headers = table_headers(lines)
    rows: list[dict] = []
    in_frontmatter = False
    fence = False
    header_cells: list[str] = []

    for index, line in enumerate(lines, start=1):
        if index == 1 and line.strip() == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if line.strip() == "---":
                in_frontmatter = False
            continue
        if line.lstrip().startswith("```"):
            fence = not fence
            continue

        is_table = line.lstrip().startswith("|")
        placement = "code" if fence else ("table" if is_table else "prose")

        if is_table:
            if index - 1 in headers:
                header_cells = headers[index - 1]
            if SEPARATOR.match(line):
                continue
            for column, (offset, cell) in enumerate(split_cells(line), start=1):
                if column == 1 and cell.strip() == "":
                    continue
                name = ""
                if index - 1 not in headers and column - 1 < len(header_cells):
                    name = header_cells[column - 1]
                elif index - 1 in headers:
                    name = clean_cell(cell)
                if not re.search(r"\d", cell):
                    continue
                rows.extend(
                    scan_text(
                        cell,
                        line,
                        source_kind="corpus document",
                        path=relative,
                        line=index,
                        placement="table",
                        column=column,
                        column_name=name,
                        offset=offset,
                    )
                )
            continue

        if not re.search(r"\d", line):
            continue
        rows.extend(
            scan_text(
                line,
                line,
                source_kind="corpus document",
                path=relative,
                line=index,
                placement=placement,
            )
        )
    return rows


def scan_table_export(path: Path, relative: str) -> list[dict]:
    lines = path.read_text(encoding="utf-8").splitlines()
    reader = csv.reader(lines)
    header = next(reader)
    rows: list[dict] = []
    record_line = 1
    for physical_line, line in enumerate(lines[1:], start=2):
        record = next(reader)
        record_line = physical_line
        data = dict(zip(header, record))
        for column, unit in CSV_NUMERIC_COLUMNS.items():
            raw = (data.get(column) or "").strip()
            if not raw or not re.search(r"\d", raw):
                continue
            for item in scan_text(
                raw,
                raw,
                source_kind="table export",
                path=relative,
                line=record_line,
                placement="table",
                column=header.index(column) + 1,
                column_name=column,
                unit_hint=unit,
            ):
                rows.append(item)
        for column in CSV_TEXT_COLUMNS:
            raw = (data.get(column) or "").strip()
            if not raw or not re.search(r"\d", raw):
                continue
            rows.extend(
                scan_text(
                    raw,
                    raw,
                    source_kind="table export",
                    path=relative,
                    line=record_line,
                    placement="table",
                    column=header.index(column) + 1,
                    column_name=column,
                )
            )
        raw = (data.get("year") or "").strip()
        if re.fullmatch(r"\d{4}", raw):
            rows.append(
                {
                    "source_kind": "table export",
                    "file": relative,
                    "line": record_line,
                    "placement": "table",
                    "column": header.index("year") + 1,
                    "column_name": "year",
                    "value": raw,
                    "unit": "",
                    "meaning": "year",
                    "meaning_source": "column",
                    "text": data.get("item", "") or data.get("company", ""),
                    "note": "",
                }
            )
    return rows


def build() -> dict:
    files = sorted(
        str(path.relative_to(ROOT)) for pattern in CORPUS_PATTERNS for path in sorted(ROOT.glob(pattern))
    )
    rows: list[dict] = []
    for relative in files:
        rows.extend(scan_markdown(ROOT / relative, relative))
    rows.extend(scan_table_export(ROOT / TABLE_CSV, TABLE_CSV))

    for index, row in enumerate(rows, start=1):
        row_id = f"V-{index:05d}"
        row["value_id"] = row_id
    ordered = [
        {
            "value_id": row["value_id"],
            "source_kind": row["source_kind"],
            "file": row["file"],
            "line": row["line"],
            "placement": row["placement"],
            "column": row["column"],
            "column_name": row["column_name"],
            "value": row["value"],
            "unit": row["unit"],
            "meaning": row["meaning"],
            "meaning_source": row["meaning_source"],
            "text": row["text"],
            "note": row["note"],
        }
        for row in rows
    ]

    manifest = json.loads((ROOT / MANIFEST).read_text(encoding="utf-8"))
    by_file = Counter(row["file"] for row in ordered)
    by_placement = Counter(row["placement"] for row in ordered)
    by_meaning = Counter(row["meaning"] for row in ordered)
    top = sorted(by_file.items(), key=lambda item: (-item[1], item[0]))[:10]

    return {
        "schema_version": SCHEMA_VERSION,
        "corpus_version": manifest.get("corpus_version", ""),
        "sources": {
            "corpus": files,
            "table_export": TABLE_CSV,
        },
        "totals": {
            "values": len(ordered),
            "table": by_placement.get("table", 0),
            "prose": by_placement.get("prose", 0),
            "code": by_placement.get("code", 0),
            "files": len(by_file),
            "corpus_files": len(files),
            "indexed_documents": manifest.get("document_count", 0),
            "with_note": sum(1 for row in ordered if row["note"]),        },
        "by_meaning": dict(sorted(by_meaning.items())),
        "top_files": [{"file": name, "values": count} for name, count in top],
        "meanings": dict(MEANINGS),
        "fields": FIELDS,
        "rows": ordered,
    }


FIELDS = [
    {"name": "value_id", "type": "string", "description": "Stable identifier of the row within this inventory (V-00001)."},
    {"name": "source_kind", "type": "string", "description": "'corpus document' for a Markdown corpus file, 'table export' for dist/tables.csv."},
    {"name": "file", "type": "string", "description": "Repository-relative path of the file the value sits in."},
    {"name": "line", "type": "integer", "description": "1-based physical line in that file."},
    {"name": "placement", "type": "string", "description": "'table' (a table cell), 'prose' (a sentence or list item) or 'code' (a fenced code block)."},
    {"name": "column", "type": "integer|null", "description": "1-based table column, or null outside a table."},
    {"name": "column_name", "type": "string", "description": "Printed column header, or the CSV field name, of the cell."},
    {"name": "value", "type": "string", "description": "The number exactly as printed, including sign, separators and a range dash."},
    {"name": "unit", "type": "string", "description": "The unit exactly as printed beside the value; empty when the text prints none."},
    {"name": "meaning", "type": "string", "description": "One word from the 'meanings' vocabulary: what the value represents."},
    {"name": "meaning_source", "type": "string", "description": "How the word was assigned: 'unit', 'column', 'context', 'shape' or 'default'."},
    {"name": "text", "type": "string", "description": "Excerpt of the source around the value, for a human spot check."},
    {"name": "note", "type": "string", "description": "Ambiguity or qualifier printed with the value; empty when there is none."},
]


def render_json(inventory: dict) -> str:
    """Serialise the inventory with one row per line, so a value is one record."""

    head = {key: value for key, value in inventory.items() if key != "rows"}
    text = json.dumps(head, indent=1, ensure_ascii=False)
    body = ",\n".join(json.dumps(row, ensure_ascii=False) for row in inventory["rows"])
    return text[:-2] + ',\n "rows": [\n' + body + "\n ]\n}\n"


def render_markdown(inventory: dict) -> str:
    totals = inventory["totals"]
    rows = inventory["rows"]
    documents = [name for name in inventory["sources"]["corpus"]]
    per_file = Counter(row["file"] for row in rows)
    per_placement: dict[str, Counter] = {}
    for row in rows:
        per_placement.setdefault(row["file"], Counter())[row["placement"]] += 1
    lines: list[str] = []
    add = lines.append
    add("# Numeric value inventory")
    add("")
    add(
        "A census of every numeric value printed in the corpus and in the exported tables. "
        "It records where each value sits, how it is printed and what it represents. "
        "It corrects nothing, normalises nothing and rounds nothing."
    )
    add("")
    add(f"Corpus release: `{inventory['corpus_version']}`. Schema version: `{inventory['schema_version']}`.")
    add("")
    add("## Headline")
    add("")
    add(f"- **{totals['values']} values** in {totals['files']} files.")
    add(f"- **{totals['table']} in tables**, **{totals['prose']} in prose**, **{totals['code']} in fenced code blocks**.")
    add(
        f"- {totals['indexed_documents']} indexed corpus documents, the bibliography register "
        f"({totals['corpus_files']} Markdown files under `corpus/`) and the export `{TABLE_CSV}`."
    )
    add(f"- {totals['with_note']} values carry a note: an approximation, a range, a separator that can be read two ways or a derived marker.")
    add("")
    add("## Ten files with the most values")
    add("")
    add("| Rank | File | Values | Table | Prose | Code |")
    add("|---:|---|---:|---:|---:|---:|")
    for rank, entry in enumerate(inventory["top_files"], start=1):
        counts = per_placement.get(entry["file"], Counter())
        add(
            f"| {rank} | `{entry['file']}` | {entry['values']} | "
            f"{counts.get('table', 0)} | {counts.get('prose', 0)} | {counts.get('code', 0)} |"
        )
    add("")
    add("## Values by meaning")
    add("")
    add("| Meaning | Values | What it covers |")
    add("|---|---:|---|")
    for meaning, description in inventory["meanings"].items():
        count = inventory["by_meaning"].get(meaning, 0)
        add(f"| {meaning} | {count} | {description} |")
    add("")
    add("## Per document")
    add("")
    add("| File | Values | Table | Prose | Code |")
    add("|---|---:|---:|---:|---:|")
    for name in documents:
        counts = per_placement.get(name, Counter())
        add(
            f"| `{name}` | {per_file.get(name, 0)} | {counts.get('table', 0)} | "
            f"{counts.get('prose', 0)} | {counts.get('code', 0)} |"
        )
    add(f"| `{TABLE_CSV}` | {per_file.get(TABLE_CSV, 0)} | {per_file.get(TABLE_CSV, 0)} | 0 | 0 |")
    add(f"| **Total** | **{totals['values']}** | **{totals['table']}** | **{totals['prose']}** | **{totals['code']}** |")
    add("")

    table_rows = [row for row in rows if row["source_kind"] == "table export"]
    section = Counter()
    for row in table_rows:
        section[row["column_name"]] += 1
    add("## Exported table values by source column")
    add("")
    add("| Export column | Values |")
    add("|---|---:|")
    for name, count in sorted(section.items(), key=lambda item: (-item[1], item[0])):
        add(f"| `{name}` | {count} |")
    add("")
    add(
        "`dist/tables.json` carries the same observations as `dist/tables.csv` in a nested form, so it is not "
        "scanned a second time: counting both would count every exported value twice."
    )
    add("")

    add("## Ambiguous or qualified values")
    add("")
    add("A value is never adjusted here. Where the printed form can be read in more than one way, the value is "
        "reproduced as printed and the row carries a note. The table counts the note types.")
    add("")
    kinds: Counter = Counter()
    for row in rows:
        if not row["note"]:
            continue
        for piece in row["note"].split("; "):
            kind = re.sub(r"\s+", " ", re.sub(r"\(.*\)", "", piece)).strip()
            kinds[kind] += 1
    add("| Note | Values |")
    add("|---|---:|")
    for kind, count in sorted(kinds.items(), key=lambda item: (-item[1], item[0])):
        add(f"| {kind} | {count} |")
    add("")
    examples = [row for row in rows if row["note"]]
    if examples:
        add("Examples, one per note type:")
        add("")
        add("| File:line | Value | Unit | Note | Context |")
        add("|---|---|---|---|---|")
        seen: set[str] = set()
        for row in examples:
            kind = re.sub(r"\s+", " ", re.sub(r"\(.*\)", "", row["note"].split("; ")[0])).strip()
            if kind in seen:
                continue
            seen.add(kind)
            context = row["text"].replace("|", "/")
            add(
                f"| `{row['file']}:{row['line']}` | `{row['value']}` | {row['unit'] or '-'} | "
                f"{row['note']} | {context[:110]} |"
            )
    add("")

    add("## Method")
    add("")
    add(
        "`tools/inventory_numbers.py` reads every Markdown file under `corpus/` and `dist/tables.csv`, and writes "
        "this report and `reports/numbers-inventory.json`. A value is a run of digits, optionally signed, with `,` "
        "or `.` separators; a range such as `80\u201390` is one value because it is printed as one. Every value keeps "
        "the printed unit and an excerpt of its line. The one-word meaning is assigned by rule, in this order: the "
        "printed unit; the column header; the shape of a four-digit year; the words `Category`, `Scope` or `ESRS` "
        "near the number; otherwise `count`. A per-cent value is a `share` when its column header says so or when "
        "`of` follows it, and a `percentage` otherwise. `meaning_source` records which rule fired, so a reader can "
        "tell a unit-based label from a guess. A quantity written in words (`three-quarters`, `double`, `half`) "
        "has no digits and is therefore not in the inventory; neither is a number in the YAML frontmatter."
    )
    add("")
    add(
        "Numbers that are references rather than quantities are blanked before extraction, and are therefore not "
        "counted: citation keys and locators (`[DT-AR-2025, p. 135]`, `\u00a75.4`, `pp. 63-65`, `Table 5.4`, "
        "`Figure 2`, `E1-6`, `ISO 14064-1`, `footnote 23`, `2022/2464`), citation keys written in a table cell "
        "(`CSRD-2026-470`), link targets and URLs, inline code (a "
        "citation is usually written in backticks in a corpus document), HTML tags, YAML frontmatter (metadata, not "
        "a claim) and ordered-list markers. In the export, only the observation fields are read: `value`, `reported_scope3`, "
        "`scope2_location_reported`, the five `*_tco2e` and `scope3_share_pct` columns, and `year`. The metadata "
        "columns - `table_id`, `section`, `row_type`, `row_number`, `item`, `perimeter`, `method`, `source`, "
        "`page`, `status`, `source_year`, `source_title`, `source_url`, `locator`, `note`, `cells_json` - are "
        "labels, locators or bibliographic data, not observations. Because of these exclusions the inventory counts "
        "values, not every digit: a page number is not a quantitative claim."
    )
    add("")
    add("Reproduce with:")
    add("")
    add("```bash")
    add("python3 tools/inventory_numbers.py")
    add("python3 tools/inventory_numbers.py --check")
    add("```")
    add("")
    add("`--check` compares both reports with what a build would write and exits non-zero if they are stale.")
    add("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the reports with a fresh build")
    args = parser.parse_args()

    inventory = build()
    outputs = {
        JSON_OUT: render_json(inventory),
        MD_OUT: render_markdown(inventory),
    }
    json.loads(outputs[JSON_OUT])  # the report must parse as JSON
    if args.check:
        stale = [
            name
            for name, text in outputs.items()
            if not (ROOT / name).exists() or (ROOT / name).read_text(encoding="utf-8") != text
        ]
        if stale:
            print("stale report: " + ", ".join(stale), file=sys.stderr)
            return 1
        print(f"{len(outputs)} reports are up to date")
        return 0

    (ROOT / "reports").mkdir(exist_ok=True)
    for name, text in outputs.items():
        (ROOT / name).write_text(text, encoding="utf-8")
        print(f"wrote {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
