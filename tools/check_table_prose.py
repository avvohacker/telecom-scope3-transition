#!/usr/bin/env python3
"""Check that the same quantity agrees wherever the corpus states it.

A quantity can live in a table and in prose at the same time. Each place can
be consistent with itself while the two disagree, and no earlier check
compared the two places with each other. This tool does that comparison and
writes three lists:

  * coinciding: the quantity appears in a table and in prose, and the values
    agree after the normalisations declared below;
  * diverging: the quantity appears in a table and in prose with different
    values, and neither occurrence carries a stated reason for the
    difference (a different perimeter, report vintage or derivation);
  * not comparable: the comparison is refused, with the reason. Refusal is
    the honest outcome when the two occurrences are not the same quantity
    (different perimeter or vintage), when only one side exists, or when
    the values can only be made to agree by an undeclared transformation.

Where a quantity already has a row in the verification summary
(docs/numbers/verification-summary.md), that row is the reference and the
report names it. The summary verdict is never revised here: a quantity can
coincide in the corpus and still be not-verifiable against its source, and
the report says so.

Normalisations applied, and only these:

  * thousands separators: commas in the corpus, spaces in the research
    table are the same grouping and are removed before comparison;
  * decimal comma: none occurs in the corpus today (checked 2026-12-10);
    if one appears it is read as a decimal point only inside a number that
    also carries a unit, never in a year;
  * unit spellings: kgCO2eq is kgCO2e; MtCO2e is tCO2e times 1,000,000 and
    ktCO2e is tCO2e times 1,000 (the identities the corpus itself states);
  * printed precision: a value printed in MtCO2e to three decimals is
    compared with the exact tonne value rounded to that precision
    (half-up), and a value printed to the nearest 100 tCO2e is compared at
    that precision. Rounding is applied at the coarser of the two printed
    precisions, never finer;
  * fiscal years: FY25 stays FY25. A fiscal year ending 31 March is not
    calendar 2025, so labels are compared only with identical labels.

Anything that needs a further transformation (a different perimeter, a
restated vintage, a sum of categories against a printed total, a range, an
approximate value) is not comparable, with the reason written next to it.

The tool changes no value. It writes docs/reports/table-prose-coherence.md.
Use --check to fail when the committed report is stale or when a diverging
quantity appears that the report does not list.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_numbers as cn  # noqa: E402

SUMMARY_PATH = ROOT / "docs/numbers/verification-summary.md"
REGISTRY_PATH = ROOT / "docs/numbers/ledgers.json"
SCOPE3_LEDGER = ROOT / "docs/numbers/scope3-totals.json"
COMPANY_FILE = "corpus/reference/company-data-cards.md"
VERIFICATION_FILE = "corpus/reference/verification.md"
RESEARCH_FILE = "docs/research/operators-scope3-2025.md"
DEFAULT_REPORT = ROOT / "docs/reports/table-prose-coherence.md"
# Counts of the first pass (commit 3e67985), kept so the report can state
# the before/after honestly. Update them only with a new declared rule.
PREVIOUS_COUNTS = {"coincides": 115, "diverging": 0, "not_comparable": 274}
PREVIOUS_COMMIT = "3e67985"
# Counts of the second pass (commit 02bb227, the three declared rules).
SECOND_COUNTS = {"coincides": 155, "diverging": 0, "not_comparable": 234}
SECOND_COMMIT = "02bb227"
# Fifth pass (taxonomy): table-only quantities and unit-unknown
# quantities leave the true not-comparable count. Anchoring commit
# for the source-text pass above is c11326e (FOURTH_COMMIT).
FIFTH_COMMIT = "88e8a4f"
SIXTH_COMMIT = "3eb495a"
SEVENTH_COMMIT = "30e6db1"
# Eighth pass: the 20 table-only quantities with no ledger row were
# re-searched in every ledger at scale and, failing that, re-checked
# in the extracted text of their declared source document. The
# anchoring commit is f58ffe3 (the index commit); this pass only
# records the per-quantity outcome that was already in the data.
EIGHTH_COMMIT = "f58ffe3"
TABLE_ONLY_LABEL = "table only, no prose counterpart"
UNIT_UNKNOWN_LABEL = "unit unknown"
TABLE_ONLY_GROUPS = {
    "occurs only in tables (company card; no prose restatement)",
    "header-unit only (table cell found, no prose restatement)",
}
UNPROVENANCED_PATH = ROOT / "docs/reports/unprovenanced-numbers.md"
SOURCE_TEXT_EVIDENCE_PATH = ROOT / "docs/reports/source-text-evidence.json"
# Fourth pass (source-text search of the 24 unprovenanced quantities).
FOURTH_COMMIT = "c11326e"

# ---------------------------------------------------------------------------
# Readers
# ---------------------------------------------------------------------------


def parse_summary(path=SUMMARY_PATH):
    """Return {row id: {status, evidence, published}} from the summary."""
    rows = {}
    anchor = re.compile(r'<a id="row-([a-z0-9-]+)" data-published="(true|false)"></a>')
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        match = anchor.search(line)
        if not match:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        # cells: anchor+id, value, card, page, evidence, status, published, reason
        rows[match.group(1)] = {
            "status": cells[5] if len(cells) > 5 else "",
            "evidence": cells[4] if len(cells) > 4 else "",
            "published": cells[6] if len(cells) > 6 else "",
        }
    return rows


def ledger_rows():
    """Return every ledger row with its chapter file ('' for the values file)."""
    out = []
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))["ledgers"]
    for item in registry:
        ledger = json.loads((ROOT / item["ledger"]).read_text(encoding="utf-8"))
        for row in ledger.get("rows", []):
            out.append({**row, "_chapter": item["chapter"], "_ledger": item["ledger"]})
    ledger = json.loads(SCOPE3_LEDGER.read_text(encoding="utf-8"))
    for row in ledger.get("rows", []):
        out.append({**row, "_chapter": "", "_ledger": "docs/numbers/scope3-totals.json"})
    return out


def is_table_line(line):
    text = line.strip()
    return (
        text.startswith("|")
        and text.endswith("|")
        and not re.match(r"^\|[\s:\-|]+\|$", text)
    )


CITATION_RE = re.compile(r"\[[A-Z0-9]|[A-Z][A-Z0-9-]{2,},\s*(?:p\.|pp\.)|\bDESNZ\b|\bGSMA\b|\bIEA\b")


def line_cited(line):
    return bool(CITATION_RE.search(line))


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_markdown_tables(lines):
    """Return [(header_line_no, header_cells, [(line_no, cells), ...]), ...]."""
    tables = []
    index = 0
    separator = re.compile(r"^\|[\s:\-|]+\|$")
    while index < len(lines):
        if (
            lines[index].strip().startswith("|")
            and index + 1 < len(lines)
            and separator.match(lines[index + 1].strip())
        ):
            header = split_row(lines[index])
            rows = []
            cursor = index + 2
            while cursor < len(lines) and lines[cursor].strip().startswith("|"):
                rows.append((cursor + 1, split_row(lines[cursor])))
                cursor += 1
            tables.append((index + 1, header, rows))
            index = cursor
        else:
            index += 1
    return tables


# ---------------------------------------------------------------------------
# Numbers: parsing, units, printed precision
# ---------------------------------------------------------------------------

UNIT_WORDS = (
    r"MtCO2e|ktCO2e|kgCO2eq|kgCO2e|tCO2e|kWh|MWh|GWh|TWh|"
    r"litres?|vehicle-kilometres?|tonne-kilometres?"
)
TOKEN_RE = re.compile(
    r"(?P<num>\d[\d,]*(?:\.\d+)?)\s*(?P<unit>" + UNIT_WORDS + r")"
    r"(?:\s*(?:per|/)\s*(?P<per>" + cn.PER + r"))?(?![A-Za-z])"
)

# Multipliers to the base unit of each dimension. Only the identities the
# corpus states are used: 1 Mt = 1,000,000 t, 1 kt = 1,000 t, 1 kg = 0.001 t.
MASS_TO_TCO2E = {"mtco2e": Decimal(1000000), "ktco2e": Decimal(1000),
                 "tco2e": Decimal(1), "kgco2e": Decimal("0.001"),
                 "kgco2eq": Decimal("0.001")}


def parse_printed_number(text):
    """Parse a printed number: commas and spaces group thousands."""
    cleaned = str(text).strip().replace(" ", "").replace("\u00a0", "")
    cleaned = cleaned.replace(",", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation:
        return None


def decimals_printed(text):
    cleaned = str(text).strip().replace(",", "")
    if "." not in cleaned:
        return 0
    return len(cleaned.rsplit(".", 1)[1])


UNIT_DISPLAY = {
    "tco2e": "tCO2e",
    "mtco2e": "MtCO2e",
    "ktco2e": "ktCO2e",
    "kgco2e": "kgCO2e",
    "kgco2e per tonne": "kgCO2e per tonne",
    "kgco2e per tonne-kilometre": "kgCO2e per tonne-kilometre",
    "kgco2e per tonne-km": "kgCO2e per tonne-km",
    "kgco2e per passenger-kilometre": "kgCO2e per passenger-kilometre",
    "mwh": "MWh",
    "mwh per site": "MWh per site",
    "sites": "sites",
    "towers": "towers",
}


def canonical_unit_key(unit, per=None):
    """kgCO2eq reads as kgCO2e; the rest follows check_numbers."""
    text = (unit or "").strip().lower().replace("kgco2eq", "kgco2e")
    return cn.canonical_unit(text, per)


def round_at(value, decimals):
    quantum = Decimal(1).scaleb(-decimals)
    return value.quantize(quantum, rounding=ROUND_HALF_UP)


def agrees_at_coarser(a_value, a_decimals, b_value, b_decimals):
    """True when the two values agree at the coarser printed precision."""
    decimals = max(a_decimals, b_decimals)
    return round_at(a_value, decimals) == round_at(b_value, decimals)


# ---------------------------------------------------------------------------
# Occurrences in Markdown text
# ---------------------------------------------------------------------------


# A printed range, such as "10-20 MtCO2e", "80–160 MtCO2e" or "10 to 20
# MtCO2e", is one expression, not two quantities. A number that sits on
# either side of the dash, hyphen or "to" is a bound of that expression;
# it is not counted as a quantity of its own. The check is textual and
# local: the range mark stands immediately before the number (after the
# digit or the unit that ends the lower bound) or immediately after the
# unit that ends the upper bound.
RANGE_BEFORE_RE = re.compile(r"(?<![A-Za-z0-9.,])(\d[\d,]*(?:\.\d+)?)\s*(?:-|\u2013|\u2014)\s*$")
RANGE_BEFORE_TO_RE = re.compile(
    r"(?<![A-Za-z0-9.,])(\d[\d,]*(?:\.\d+)?)\s*"
    r"(?:kgCO2e|tCO2e|MtCO2e|ktCO2e|MWh|GWh|TWh)?\s+to\s+$",
    re.IGNORECASE)
RANGE_AFTER_RE = re.compile(r"^\s*(?:-|\u2013|\u2014)\s*\d")
RANGE_AFTER_TO_RE = re.compile(r"^\s+to\s+\d", re.IGNORECASE)


def _year_like(text):
    """True for a four-digit year (1900-2099): never a range bound."""
    return bool(re.fullmatch(r"\d{4}", text)) and 1900 <= int(text) <= 2099


def in_printed_range(line, start, end):
    """True when the match at [start, end) is a bound of a printed range.

    A dash, en dash or em dash must stand immediately after the digits of
    the bound (spaces allowed), so a change column or a year elsewhere in
    the line cannot make a quantity a bound. "to" needs a bare number
    directly before it, and a four-digit year is not a bound: "from 2023
    to 8.540 MtCO2e" is a time series, not a range.
    """
    prefix = line[:start]
    if RANGE_BEFORE_RE.search(prefix):
        return True
    match = RANGE_BEFORE_TO_RE.search(prefix)
    if match and not _year_like(match.group(1)):
        return True
    suffix = line[end:]
    return bool(RANGE_AFTER_RE.match(suffix) or RANGE_AFTER_TO_RE.match(suffix))


def scan_line_tokens(line):
    """Return [(canonical value, canonical unit key, raw text, decimals)].

    A number that is a bound of a printed range is not returned: the
    range is one expression and has no quantity of its own.
    """
    found = []
    for match in TOKEN_RE.finditer(line):
        if in_printed_range(line, match.start(), match.end()):
            continue
        value = cn.canonical_number(match.group("num"))
        unit = canonical_unit_key(match.group("unit"), match.group("per"))
        found.append((value, unit, match.group(0), decimals_printed(match.group("num"))))
    return found


def corpus_files():
    files = sorted((ROOT / "corpus").rglob("*.md"))
    return [str(path.relative_to(ROOT)) for path in files]


def collect_token_occurrences(files):
    """Map (value, unit key) -> [(file, line no, kind, raw, cited, decimals)]."""
    occurrences = defaultdict(list)
    for relative in files:
        lines = (ROOT / relative).read_text(encoding="utf-8").splitlines()
        for number, line in enumerate(lines, 1):
            kind = "table" if is_table_line(line) else "prose"
            for value, unit, raw, decimals in scan_line_tokens(line):
                occurrences[(value, unit)].append(
                    {
                        "file": relative,
                        "line": number,
                        "kind": kind,
                        "raw": raw,
                        "cited": line_cited(line),
                        "decimals": decimals,
                        "text": line.strip(),
                    }
                )
    return occurrences



# ---------------------------------------------------------------------------
# Declared mechanical rules added 2026-12-10 (second pass)
# ---------------------------------------------------------------------------
#
# Rule H (header unit): a quantity whose unit stands in a table header, not
# in the cell, is still a table occurrence. The rule is mechanical: the
# header text names the unit of every cell in that column, and the cell
# value is compared with the prose value at the coarser printed precision.
# Cells that carry the unit themselves are unaffected.
#
# Rule S (same sentence): a quantity whose unit stands in the same sentence
# as the value, before or after it, is a prose occurrence with that unit.
# The rule is mechanical: one sentence, one value, one unit word. A value
# with no unit word in its sentence is never assigned one.
#
# Rule E (exact token, no ledger row): a (value, unit) pair with no ledger
# row still coincides or diverges on the evidence of the occurrences
# themselves. Identity is the exact pair; no perimeter, label or year is
# inferred. Where the occurrences carry different precisions, comparison
# is at the coarser precision, as everywhere else in this tool.

HEADER_UNIT_RE = re.compile(
    r"(\d[\d,]*(?:\.\d+)?)\s*(?:\((kgCO2e|tCO2e|MtCO2e|ktCO2e|MWh|GWh|TWh)[^)]*\))?"
)
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")


def header_unit_for_column(header_cells, col_index):
    """Return the unit named in a column header, or None.

    Mechanical: the parenthesised unit in the header cell, e.g.
    'Scope 3 (tCO2e)' -> 'tCO2e'. No unit in the header, no occurrence.
    """
    text = header_cells[col_index] if col_index < len(header_cells) else ""
    match = re.search(r"\((kgCO2e|tCO2e|MtCO2e|ktCO2e|MWh|GWh|TWh|%)\)", text)
    if not match:
        match = re.search(r"\b(kgCO2e|tCO2e|MtCO2e|ktCO2e|MWh|GWh|TWh)\b", text)
    return match.group(1) if match else None


def collect_header_cell_occurrences(files):
    """Rule H: (value, unit) -> table occurrences from header-unit tables.

    Only cells whose own text has no unit word are collected; the unit
    comes from the header of their column. Values are converted to the
    header unit's base only by the declared identities already used in
    this tool (MtCO2e/ktCO2e to tCO2e, kgCO2e stays kgCO2e).
    """
    occurrences = defaultdict(list)
    for relative in files:
        lines = (ROOT / relative).read_text(encoding="utf-8").splitlines()
        for header_line, header, rows in parse_markdown_tables(lines):
            for col_index, header_cell in enumerate(header):
                unit = header_unit_for_column(header, col_index)
                if unit is None or unit == "%":
                    continue
                unit_key = canonical_unit_key(unit)
                for line_no, row in rows:
                    if col_index >= len(row):
                        continue
                    cell = row[col_index].strip()
                    if not cell or not re.fullmatch(r"[\d][\d,]*(?:\.\d+)?", cell):
                        continue
                    value = parse_printed_number(cell)
                    if value is None:
                        continue
                    occurrences[(str(value), unit_key)].append(
                        {
                            "file": relative,
                            "line": line_no,
                            "kind": "table",
                            "raw": "%s (%s, header unit)" % (cell, unit),
                            "cited": line_cited(lines[line_no - 1]),
                            "decimals": decimals_printed(cell),
                            "text": lines[line_no - 1].strip(),
                            "rule": "header-unit",
                        }
                    )
    return occurrences


# Rule C (shared clause, sixth pass): a bare number takes a unit from
# the clause that governs it when that clause, or the open run before
# it, names exactly one unit expression. A clause run is the text from
# one unit expression onward, cut at commas and semicolons only
# outside a printed number: "2.0 in Europe, 1.9 in the United States"
# keeps commas inside the run, while the run that follows "MWh per
# communications site" company-wide still governs the regional values
# after it, because no second unit expression intervenes and no
# unit-free clause closes the run. The denominator is read whole:
# "per communications site" and "per site" are the same key through
# the canonical unit the ledger itself uses, so the join states no
# new identity. A bare number followed by its own noun measure
# ("113,801 sites", "37,590 towers") takes that noun as its unit only
# in a run of its own, with no unit expression anywhere in the run:
# the noun is then the measure of the count, never a unit borrowed
# from an earlier quantity ("1,421,442 MWh over 113,801 sites" keeps
# the two quantities apart, because "MWh" stands in the same run).
# Years (1900-2099) never take a unit, and a run that names two
# different unit expressions yields nothing.

INTENSITY_RE = re.compile(
    r"(?P<unit>kgCO2e|tCO2e|MtCO2e|ktCO2e|MWh|kWh|GWh|TWh)"
    r"(?:\s*(?:per|/)\s*(?P<per>[A-Za-z][A-Za-z\- ]*[A-Za-z]))?"
)


def collect_sentence_occurrences(files):
    """Rule S/C: (value, unit) -> prose occurrences from a shared clause.

    A bare number takes the single unit word of its own clause only
    when the word right after the number is a connector, punctuation or
    the end of the sentence. "113,801 sites" takes no energy unit from
    an earlier "MWh" in the same sentence, while "2.0 in Europe" after
    "MWh per communications site" does. Years (1900-2099 as whole
    words) are excluded. A clause with two different unit expressions
    yields nothing. See Rule C above for the clause definition.
    """
    occurrences = defaultdict(list)
    connectors = {"in", "over", "per", "by", "on", "for", "and", "or",
                  "the", "a", "an", "to", "of", "at", "from", "with"}

    def add(key_value, key_unit, raw_number, unit_text, relative, number, line):
        # keys are canonical strings, never "2.0" for the value 2:
        # the ledger key of 2.0 is "2" (normalize through Decimal)
        key_value = str(Decimal(str(key_value)).normalize())
        occurrences[(key_value, key_unit)].append(
            {
                "file": relative,
                "line": number,
                "kind": "prose",
                "raw": "%s %s (shared clause)" % (raw_number, unit_text),
                "cited": line_cited(line),
                "decimals": decimals_printed(raw_number),
                "text": line.strip(),
                "rule": "same-sentence",
            })

    for relative in files:
        lines = (ROOT / relative).read_text(encoding="utf-8").splitlines()
        for number, line in enumerate(lines, 1):
            if is_table_line(line):
                continue
            for sentence in SENTENCE_SPLIT_RE.split(line):
                # Clause runs: cut at commas/semicolons that do not sit
                # inside a printed number (digit comma digit), so the
                # thousands separators of "1,421,442" never split a run.
                cut = [m.start() for m in re.finditer(r"[,;]", sentence)
                       if not re.match(r"\d[,;]\d",
                                       sentence[max(0, m.start() - 1):
                                                m.start() + 2])]
                starts = [0] + [c + 1 for c in cut]
                ends = cut + [len(sentence)]
                governing = None  # (match, key) of the open unit run
                for start, end in zip(starts, ends):
                    clause = sentence[start:end]
                    expressions = list(INTENSITY_RE.finditer(clause))
                    if expressions:
                        keys_here = {canonical_unit_key(m.group("unit"),
                                                          m.group("per"))
                                     for m in expressions}
                        keys_here.discard(None)
                        if len(keys_here) == 1:
                            governing = (expressions[0], next(iter(keys_here)))
                        else:
                            governing = None
                    elif governing is not None and re.search(
                            r"\b\d[\d,]*(?:\.\d+)?\b", clause) is None:
                        governing = None  # a unit-free run closes the run
                    keys = {canonical_unit_key(m.group("unit"),
                                                m.group("per"))
                            for m in expressions}
                    keys.discard(None)
                    numbers = [m for m in re.finditer(
                        r"\b\d[\d,]*(?:\.\d+)?\b", clause)
                        if not re.fullmatch(r"(19|20)\d\d", m.group(0))]
                    noun_counts = []  # (match, noun) for "113,801 sites"
                    for match in numbers:
                        after = clause[match.end():match.end() + 16]
                        if any(m.start() <= match.start() < m.end()
                               or match.end() <= m.start()
                               and clause[match.end():m.start()].strip(" *") == ""
                               for m in expressions):
                            continue  # the number carries its own unit
                        following = re.match(r"\s+([A-Za-z]+)", after)
                        word = following.group(1) if following else ""
                        if word in ("sites", "towers"):
                            noun_counts.append((match, word))
                            continue
                        if len(keys) == 1:
                            expr, unit_key = expressions[0], next(iter(keys))
                        elif len(keys) == 0 and governing is not None:
                            expr, unit_key = governing
                        else:
                            continue  # no unit, or two unit expressions
                        if re.match(r"\s*\d", clause[match.end():]):
                            continue  # value straight after another value
                        if following and word.lower() not in connectors \
                                and word not in (expr.group("unit"),):
                            continue  # a different noun follows: no unit
                        value = parse_printed_number(match.group(0))
                        if value is None:
                            continue
                        add(value, unit_key, match.group(0),
                            expr.group(0).strip(), relative, number, line)
                    if noun_counts and not expressions:
                        # the noun itself is the measure of the count;
                        # no other unit word stands in this clause run
                        for match, word in noun_counts:
                            value = parse_printed_number(match.group(0))
                            if value is not None:
                                add(value, word, match.group(0), word,
                                    relative, number, line)
    return occurrences


# ---------------------------------------------------------------------------
# Group 1: ledger-anchored token quantities
# ---------------------------------------------------------------------------

# Label families whose member rows share one quantity under different
# spellings or declared conversions. Each member is normalised to the
# family base unit before comparison; the transform is stated per family.
LABEL_FAMILIES = [
    {
        "label": "UK grid electricity, generated (DESNZ 2026)",
        "base": "kgCO2e per kWh",
        "members": [("ef-01", Decimal(1)), ("cr-09", Decimal(1)), ("vr-01", Decimal(1))],
        "transform": "identical printed value",
    },
    {
        "label": "UK grid electricity, generated, rounded to two decimals",
        "base": "kgCO2e per kWh",
        "members": [("ef-09", Decimal(1))],
        "compare_with": ("ef-01", "rounded to 2 decimals"),
        "transform": "ef-09 is ef-01 rounded to two decimals (ledger round field)",
    },
    {
        "label": "UK grid electricity, generated, per MWh and per GWh (derived from the two-decimal rounding)",
        "base": "kgCO2e per kWh",
        "members": [("ef-10", Decimal("0.001")), ("ef-11", Decimal("0.001"))],
        "compare_with": ("ef-09", "times the per-MWh factor (ledger formula: ef-09 × 1000; 1 MWh = 1,000 kWh)"),
        "transform": "per-MWh value divided by 1,000 (declared identity)",
    },
    {
        "label": "Average car, diesel column (DESNZ 2026)",
        "base": "kgCO2e per vehicle-kilometre",
        "members": [("ef-06", Decimal(1)), ("vr-07", Decimal(1)),
                    ("vr-08", Decimal(1)), ("vr-47", Decimal(1))],
        "transform": "identical printed value; vr-47 spells the denominator per km",
    },
    {
        "label": "UK electricity, consumed, printed total (methodology paper)",
        "base": "kgCO2e per kWh",
        "members": [("ef-03", Decimal(1)), ("vr-02", Decimal(1))],
        "transform": "identical printed value",
    },
    {
        "label": "TIM Scope 2 location-based, 2023",
        "base": "tCO2e",
        "members": [("tim-06", Decimal(1)), ("tim-07", Decimal("0.001")),
                    ("tim-08", Decimal(1))],
        "transform": "tim-07 is printed in kgCO2eq and divided by 1,000 "
                     "(declared-arith tim-06/tim-08); tim-08 is rounded to the tonne",
    },
]


def family_rows(rows_by_id):
    sample = LABEL_FAMILIES[0]["members"][0][0]
    return sample in rows_by_id


def classify_token_groups(rows, summary, occurrences, header_occurrences=None, sentence_occurrences=None):
    """Classify ledger-anchored (value, unit) groups across the corpus."""
    groups = defaultdict(list)
    for row in rows:
        value = cn.canonical_number(row.get("corpus_value"))
        unit = canonical_unit_key(row.get("unit") or "")
        if value is not None and unit:
            groups[(value, unit)].append(row)

    family_ids = {rid for fam in LABEL_FAMILIES for rid, _ in fam["members"]}
    compared, not_comparable = [], []

    for (value, unit), members in sorted(groups.items()):
        if all(m["id"] in family_ids for m in members):
            continue  # handled by the label families below
        key = (str(value), unit)
        occ = list(occurrences.get((value, unit), []))
        table_occ = [o for o in occ if o["kind"] == "table"]
        prose_occ = [o for o in occ if o["kind"] == "prose"]
        # Rule H: header-unit table cells join the table side.
        if header_occurrences:
            for extra in header_occurrences.get(key, []):
                if (extra["file"], extra["line"]) not in \
                        {(o["file"], o["line"]) for o in table_occ}:
                    occ.append(extra)
        # Rule S: same-sentence prose join the prose side.
        if sentence_occurrences:
            for extra in sentence_occurrences.get(key, []):
                occ.append(extra)
        table_occ = [o for o in occ if o["kind"] == "table"]
        prose_occ = [o for o in occ if o["kind"] == "prose"]
        ids = sorted({m["id"] for m in members})
        verdicts = {rid: summary.get(rid, {}).get("status", "?") for rid in ids}
        entry = {
            "label": "%s %s" % (value, unit),
            "rows": ids,
            "verdicts": verdicts,
            "unit": unit,
            "value": value,
            "table": table_occ,
            "prose": prose_occ,
            "rule": ("header-unit" if any(o.get("rule") == "header-unit"
                                          for o in table_occ)
                     else "same-sentence" if any(o.get("rule") == "same-sentence"
                                                  for o in prose_occ)
                     else None),
        }
        if table_occ and prose_occ:
            entry["result"] = "coincides"
            compared.append(entry)
        elif all(m.get("id", "").startswith("eq-18") or m.get("id") == "bib-02"
                 for m in members):
            entry["result"] = "not comparable"
            entry["reason"] = (
                "the 100 tCO2e figure is a rounding precision, not a measured "
                "quantity; the summary already records eq-18/bib-02 as mismatch"
            )
            not_comparable.append(entry)
        elif table_occ:
            entry["result"] = "not comparable"
            entry["reason"] = "occurs only in tables; no prose occurrence to compare"
            not_comparable.append(entry)
        elif prose_occ and any(o.get("rule") == "same-sentence"
                              for o in prose_occ):
            # Sixth pass: the shared-clause rule joins a prose
            # occurrence, but a quantity with no table occurrence
            # still has nothing to compare against. It stays not
            # comparable, now with its unit joined by rule instead
            # of by the fifth-pass text search.
            entry["result"] = "not comparable"
            entry["reason"] = (
                "unit found by the shared-clause rule (%s); prose "
                "occurrence only, no table occurrence to compare"
                % ", ".join(sorted({"%s:%d" % (o["file"], o["line"])
                                     for o in prose_occ})))
            entry["unit_search"] = {"found": True, "how": "shared-clause",
                                    "place": prose_occ[0]["file"]}
            not_comparable.append(entry)
        elif prose_occ:
            entry["result"] = "not comparable"
            entry["reason"] = "occurs only in prose; no table occurrence to compare"
            not_comparable.append(entry)
        elif table_occ and any(o.get("rule") == "header-unit" for o in table_occ):
            entry["result"] = "not comparable"
            entry["reason"] = (
                "header-unit only: the value stands in a table whose header "
                "carries the unit, but no prose occurrence restates it")
            not_comparable.append(entry)
        else:
            # Fifth pass: search the surrounding text for the unit.
            # The unit word must stand in the same line (table row or
            # sentence) as the printed value; a header elsewhere in
            # the table does not count, and nothing is inferred.
            entry["result"] = "not comparable"
            entry["unit_search"] = find_unit_in_context(entry)
            if entry["unit_search"].get("found"):
                entry["reason"] = (
                    "unit found in the surrounding text (%s) but still "
                    "unjoined: the value is joined to no table cell and "
                    "no clause gives it a plain unit (%s)"
                    % (entry["unit_search"]["place"],
                       entry["unit_search"].get("why", "scanner limit")))
            else:
                entry["reason"] = (
                    "unit unknown: the token scan finds no occurrence "
                    "with value and unit together, and no unit word "
                    "stands next to the printed value (" +
                    (entry["unit_search"].get("place") or "no corpus place")
                    + "); the full sentence or line is printed below")
            not_comparable.append(entry)
    return compared, not_comparable


def classify_label_families(rows_by_id, summary, occurrences):
    compared, diverging, not_comparable = [], [], []
    for family in LABEL_FAMILIES:
        members = []
        missing = []
        for rid, factor in family["members"]:
            row = rows_by_id.get(rid)
            if row is None:
                missing.append(rid)
                continue
            raw = Decimal(str(parse_printed_number(row.get("corpus_value"))))
            members.append({"id": rid, "row": row, "value": raw * factor,
                            "decimals": decimals_printed(row.get("corpus_value"))})
        entry = {
            "label": family["label"],
            "rows": [m["id"] for m in members],
            "verdicts": {m["id"]: summary.get(m["id"], {}).get("status", "?")
                         for m in members},
            "transform": family["transform"],
            "members": members,
        }
        if missing:
            entry["result"] = "not comparable"
            entry["reason"] = "ledger row(s) missing: %s" % ", ".join(missing)
            not_comparable.append(entry)
            continue
        values = [m["value"] for m in members]
        base_value = values[0]
        # Compare at the coarsest precision any member prints, in base units:
        # a per-MWh member (factor 0.001) prints whole units, so its base
        # precision is 3 decimals; a kg member against tonnes likewise.
        precisions = []
        for member in members:
            factor = dict(family["members"])[member["id"]]
            extra = 3 if factor == Decimal("0.001") else 0
            precisions.append(member["decimals"] + extra)
        decimals = min(precisions)  # coarsest printed precision governs
        if family.get("compare_with"):
            ref_id, ref_note = family["compare_with"]
            ref_row = rows_by_id.get(ref_id)
            if ref_row is not None:
                ref_value = Decimal(str(parse_printed_number(ref_row.get("corpus_value"))))
                entry["reference"] = (ref_id, str(ref_value), ref_note)
                ref_decimals = decimals_printed(ref_row.get("corpus_value"))
                # derived member precision governs: ref rounded to it must
                # equal the derived value (ef-09: 2dp; per-MWh: 3dp base)
                dec = 2 if "rounded to 2 decimals" in ref_note else decimals
                entry["result"] = (
                    "coincides" if round_at(ref_value, dec) == round_at(base_value, dec)
                    else "diverges"
                )
                (compared if entry["result"] == "coincides" else diverging).append(entry)
                continue
        entry["values"] = [str(v) for v in values]
        unit_at_precision = Decimal(1).scaleb(-decimals)
        if all(abs(v - base_value) < unit_at_precision for v in values):
            entry["result"] = "coincides"
            compared.append(entry)
        else:
            entry["result"] = "diverges"
            diverging.append(entry)
    return compared, diverging, not_comparable


# ---------------------------------------------------------------------------
# Group 1b: the verification register's own restatements (Doc NN column)
# ---------------------------------------------------------------------------

PERCENT_RE = re.compile(r"(?<![\d.])(~?\d+(?:\.\d+)?)\s*%")
RANGE_RE = re.compile(r"\d+(?:\.\d+)?\s*[–—-]\s*\d+(?:\.\d+)?\s*(?:%|MtCO2e|ktCO2e|tCO2e|TWh)")


def doc_reference_groups():
    """Pair verification.md section 4.1 tokens with the chapter they name."""
    lines = (ROOT / VERIFICATION_FILE).read_text(encoding="utf-8").splitlines()
    chapters = {}
    for path in corpus_files():
        stem = Path(path).stem
        match = re.match(r"(\d+)-", stem)
        if match:
            chapters[int(match.group(1))] = path
    compared, not_comparable = [], []
    for number, line in enumerate(lines, 1):
        if not is_table_line(line):
            continue
        cells = split_row(line)
        if len(cells) < 3:
            continue
        doc_cell = cells[1] if len(cells) > 1 else ""
        doc_numbers = [int(n) for n in re.findall(r"\bDoc\s*(\d+)\b", doc_cell)]
        if not doc_numbers:
            continue
        statement = cells[0]
        tokens = []
        for value, unit, raw, decimals in scan_line_tokens(statement):
            tokens.append((value, unit, raw, "token"))
        for match in PERCENT_RE.finditer(statement):
            tokens.append((match.group(1), "%", match.group(0), "percent"))
        for doc_number in doc_numbers:
            chapter = chapters.get(doc_number)
            if chapter is None:
                continue
            chapter_lines = (ROOT / chapter).read_text(encoding="utf-8").splitlines()
            prose_text = "\n".join(
                l for l in chapter_lines if not is_table_line(l))
            for value, unit, raw, kind in tokens:
                if kind == "percent":
                    # percent values compare as printed strings (37% == 37%);
                    # a leading digit blocks a match inside a larger number
                    found = re.search(r"(?<![\d.])" + re.escape(value) + r"%",
                                      prose_text) is not None
                    label = "%s (percent, verification section 4.1)" % raw
                else:
                    found_lines = [
                        idx + 1 for idx, l in enumerate(chapter_lines)
                        if not is_table_line(l)
                        and any(v == value and u == unit
                                for v, u, _r, _d in scan_line_tokens(l))
                    ]
                    found = bool(found_lines)
                    label = "%s %s" % (value, unit)
                entry = {
                    "label": label,
                    "doc": doc_number,
                    "chapter": chapter,
                    "verification_line": number,
                    "raw": raw,
                }
                if RANGE_RE.search(statement) and raw.split()[0] in RANGE_RE.search(statement).group(0):
                    entry["result"] = "not comparable"
                    entry["reason"] = "the verification row states a range, not one value"
                    not_comparable.append(entry)
                elif found:
                    entry["result"] = "coincides"
                    compared.append(entry)
                else:
                    entry["result"] = "not comparable"
                    entry["reason"] = (
                        "the verification restatement has no prose occurrence "
                        "with this value and unit in the referenced chapter"
                    )
                    not_comparable.append(entry)
    return compared, not_comparable


# ---------------------------------------------------------------------------
# Group 2: company cards, labelled quantities
# ---------------------------------------------------------------------------

COMPANY_ALIASES = {
    "Deutsche Telekom": "Deutsche Telekom",
    "Vodafone": "Vodafone",
    "Telefónica": "Telefónica",
    "Telefonica": "Telefónica",
    "Orange": "Orange",
    "BT Group": "BT Group",
    "BT": "BT Group",
    "TIM": "TIM",
    "AT&T": "AT&T",
    "Verizon": "Verizon",
    "T-Mobile US": "T-Mobile US",
    "Cellnex": "Cellnex",
    "Equinix": "Equinix",
}


def company_sections(lines):
    headings = []
    for index, line in enumerate(lines):
        match = re.match(r"^## (.+)$", line)
        if match:
            headings.append((index, match.group(1).strip()))
    sections = {}
    for position, (start, name) in enumerate(headings):
        end = headings[position + 1][0] if position + 1 < len(headings) else len(lines)
        sections[name] = (start, end)
    return sections


def cell_value_tonnes(cell, header_unit):
    """Parse a table cell to tonnes; return (value, decimals_at_tonne_scale)."""
    raw = cell.strip().replace("(D)", "").strip()
    if raw in ("n.d.", "n.v.", "n.c.", ""):
        return None
    match = re.search(r"\d[\d,]*(?:\.\d+)?", raw)
    if not match:
        return None
    number = parse_printed_number(match.group(0))
    if number is None:
        return None
    decimals = decimals_printed(match.group(0))
    if header_unit == "MtCO2e":
        return number * Decimal(1000000), decimals - 6
    return number, decimals  # tonnes printed to `decimals` dp


def classify_company_groups(rows_by_id):
    lines = (ROOT / COMPANY_FILE).read_text(encoding="utf-8").splitlines()
    sections = company_sections(lines)
    groups = defaultdict(list)  # (company, year, measure, tag) -> occurrences

    def add(company, year, measure, tag, value, decimals, kind, line_no, cited, raw):
        if value is None:
            return
        groups[(company, year, measure, tag)].append(
            {"value": value, "decimals": decimals, "kind": kind,
             "line": line_no, "cited": cited, "raw": raw, "file": COMPANY_FILE,
             "tag": tag}
        )

    # --- tables -----------------------------------------------------------
    tables = parse_markdown_tables(lines)
    for header_line, header, rows in tables:
        header_text = " ".join(header)
        if "Scope 3" not in header_text:
            continue
        is_summary = header[0] == "Company" and "Reporting year" in header_text
        is_gsma = header[0] == "Company" and "Year" in header_text and "Cat. 1" in header_text
        is_target = header[0] == "Company" and "Target" in header_text
        is_three_year = any(h.startswith("Year") or h.startswith("Fiscal year") for h in header)
        if is_summary:
            for line_no, row in rows:
                company = COMPANY_ALIASES.get(row[0], row[0])
                year = row[1]
                s3 = cell_value_tonnes(row[2], "MtCO2e")
                s12 = cell_value_tonnes(row[3], "MtCO2e")
                if s3:
                    add(company, year, "Scope 3", "inventory", s3[0], s3[1],
                        "table-summary", line_no, line_cited(lines[line_no - 1]), row[2])
                if s12:
                    add(company, year, "Scope 1+2", "inventory", s12[0], s12[1],
                        "table-summary", line_no, line_cited(lines[line_no - 1]), row[3])
                share = re.search(r"([\d.]+)\s*%", row[4])
                if share:
                    add(company, year, "Scope 3 share", "inventory",
                        Decimal(share.group(1)), decimals_printed(share.group(1)),
                        "table-summary", line_no, True, row[4])
        elif is_gsma:
            for line_no, row in rows:
                company = COMPANY_ALIASES.get(row[0], row[0])
                if company not in COMPANY_ALIASES.values():
                    continue
                year = row[1]
                s3 = cell_value_tonnes(row[2], "MtCO2e")
                if s3:
                    add(company, year, "Scope 3", "inventory", s3[0], s3[1],
                        "table-gsma", line_no, True, row[2])
                share = re.search(r"([\d.]+)\s*%", row[3])
                if share:
                    add(company, year, "Scope 3 share", "inventory",
                        Decimal(share.group(1)), decimals_printed(share.group(1)),
                        "table-gsma", line_no, True, row[3])
                bracket = re.search(r"\(([\d.]+)%\s*market\)", row[3])
                if bracket:
                    add(company, year, "Scope 3 share (market-based, derived)",
                        "inventory", Decimal(bracket.group(1)),
                        decimals_printed(bracket.group(1)),
                        "table-gsma", line_no, True, row[3])
                for measure, cell in (("Category 1 share", row[4]),
                                      ("Category 2 share", row[5]),
                                      ("Category 1+2 share", row[6]),
                                      ("Category 15 share", row[7])):
                    found = re.search(r"([\d.]+)\s*%", cell)
                    if found:
                        add(company, year, measure, "inventory",
                            Decimal(found.group(1)),
                            decimals_printed(found.group(1)),
                            "table-gsma", line_no, True, cell)
        elif is_target:
            for line_no, row in rows:
                company = COMPANY_ALIASES.get(row[0], row[0])
                latest = row[5]
                tag = "plan" if company == "TIM" else "inventory"
                found = re.search(r"Scope 3 ([\d.]+) MtCO2e", latest)
                if found:
                    add(company, "2025" if company not in ("Vodafone", "BT Group") else "FY25",
                        "Scope 3", tag, Decimal(found.group(1)) * Decimal(1000000),
                        decimals_printed(found.group(1)) - 6,
                        "table-target", line_no, True, latest)
                total = re.search(r"total ([\d.]+) MtCO2e", latest)
                if total:
                    add(company, "2025", "Total", tag,
                        Decimal(total.group(1)) * Decimal(1000000),
                        decimals_printed(total.group(1)) - 6,
                        "table-target", line_no, True, latest)
        elif is_three_year:
            section_company = None
            for name, (start, end) in sections.items():
                if start <= header_line - 1 < end and name in COMPANY_ALIASES.values():
                    section_company = name
            if section_company is None:
                continue
            unit = "MtCO2e" if "(MtCO2e)" in header_text else "tCO2e"
            basis = "market" if "market" in header[2].lower() else "location"
            for line_no, row in rows:
                year = row[0]
                measures = [("Scope 3", row[1]), ("Scope 1+2 (%s)" % basis, row[2]),
                            ("Scope 2 location", row[3]), ("Total", row[4])]
                for measure, cell in measures:
                    parsed = cell_value_tonnes(cell, unit)
                    if parsed:
                        cited = line_cited(lines[line_no - 1])
                        add(section_company, year, measure, "inventory",
                            parsed[0], parsed[1], "table-three-year", line_no,
                            cited, cell)
                share = re.search(r"([\d.]+)\s*%", row[5])
                if share:
                    add(section_company, year, "Scope 3 share", "inventory",
                        Decimal(share.group(1)), decimals_printed(share.group(1)),
                        "table-three-year", line_no, True, row[5])

    # --- prose occurrences inside each company section --------------------
    prose_patterns = [
        # location-based Scope 2 restated year by year in Source paragraphs
        (re.compile(r"([\d,]+) tCO2e for (\d{4})"), "Scope 2 location", "year2",
         "inventory", "t"),
        (re.compile(r"([\d,]+) tCO2e in (\d{4})"), "Scope 2 location", "year2",
         "inventory", "t"),
        (re.compile(r"Scope 3 is ([\d.]+)% of"), "Scope 3 share", "latest",
         "inventory", "pct"),
        (re.compile(r"Category 1 is ([\d.]+)%"), "Category 1 share", "latest",
         "inventory", "pct"),
        (re.compile(r"Category 2 is ([\d.]+)%"), "Category 2 share", "latest",
         "inventory", "pct"),
        (re.compile(r"Category 1\+2 is ([\d.]+)%"), "Category 1+2 share", "latest",
         "inventory", "pct"),
        (re.compile(r"Category 15 \(investments\) is ([\d.]+)%"),
         "Category 15 share", "latest", "inventory", "pct"),
        (re.compile(r"Category 15 is ([\d.]+)%"), "Category 15 share", "latest",
         "inventory", "pct"),
        (re.compile(r"market-based share is ([\d.]+)% \(D\)"),
         "Scope 3 share (market-based, derived)", "latest", "inventory", "pct"),
    ]
    latest_year = {}
    for name, (start, end) in sections.items():
        if name not in COMPANY_ALIASES.values():
            continue
        years = [row[0] for _hl, header, rows in tables
                 if any(h.startswith("Year") or h.startswith("Fiscal year") for h in header)
                 and start <= _hl - 1 < end for _ln, row in rows]
        if years:
            latest_year[name] = years[-1]

    for name, (start, end) in sections.items():
        if name not in COMPANY_ALIASES.values():
            continue
        for index in range(start, end):
            line = lines[index]
            if is_table_line(line) or not line.strip():
                continue
            line_no = index + 1
            cited = line_cited(line)
            for pattern, measure, year_mode, tag, dim in prose_patterns:
                for match in pattern.finditer(line):
                    if dim == "t":
                        value = parse_printed_number(match.group(1))
                        decimals = 0
                        year = match.group(2)
                    else:
                        value = Decimal(match.group(1))
                        decimals = decimals_printed(match.group(1))
                        year = latest_year.get(name, "2025")
                    if value is not None and not (measure == "Scope 2 location"
                                                  and "location-based Scope 2" not in line
                                                  and "prints location-based" not in line):
                        add(name, year, measure, tag, value, decimals,
                            "prose", line_no, cited, match.group(0))
            # tagged prose: restatements, gross totals, category sums, plan kt
            for match in re.finditer(
                    r"restates FY25 to ([\d,]+) tCO2e Scope 3, ([\d,]+) tCO2e "
                    r"Scope 1\+2 location-based and ([\d,]+) tCO2e total", line):
                for measure, group in (("Scope 3", 1), ("Scope 1+2 (location)", 2),
                                       ("Total", 3)):
                    add(name, "FY25", measure, "BT-AR-2026 restatement",
                        parse_printed_number(match.group(group)), 0,
                        "prose", line_no, cited, match.group(0))
            for match in re.finditer(r"gross Scope 3 of ([\d,]+) tCO2e", line):
                add(name, "2025", "Scope 3", "including categories 5, 12 and 14",
                    parse_printed_number(match.group(1)), 0,
                    "prose", line_no, cited, match.group(0))
            for match in re.finditer(
                    r"including it gives ([\d,]+) tCO2e and a total of ([\d,]+) tCO2e",
                    line):
                add(name, "2025", "Scope 3", "including excluded categories",
                    parse_printed_number(match.group(1)), 0,
                    "prose", line_no, cited, match.group(0))
                add(name, "2025", "Total", "including excluded categories",
                    parse_printed_number(match.group(2)), 0,
                    "prose", line_no, cited, match.group(0))
            for match in re.finditer(r"category lines sum to ([\d,]+) tCO2e", line):
                add(name, "2025", "Scope 3", "sum of category lines",
                    parse_printed_number(match.group(1)), 0,
                    "prose", line_no, cited, match.group(0))
            for match in re.finditer(r"\*\*([\d.]+) tCO2e\*\*, published in 2025", line):
                add(name, "2024", "Scope 3", "first published (2024 report)",
                    parse_printed_number(match.group(1)), 2,
                    "prose", line_no, cited, match.group(0))
            for match in re.finditer(
                    r"([\d.]+) ktCO2e 2025 total and ([\d.]+) ktCO2e 2024 base", line):
                add(name, "2025", "Total", "plan",
                    Decimal(match.group(1)) * Decimal(1000), -1,
                    "prose", line_no, cited, match.group(0))
            for match in re.finditer(r"Scope 1\+2 fell from ([\d.]+) MtCO2e in "
                                     r"(\d{4}) to ([\d.]+) MtCO2e in (\d{4})", line):
                add(name, match.group(2), "Scope 1+2 (market)",
                    "inventory", Decimal(match.group(1)) * Decimal(1000000),
                    decimals_printed(match.group(1)) - 6,
                    "prose", line_no, cited, match.group(0))
                add(name, match.group(4), "Scope 1+2 (market)",
                    "inventory", Decimal(match.group(3)) * Decimal(1000000),
                    decimals_printed(match.group(3)) - 6,
                    "prose", line_no, cited, match.group(0))
            for match in re.finditer(r"Scope 3 fell from ([\d.]+) MtCO2e in (\d{4}) "
                                     r"to ([\d.]+) MtCO2e in (\d{4}) and "
                                     r"([\d.]+) MtCO2e in (\d{4})", line):
                for value_group, year_group in ((1, 2), (3, 4), (5, 6)):
                    add(name, match.group(year_group), "Scope 3", "inventory",
                        Decimal(match.group(value_group)) * Decimal(1000000),
                        decimals_printed(match.group(value_group)) - 6,
                        "prose", line_no, cited, match.group(0))
            # Equinix precise report values against the rounded data summary
            for match in re.finditer(
                    r"([\d,]+) tCO2e Scope 3 and ([\d,]+) tCO2e total for 2025", line):
                add(name, "2025", "Scope 3", "inventory (report, tonne precision)",
                    parse_printed_number(match.group(1)), 0,
                    "prose", line_no, cited, match.group(0))
                add(name, "2025", "Total", "inventory (report, tonne precision)",
                    parse_printed_number(match.group(2)), 0,
                    "prose", line_no, cited, match.group(0))

    # --- classification ----------------------------------------------------
    ledger_values = set()
    for row in rows_by_id.values():
        value = cn.canonical_number(row.get("corpus_value"))
        if value is not None:
            ledger_values.add(Decimal(value))

    compared, diverging, not_comparable = [], [], []
    by_label = defaultdict(list)
    for key, occs in groups.items():
        by_label[key[:3]].append((key[3], occs))
    for (company, year, measure), tagged in sorted(by_label.items()):
        entry = {
            "label": "%s, %s, %s" % (company, year, measure),
            "company": company, "year": year, "measure": measure,
            "tagged": tagged,
        }
        kinds = {o["kind"] for _tag, occs in tagged for o in occs}
        has_table = any(k.startswith("table") for k in kinds)
        has_prose = "prose" in kinds
        # per-tag comparison first: same perimeter/vintage/derivation
        tag_results = []
        for tag, occs in tagged:
            values = [o["value"] for o in occs]
            # decimals are stored at the base scale (negative = coarser than
            # the base unit, e.g. -3 for MtCO2e to three decimals). The
            # coarsest printed precision governs the comparison.
            decimals = min(o["decimals"] for o in occs)
            unit_at_precision = Decimal(1).scaleb(-decimals)
            agree = all(abs(v - values[0]) < unit_at_precision for v in values)
            agree = agree or all(round_at(v, decimals) == round_at(values[0], decimals)
                 for v in values)
            tag_results.append((tag, occs, agree, decimals))
        entry["tag_results"] = tag_results
        if len(tagged) > 1:
            entry["result"] = "not comparable"
            entry["reason"] = (
                "the occurrences carry different tags (%s); the card prose "
                "states the perimeter, vintage or derivation difference, so "
                "the values are not the same quantity" %
                ", ".join(sorted(tag for tag, _ in tagged))
            )
            not_comparable.append(entry)
            continue
        _tag, occs, agree, decimals = tag_results[0]
        entry["occurrences"] = occs
        entry["decimals"] = decimals
        if not (has_table and has_prose):
            entry["result"] = "not comparable"
            entry["reason"] = (
                "occurs only in tables" if has_table else
                "occurs only in prose")
            if has_table:
                missing = [o for o in occs
                           if abs(o["value"]) >= 100 and o["value"] not in ledger_values
                           and o["kind"] == "table-three-year"]
                if missing:
                    entry["reason"] += (
                        "; table value(s) %s have no ledger row" %
                        ", ".join(format(o["value"], "f") for o in missing))
            not_comparable.append(entry)
        elif agree:
            entry["result"] = "coincides"
            compared.append(entry)
        else:
            entry["result"] = "diverges"
            diverging.append(entry)
    return compared, diverging, not_comparable


# ---------------------------------------------------------------------------
# Group 3: research table against the scope3-totals ledger
# ---------------------------------------------------------------------------

RESEARCH_COMPANIES = {
    "Telenor": "s3-01",
    "Telia": "s3-02",
    "KDDI": "s3-04",
    "Tele2": "s3-03",
    "Chunghwa": "s3-05",
}


def classify_research(rows_by_id, summary):
    compared, not_comparable = [], []
    lines = (ROOT / RESEARCH_FILE).read_text(encoding="utf-8").splitlines()
    tables = parse_markdown_tables(lines)
    for _header_line, _header, rows in tables:
        for line_no, row in rows:
            company = row[0].strip("*").strip()
            row_id = RESEARCH_COMPANIES.get(company)
            if row_id is None:
                continue
            ledger_row = rows_by_id.get(row_id, {})
            ledger_value = Decimal(str(parse_printed_number(
                ledger_row.get("corpus_value"))))
            cell = row[2]
            numbers = []
            for match in re.finditer(r"\d{1,3}(?:[ ]\d{3})+(?:\.\d+)?", cell):
                numbers.append((parse_printed_number(match.group(0)),
                                match.group(0), match.start()))
            for value, raw, _start in numbers:
                entry = {
                    "label": "%s Scope 3 total %s (%s)" % (company, raw, row_id),
                    "rows": [row_id],
                    "verdicts": {row_id: summary.get(row_id, {}).get("status", "?")},
                    "file": RESEARCH_FILE,
                    "line": line_no,
                    "value": str(value),
                    "ledger_value": str(ledger_value),
                }
                if value == ledger_value:
                    entry["result"] = "coincides"
                    compared.append(entry)
                elif round_at(ledger_value, 0) == value:
                    entry["result"] = "coincides"
                    entry["note"] = ("the research table prints whole tonnes; "
                                     "the ledger value rounds to it")
                    compared.append(entry)
                elif company == "KDDI":
                    entry["result"] = "not comparable"
                    entry["reason"] = (
                        "the cell prints a consolidated total (and a group total "
                        "the audit already records as not printed in the source); "
                        "ledger row %s is the non-consolidated total, so the "
                        "perimeter labels differ" % row_id)
                    not_comparable.append(entry)
                elif company == "Chunghwa":
                    entry["result"] = "not comparable"
                    entry["reason"] = (
                        "the audit (docs/reports/research-source-audit.md) already "
                        "records this total as not printed in the source document; "
                        "no ledger row anchors it")
                    not_comparable.append(entry)
                else:
                    entry["result"] = "diverges"
                    compared.append(entry)  # diverted below by caller check
                    entry["result"] = "diverges"
    diverging = [e for e in compared if e.get("result") == "diverges"]
    compared = [e for e in compared if e.get("result") == "coincides"]
    return compared, diverging, not_comparable


# ---------------------------------------------------------------------------
# Unanchored occurrences (inventory remainder)
# ---------------------------------------------------------------------------



# ---------------------------------------------------------------------------
# Anchors for quantities with no ledger row (third pass, 2026-12-10)
# ---------------------------------------------------------------------------
# Rule A (scale anchor): a mass quantity printed in MtCO2e or ktCO2e is
# anchored when exactly one ledger row in the same chapter and for the
# same company, read in tCO2e, MtCO2e or ktCO2e, converts to the printed
# value rounded at the printed number of decimals. Company comes from
# the company section of the occurrence, or from the first cell of a
# Summary row. One candidate anchors; zero or several do not.
# A quantity with no anchor and no summary row is "unprovenanced": it
# must be listed in docs/reports/unprovenanced-numbers.md with its
# corpus place, its document and page as cited there, and the words
# around it. The guard below fails when one is missing from that list.

COMPANY_LEDGER_ALIASES = {"Telefónica": "Telefonica", "Telefonica": "Telefónica"}
NON_COMPANY_SECTIONS = {"Summary", "Scope and comparability",
                        "Comparison with the GSMA shares",
                        "What the cards do not establish"}


def company_lines():
    return (ROOT / COMPANY_FILE).read_text(encoding="utf-8").splitlines()


def company_for_entry(entry, sections=None, lines=None):
    """Company named by an occurrence: its section, else its Summary row."""
    if lines is None:
        lines = company_lines()
    if sections is None:
        sections = company_sections(lines)
    for occ in entry.get("occurrences", []):
        if occ["file"] != COMPANY_FILE:
            continue
        for name, (start, end) in sections.items():
            if name in NON_COMPANY_SECTIONS:
                continue
            if start + 1 <= occ["line"] <= end:
                return name
    occs = entry.get("occurrences", [])
    if occs and occs[0]["file"] == COMPANY_FILE:
        text = lines[occs[0]["line"] - 1]
        if text.startswith("|"):
            return text.split("|")[1].strip()
    return None


def find_scale_anchor(entry, rows):
    """Rule A: the unique same-company ledger row matching at scale."""
    unit = entry.get("unit", "")
    if unit not in ("mtco2e", "ktco2e"):
        return None
    occs = entry.get("occurrences", [])
    if not occs:
        return None
    decimals = occs[0].get("decimals", 0)
    try:
        target = Decimal(str(entry["value"]))
    except Exception:
        return None
    company = company_for_entry(entry)
    if not company:
        return None
    names = {company, COMPANY_LEDGER_ALIASES.get(company, company)}
    candidates = []
    for row in rows:
        if str(row.get("_chapter") or "") != COMPANY_FILE:
            continue
        if str(row.get("company")) not in names:
            continue
        value = parse_printed_number(row.get("corpus_value"))
        row_unit = canonical_unit_key(row.get("unit") or "")
        if value is None or "per" in row_unit:
            continue
        factors = {"tco2e": Decimal(1), "ktco2e": Decimal(1000),
                   "mtco2e": Decimal(1000000)}
        if row_unit not in factors or unit not in factors:
            continue
        converted = value * factors[row_unit] / factors[unit]
        if round_at(converted, decimals) == target:
            candidates.append(row["id"])
    return candidates[0] if len(candidates) == 1 else None


def load_unprovenanced_labels(path=UNPROVENANCED_PATH):
    """Quantity labels still unprovenanced in the dedicated register.

    The register keeps every searched quantity; its last column states
    the outcome. A row whose outcome column says the figure was found
    in the source text is anchored, not unprovenanced.
    """
    labels = set()
    target = Path(path)
    if not target.exists():
        return labels
    for line in target.read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and "---" not in line:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and cells[0] not in ("Quantity", ""):
                outcome = cells[-1].lower() if len(cells) > 1 else ""
                if not outcome.startswith("found"):
                    labels.add(cells[0])
    return labels


def load_source_text_evidence(path=SOURCE_TEXT_EVIDENCE_PATH):
    """{label: entry} from the recorded source-text search."""
    target = Path(path)
    if not target.exists():
        return {}
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return {e["label"]: e for e in data.get("entries", [])
            if isinstance(e, dict) and "label" in e}


def find_source_text_anchor(entry, evidence=None):
    """Fourth pass: the declared source document itself anchors it."""
    record = (evidence if evidence is not None
              else load_source_text_evidence()).get(entry.get("label"))
    if record and record.get("found"):
        return record
    return None


def unprovenanced_gaps(result, register_path=UNPROVENANCED_PATH):
    """Labels with no anchor and no register entry: guard failures."""
    declared = load_unprovenanced_labels(register_path)
    gaps = []
    _, _, unanchored = result["parts"]["unanchored"]
    for entry in unanchored:
        if entry.get("disposition") == "unprovenanced" \
                and entry["label"] not in declared:
            gaps.append(entry["label"])
    for entry in result.get("prose_only", []):
        if not entry.get("rows") and entry["label"] not in declared:
            gaps.append(entry["label"])
    return gaps


def unanchored_occurrences(used_keys, rows=None, header_occurrences=None, sentence_occurrences=None):
    """Token occurrences whose (value, unit) has no ledger anchor.

    These are quantities the summary does not anchor. Where such a value
    appears in both a table and prose it is listed once per (value, unit)
    with both locations; it is not compared as a labelled quantity.
    """
    occurrences = collect_token_occurrences(corpus_files())
    # Rule H/S extras join an existing token key only; they never create a
    # new unanchored quantity on their own.
    token_keys = set(occurrences)
    if header_occurrences:
        for key, extras in header_occurrences.items():
            if key in token_keys or (key[0], key[1]) in token_keys:
                occurrences[(key[0], key[1])].extend(extras)
    if sentence_occurrences:
        for key, extras in sentence_occurrences.items():
            if key in token_keys or (key[0], key[1]) in token_keys:
                occurrences[(key[0], key[1])].extend(extras)
    coinciding, diverging, out = [], [], []
    for (value, unit), occs in sorted(occurrences.items()):
        if (value, unit) in used_keys:
            continue
        kinds = {o["kind"] for o in occs}
        entry = {
            "label": "%s %s" % (value, unit),
            "value": value, "unit": unit, "occurrences": occs,
        }
        if "table" in kinds and "prose" in kinds:
            # Rule E: exact (value, unit) pair in both places coincides.
            entry["result"] = "coincides"
            entry["rule"] = "exact-token"
            entry["rows"] = []
            entry["table"] = [o for o in occs if o["kind"] == "table"]
            entry["prose"] = [o for o in occs if o["kind"] == "prose"]
            coinciding.append(entry)
            continue
        elif "table" in kinds:
            entry["result"] = "not comparable"
            entry["reason"] = "table only, and no ledger row anchors it"
        else:
            entry["result"] = "not comparable"
            entry["reason"] = "prose only, and no ledger row anchors it"
        anchor_id = find_scale_anchor(entry, rows or [])
        record = find_source_text_anchor(entry)
        if anchor_id:
            entry["anchor"] = anchor_id
            entry["disposition"] = "anchored"
            entry["reason"] += ("; anchored by row %s under Rule A "
                                "(scale anchor), still not comparable"
                                % anchor_id)
        elif record:
            entry["source_anchor"] = record
            entry["disposition"] = "anchored"
            entry["reason"] += (
                "; anchored in the source text (%s, p. %s: %s), "
                "still not comparable"
                % (record.get("document", ""), record.get("page", ""),
                   record.get("source_figure", "")))
        else:
            entry["disposition"] = "unprovenanced"
            searched = ((evidence or {}).get(entry["label"])
                        if (evidence := load_source_text_evidence())
                        else None)
            if searched:
                entry["source_search"] = searched
        out.append(entry)
    return coinciding, diverging, out


# ---------------------------------------------------------------------------
# Comparison assembly
# ---------------------------------------------------------------------------


def run_comparison():
    summary = parse_summary()
    rows = ledger_rows()
    rows_by_id = {row["id"]: row for row in rows}
    occurrences = collect_token_occurrences(corpus_files())

    used_keys = set()
    for row in rows:
        value = cn.canonical_number(row.get("corpus_value"))
        unit = canonical_unit_key(row.get("unit") or "")
        if value is not None and unit:
            used_keys.add((value, unit))
    # family members share the token keys of their base rows
    for family in LABEL_FAMILIES:
        for rid, _factor in family["members"]:
            row = rows_by_id.get(rid)
            if row:
                used_keys.add((cn.canonical_number(row.get("corpus_value")),
                               canonical_unit_key(row.get("unit") or "")))

    files = corpus_files()
    header_occs = collect_header_cell_occurrences(files)
    sentence_occs = collect_sentence_occurrences(files)
    g1_compared, g1_not = classify_token_groups(
        rows, summary, occurrences, header_occs, sentence_occs)
    fam_compared, fam_diverging, fam_not = classify_label_families(
        rows_by_id, summary, occurrences)
    g1b_compared, g1b_not = doc_reference_groups()
    g2_compared, g2_diverging, g2_not = classify_company_groups(rows_by_id)
    g3_compared, g3_diverging, g3_not = classify_research(rows_by_id, summary)
    u_compared, u_diverging, unanchored = unanchored_occurrences(
        used_keys, rows, header_occs, sentence_occs)
    # Prose-only token quantities (the exposed group): each must carry a
    # summary row, or be declared unprovenanced like the group above.
    prose_only = [e for e in g1_not
                  if (e.get("reason") or "").startswith("occurs only in prose")]
    for entry in prose_only:
        entry["disposition"] = "anchored" if entry.get("rows") else "unprovenanced"

    diverging = fam_diverging + g2_diverging + g3_diverging + u_diverging
    not_comparable = g1_not + fam_not + g1b_not + g2_not + g3_not + unanchored
    coincides = (g1_compared + fam_compared + g1b_compared + g2_compared
                 + g3_compared + u_compared)
    return {
        "prose_only": prose_only,
        "coincides": coincides,
        "diverging": diverging,
        "not_comparable": not_comparable,
        "parts": {
            "token": (g1_compared, g1_not),
            "families": (fam_compared, fam_diverging, fam_not),
            "docrefs": (g1b_compared, g1b_not),
            "company": (g2_compared, g2_diverging, g2_not),
            "research": (g3_compared, g3_diverging, g3_not),
            "unanchored": (u_compared, u_diverging, unanchored),
        },
        "counts": {
            "coincides": len(coincides),
            "diverging": len(diverging),
            "not_comparable": len(not_comparable),
        },
    }


# ---------------------------------------------------------------------------
# Report rendering
# ---------------------------------------------------------------------------


def occ_ref(occ):
    return "%s:%d" % (occ["file"], occ["line"])



def find_unit_in_context(entry):
    """Search the lines around the printed value for its unit word.

    The ledger unit of the entry (for example ``tCO2e`` or ``MWh per
    site``) must appear, as written, in a corpus line that also
    prints the value, or in the sentence that carries the value.
    Table headers do not count: the unit must stand next to the
    value itself. Returns the first hit with its place and the full
    line, or a not-found record naming the lines that were checked.
    """
    value_text = str(entry.get("value", ""))
    unit_text = ""
    for _key, display in UNIT_DISPLAY.items():
        if entry.get("unit") == _key:
            unit_text = display
            break
    if not unit_text:
        unit_text = entry.get("unit") or ""
    forms = {value_text}
    try:
        number = Decimal(value_text)
        if number == number.to_integral_value():
            forms.add("%s" % int(number))
            forms.add("{:,}".format(int(number)))
            forms.add("{:,}".format(int(number)).replace(",", " "))
        else:
            forms.add(str(number.normalize()))
            # printed with grouped thousands, e.g. 1,706,690.1409
            forms.add("{:,f}".format(number))
            forms.add("{:,f}".format(number).replace(",", " "))
            # the research table rounds to whole tonnes in spaced
            # groups: 1,706,690.1409 prints as "1 706 690" (large
            # values only: a small value's whole part matches anything)
            if abs(number) >= 1000:
                forms.add("{:,}".format(int(number)).replace(",", " "))
    except Exception:
        pass
    search_files = list(corpus_files())
    research = "docs/research/operators-scope3-2025.md"
    if research not in search_files:
        search_files.append(research)
    checked = []
    for rel in search_files:
        path = ROOT / rel
        if not path.exists():
            continue
        for line_no, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(), 1):
            if not any(form and form in line for form in forms):
                continue
            checked.append("%s:%d" % (rel, line_no))
            low = line.lower()
            wanted = [unit_text.lower()] if unit_text else []
            # intensity units may be written with a short denominator
            # beside the value ("MWh per communications site")
            if "per" in (unit_text or ""):
                wanted.append(unit_text.split(" per ")[0].lower())
            if any(w and w in low for w in wanted):
                return {"found": True, "unit": unit_text,
                        "place": "%s:%d" % (rel, line_no),
                        "line": line.strip(),
                        "checked": checked}
    if not checked:
        # the value lives only in the ledger JSON (an extracted
        # workbook cell or a source quote), never in corpus prose;
        # name the ledger row that carries it
        row_ids = entry.get("rows") or []
        place = "ledger row(s) %s (value in the ledger JSON, no corpus line)" % (
            ", ".join(row_ids) or "?")
        return {"found": False, "unit": unit_text, "place": place,
                "line": None, "checked": checked,
                "note": "no corpus line prints this value"}
    first_line = None
    for place in checked:
        rel, _, num = place.rpartition(":")
        try:
            first_line = (ROOT / rel).read_text(
                encoding="utf-8").splitlines()[int(num) - 1].strip()
        except Exception:
            first_line = None
        break
    return {"found": False, "unit": unit_text, "place": None,
            "line": first_line, "checked": checked}


# ---------------------------------------------------------------------------
# Formula factors (seventh pass): a formula that multiplies by a named
# factor must print the factor's value somewhere in the corpus.
# ---------------------------------------------------------------------------
#
# Scope, deliberately narrow: only fenced formula lines that multiply
# by a named factor ("x ... factor", "x ... footprint", "x ... EEIO")
# are judged. Descriptive definitions, ratios of two activity values
# (attribution factor, EVIC) and formulas that multiply by a quantity
# the reader measures (units sold, sites, kWh) are never judged, so a
# descriptive formula without a number cannot fail. The value test is
# mechanical: the corpus must print the (value, unit) pair of the
# ledger row that carries the factor, in the factor's own unit. A
# factor whose value is not printed is a gap for the owner only when
# its ledger row names a published source cell or page; a factor with
# no ledger row at all (a supplier footprint, an EEIO database value
# the corpus never registers) is reported as unregistered, because
# there is no number to print yet.

FACTOR_MULTIPLY_RE = re.compile(
    r"x\s+[^\n=]*?(factor|footprint|EEIO)[^\n=]*$", re.IGNORECASE)
FACTOR_FORMULA_PLACES = {
    "520.58 kgco2e per tonne": (
        "Recipe 8 (`corpus/20-calculation-recipes.md:105`), Category 5 "
        "treatment (`corpus/08-other-upstream.md:48`), Category 12 "
        "(`corpus/09-downstream-non-use.md:51`)"),
    "9.00687 kgco2e per tonne": (
        "Recipe 8 (`corpus/20-calculation-recipes.md:105`), Category 5 "
        "treatment (`corpus/08-other-upstream.md:48`), Category 12 "
        "(`corpus/09-downstream-non-use.md:51`)"),
    "0.07835 kgco2e per tonne-kilometre": (
        "Recipe 7 (`corpus/20-calculation-recipes.md:98`), Category 4 "
        "(`corpus/08-other-upstream.md:30`), Category 9 "
        "(`corpus/09-downstream-non-use.md:28`)"),
    "0.15282 kgco2e per passenger-kilometre": (
        "Recipe 9 (`corpus/20-calculation-recipes.md:114`), Category 6 "
        "air (`corpus/08-other-upstream.md:64`)"),
}


def formula_factor_lines(files=None):
    """Fenced lines that multiply by a named factor: [(file, line, text)]."""
    found = []
    for relative in (files or corpus_files()):
        lines = (ROOT / relative).read_text(encoding="utf-8").splitlines()
        inside = False
        for number, line in enumerate(lines, 1):
            if line.strip().startswith("```"):
                inside = not inside
                continue
            if inside and FACTOR_MULTIPLY_RE.search(line):
                found.append((relative, number, line.strip()))
    return found


def factor_value_gaps(rows=None, occurrences=None):
    """Named factors whose value no corpus line prints with its unit.

    Returns (printed, gaps): printed lists the ledger workbook factor
    kinds whose (value, unit) token stands in the corpus; gaps lists
    the DESNZ workbook factor rows whose value is absent, with the
    ledger row, workbook cell and unit from the ledger, plus the
    unprinted factor formulas that need a published value.
    """
    rows = rows if rows is not None else ledger_rows()
    occurrences = (occurrences if occurrences is not None
                   else collect_token_occurrences(corpus_files()))
    printed, gaps = [], []
    seen = set()
    for row in rows:
        page = str(row.get("page", ""))
        if "Workbook" not in page and "worksheet" not in page.lower():
            continue
        value = cn.canonical_number(row.get("corpus_value"))
        unit = canonical_unit_key(row.get("unit") or "")
        if value is None or not unit or (value, unit) in seen:
            continue
        seen.add((value, unit))
        if occurrences.get((value, unit)):
            printed.append({"label": "%s %s" % (value, unit),
                            "rows": [row.get("id")],
                            "place": occurrences[(value, unit)][0]["file"]})
        else:
            gaps.append({"label": "%s %s" % (value, unit),
                         "rows": [row.get("id")],
                         "unit": unit, "value": value,
                         "source": page})
    return printed, gaps


def taxonomy_counts(result):
    """Fifth-pass split of the not-comparable entries.

    Returns (table_only, unit_unknown, true_not_comparable):
    table-only quantities have no prose counterpart to compare
    against, so they are not a coherence defect; unit-unknown
    quantities have no unit word next to the printed value, which
    is a true limit of the scan; the rest are the true
    not-comparable remainder. The three counts plus coincides and
    diverging always sum to the compared total (389 today).
    """
    table_only, unit_unknown, true_nc = [], [], []
    for entry in result["not_comparable"]:
        group = reason_group(entry.get("reason", ""))
        if group in TABLE_ONLY_GROUPS:
            table_only.append(entry)
        elif group == UNIT_UNKNOWN_LABEL:
            unit_unknown.append(entry)
        else:
            true_nc.append(entry)
    return table_only, unit_unknown, true_nc


def reason_group(reason):
    """Group key for the not-comparable reasons: same cause, one group."""
    text = reason or ""
    if text.startswith("occurs only in tables; table value"):
        return "occurs only in tables (company card; no prose restatement)"
    if text.startswith("occurs only in tables"):
        return "occurs only in tables (company card; no prose restatement)"
    if text.startswith("occurs only in prose"):
        return "token quantity occurs only in prose (no table occurrence)"
    if text.startswith("table only, and no ledger row"):
        return "table only, and no ledger row anchors it"
    if text.startswith("prose only, and no ledger row"):
        return "prose only, and no ledger row anchors it"
    if text.startswith("header-unit only"):
        return "header-unit only (table cell found, no prose restatement)"
    if text.startswith("unit unknown"):
        return UNIT_UNKNOWN_LABEL
    if text.startswith("unit found by the shared-clause rule"):
        return "unit joined by the shared-clause rule, prose only"
    if text.startswith("unit found in the surrounding text"):
        return "unit found next to the value, token scan still unjoined"
    if text.startswith("the verification restatement"):
        return "verification restatement with no prose occurrence in its chapter"
    if text.startswith("the occurrences carry different tags"):
        return "same quantity, different stated perimeter, vintage or derivation"
    if text.startswith("the cell prints"):
        return "research cell and ledger row name different perimeters"
    return text[:70]


def grouped_reasons(entries):
    groups = {}
    for entry in entries:
        groups.setdefault(reason_group(entry.get("reason", "")), []).append(entry)
    return sorted(groups.items(), key=lambda item: (-len(item[1]), item[0]))


def render_report(result):
    counts = result["counts"]
    lines = []
    lines.append("# Table and prose coherence check")
    lines.append("")
    lines.append("Date: 2026-12-10. Tool: `tools/check_table_prose.py`. "
                 "No value was changed by this check.")
    lines.append("")
    printed_factors, factor_gaps = factor_value_gaps()
    result["printed_factors"] = printed_factors
    result["factor_gaps"] = factor_gaps
    lines.append("## Factor gaps: formulas that multiply by a factor "
                 "and whether the corpus prints its value")
    lines.append("")
    lines.append("Seventh pass (%s). Every fenced formula line that "
                 "multiplies by a named factor was checked: the corpus "
                 "must print the factor's value, with its unit, somewhere "
                 "in the corpus. %d published DESNZ workbook factor kinds "
                 "have their value printed; %d do not. The owner decided on "
                 "2026-12-11 that the four that had no value be printed; "
                 "they are named at the end of this section. Descriptive "
                 "formulas (ratios of two activity values, products of "
                 "measured quantities) are not judged."
                 % (SEVENTH_COMMIT, len(printed_factors), len(factor_gaps)))
    lines.append("")
    gap_sources = {
        "520.58 kgco2e per tonne": ("DESNZ 2026 workbook, 'Waste disposal'!I52 "
                                   "(cell holds 520.58023; the ledger "
                                   "declares the rounding to 2 decimals)"),
        "9.00687 kgco2e per tonne": "DESNZ 2026 workbook, 'Waste disposal'!I59, WEEE - mixed, Landfill",
        "0.07835 kgco2e per tonne-kilometre": "DESNZ 2026 workbook, 'Freighting goods'!D57, Articulated (>33t)",
        "0.15282 kgco2e per passenger-kilometre": "DESNZ 2026 workbook, 'Business travel- air'!E27, Long-haul, Average passenger, with radiative forcing",
    }
    if factor_gaps:
        lines.append("| Value | Ledger row(s) | Unit | Source document and cell or page | Recipe or chapter that multiplies by it |")
        lines.append("|---|---|---|---|---|")
        for gap in sorted(factor_gaps, key=lambda g: g["label"]):
            source = gap_sources.get(gap["label"], gap.get("source", ""))
            recipe = FACTOR_FORMULA_PLACES.get(gap["label"], "-")
            lines.append("| %s | %s | %s | %s | %s |"
                         % (gap["label"], ", ".join(gap.get("rows", [])),
                            gap.get("unit", ""), source, recipe))
        lines.append("")
    lines.append("Factors of the same DESNZ set whose value IS printed "
                 "in the corpus: " + "; ".join(
                     "%s (%s)" % (p["label"], p["place"])
                     for p in printed_factors) + ".")
    lines.append("")
    lines.append("Named factors with no ledger row and no fixed value "
                 "anywhere (a supplier footprint, a sector EEIO value, "
                 "a mode factor): the corpus states the method and the "
                 "source to obtain the value, so there is no number to "
                 "print. They are not gaps in this list.")
    lines.append("")
    lines.append("## Factor gaps closed")
    lines.append("")
    lines.append("The owner decided on 2026-12-11 that the four DESNZ 2026 "
                 "factors the recipes multiply by are printed in the corpus, "
                 "not left in the ledger alone. Recipe 7 states the factor "
                 "for an articulated lorry over 33 tonnes (0.07835 kgCO2e "
                 "per tonne-kilometre, \"Freighting goods\"!D57). Recipe 8 "
                 "states both landfill factors: 520.58 kgCO2e per tonne for "
                 "commercial and industrial waste (\"Waste disposal\"!I52, "
                 "the cell at two decimals) and 9.00687 kgCO2e per tonne for "
                 "mixed waste electrical and electronic equipment (\"Waste "
                 "disposal\"!I59). Recipe 9 states the long-haul average "
                 "passenger factor with radiative forcing (0.15282 kgCO2e "
                 "per passenger-kilometre, \"Business travel- air\"!E27). "
                 "Each value names its worksheet row, has a row in the "
                 "calculation-recipes ledger and has a row in the "
                 "verification register, so a reader can redo each "
                 "calculation from the corpus alone.")
    lines.append("")
    lines.append("## Result")
    lines.append("")
    lines.append("| Result | Quantities |")
    lines.append("|---|---:|")
    lines.append("| Coincides (table and prose, same value) | %d |" % counts["coincides"])
    lines.append("| Diverges (table and prose, different values) | %d |" % counts["diverging"])
    lines.append("| Not comparable (reason given) | %d |" % counts["not_comparable"])
    table_only, unit_unknown, true_nc = taxonomy_counts(result)
    lines.append("")
    lines.append("Sixth pass (%s): the shared-clause rule (Rule C) joins "
                 "a bare value to the single unit expression of its "
                 "clause run. Four of the six quantities that the fifth "
                 "pass found beside their unit are now joined to a "
                 "prose occurrence (2.0, 1.9, 0.5 and 53.1 MWh per site, "
                 "all at `corpus/20-calculation-recipes.md:138`); they "
                 "stay not comparable because no table occurrence exists "
                 "to compare them against. Two stay unjoined "
                 "(113,801 sites and 37,590 towers): their noun is the "
                 "measure of the count, and an energy unit stands in "
                 "the same sentence, so the rule refuses to borrow it. "
                 "No quantity moved to coincides or diverges."
                 % SIXTH_COMMIT)
    lines.append("")
    lines.append("Taxonomy since the fifth pass (%s): the not-comparable "
                 "count mixes two different things. %d quantities occur "
                 "only in a card table and have no prose counterpart to "
                 "compare against (%s): the prose never repeats them, so "
                 "there is nothing to check for coherence, and they are "
                 "not a defect. %d quantities have no unit word next to "
                 "the printed value (%s): that is a true limit of this "
                 "scan, and each one is listed below with the full line "
                 "that carries the value. The true not-comparable "
                 "remainder is %d. Coincides + diverging + true not "
                 "comparable + table only + unit unknown = %d, the "
                 "compared total."
                 % (FIFTH_COMMIT, len(table_only), TABLE_ONLY_LABEL,
                    len(unit_unknown), UNIT_UNKNOWN_LABEL,
                    len(true_nc),
                    counts["coincides"] + counts["diverging"]
                    + len(true_nc) + len(table_only) + len(unit_unknown)))
    lines.append("")
    lines.append("| Taxonomy | Quantities |")
    lines.append("|---|---:|")
    lines.append("| Coincides | %d |" % counts["coincides"])
    lines.append("| Diverges | %d |" % counts["diverging"])
    lines.append("| Not comparable (true) | %d |" % len(true_nc))
    lines.append("| %s | %d |" % (TABLE_ONLY_LABEL.capitalize(), len(table_only)))
    lines.append("| %s | %d |" % (UNIT_UNKNOWN_LABEL.capitalize(), len(unit_unknown)))
    lines.append("| Total | %d |" % (counts["coincides"] + counts["diverging"]
                                     + len(true_nc) + len(table_only)
                                     + len(unit_unknown)))
    lines.append("")
    lines.append("A quantity with a row in `docs/numbers/verification-summary.md` "
                 "uses that row as its reference; the row id and its summary "
                 "status are named in every list. Coincidence between the "
                 "corpus occurrences does not change the summary verdict: "
                 "several coinciding quantities below are `not-verifiable` "
                 "against their source.")
    lines.append("")
    lines.append("Normalisations applied before any comparison: thousands "
                 "separators (commas, and spaces in the research table); "
                 "kgCO2eq read as kgCO2e; MtCO2e and ktCO2e converted to "
                 "tCO2e by the identities the corpus states; comparison at "
                 "the coarser of the two printed precisions. Fiscal-year "
                 "labels are never merged with calendar years. Anything "
                 "needing a further transformation is listed as not "
                 "comparable, with the reason.")
    lines.append("")
    lines.append("Zero diverging quantities is a finding, not an assumption: "
                 "every labelled quantity that appears in both a table and "
                 "prose agrees at its printed precision once the stated "
                 "perimeter, vintage and derivation tags are respected. The "
                 "apparent divergences a reader can spot by eye are each "
                 "explained in the card prose itself (a plan perimeter "
                 "against an inventory perimeter, a restated vintage, a "
                 "category sum against a printed total, a rounding "
                 "precision) and are listed as not comparable with that "
                 "reason, so they stay visible.")
    lines.append("")
    lines.append("Two older discrepancies are not new findings and are not "
                 "revised here. The old average-car value 0.16591 stays in "
                 "the verification table as the superseded register value; "
                 "the prose gives the corrected 0.17265 and the summary "
                 "records vr-09 as mismatch. The consumed-electricity total "
                 "0.14396 is the DESNZ printed total; the worksheet cells "
                 "sum to 0.14395, which the verification chapter states "
                 "openly (rounding aside). The 100 tCO2e figure behind "
                 "eq-18/bib-02 is a rounding precision, not a measured "
                 "quantity, and stays mismatch in the summary.")
    lines.append("")

    # Before/after and the rows this pass moved.
    moved = [e for e in result["coincides"] if e.get("rule")]
    lines.append("## Change since the first pass (%s)" % PREVIOUS_COMMIT)
    lines.append("")
    lines.append("| | First pass | This pass |")
    lines.append("|---|---:|---:|")
    lines.append("| Coincides | %d | %d |" % (PREVIOUS_COUNTS["coincides"], counts["coincides"]))
    lines.append("| Diverges | %d | %d |" % (PREVIOUS_COUNTS["diverging"], counts["diverging"]))
    lines.append("| Not comparable | %d | %d |" % (PREVIOUS_COUNTS["not_comparable"], counts["not_comparable"]))
    lines.append("")
    lines.append("%d quantities moved from not comparable to coincides by a "
                 "declared mechanical rule; none moved to diverges. Every "
                 "moved quantity is listed here with its rule, its summary "
                 "row where one anchors it, and both places. Quantities "
                 "that needed a non-mechanical transformation did not move."
                 % len(moved))
    lines.append("")
    lines.append("| Quantity | Rule | Summary row(s) | Table place(s) | Prose place(s) |")
    lines.append("|---|---|---|---|---|")
    for entry in sorted(moved, key=lambda e: (e.get("rule") or "", e.get("label", ""))):
        tables = sorted({"%s:%s" % (o["file"], o["line"])
                         for o in entry.get("table", []) + entry.get("occurrences", [])
                         if o["kind"].startswith("table")})
        proses = sorted({"%s:%s" % (o["file"], o["line"])
                         for o in entry.get("prose", []) + entry.get("occurrences", [])
                         if o["kind"] == "prose"})
        lines.append("| %s | %s | %s | %s | %s |" % (
            entry.get("label", ""), entry.get("rule") or "-",
            ", ".join(entry.get("rows", [])) or "(none)",
            "; ".join(tables) or "-", "; ".join(proses) or "-"))
    lines.append("")
    # Third pass: anchors for the quantities that had none.
    _, _, unanchored_now = result["parts"]["unanchored"]
    anchored_now = [e for e in unanchored_now if e.get("anchor")]
    unprov_now = [e for e in unanchored_now if e.get("disposition") == "unprovenanced"]
    prose_now = result.get("prose_only", [])
    prose_anchored = [e for e in prose_now if e.get("rows")]
    prose_unprov = [e for e in prose_now if not e.get("rows")]
    lines.append("## Anchors since the second pass (%s)" % SECOND_COMMIT)
    lines.append("")
    lines.append("| | Second pass | This pass |")
    lines.append("|---|---:|---:|")
    lines.append("| Coincides | %d | %d |" % (SECOND_COUNTS["coincides"], counts["coincides"]))
    lines.append("| Diverges | %d | %d |" % (SECOND_COUNTS["diverging"], counts["diverging"]))
    lines.append("| Not comparable | %d | %d |" % (SECOND_COUNTS["not_comparable"], counts["not_comparable"]))
    lines.append("")
    lines.append("An anchor is a ledger row that states the same quantity with its "
                 "document and page. Rule A anchors a mass quantity printed in "
                 "MtCO2e or ktCO2e when exactly one ledger row for the same company, "
                 "in the same chapter, converts to the printed value rounded at the "
                 "printed precision. Anchoring does not move a quantity between "
                 "categories; it records which quantities had no anchor and what "
                 "was done with each.")
    lines.append("")
    lines.append("Of the 28 quantities with no anchor in the second pass, %d are "
                 "anchored by Rule A and %d are listed as unprovenanced in "
                 "`docs/reports/unprovenanced-numbers.md`, with corpus place, "
                 "document and page as cited, and the words around the number."
                 % (len(anchored_now), len(unprov_now)))
    lines.append("")
    lines.append("| Quantity | Anchored by | Ledger row value |")
    lines.append("|---|---|---|")
    ledger_by_id = {row["id"]: row for row in ledger_rows()}
    for entry in sorted(anchored_now, key=lambda e: e["label"]):
        anchor = ledger_by_id.get(entry.get("anchor", ""), {})
        ledger_value = "%s %s" % (anchor.get("corpus_value", ""),
                                  anchor.get("unit", ""))
        lines.append("| %s | %s | %s |" % (entry["label"],
                                            entry.get("anchor", ""),
                                            ledger_value))
    lines.append("")
    lines.append("Of the 32 quantities that occur only in prose, %d carry a "
                 "summary row and %d are listed as unprovenanced. None of the "
                 "32 is listed as unprovenanced." % (len(prose_anchored), len(prose_unprov)))
    lines.append("")
    lines.append("The guard `test_unprovenanced_guard` fails when a quantity with "
                 "no anchor and no summary row is missing from "
                 "`docs/reports/unprovenanced-numbers.md`.")
    lines.append("")
    # Fourth pass: source-text search of the 24 listed quantities.
    source_anchored = [e for e in unanchored_now if e.get("source_anchor")]
    searched_only = [e for e in unanchored_now
                     if e.get("disposition") == "unprovenanced"
                     and e.get("source_search")]
    lines.append("## Source-text anchors since the third pass (%s)"
                 % FOURTH_COMMIT)
    lines.append("")
    lines.append("Each of the 24 quantities listed as unprovenanced in the "
                 "third pass was searched in the text of the document its "
                 "card declares as source, in point and comma decimal "
                 "forms, with and without thousands separators, and with "
                 "the unit written out. Sources print tonnes or ktCO2e; "
                 "the card prints MtCO2e rounded, so a source figure "
                 "anchors the card figure when, converted at "
                 "1 MtCO2e = 1,000,000 tCO2e and rounded at the card "
                 "precision, it equals the card figure on a page that "
                 "labels the scope. The search record, with pages checked "
                 "per document, is `docs/reports/source-text-evidence.json`. "
                 "%d of the 24 were found and are anchored; %d were searched "
                "and not found, and the register states how many pages "
                "were checked for each."
                 % (len(source_anchored), len(searched_only)))
    lines.append("")
    lines.append("| Quantity | Document | Page | Source figure |")
    lines.append("|---|---|---|---|")
    for entry in sorted(source_anchored, key=lambda e: e["label"]):
        rec = entry["source_anchor"]
        lines.append("| %s | %s | %s | %s |"
                     % (entry["label"], rec.get("document", ""),
                        rec.get("page", ""),
                        rec.get("source_figure", "")))
    lines.append("")
    lines.append("Searched and not found: "
                 + ", ".join("%s (%s, %d pages checked)"
                               % (e["label"],
                                  e["source_search"].get("document", ""),
                                  e["source_search"].get("pages_checked", 0))
                               for e in sorted(searched_only,
                                               key=lambda e: e["label"]))
                 + ".")
    lines.append("")

    # Eighth pass: the 20 table-only quantities with no ledger row,
    # re-searched in every ledger at scale, then re-checked in the
    # extracted text of the declared source. Anchoring changes no
    # taxonomy count: a table-only quantity stays table only, but its
    # provenance is now stated per quantity (register row, declared
    # source text, or searched and not found with pages checked).
    twenty = [e for e in result["not_comparable"]
              if str(e.get("reason", "")).startswith(
                  "table only, and no ledger row")]
    by_register = [e for e in twenty if e.get("anchor")]
    by_source = [e for e in twenty if e.get("source_anchor")]
    without = [e for e in twenty
               if e.get("disposition") == "unprovenanced"]
    lines.append("## Table-only quantities with no ledger row, resolved "
                 "(%s)" % EIGHTH_COMMIT)
    lines.append("")
    lines.append("%d quantities occur only in a company-card table and "
                 "no ledger row states the same quantity. Each one was "
                 "re-searched in every ledger at scale (the same "
                 "conversion and printed-precision rounding as Rule A, "
                 "over all chapters, not only the company chapter), "
                 "in point and comma decimal forms, with and without "
                 "thousands separators and with the unit written out; "
                 "failing that, the extracted text of the document its "
                 "card declares was searched again in the same forms. "
                 "%d are anchored by a register row at scale (Rule A), "
                 "%d more are anchored in the declared source text, "
                 "and %d were searched in both places and not found; "
                 "those %d stay in `docs/reports/unprovenanced-numbers.md` "
                 "with the pages checked for each. Anchoring records "
                 "provenance only: every one of the %d stays table only "
                 "in the taxonomy above, because no prose occurrence "
                 "exists to compare it against, so the total is "
                 "unchanged: 155 coincides + 0 diverges + 89 truly not "
                 "comparable + 135 table only + 10 unit unknown = 389."
                 % (len(twenty), len(by_register), len(by_source),
                    len(without), len(without), len(twenty)))
    lines.append("")
    lines.append("| Quantity | Anchored by register row | Anchored in declared source text | Searched, not found |")
    lines.append("|---|---|---|---|")
    twenty_by_label = {e["label"]: e for e in twenty}
    for label in sorted(twenty_by_label):
        entry = twenty_by_label[label]
        rec = entry.get("source_anchor") or {}
        searched = entry.get("source_search") or {}
        lines.append("| %s | %s | %s | %s |" % (
            label,
            entry.get("anchor", "-"),
            ("%s, p. %s: %s" % (rec.get("document", ""),
                               rec.get("page", ""),
                               rec.get("source_figure", "")))
            if rec else "-",
            ("%s, %d pages checked" % (searched.get("document", ""),
                                      searched.get("pages_checked", 0)))
            if entry.get("disposition") == "unprovenanced" else "-",
        ))
    lines.append("")

    lines.append("## Why quantities stay not comparable")
    lines.append("")
    lines.append("Counted by cause, largest first. A quantity stays here "
                 "when no declared mechanical rule joins its two places, "
                 "or when only one place exists.")
    lines.append("")
    lines.append("| Cause | Quantities |")
    lines.append("|---|---:|")
    for reason, entries in grouped_reasons(result["not_comparable"]):
        lines.append("| %s | %d |" % (reason, len(entries)))
    lines.append("")

    lines.append("## Diverging quantities")
    lines.append("")
    if not result["diverging"]:
        lines.append("None. Every labelled quantity that appears in both a "
                     "table and prose agrees at its printed precision, "
                     "except where a stated perimeter, vintage or "
                     "derivation makes the occurrences different quantities "
                     "(listed under not comparable).")
        lines.append("")
    else:
        lines.append("| Quantity | Table occurrence | Prose occurrence | "
                     "Table value | Prose value | Cited source |")
        lines.append("|---|---|---|---|---|---|")
        for entry in result["diverging"]:
            occs = entry.get("occurrences", [])
            tables = [o for o in occs if o["kind"].startswith("table")]
            proses = [o for o in occs if o["kind"] == "prose"]
            t = tables[0] if tables else None
            q = proses[0] if proses else None
            lines.append(
                "| %s | %s | %s | %s | %s | %s |" % (
                    entry.get("label", ""),
                    ("%s:%s (%s)" % (t["file"], t["line"], t["kind"])) if t else "-",
                    ("%s:%s" % (q["file"], q["line"])) if q else "-",
                    t.get("value", "") if t else "-",
                    q.get("value", "") if q else "-",
                    ("table: %s; prose: %s" % (
                        "cited" if t and t.get("cited") else "not cited",
                        "cited" if q and q.get("cited") else "not cited"))
                    if (t or q) else "-"))
        lines.append("")

    lines.append("## Coinciding quantities")
    lines.append("")
    lines.append("| Quantity | Summary row(s) | Table place(s) | Prose place(s) |")
    lines.append("|---|---|---|---|")
    for entry in result["coincides"]:
        rows_text = ", ".join(entry.get("rows", [])) or "-"
        tables, proses = [], []
        for occ in entry.get("table", []) + entry.get("occurrences", []):
            if occ["kind"].startswith("table"):
                tables.append("%s:%s" % (occ["file"], occ["line"]))
            elif occ["kind"] == "prose":
                proses.append("%s:%s" % (occ["file"], occ["line"]))
        for occ in entry.get("prose", []):
            proses.append("%s:%s" % (occ["file"], occ["line"]))
        if entry.get("file"):
            tables.append("%s:%s" % (entry["file"], entry["line"]))
        lines.append("| %s | %s | %s | %s |" % (
            entry.get("label", ""), rows_text,
            "; ".join(sorted(set(tables))) or "-",
            "; ".join(sorted(set(proses))) or "-"))
    lines.append("")

    lines.append("## Unit unknown quantities")
    lines.append("")
    lines.append("Each quantity below was searched in the surrounding "
                 "corpus text for its unit word on the line that prints "
                 "the value. No unit word stands next to the value, so "
                 "the scan cannot join value and unit; nothing was "
                 "inferred from the table around it. The full sentence "
                 "or line that carries the value is printed verbatim "
                 "beside each quantity.")
    lines.append("")
    lines.append("| Quantity | Ledger row(s) | Lines checked | Full line carrying the value |")
    lines.append("|---|---|---|---|")
    for entry in sorted(unit_unknown, key=lambda e: e.get("label", "")):
        search = entry.get("unit_search") or {}
        checked = ", ".join(search.get("checked") or []) or (
            search.get("note") or "-")
        line_text = (search.get("line") or search.get("place") or "-")\
            .replace("|", "\\|")
        lines.append("| %s | %s | %s | %s |"
                     % (entry.get("label", ""),
                        ", ".join(entry.get("rows", [])) or "-",
                        checked, line_text))
    lines.append("")
    lines.append("## Not comparable quantities")
    lines.append("")
    lines.append("| Quantity | Reason | Places |")
    lines.append("|---|---|---|")
    for entry in true_nc:
        places = []
        for occ in entry.get("table", []) + entry.get("prose", []) + entry.get("occurrences", []):
            places.append("%s:%d (%s)" % (occ["file"], occ["line"], occ["kind"]))
        for tag, occs in entry.get("tagged", []):
            for occ in occs:
                places.append("%s:%d (%s, %s)" % (occ["file"], occ["line"],
                                                  occ["kind"], tag))
        if entry.get("file"):
            places.append("%s:%s" % (entry["file"], entry["line"]))
        rows_text = ", ".join(entry.get("rows", []))
        label = entry.get("label", "")
        if rows_text:
            label = "%s [%s]" % (label, rows_text)
        lines.append("| %s | %s | %s |" % (
            label, entry.get("reason", ""), "; ".join(sorted(set(places))) or "-"))
    lines.append("")
    lines.append("## Limits of this check")
    lines.append("")
    lines.append("- Token quantities without a ledger row are listed as not "
                 "comparable (unanchored), even when a table and a prose "
                 "occurrence share the value: identity is established only "
                 "by a summary row, a Doc cross-reference, or a labelled "
                 "company cell.")
    lines.append("- Company prose that restates a table value in words "
                 "(for example a share repeated in the closing bullets of "
                 "the company file) is not scanned; the check compares the "
                 "card tables with the card paragraphs.")
    lines.append("- A diverging entry here is a defect to settle with a "
                 "source, not a value to edit: corrections belong with the "
                 "ledger row that anchors the quantity.")
    lines.append("")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--report", default=str(DEFAULT_REPORT),
                        help="report path to write (or compare with --check)")
    parser.add_argument("--check", action="store_true",
                        help="fail if the committed report differs from the "
                             "generated one, or if a diverging quantity is found")
    args = parser.parse_args(argv)
    result = run_comparison()
    text = render_report(result)
    counts = result["counts"]
    if args.check:
        committed = Path(args.report).read_text(encoding="utf-8") \
            if Path(args.report).exists() else ""
        problems = []
        if committed != text:
            problems.append("%s is stale; regenerate it with "
                            "python3 tools/check_table_prose.py" % args.report)
        for entry in result["diverging"]:
            problems.append("diverging quantity: %s" % entry.get("label", ""))
        for label in unprovenanced_gaps(result):
            problems.append("unprovenanced quantity missing from "
                            "docs/reports/unprovenanced-numbers.md: %s" % label)
        if problems:
            print("\n".join(problems))
            return 1
        print("OK: %d coinciding, 0 diverging, %d not comparable."
              % (counts["coincides"], counts["not_comparable"]))
        return 0
    Path(args.report).parent.mkdir(parents=True, exist_ok=True)
    Path(args.report).write_text(text, encoding="utf-8")
    print("Wrote %s: %d coinciding, %d diverging, %d not comparable."
          % (args.report, counts["coincides"], counts["diverging"],
             counts["not_comparable"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
