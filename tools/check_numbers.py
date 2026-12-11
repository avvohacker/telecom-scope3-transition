#!/usr/bin/env python3
"""Check the numbers a chapter states against the files its source cards hold.

The source register answers one question: does the document exist, and is it the
file the card describes? It does not answer the next one: is the figure written
in the corpus the figure in that document? This tool answers the second.

The evidence is a ledger, `docs/numbers/<chapter>.json`. Each row holds the
number as the corpus prints it, the value in the source, the page and the unit
where the source states one, and the card that holds the file. A row is

  * `matches`        — the source states this value, in this unit, on this page;
  * `differs`        — the source does not state it, or states another value;
  * `not verifiable` — no source can settle it, and the row says why.

The tool checks the ledger against the chapter and the register:

  * every number with a unit in the chapter has a row, and every row quotes the
    chapter verbatim, so no figure is left unchecked and no row is invented;
  * each row names a card that declares the same SHA-256 as the evidence file,
    so the file read here is the file the register hashed;
  * a `matches` row must agree with its source value, or with the arithmetic
    formula it declares, so a figure cannot be quietly adjusted;
  * a row that quotes a printed line also names the line of the page text, and
    the tool checks that this line carries the quotation, so a locator becomes
    a proof a reader can follow without opening the document;
  * when the evidence file is in the workspace, the cell named by a `matches`
    row is read out of the workbook and compared with the row, so the value is
    not only copied from the ledger;
  * a value may instead come from text printed on a page (`via: page`): the
    row then names the recorded page, quotes the line that carries the value,
    and the checker confirms that the quoted line itself carries that value,
    so a page reading is checked as strictly as a cell reading.

The generated page is `docs/numbers.html`, built from the ledger. `--check`
compares the page with the ledger and writes nothing, which is how continuous
integration keeps the page from drifting.

Usage:
    python3 tools/check_numbers.py [--ledger PATH] [--page PATH] [--check]
    python3 tools/check_numbers.py --coverage docs/numbers-coverage.html [--check]
    python3 tools/check_numbers.py --substitutions docs/substitutions.html [--check]
    python3 tools/check_numbers.py --root DIR --check

Exit 0 when the ledger and the page are consistent, 1 otherwise.
"""

import argparse
import ast
import collections
import glob
import hashlib
import html
import json
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_LEDGER = os.path.join("docs", "numbers", "emission-factors.json")
DEFAULT_PAGE = os.path.join("docs", "numbers.html")
SUMMARY_REL = "docs/numbers/verification-summary.md"
# The site page that carries the row anchors. A number page links to it by the
# relative path computed in `main`, so a rebuild keeps the reader on the site.
ROWS_REL = "docs/rows.html"
SUMMARY_ANCHOR_RE = re.compile(
    r'<a id="row-([^"]+)" data-published="true"></a>')


VERDICTS = ("matches", "differs", "not verifiable")
KINDS = ("source", "arithmetic", "illustrative")
# How a source value is read out of its file: from a worksheet cell, or printed
# on a page of text. The field is `via` on the row, and the verifier checks the
# kind it names: a cell row must name sheet and cell, a page row must name the
# recorded page and quote the line that carries the value.
VIAS = ("cell", "page")
# Where a number comes from: read in a source, calculated by us, or invented for
# an example. A derived row must carry a formula written in row references, so
# the tool can rebuild it from the values of the rows it names.
ORIGINS = ("autonomous", "derived", "invented")
REFERENCE_RE = re.compile(r"\{([A-Za-z0-9._-]+)\}")

# The units the corpus panel uses. A number counts as a quantity only when one
# of these follows it, so years, section numbers and category labels are not
# forced into the ledger.
UNIT = r"kgCO2e|tCO2e|kWh|MWh|GWh|TWh|litres?|vehicle-kilometres?|tonne-kilometres?"
# The corpus writes a rate both ways: "kgCO2e per kilowatt-hour" in prose and
# "kgCO2e/kWh", "kgCO2e/L", "kgCO2e/t-km", "tCO2e/t" in an example. A shortened
# denominator must read as the same quantity, or the same figure counts twice,
# once as a row the ledger has and once as a quantity it has not reached.
PER = (r"kilowatt-hours?|communications sites?|kWh|MWh|GWh|TWh|tonne-kilometres?|tonne-km|t-km|tonnes?|t|litres?|litre|L|"
       r"vehicle-kilometres?|passenger-kilometres?|passenger-km|euros?|EUR|km")
TOKEN_RE = re.compile(
    r"(?P<num>\d[\d,]*(?:\.\d+)?)\s*(?P<unit>" + UNIT + r")"
    r"(?:\s*(?:per|/)\s*(?P<per>" + PER + r"))?(?![A-Za-z])"
)
SINGULAR = {
    "litres": "litre",
    "litre": "litre",
    "l": "litre",
    "vehicle-kilometres": "vehicle-kilometre",
    "vehicle-kilometre": "vehicle-kilometre",
    "tonne-kilometres": "tonne-kilometre",
    "tonne-kilometre": "tonne-kilometre",
    "tonne-km": "tonne-kilometre",
    "t-km": "tonne-kilometre",
    "tonnes": "tonne",
    "tonne": "tonne",
    "t": "tonne",
    "km": "kilometre",
    "kilometre": "kilometre",
    "passenger-km": "passenger-kilometre",
    "eur": "euro",
    "kilowatt-hour": "kwh",
    "kilowatt-hours": "kwh",
    "communications site": "site",
    "communications sites": "site",
}
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


# --------------------------------------------------------------------------
# Numbers and units
# --------------------------------------------------------------------------


def canonical_number(text):
    """Return a decimal number without thousands separators or trailing zeros."""
    if text is None:
        return None
    try:
        value = Decimal(str(text).replace(",", "").strip())
    except (InvalidOperation, AttributeError):
        return None
    return format(value.normalize(), "f")


def canonical_unit(unit, per=None):
    """Return a unit key such as `kgco2e per kwh`, singularised and lowercased."""
    if not unit:
        return None
    text = unit.strip().lower()
    if per:
        return SINGULAR.get(text, text) + " per " + SINGULAR.get(per.lower(), per.lower())
    # A ledger row writes the whole rate in one string ("kgCO2e per km"), and the
    # scanner writes it in two parts. Split the string so both reach one key, and
    # so "km" and "kilometre" are the same denominator.
    if " per " in text:
        head, _, tail = text.partition(" per ")
        return SINGULAR.get(head, head) + " per " + SINGULAR.get(tail, tail)
    return SINGULAR.get(text, text)


def scan_tokens(text):
    """Count the quantities of a text by (value, unit key)."""
    counts = collections.Counter()
    for match in TOKEN_RE.finditer(text):
        counts[(canonical_number(match.group("num")),
                canonical_unit(match.group("unit"), match.group("per")))] += 1
    return counts


def evaluate_formula(formula):
    """Return the value of a formula made of numbers, +, -, * and /."""
    tree = ast.parse(formula, mode="eval")

    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return Decimal(str(node.value))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -walk(node.operand)
        if isinstance(node, ast.BinOp):
            left, right = walk(node.left), walk(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                return left / right
        raise ValueError("formula uses an operator the checker does not allow: " + formula)

    return walk(tree)


def resolve_references(formula, rows_by_id, depth=0):
    """Replace {row-id} with the value that row records, and return the formula.

    An autonomous row contributes its source value, an invented row the value
    the chapter prints, a derived row the result of its own formula. A cycle or
    an unknown id is an error, not a zero.
    """
    def value_of(rid):
        if rid not in rows_by_id:
            raise ValueError("formula names row %r, which is not in the ledger" % rid)
        row = rows_by_id[rid]
        origin = row.get("origin")
        if origin == "derived":
            if depth > 6:
                raise ValueError("the formula of %s refers back to itself" % rid)
            nested = resolve_references(row.get("formula") or "", rows_by_id, depth + 1)
            return evaluate_formula(nested)
        if origin == "autonomous":
            number = canonical_number(row.get("source_value"))
        else:
            number = canonical_number(row.get("corpus_value"))
        if number is None:
            raise ValueError("row %r records no value to use" % rid)
        return Decimal(number)

    def replace(match):
        return format(value_of(match.group(1)), "f")

    return REFERENCE_RE.sub(replace, formula)


def round_to(value, places):
    """Round a Decimal half-up to the number of places the chapter prints."""
    quantum = Decimal(1).scaleb(-int(places))
    return value.quantize(quantum, rounding=ROUND_HALF_UP)


def decimals_of(text):
    """Return how many decimals a printed number shows, as in `0.13096` -> 5."""
    text = str(text).strip()
    if "e" in text.lower():
        text = format(Decimal(text), "f")
    return len(text.split(".")[1]) if "." in text else 0


def page_line_of(text, quote):
    """Return the 1-based line of a page text that carries a quotation, or None."""
    if not text or not quote:
        return None
    for number, line in enumerate(text.split("\n"), 1):
        if quote in line:
            return number
    return None


def page_line_carries_value(text, quote, canonical_source, radius=3):
    """True when the quotation sits in a window of the page that carries the value.

    The page reading of a `via: page` row, checked the way a cell reading is
    checked in the workbook: the number must come out of the recorded page
    text, not only out of the ledger. Many tables print one cell per line, so
    the label and its value sit on neighbouring lines; the search therefore
    covers the quoted line and the lines around it, but no further, so a
    value from another row of the page cannot settle this row. Quoted numbers
    are read with the same grouping the corpus prints (commas, a decimal
    point) and compared at the precision the source value shows, so a page
    that prints 240,827 carries the source value 240827, and one that prints
    0.14396 carries 0.14396.
    """
    line = page_line_of(text, quote)
    if line is None:
        return False
    lines = str(text).split("\n")
    start = max(0, line - 1 - radius)
    stop = min(len(lines), line + radius)
    for window_line in lines[start:stop]:
        for match in re.finditer(r"\d[\d,]*(?:\.\d+)?", window_line):
            found = canonical_number(match.group(0))
            if found is None:
                continue
            if same_at_printed_precision(found, canonical_source):
                return True
            # A table may print kilograms where the corpus keeps tonnes: the
            # same quantity divided by 1,000 carries the claimed value.
            if same_at_printed_precision(Decimal(found) / Decimal(1000), canonical_source):
                return True
    return False


def scope_tokens(text):
    """Return the Scope numbers a text names, as {'1', '2', '3', '1+2'}.

    The combined form is recognised in its printed variants (Scope 1+2,
    Scope 1, 2 and 3, Total Scopes 1 & 2); a combined token never also
    counts as its parts, so a page that prints only a combined total does
    not claim to print Scope 1 alone.
    """
    lowered = (text or "").lower()
    found = set()
    # A comma joins scopes only before another digit and no word, so the
    # comma of 'Scope 1, 2025 column' stays a separator of the sentence.
    # Years (2025, FY25) are not scopes: a scope number is one digit, and a
    # comma joins scopes only before a single scope digit, so the comma of
    # 'Scope 1, 2025 column' stays a separator of the sentence.
    for match in re.finditer(r"scopes?\s*(\d(?:\s*(?:\+|,|&|and\s+)\s*(?:scopes?\s*)?\d(?!\d))*)", lowered):
        parts = [re.sub(r"^scopes?\s*", "", part.strip()) for part in re.split(r"\+|,|&|\band\b", match.group(1)) if part.strip()]
        if parts == ["1", "2"]:
            found.add("1+2")
        else:
            found.update(parts)
    return found


def same_at_printed_precision(cell_value, printed):
    """Compare a stored number with a printed one at the precision of the print.

    Spreadsheets store 0.13096 as 0.13095999999999999. The document prints the
    factor to five decimals, so the comparison is made at five decimals; this
    compares what the source shows, not the binary noise behind it.
    """
    left = canonical_number(cell_value)
    right = canonical_number(printed)
    if left is None or right is None:
        return cell_value == printed
    places = decimals_of(printed)
    return round_to(Decimal(left), places) == round_to(Decimal(right), places)


# --------------------------------------------------------------------------
# Evidence files
# --------------------------------------------------------------------------


def read_xlsx_cell(path, sheet, cell):
    """Return the value of one cell of an .xlsx file, read with zipfile and XML."""
    with zipfile.ZipFile(path) as archive:
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        rels = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        targets = {rel.get("Id"): rel.get("Target") for rel in rels}
        sheet_path = None
        for node in workbook.find("{%s}sheets" % NS):
            if node.get("name") == sheet:
                rid = node.get("{%s}id" % "http://schemas.openxmlformats.org/officeDocument/2006/relationships")
                target = targets[rid]
                sheet_path = target.lstrip("/") if target.startswith("/") else "xl/" + target
                break
        if sheet_path is None:
            raise KeyError("workbook has no worksheet named %r" % sheet)
        try:
            shared_root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            strings = ["".join(t.text or "" for t in si.iter("{%s}t" % NS)) for si in shared_root]
        except KeyError:
            strings = []
        root = ET.fromstring(archive.read(sheet_path))
        for node in root.iter("{%s}c" % NS):
            if node.get("r") != cell:
                continue
            kind = node.get("t")
            value = node.find("{%s}v" % NS)
            inline = node.find("{%s}is" % NS)
            if kind == "s" and value is not None:
                return strings[int(value.text)]
            if kind == "inlineStr" and inline is not None:
                return "".join(t.text or "" for t in inline.iter("{%s}t" % NS))
            return value.text if value is not None else None
        raise KeyError("worksheet %r has no cell %r" % (sheet, cell))


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def load_card_digests(root):
    """Return {card id: sha256 declared in the card} for every source card."""
    digests = {}
    sources = os.path.join(root, "sources")
    for folder, _, files in os.walk(sources):
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            with open(os.path.join(folder, name), "r", encoding="utf-8", errors="replace") as handle:
                text = handle.read()
            card = re.search(r"^id\s*:\s*(\S+)", text, re.MULTILINE)
            digest = re.search(r"^sha256\s*:\s*\"?([0-9a-f]{64})\"?", text, re.MULTILINE)
            if card:
                digests[card.group(1)] = digest.group(1) if digest else None
    return digests


# --------------------------------------------------------------------------
# Validation
# --------------------------------------------------------------------------


def validate(ledger, chapter_text, card_digests, root=None, evidence=None, records=None):
    """Return a list of problems. Pure: the caller passes the text and digests.

    `evidence` maps an evidence id to the page text recorded for it, and
    `records` lists the ids of the data file when the chapter is a JSON record
    file rather than prose. Both are optional.
    """
    problems = []
    rows = ledger.get("rows") or []
    if not rows and not ledger.get("no_sourced_quantities"):
        return ["ledger has no rows"]

    seen_ids = set()
    covered = collections.defaultdict(set)

    for row in rows:
        rid = row.get("id") or "<no id>"
        for field in ("id", "kind", "corpus_text", "corpus_value", "unit", "verdict"):
            if not row.get(field):
                problems.append("%s: missing %s" % (rid, field))
        if rid in seen_ids:
            problems.append("%s: duplicate id" % rid)
        seen_ids.add(rid)
        if row.get("kind") not in KINDS:
            problems.append("%s: unknown kind %r" % (rid, row.get("kind")))
        if row.get("verdict") not in VERDICTS:
            problems.append("%s: unknown verdict %r" % (rid, row.get("verdict")))
            continue

        # The row must quote the chapter, and it must not quote a sentence that
        # six rows could claim.
        text = row.get("corpus_text") or ""
        if text and text not in chapter_text:
            problems.append("%s: corpus_text is not in the chapter: %r" % (rid, text))

        value = canonical_number(row.get("corpus_value"))
        unit = canonical_unit(row.get("unit"))
        if value is None:
            problems.append("%s: corpus_value is not a number: %r" % (rid, row.get("corpus_value")))
        if not unit:
            problems.append("%s: unit is empty" % rid)
        if value is not None and unit:
            covered[value].add(unit)

        # The card is the evidence. A row that names one must name a card that
        # declares the same digest as the file recorded at the top of the ledger.
        # A page row checked in a second file of the same ledger (via: page)
        # declares that file in its own file_sha256 instead, and the recorded
        # page text below is checked against the card that hashed that file.
        card = row.get("card")
        if card:
            if card not in card_digests:
                problems.append("%s: card %s is not in the register" % (rid, card))
            elif row.get("file") and row.get("via") != "page" and ledger.get("source_file_sha256") \
                    and card_digests.get(card) != ledger.get("source_file_sha256"):
                problems.append(
                    "%s: card %s declares %s but the ledger records the file as %s"
                    % (rid, card, card_digests.get(card), ledger.get("source_file_sha256")))
            if row.get("file_sha256") and card_digests.get(card) != row.get("file_sha256"):
                problems.append(
                    "%s: card %s declares %s but the row records the file as %s"
                    % (rid, card, card_digests.get(card), row.get("file_sha256")))
        elif row.get("kind") == "source":
            problems.append("%s: a source row needs a card" % rid)
        elif row.get("kind") == "arithmetic" and row.get("basis") != "illustrative" and not row.get("origin"):
            # Arithmetic on invented inputs has no card to name; the row says so
            # with basis: illustrative and must explain the inputs in its note.
            problems.append("%s: an arithmetic row needs a card, or basis: illustrative" % rid)
        if row.get("basis") == "illustrative" and not row.get("note"):
            problems.append("%s: an arithmetic row on invented inputs must say so in its note" % rid)

        # Where the number comes from. An autonomous number rests on a source.
        # A derived number rests on a formula written in row references. An
        # invented number rests on nothing, and says so.
        origin = row.get("origin")
        if origin is not None:
            if origin not in ORIGINS:
                problems.append("%s: unknown origin %r" % (rid, origin))
            elif origin == "autonomous":
                if not (row.get("card") or row.get("evidence")):
                    problems.append("%s: an autonomous row must name the source it was read in" % rid)
            elif origin == "invented":
                if row.get("kind") == "source":
                    problems.append("%s: an invented number cannot be a source row" % rid)
                if not (row.get("reason") or row.get("note")):
                    problems.append("%s: an invented row must say where the number comes from" % rid)
            elif origin == "derived":
                if not row.get("formula"):
                    problems.append("%s: a derived row needs a formula" % rid)
                elif not REFERENCE_RE.search(row["formula"]):
                    problems.append("%s: a derived formula must name the rows it uses, as {row-id}" % rid)

        places = row.get("round")

        if row.get("verdict") == "matches":
            if not row.get("page"):
                problems.append("%s: a matches row needs a page or a cell" % rid)
            if row.get("kind") == "source":
                source_value = canonical_number(row.get("source_value"))
                if source_value is None:
                    problems.append("%s: a matches source row needs source_value" % rid)
                elif value is not None:
                    left = Decimal(value)
                    right = Decimal(source_value)
                    if places is not None:
                        left, right = round_to(left, places), round_to(right, places)
                    if left != right:
                        problems.append("%s: corpus value %s does not match source value %s"
                                        % (rid, row.get("corpus_value"), row.get("source_value")))
            elif row.get("kind") == "arithmetic":
                if not row.get("formula"):
                    problems.append("%s: a matches arithmetic row needs a formula" % rid)
                elif row.get("origin") == "derived":
                    pass  # rebuilt from the rows it names, after this loop
                else:
                    try:
                        computed = evaluate_formula(row["formula"])
                    except (ValueError, SyntaxError, InvalidOperation, ZeroDivisionError) as exc:
                        problems.append("%s: cannot evaluate the formula: %s" % (rid, exc))
                    else:
                        if places is not None:
                            computed = round_to(computed, places)
                        if value is not None and computed != Decimal(value):
                            problems.append("%s: formula %s gives %s, not %s"
                                            % (rid, row["formula"], computed, row.get("corpus_value")))

        if row.get("verdict") == "differs" and not row.get("note"):
            problems.append("%s: a differs row must say what the source states" % rid)
        if row.get("verdict") == "differs" and row.get("kind") == "source":
            printed = canonical_number(row.get("source_value"))
            if printed is None:
                problems.append("%s: a differs source row must record the printed value in source_value" % rid)
            elif value is not None and printed == value:
                problems.append("%s: a differs row cannot print the corpus value" % rid)
        if row.get("verdict") == "not verifiable" and not row.get("reason"):
            problems.append("%s: a not verifiable row must say why" % rid)
        if row.get("verdict") == "not verifiable" and row.get("source_value"):
            problems.append("%s: a row the page does not settle must not record a source value" % rid)

        # Where the value was read: a worksheet cell, or text printed on a page.
        # The register must say which, and each kind carries its own locator.
        via = row.get("via")
        if via is not None:
            if via not in VIAS:
                problems.append("%s: unknown via %r (want 'cell' or 'page')" % (rid, via))
            elif via == "cell":
                if not (row.get("sheet") and row.get("cell")):
                    problems.append("%s: a cell row names its worksheet and cell" % rid)
                if row.get("evidence"):
                    problems.append("%s: a cell row is checked in the workbook, it needs no page of text" % rid)
            elif via == "page":
                if row.get("verdict") == "not verifiable":
                    # The page was opened and read, and the figure is not on it:
                    # the row says so, with the page it was read on and why it
                    # does not settle the value. A page row with no recorded
                    # text cannot be told apart from a row never checked.
                    if not row.get("cloud_page"):
                        problems.append("%s: a not verifiable page row names the page that was read" % rid)
                    if row.get("evidence"):
                        problems.append("%s: a not verifiable row records no page text" % rid)
                    if not row.get("reason"):
                        problems.append("%s: a not verifiable page row says why the page does not settle it" % rid)
                else:
                    if not row.get("evidence"):
                        problems.append("%s: a page row names the recorded page it was read on" % rid)
                if row.get("sheet") or row.get("cell"):
                    problems.append("%s: a page row has no worksheet cell" % rid)

        # A row whose evidence is a page of text: the quoted printed line must
        # sit in that page text, and the page text must come from the file the
        # card hashed.
        evidence_id = row.get("evidence")
        if evidence_id:
            entry = (evidence or {}).get(evidence_id)
            quote = row.get("quoted_line")
            if entry is None:
                problems.append("%s: evidence %r is not in the evidence file" % (rid, evidence_id))
                continue
            if not quote:
                problems.append("%s: an evidence row needs quoted_line" % rid)
            elif quote not in (entry.get("text") or ""):
                problems.append("%s: the quoted line is not in the recorded page text" % rid)
            if entry.get("sha256") != card_digests.get(card):
                problems.append("%s: the evidence page comes from %s but card %s declares %s"
                                % (rid, entry.get("sha256"), card, card_digests.get(card)))
            if str(entry.get("page")) != str(row.get("pdf_page")):
                problems.append("%s: the row names page %s but the evidence was taken from page %s"
                                % (rid, row.get("pdf_page"), entry.get("page")))
            # The line of the page, where the ledger claims one, must be the
            # line that carries the quotation. A locator that points at the
            # wrong line is worse than no locator: it looks checked.
            if row.get("page_line") is not None:
                expected = page_line_of(entry.get("text") or "", quote or "")
                if expected is None:
                    problems.append("%s: the page text holds no line that carries the quotation" % rid)
                elif str(row.get("page_line")) != str(expected):
                    problems.append("%s: the row names line %s of the page but the quotation is on line %s"
                                    % (rid, row.get("page_line"), expected))
            elif ledger.get("require_page_line"):
                problems.append("%s: the ledger requires the page line of every quotation" % rid)
            # A page reading must carry the value it claims, in the line it
            # quotes: the check a cell reading gets from the workbook, made on
            # the page text.
            if via == "page" and row.get("verdict") in ("matches", "differs") and quote:
                source = canonical_number(row.get("source_value"))
                if source is not None and not page_line_carries_value(entry.get("text") or "", quote, source):
                    problems.append(
                        "%s: the quoted line does not carry the source value %s"
                        % (rid, row.get("source_value")))
            # A matches page row also promises that its label is the page's:
            # a value can sit on the page under another row, and then the
            # figure matches but the label does not (the wrong-label case:
            # 31,853.30 printed as Scope 1, kept as Scope 1+2 market-based).
            # A single Scope named in the label must appear on the recorded
            # page. A combined Scope 1+2 must appear near the quoted value,
            # because a page can print that total for another row while this
            # value belongs to one Scope alone; the window is wider than the
            # value check above because tables print a label many lines
            # above its last value.
            if via == "page" and row.get("verdict") == "matches":
                page_text = entry.get("text") or ""
                label_scopes = scope_tokens(row.get("row_label") or "")
                printed_scopes = scope_tokens(page_text)
                for scope in sorted(label_scopes):
                    if scope == "1+2":
                        line = page_line_of(page_text, quote or "")
                        lines = page_text.split("\n")
                        window = ""
                        if line is not None:
                            window = "\n".join(lines[max(0, line - 11):line + 10])
                        if "1+2" not in scope_tokens(window):
                            problems.append(
                                "%s: the label names a combined Scope 1+2 but the quoted value "
                                "does not sit under one on the recorded page" % rid)
                    elif scope not in printed_scopes and not (
                            "1+2" in printed_scopes and scope in ("1", "2")):
                        problems.append(
                            "%s: the label names Scope %s but the recorded page does not print it"
                            % (rid, scope))

        if row.get("page_line") is not None and not evidence_id:
            problems.append("%s: a page line needs a page of recorded text" % rid)

        # When the file is here, read the cell: the value must come out of the
        # document, not only out of the ledger.
        if root and row.get("file") and row.get("sheet") and row.get("cell"):
            path = os.path.join(root, row["file"])
            if os.path.exists(path) and row.get("source_value"):
                try:
                    cell_value = read_xlsx_cell(path, row["sheet"], row["cell"])
                except (KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
                    problems.append("%s: cannot read %s!%s: %s" % (rid, row["sheet"], row["cell"], exc))
                else:
                    if not same_at_printed_precision(cell_value, row.get("source_value")):
                        problems.append("%s: cell %s!%s holds %r but the row records %r"
                                        % (rid, row["sheet"], row["cell"], cell_value, row.get("source_value")))

    # Completeness: a quantity of the chapter with no row is a figure nobody
    # checked, which is the defect this tool exists to prevent.
    for (value, unit), count in sorted(scan_tokens(chapter_text).items()):
        # A row covers the quantity when it records the same value and a unit
        # that starts with the scanned unit: the scanner cannot see a
        # denominator written after a comma, as in `11.0 MWh per site`.
        if not any(row_unit == unit or row_unit.startswith(unit + " per ")
                   for row_unit in covered.get(value, ())):
            problems.append("the chapter states %s %s %d time(s) and no row checks it"
                            % (value, unit, count))

    # A derived number is rebuilt from the rows its formula names, never taken
    # from the ledger. An unknown reference or a different result is a failure.
    rows_by_id = {row.get("id"): row for row in rows if row.get("id")}
    for row in rows:
        if row.get("origin") != "derived" or not row.get("formula"):
            continue
        rid = row["id"]
        try:
            computed = evaluate_formula(resolve_references(row["formula"], rows_by_id))
        except (ValueError, SyntaxError, InvalidOperation, ZeroDivisionError) as exc:
            problems.append("%s: cannot rebuild the derived value: %s" % (rid, exc))
            continue
        value = canonical_number(row.get("corpus_value"))
        if row.get("verdict") != "matches" or value is None:
            continue
        if row.get("round") is not None:
            computed = round_to(computed, row["round"])
        if computed != Decimal(value):
            problems.append("%s: the rows it names give %s, not %s"
                            % (rid, computed, row.get("corpus_value")))

    # The same rule for a record file: every record needs a row.
    if records is not None:
        used = [row.get("record") for row in rows]
        for record in records:
            if record not in used:
                problems.append("record %s has no row" % record)
        for name in used:
            if not name:
                problems.append("a row names no record of %s" % ledger.get("records_file"))
            elif name not in records:
                problems.append("row names record %r, which is not in %s"
                                % (name, ledger.get("records_file")))

    return problems


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------


def load_evidence(path):
    """Return {id: entry} from an evidence file, or {} when the ledger has none."""
    if not path or not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle).get("entries", {})


def load_record_ids(path):
    """Return the ids of a JSON list of records, or None when there is no file."""
    if not path or not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        return None
    return [record.get("id") for record in data if record.get("id")]


def verification_summary_ids(path=None):
    """Return the stable row anchors in the published-number summary."""
    path = path or os.path.join(ROOT, SUMMARY_REL)
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError:
        return set()
    return set(SUMMARY_ANCHOR_RE.findall(text))


def summarise(ledger):
    counts = collections.Counter(row.get("verdict") for row in ledger["rows"])
    kinds = collections.Counter(row.get("kind") for row in ledger["rows"])
    cells = sum(1 for row in ledger["rows"] if row.get("sheet") and row.get("cell"))
    pages = sum(1 for row in ledger["rows"] if row.get("via") == "page")
    return counts, kinds, cells, pages


def render(ledger, summary_ids=(), rows_href="rows.html"):
    counts, kinds, cells, pages = summarise(ledger)
    rows = ledger["rows"]
    total = len(rows)
    summary_ids = set(summary_ids)
    linked = False

    def e(text):
        return html.escape("" if text is None else str(text))

    cards = sorted({row["card"] for row in rows if row.get("card")})
    table = []
    for row in rows:
        verdict = row["verdict"]
        source = row.get("source_value")
        if source is not None:
            source_html = "<code>%s</code>" % e(source)
        elif row.get("formula"):
            source_html = '<span class="small">%s</span>' % e(row["formula"])
        else:
            source_html = '<span class="small">not stated</span>'
        card = row.get("card")
        if card:
            card_html = '<a href="sources.html">%s</a>' % e(card)
        else:
            card_html = '<span class="small">no card</span>'
        detail = e(row.get("row_label") or "")
        if row.get("quoted_line"):
            quoted = "&ldquo;%s&rdquo;" % e(row["quoted_line"])
            if row.get("page_line") is not None:
                quoted += ' <span class="small">line %s</span>' % e(row["page_line"])
            detail = quoted + ("<br>" + detail if detail else "")
        note_html = e(row.get("note") or row.get("reason") or "")
        if row.get("chain"):
            note_html += '<br><span class="small">Chain: %s</span>' % e(row["chain"])
        summary_link = ""
        if row.get("id") in summary_ids:
            linked = True
            summary_link = (
                '<sup class="summary-link"><a href="%s#row-%s"'
                ' title="Summary note for row %s: card, page and evidence type">note</a></sup>'
                % (e(rows_href), e(row["id"]), e(row["id"])))
        table.append(
            "        <tr data-verdict=\"%s\" data-ledger-row=\"%s\">\n"
            "          <td class=\"value-cell\"><code>%s</code>%s</td>\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "          <td>%s<br><span class=\"small\">%s</span></td>\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "        </tr>" % (
                e(verdict), e(row.get("id") or ""), e(row["corpus_value"]), summary_link,
                e(row["unit"]), source_html, e(row.get("page") or ""), detail,
                card_html, e(verdict), note_html))

    findings = [row for row in rows if row["verdict"] in ("differs", "not verifiable")]
    finding_items = []
    for row in findings:
        label = "Differs" if row["verdict"] == "differs" else "Not verifiable"
        finding_items.append(
            "        <li><strong>%s</strong> — <code>%s</code> %s: %s</li>"
            % (label, e(row["corpus_value"]), e(row["unit"]), e(row.get("note") or row.get("reason") or "")))


    page = (
        "<!doctype html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        "  <meta charset=\"utf-8\">\n"
        "  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "  <title>Number check · Emission factors · Scope 3 in Telecommunications</title>\n"
        "  <meta name=\"description\" content=\"Each number of the emission-factors chapter, the value in the source document, the worksheet or page where it sits, and the card that holds the file.\">\n"
        "  <link rel=\"canonical\" href=\"https://avvohacker.github.io/telecom-scope3-transition/numbers.html\">\n"
        "  <meta property=\"og:type\" content=\"website\">\n"
        "  <meta property=\"og:title\" content=\"Number check · Emission factors\">\n"
        "  <meta property=\"og:url\" content=\"https://avvohacker.github.io/telecom-scope3-transition/numbers.html\">\n"
        "  <link rel=\"stylesheet\" href=\"assets/style.css?v=20261209a\">\n"
        "</head>\n"
        "<body>\n"
        "  <header class=\"site-header\">\n"
        "    <a class=\"site-title\" href=\"index.html\">Scope 3 in Telecommunications</a>\n"
        "    <nav>\n"
        "      <a href=\"findings.html\">Findings</a>\n"
        "      <a href=\"verification.html\">Verification</a>\n"
        "      <a href=\"estimates.html\">Estimates</a>\n"
        "      <a href=\"method.html\">Method</a>\n"
        "      <a href=\"corpus.html\">Corpus</a>\n"
        "      <a href=\"sources.html\">Sources</a>\n"
        "      <a href=\"data.html\">Data</a>\n"
        "      <a href=\"gaps.html\">Gaps</a>\n"
        "      <a href=\"search.html\">Search</a>\n"
        "      <a href=\"about.html\">About</a>\n"
        "    </nav>\n"
        "  </header>\n"
        "\n"
        "  <main>\n"
        "    <p class=\"kicker\">Numbers · Emission factors</p>\n"
        "    <h1>Every factor in the emission-factors chapter, against the source</h1>\n"
        "    <p class=\"lede\">The register says a document exists and the file is the one described. This page says something else: for each number in <a href=\"corpus.html\">S3-TEL-04, Emission factors</a>, the value the source states, the worksheet or page where it sits, the unit, and the card that holds the file. A number the source does not state is reported, not corrected in the chapter.</p>\n"
        "\n"
        "    <section>\n"
        "      <h2>Result for this chapter</h2>\n"
        "      <p>Checked on %s against the file held by card <code>%s</code>, SHA-256 <code>%s</code>. %d rows: %d match the source, %d differ, %d cannot be verified. %d rows name a worksheet cell; the rest are arithmetic on the factors above them.</p>\n"
        "      <p class=\"small\">The evidence file is a workbook of 40 worksheets, so the locator is a worksheet and a cell rather than a page number. The workbook is not republished here: it stays with the publisher, and the card records its hash.</p>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>Rows</h2>\n"
        "      <div class=\"table-scroll\">\n"
        "        <table class=\"company-table\" id=\"numbers-table\">\n"
        "          <thead>\n"
        "            <tr>\n"
        "              <th scope=\"col\">In the corpus</th>\n"
        "              <th scope=\"col\">Unit</th>\n"
        "              <th scope=\"col\">In the source</th>\n"
        "              <th scope=\"col\">Where</th>\n"
        "              <th scope=\"col\">Card</th>\n"
        "              <th scope=\"col\">Verdict</th>\n"
        "              <th scope=\"col\">Note</th>\n"
        "            </tr>\n"
        "          </thead>\n"
        "          <tbody>\n"
        "%s\n"
        "          </tbody>\n"
        "        </table>\n"
        "      </div>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>What does not match</h2>\n"
        "      <ul>\n"
        "%s\n"
        "      </ul>\n"
        "      <p class=\"small\">The chapter is not edited to make these rows agree. A figure that differs stays in the corpus with the correction recorded here, so a reader can see both the claim and the evidence, and the next release can carry the change with its own note.</p>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>How the check works</h2>\n"
        "      <p>The ledger is <code>%s</code>. It holds one row per quantity, and <code>tools/check_numbers.py</code> refuses to pass when a quantity of the chapter has no row, when a row quotes a sentence the chapter does not contain, when a row names a card whose SHA-256 is not the file recorded in the ledger, when a <code>matches</code> row disagrees with its source value or with its own formula, or when a cell read from the workbook disagrees with the row. The page above is generated from the ledger, and <code>--check</code> fails when the committed page and the ledger drift apart.</p>\n"
        "      <p class=\"small\">A row marked <em>not verifiable</em> is not a failure of the source: it is a number no source can settle, and the row says which one and why.</p>\n"
        "    </section>\n"
        "\n"
        "    <footer>\n"
        "      <p>Version 0.6 · 4 December 2026 · <a href=\"https://github.com/avvohacker/telecom-scope3-transition/blob/main/LICENSE\">All rights reserved</a>.</p>\n"
        "      <p><a href=\"data.html\">Data</a> · <a href=\"cite.html\">Cite</a> · <a href=\"verification.html\">Verification register</a> · <a href=\"method.html\">Method</a></p>\n"
        "    </footer>\n"
        "  </main>\n"
        "</body>\n"
        "</html>\n"
    ) % (
        e(ledger.get("checked_on")), e(", ".join(cards)), e(ledger.get("source_file_sha256")), total,
        counts.get("matches", 0), counts.get("differs", 0), counts.get("not verifiable", 0),
        cells, "\n".join(table), "\n".join(finding_items), e(ledger.get("chapter")),
    )
    # The chapter key and title belong in the prose, so format them in.
    page = page.replace(
        "S3-TEL-04, Emission factors",
        "%s, %s" % (e(ledger.get("chapter_key")), e(ledger.get("chapter_title"))))

    # A ledger that checks a record file, or that proves its values with a page
    # of text rather than a worksheet cell, brings its own wording for the page.
    meta = ledger.get("page") or {}
    for pattern, value in (
        (r"<title>.*?</title>", "<title>%s</title>" % e(meta.get("title"))),
        (r'<p class="kicker">.*?</p>', '<p class="kicker">%s</p>' % e(meta.get("kicker"))),
        (r"<h1>.*?</h1>", "<h1>%s</h1>" % e(meta.get("heading"))),
        (r'<p class="lede">.*?</p>', '<p class="lede">%s</p>' % e(meta.get("lede"))),
    ):
        if meta.get("title"):
            page = re.sub(pattern, value.replace("\\", "\\\\"), page, count=1, flags=re.S)

    if cells and pages:
        detail = ("%d rows name a worksheet cell, %d rows are read on a printed page "
                  "(via: page, with the line that carries the value quoted); "
                  "the rest are arithmetic on the factors above them, "
                  "or an input the chapter marks illustrative." % (cells, pages))
    elif cells:
        detail = ("%d rows name a worksheet cell; the rest are arithmetic on the factors above them, "
                  "or an input the chapter marks illustrative." % cells)
    else:
        detail = ("Every row quotes the printed line it rests on; the tool checks that line against the "
                  "page text recorded for it, and the page text against the hash the card declares.")
    if meta.get("note"):
        page = re.sub(r'      <p class="small">The evidence file is a workbook.*?</p>',
                      '      <p class="small">%s</p>' % e(meta["note"]), page, count=1, flags=re.S)
    context = meta.get("context") or ("against the file held by card <code>%s</code>, SHA-256 <code>%s</code>"
                                      % (e(", ".join(cards)), e(ledger.get("source_file_sha256"))))
    stats = ("      <p>Checked on %s %s. %d rows: %d match the source, %d differ, "
             "%d cannot be verified. %s</p>" % (
                 e(ledger.get("checked_on")), context, total, counts.get("matches", 0),
                 counts.get("differs", 0), counts.get("not verifiable", 0), detail))
    page = re.sub(r"      <p>Checked on .*?</p>", stats.replace("\\", "\\\\"), page, count=1, flags=re.S)
    if linked:
        page = page.replace(
            "      </div>\n    </section>\n\n    <section>\n      <h2>What does not match",
            "      </div>\n"
            "      <p class=\"small\">A superscript <strong>note</strong> on a published number "
            "opens its row in the <a href=\"%s\">row table</a> on this site, with the card, "
            "page and evidence type.</p>\n"
            "    </section>\n\n    <section>\n      <h2>What does not match" % e(rows_href),
            1)
    return page


# --------------------------------------------------------------------------
# Coverage of the whole corpus
# --------------------------------------------------------------------------

# One row per chapter, so a chapter with no ledger is visible instead of
# missing. Nothing is covered unless every quantity in the chapter is checked
# against a source or a formula, and no row of its ledger is unsourced.
#
# The documents with no unit-bearing quantity are not a backlog. Each was
# read on 2026-12-10 for an operator total for 2025 (a number attributed to
# a named company for 2025), and none prints one
# (docs/decisions/2026-12-10-nineteen-without-figures-operator-totals.md).
# They are method, regulation, sector-context or reference documents, so
# they are listed apart and are never a denominator of the coverage figure:
# the headline counts only the documents that carry figures. The check
# fails when a document below acquires a quantity, or when a document with
# no figures is not listed here, so regenerating the page cannot quietly
# move a method document into the figures group.
METHOD_DOCUMENTS = {
    "corpus/00-telecom-value-chain.md": (
        "Sector context",
        "Industry and national shares only, including 29.5 MtCO2e for France [ADEME-ARCEP, p. 4]; no company's 2025 emissions total."),
    "corpus/01-scopes-boundaries-consolidation.md": (
        "Method (boundaries)",
        "Definitions of Scopes 1 to 3 and consolidation approaches; no company figure."),
    "corpus/02-scope3-categories.md": (
        "Method (categories)",
        "The 15 categories and their telecom relevance; no company figure."),
    "corpus/03-data-quality-uncertainty.md": (
        "Method (data quality)",
        "Data-quality indicators and screening thresholds; no company total."),
    "corpus/05-cat1-purchased-goods-services.md": (
        "Method (Category 1)",
        "Category share only (about 37% of Scope 3 in the GSMA 2026 analysis); no operator total."),
    "corpus/06-cat2-capital-goods.md": (
        "Method (Category 2)",
        "Category share only (about 15% of operator Scope 3 in the GSMA 2026 analysis); no operator total."),
    "corpus/08-other-upstream.md": (
        "Method (Categories 4 to 8)",
        "Definitions and boundary rules for transport, waste, travel, commuting and leased assets; no company figure."),
    "corpus/09-downstream-non-use.md": (
        "Method (Categories 9, 10, 12 to 14)",
        "Definitions and boundary rules for downstream categories other than use; no company figure."),
    "corpus/11-cat15-investments.md": (
        "Method (Category 15)",
        "Category share only (around 10% of Scope 3 where it applied, GSMA 2026); no operator total."),
    "corpus/14-circular-economy.md": (
        "Method and practice (circular economy)",
        "One attributed 2025 count in devices, not emissions (Deutsche Telekom refurbished devices), and global avoided-emission ranges that are not operator-specific; no operator total."),
    "corpus/15-supplier-engagement.md": (
        "Method (supplier engagement)",
        "Category 1 and 2 shares only (about 37% and 15%, GSMA 2026); no operator total."),
    "corpus/16-target-setting-sbti.md": (
        "Method and rule set (SBTi)",
        "Target-setting rules and thresholds; no company's emissions total."),
    "corpus/17-transition-plan-frameworks.md": (
        "Method (plan frameworks)",
        "Disclosure frameworks (TPT, IFRS S2, GHG Protocol, ISO 14064-1); no company figure."),
    "corpus/18-transition-plan-components.md": (
        "Method (plan components)",
        "Levers, capital expenditure and governance; quantities are stated in words, with no operator total."),
    "corpus/19-measurement-workflow.md": (
        "Method (workflow)",
        "The annual measurement cycle and its controls; no company total."),
    "corpus/21-enablement-avoided-emissions.md": (
        "Method (avoided emissions, outside the inventory)",
        "Outside Scopes 1, 2 and 3 by definition, because avoided emissions are not deducted from them; no operator total."),
    "corpus/22-csrd-esrs-2026.md": (
        "Regulation (CSRD/ESRS 2026)",
        "Disclosure rules and thresholds; no company emissions total."),
    "corpus/23-esrs-e1-1-transition-plan.md": (
        "Regulation (ESRS E1-1)",
        "Transition-plan disclosure requirements; no company figure."),
    "corpus/reference/glossary.md": (
        "Reference (glossary)",
        "Definitions of terms; no company figure."),
}


def method_document_problems(rows, method_documents=None):
    """Return problems with the method list, given coverage rows. Pure.

    A method document must still carry no quantity the scanner counts, and
    every document with no figures must be on the list. Either breach means
    the page would count a method document as a document with figures, or
    hide a document with no figures in the wrong list.
    """
    if method_documents is None:
        method_documents = METHOD_DOCUMENTS
    problems = []
    by_chapter = {row["chapter"]: row for row in rows}
    for chapter in sorted(method_documents):
        row = by_chapter.get(chapter)
        if row is None:
            problems.append(
                "%s is listed as a method document but is not in the corpus" % chapter)
        elif row["quantities"] or row["verdict"] != "no figures":
            problems.append(
                "%s is listed as a method document but now carries %d unit-bearing "
                "quantities (verdict %s); read it for an operator total, check it "
                "in a ledger, and remove it from the method list"
                % (chapter, row["quantities"], row["verdict"]))
    for row in rows:
        if row["verdict"] == "no figures" and row["chapter"] not in method_documents:
            problems.append(
                "%s has no figures but is not in the method list; read it for an "
                "operator total and list it as a method document with its reason"
                % row["chapter"])
    return problems

def coverage_table(entries):
    """Return one summary row per chapter.

    entries: list of {chapter, text, ledger} where ledger may be None.
    A partial chapter is one that has a ledger but still holds a quantity no
    source settles, invented figures or quantities with no row at all.
    """
    out = []
    for entry in entries:
        tokens = scan_tokens(entry["text"])
        row = {
            "chapter": entry["chapter"],
            "quantities": len(tokens),
            "verified": 0,
            "unverifiable": 0,
            "missing": 0,
            "unsourced_rows": 0,
            "invented": 0,
            "ledger": entry.get("ledger_path"),
            "page": entry.get("page"),
            "reason": "",
        }
        ledger = entry.get("ledger")
        if not row["quantities"]:
            # A document with no unit-bearing quantity has nothing to check, so it
            # is not waiting for a ledger: the verdict says so instead of leaving
            # it in the same state as a chapter nobody has started.
            row["verdict"] = "no figures"
            out.append(row)
            continue
        if ledger is None:
            row["verdict"] = "none"
            out.append(row)
            continue
        def invented_row(item):
            return item.get("origin") == "invented" or item.get("kind") == "illustrative"

        by_quantity = collections.defaultdict(set)
        rows_by_quantity = collections.defaultdict(list)
        for item in ledger["rows"]:
            value = canonical_number(item.get("corpus_value"))
            unit = canonical_unit(item.get("unit"))
            if value is not None and unit:
                by_quantity[(value, unit)].add(item.get("verdict"))
                rows_by_quantity[(value, unit)].append(item)
        for key in tokens:
            verdicts = by_quantity.get(key, set())
            if verdicts & {"matches", "differs"}:
                row["verified"] += 1
            elif verdicts == {"not verifiable"}:
                row["unverifiable"] += 1
            else:
                row["missing"] += 1
            # A quantity stands on an example alone when every row that carries it
            # is invented. That is the count the reader needs: how much of this
            # document rests on figures we chose rather than figures we read.
            holders = rows_by_quantity.get(key, [])
            if holders and all(invented_row(item) for item in holders) \
                    and not (verdicts & {"matches", "differs"}):
                row["invented"] += 1
        row["unsourced_rows"] = sum(
            1 for item in ledger["rows"] if item.get("verdict") == "not verifiable")
        # Why a document is not covered, in a short phrase: a figure the ledger
        # has not reached, a source that could not be opened, or a figure the
        # chapter invents. The last two are different problems for the reader.
        invented = sum(1 for item in ledger["rows"] if invented_row(item))
        unread = sum(1 for item in ledger["rows"]
                     if item.get("verdict") == "not verifiable" and not invented_row(item))
        reasons = []
        if row["missing"]:
            reasons.append("no row")
        if unread:
            reasons.append("unread source")
        if invented:
            reasons.append("invented factors")
        row["reason"] = "mixed" if len(reasons) > 1 else (reasons[0] if reasons else "")
        if row["quantities"] and not row["missing"] and not row["unverifiable"] \
                and not row["unsourced_rows"]:
            row["verdict"] = "covered"
        elif row["verified"] or row["unverifiable"] or row["missing"]:
            row["verdict"] = "partial"
        else:
            row["verdict"] = "none"
        out.append(row)
    return out


def render_coverage(rows, method_documents=None):
    if method_documents is None:
        method_documents = METHOD_DOCUMENTS
    counts = collections.Counter(row["verdict"] for row in rows)
    with_ledger = sum(1 for row in rows if row["ledger"])
    # The headline denominator is the documents that carry figures. A method
    # document cannot print an operator total, so counting it here would make
    # the coverage figure say a backlog exists where by nature there is none.
    with_figures = [row for row in rows if row["verdict"] != "no figures"]
    method_rows = [row for row in rows if row["verdict"] == "no figures"]
    quantities = sum(row["quantities"] for row in rows)
    verified = sum(row["verified"] for row in rows)
    unverifiable = sum(row["unverifiable"] for row in rows)
    invented_quantities = sum(row["invented"] for row in rows)

    def e(text):
        return html.escape("" if text is None else str(text))

    def name_of(row):
        if row["page"]:
            # The page sits in docs/ beside the ledgers' pages, so the link is a
            # file name and not a path from the repository root.
            return '<a href="%s"><code>%s</code></a>' % (e(os.path.basename(row["page"])), e(row["chapter"]))
        return "<code>%s</code>" % e(row["chapter"])

    table = []
    for row in with_figures:
        table.append(
            "        <tr data-verdict=\"%s\">\n"
            "          <td>%s</td>\n"
            "          <td>%d</td>\n"
            "          <td>%d</td>\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "        </tr>" % (
                e(row["verdict"]), name_of(row), row["quantities"], row["verified"],
                str(row["unverifiable"]) if row["ledger"] else "&mdash;",
                str(row["invented"]) if row["ledger"] else "&mdash;",
                e(row.get("reason")) if row.get("reason") else "&mdash;", e(row["verdict"])))
    method_table = []
    for row in method_rows:
        kind, reason = method_documents.get(row["chapter"], ("Method or context", "No operator total for 2025 was found in the text (read 2026-12-10)."))
        method_table.append(
            "        <tr data-verdict=\"no figures\">\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "          <td>No</td>\n"
            "          <td>%s</td>\n"
            "        </tr>" % (
                name_of(row), e(kind), e(reason)))

    return (
        "<!doctype html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        "  <meta charset=\"utf-8\">\n"
        "  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "  <title>Number coverage · Scope 3 in Telecommunications</title>\n"
        "  <meta name=\"description\" content=\"One row per document with figures: how many it holds, how many are checked against a source, and how many no source settles. Method and context documents are listed apart.\">\n"
        "  <link rel=\"canonical\" href=\"https://avvohacker.github.io/telecom-scope3-transition/numbers-coverage.html\">\n"
        "  <meta property=\"og:type\" content=\"website\">\n"
        "  <meta property=\"og:title\" content=\"Number coverage\">\n"
        "  <meta property=\"og:url\" content=\"https://avvohacker.github.io/telecom-scope3-transition/numbers-coverage.html\">\n"
        "  <link rel=\"stylesheet\" href=\"assets/style.css?v=20261209a\">\n"
        "</head>\n"
        "<body>\n"
        "  <header class=\"site-header\">\n"
        "    <a class=\"site-title\" href=\"index.html\">Scope 3 in Telecommunications</a>\n"
        "    <nav>\n"
        "      <a href=\"findings.html\">Findings</a>\n"
        "      <a href=\"verification.html\">Verification</a>\n"
        "      <a href=\"estimates.html\">Estimates</a>\n"
        "      <a href=\"method.html\">Method</a>\n"
        "      <a href=\"corpus.html\">Corpus</a>\n"
        "      <a href=\"sources.html\">Sources</a>\n"
        "      <a href=\"data.html\">Data</a>\n"
        "      <a href=\"gaps.html\">Gaps</a>\n"
        "      <a href=\"search.html\">Search</a>\n"
        "      <a href=\"about.html\">About</a>\n"
        "    </nav>\n"
        "  </header>\n"
        "\n"
        "  <main>\n"
        "    <p class=\"kicker\">Numbers · Coverage</p>\n"
        "    <h1>Number coverage, chapter by chapter</h1>\n"
        "    <p class=\"lede\">The documents that carry figures have a row in the first table: the number of unit-bearing quantities the scanner finds, how many of them are checked against a source or a formula, how many no source settles, and the verdict for the document. A document with no ledger shows the verdict <code>none</code>. The method and context documents, which contain no unit-bearing quantity and print no operator total for 2025, are listed apart in the second table with the reason for each.</p>\n"
        "\n"
        "    <section>\n"
        "      <h2>Result</h2>\n"
        "      <p><strong>%d covered out of %d with figures</strong> (%d partial, %d with no ledger), and %d documents of method or context with no unit-bearing quantity at all. Across the corpus the scanner finds %d unit-bearing quantities, %d of them checked, %d with no source that settles them, and %d that stand on an example of our own and on nothing else.</p>\n"
        "      <p class=\"small\">An invented figure that has a published cell beside it is listed, with the example result a substitution would change, in <a href=\"substitutions.html\">substitutions.html</a>; that page changes no verdict. A chapter is <code>covered</code> only when every quantity in it is checked and its ledger holds no unsourced row. An invented figure keeps a chapter at <code>partial</code> even when every other number matches, because an example is not evidence. The reason column says what keeps a document short: <code>invented factors</code> is a worked example of our own, <code>unread source</code> is a document no one could open, <code>no row</code> is a figure the ledger has not reached, and <code>mixed</code> is more than one of the three.</p>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>Documents with figures</h2>\n"
        "      <p class=\"small\">These %d documents carry unit-bearing quantities, so a ledger can check them. %d are covered and %d are partial.</p>\n"
        "      <div class=\"table-scroll\">\n"
        "        <table class=\"company-table\" id=\"coverage-table\">\n"
        "          <thead>\n"
        "            <tr>\n"
        "              <th scope=\"col\">Chapter</th>\n"
        "              <th scope=\"col\">Quantities</th>\n"
        "              <th scope=\"col\">Checked</th>\n"
        "              <th scope=\"col\">No source</th>\n"
        "              <th scope=\"col\">Invented</th>\n"
        "              <th scope=\"col\">Reason</th>\n"
        "              <th scope=\"col\">Verdict</th>\n"
        "            </tr>\n"
        "          </thead>\n"
        "          <tbody>\n"
        "%s\n"
        "          </tbody>\n"
        "        </table>\n"
        "      </div>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>Method and context documents (no figures)</h2>\n"
        "      <p class=\"small\">These %d documents carry no unit-bearing quantity and print no operator total for 2025, so no ledger can check them and they are not part of the coverage figure above. Each was read on 2026-12-10 for an operator total; the reading is recorded in <code>docs/decisions/2026-12-10-nineteen-without-figures-operator-totals.md</code>.</p>\n"
        "      <div class=\"table-scroll\">\n"
        "        <table class=\"company-table\" id=\"method-table\">\n"
        "          <thead>\n"
        "            <tr>\n"
        "              <th scope=\"col\">Document</th>\n"
        "              <th scope=\"col\">Type</th>\n"
        "              <th scope=\"col\">Operator total for 2025?</th>\n"
        "              <th scope=\"col\">Why it has no figures</th>\n"
        "            </tr>\n"
        "          </thead>\n"
        "          <tbody>\n"
        "%s\n"
        "          </tbody>\n"
        "        </table>\n"
        "      </div>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>How the table is built</h2>\n"
        "      <p>The tables are generated by <code>tools/check_numbers.py --coverage</code> from the corpus and from the ledgers listed in <code>docs/numbers/ledgers.json</code>. The quantity count comes from the same scanner the check uses, so the numbers here and the numbers the check counts cannot drift. <code>--check</code> fails when the committed page and the ledgers disagree, when a method document acquires a unit-bearing quantity, or when a document with no figures is not listed as a method document, and a document with figures and no ledger is shown at once instead of staying invisible.</p>\n"
        "      <p class=\"small\">A document with figures and no ledger shows the verdict <code>none</code>. A method document has nothing to check; the second table holds it apart so it cannot be read as a document still waiting for a ledger.</p>\n"
        "    </section>\n"
        "\n"
        "    <footer>\n"
        "      <p>Version 0.6 · 4 December 2026 · <a href=\"https://github.com/avvohacker/telecom-scope3-transition/blob/main/LICENSE\">All rights reserved</a>.</p>\n"
        "      <p><a href=\"data.html\">Data</a> · <a href=\"cite.html\">Cite</a> · <a href=\"verification.html\">Verification register</a> · <a href=\"method.html\">Method</a></p>\n"
        "    </footer>\n"
        "  </main>\n"
        "</body>\n"
        "</html>\n"
    ) % (
        counts.get("covered", 0), len(with_figures), counts.get("partial", 0),
        counts.get("none", 0), counts.get("no figures", 0), quantities, verified,
        unverifiable, invented_quantities, len(with_figures),
        counts.get("covered", 0), counts.get("partial", 0), "\n".join(table),
        counts.get("no figures", 0), "\n".join(method_table))


# --------------------------------------------------------------------------
# Substitutions: invented figures that could take a published value
# --------------------------------------------------------------------------

# A page of choices, not of status. Every invented figure of the corpus is
# either paired with a published value for the same quantity, or shown with the
# reason it has none. Two kinds of source are read: a cell of a workbook, and a
# page of a report the register holds. The second kind is what tells a figure
# that no document states from a figure that is published and not registered.
# No ledger is edited and no verdict moves.

UNITS = {
    "kgco2e": ("co2e", Decimal(1)),
    "tco2e": ("co2e", Decimal(1000)),
    "kwh": ("energy", Decimal(1)),
    "mwh": ("energy", Decimal(1000)),
    "gwh": ("energy", Decimal(1000000)),
    "tonne": ("mass", Decimal(1)),
    "t": ("mass", Decimal(1)),
}
DENOMINATORS = {
    "kwh": ("energy", Decimal(1)),
    "mwh": ("energy", Decimal(1000)),
    "gwh": ("energy", Decimal(1000000)),
    "km": ("distance", Decimal(1)),
    "kilometre": ("distance", Decimal(1)),
    "vehicle-kilometre": ("distance", Decimal(1)),
    "passenger-kilometre": ("distance", Decimal(1)),
    "tonne-kilometre": ("freight", Decimal(1)),
    "tonne": ("mass", Decimal(1)),
    "t": ("mass", Decimal(1)),
    "euro": ("currency", Decimal(1)),
    "site": ("site", Decimal(1)),
}
CANDIDATE_RE = re.compile(r"\bCAND\b")
GAP_STATUS = ("no published value", "published, not registered")


def rate_of(unit):
    """Return the dimensions and factors of a unit such as `kgCO2e per kWh`."""
    key = canonical_unit(unit)
    if key == "ratio":
        # A dimensionless ratio, such as a power usage effectiveness, is a
        # quantity in its own right: both sides carry the same empty dimension.
        return "ratio", Decimal(1), "ratio", Decimal(1)
    if not key or " per " not in key:
        raise ValueError("unit %r is not a rate" % unit)
    numerator, _, denominator = key.partition(" per ")
    if numerator not in UNITS:
        raise ValueError("unit %r has no numerator the page can compare" % unit)
    if denominator not in DENOMINATORS:
        raise ValueError("unit %r has a denominator the page cannot compare" % unit)
    num_dim, num_factor = UNITS[numerator]
    den_dim, den_factor = DENOMINATORS[denominator]
    return num_dim, num_factor, den_dim, den_factor


def in_printed_units(value, printed, real):
    """Return a published value expressed in the units the figure prints."""
    p_num_dim, p_num, p_den_dim, p_den = printed
    r_num_dim, r_num, r_den_dim, r_den = real
    return value * (r_num / p_num) * (p_den / r_den)


def grouped(text):
    """Return a printed number with thousands separators and its own decimals."""
    text = str(text)
    whole, _, decimals = text.partition(".")
    try:
        whole = "{:,}".format(int(whole))
    except ValueError:
        return text
    return whole + ("." + decimals if decimals else "")


def format_value(value):
    """Return a Decimal as a page figure: two decimals, thousands separated."""
    places = 2 if abs(value) >= 1 else 4
    text = format(round_to(value, places).normalize(), "f")
    whole, _, decimals = text.partition(".")
    whole = "{:,}".format(int(whole))
    return whole + ("." + decimals if decimals else "")


def ratio_of(printed, real):
    """Return the fold difference between two values, and its direction."""
    if printed == real:
        return Decimal(1), "same"
    if real > printed:
        return round_to(real / printed, 2 if real / printed < 10 else 1), "higher"
    return round_to(printed / real, 2 if printed / real < 10 else 1), "lower"


def invented_counts(ledgers):
    """Return {chapter key: invented figures} over the ledgers given."""
    counts = collections.Counter()
    for ledger in ledgers.values():
        for row in ledger.get("rows") or []:
            if row.get("origin") == "invented" or row.get("kind") == "illustrative":
                counts[ledger.get("chapter_key")] += 1
    return counts


def substitution_rows(data, ledgers, evidence, root=None):
    """Pair sourced published values with the quantities of the corpus, and list what has no candidate.

    A candidate names a sourced ledger row (its value read from a workbook cell
    or a recorded report page) and the published value of the same quantity.
    There is no worked-example result: where the old invented example used that
    quantity, the row now carries its published value. A figure with no
    candidate must have a line in `without`, with a status and a reason, so no
    sourced quantity leaves the page unexplained. The two lists must name each
    established row at most once across both.
    """
    problems = []
    sources = {item.get("id"): item for item in data.get("sources") or []}
    digests = load_card_digests(root) if root else {}
    for source in sources.values():
        name = source.get("id") or "<no id>"
        if not source.get("title"):
            problems.append("source %s has no title" % name)
        if source.get("kind") not in ("workbook", "report"):
            problems.append("source %s has an unknown kind %r" % (name, source.get("kind")))
        if root and source.get("card") and source.get("sha256"):
            if digests.get(source["card"]) != source["sha256"]:
                problems.append("source %s: card %s declares %s but the page records %s"
                                % (name, source["card"], digests.get(source["card"]),
                                   source["sha256"]))

    established = set()
    for path, ledger in ledgers.items():
        for item in ledger.get("rows") or []:
            if (item.get("kind") == "source"
                    and item.get("verdict") in ("matches", "differs")
                    and canonical_number(item.get("corpus_value")) is not None
                    and canonical_unit(item.get("unit"))):
                established.add((path, item.get("id")))

    def lookup(path, rid):
        ledger = ledgers.get(path)
        if ledger is None:
            return None, None
        return ledger, {item.get("id"): item for item in ledger.get("rows") or []}.get(rid)

    rows = []
    accounted = set()
    for entry in data.get("candidates") or []:
        name = "%s %s" % (entry.get("ledger"), entry.get("row"))
        key = (entry.get("ledger"), entry.get("row"))
        if key in accounted:
            problems.append("%s: the figure is listed twice" % name)
            continue
        ledger, row = lookup(entry.get("ledger"), entry.get("row"))
        if ledger is None:
            problems.append("%s: the ledger is not in the register" % name)
            continue
        if row is None:
            problems.append("%s: the ledger has no such row" % name)
            continue
        if key not in established:
            problems.append("%s: the row is not a sourced figure" % name)
            continue
        accounted.add(key)
        printed_text = canonical_number(row.get("corpus_value"))
        real = entry.get("real") or {}
        real_text = canonical_number(real.get("value"))
        if printed_text is None or real_text is None:
            problems.append("%s: the printed figure or the published value is not a number" % name)
            continue
        source = sources.get(real.get("source") or entry.get("source"))
        if source is None:
            problems.append("%s: the published value names no source of the page" % name)
            continue
        try:
            printed_rate = rate_of(entry.get("as") or row.get("unit"))
            real_rate = rate_of(real.get("unit"))
        except ValueError as exc:
            problems.append("%s: %s" % (name, exc))
            continue
        if (printed_rate[0], printed_rate[2]) != (real_rate[0], real_rate[2]):
            problems.append("%s: the published value measures another quantity than the figure" % name)
            continue
        if not entry.get("quantity"):
            problems.append("%s: the entry does not name the quantity" % name)
            continue
        printed = Decimal(printed_text)
        if printed == 0:
            problems.append("%s: the printed figure is zero" % name)
            continue
        real_value = Decimal(real_text)
        real_here = in_printed_units(real_value, printed_rate, real_rate)
        if source.get("kind") == "workbook":
            if not (real.get("sheet") and real.get("cell")):
                problems.append("%s: a workbook value needs a sheet and a cell" % name)
                continue
            if root and source.get("file"):
                path0 = os.path.join(root, source["file"])
                if os.path.exists(path0) and sha256_of(path0) == source.get("sha256"):
                    try:
                        cell_value = read_xlsx_cell(path0, real["sheet"], real["cell"])
                    except (KeyError, zipfile.BadZipFile, ET.ParseError) as exc:
                        problems.append("%s: cannot read %s!%s: %s"
                                        % (name, real["sheet"], real["cell"], exc))
                        continue
                    if not same_at_printed_precision(cell_value, real_text):
                        problems.append("%s: cell %s!%s holds %r but the page records %r"
                                        % (name, real["sheet"], real["cell"], cell_value, real_text))
                        continue
        else:
            quote = real.get("quote") or ""
            page = evidence.get(real.get("evidence"))
            if page is None:
                problems.append("%s: evidence %r is not recorded for that ledger"
                                % (name, real.get("evidence")))
                continue
            if page.get("sha256") != source.get("sha256"):
                problems.append("%s: the page comes from %s but the source records %s"
                                % (name, page.get("sha256"), source.get("sha256")))
                continue
            if str(page.get("page")) != str(real.get("page")):
                problems.append("%s: the row names page %s but the text was taken from page %s"
                                % (name, real.get("page"), page.get("page")))
                continue
            if quote not in (page.get("text") or ""):
                problems.append("%s: the quoted line is not in the recorded page text" % name)
                continue
            if str(real.get("line")) != str(page_line_of(page.get("text") or "", quote)):
                problems.append("%s: the row names line %s of the page but the quotation is on line %s"
                                % (name, real.get("line"),
                                   page_line_of(page.get("text") or "", quote)))
                continue
            if real_text not in quote:
                problems.append("%s: the quoted line does not carry the value %s" % (name, real_text))
                continue
        factor, direction = ratio_of(printed, real_here)
        rows.append({
            "chapter": ledger.get("chapter_key"),
            "example": entry.get("example"),
            "quantity": entry.get("quantity"),
            "row": row.get("id"),
            "printed": grouped(printed_text),
            "printed_unit": row.get("unit"),
            "real": grouped(real.get("value") or real_text),
            "real_unit": real.get("unit"),
            "real_exact": format(real_here.normalize(), "f"),
            "source_id": source.get("id"),
            "source_kind": "Workbook" if source.get("kind") == "workbook" else "Register",
            "source_title": source.get("title"),
            "where": ("%s › %s › %s" % (os.path.basename(source.get("file") or ""),
                                         real.get("sheet"), real.get("cell")))
                     if source.get("kind") == "workbook"
                     else "%s › p. %s › line %s" % (source.get("id"), real.get("page"),
                                                    real.get("line")),
            "where_detail": real.get("line") if source.get("kind") == "workbook"
                            else (real.get("quote") or ""),
            "note": real.get("note"),
            "factor": factor,
            "direction": direction,
            "old": row.get("corpus_value"),
            "new": real.get("value") or real_text,
            "result_unit": row.get("unit"),
            "result_row": row.get("id"),
            "expression": "value in place",
        })

    rows.sort(key=lambda item: (-item["factor"], str(item["chapter"]), str(item["row"])))

    gaps = []
    seen = set()
    for gap in data.get("without") or []:
        key = (gap.get("ledger"), gap.get("row"))
        name = "%s %s" % key
        ledger, row = lookup(gap.get("ledger"), gap.get("row"))
        if ledger is None:
            problems.append("%s: the ledger is not in the register" % name)
            continue
        if row is None:
            problems.append("%s: the ledger has no such row" % name)
            continue
        if key in seen:
            problems.append("%s: the figure is listed twice" % name)
            continue
        if key in accounted:
            problems.append("%s: the figure has a candidate and a line with no candidate" % name)
            continue
        seen.add(key)
        if gap.get("status") not in GAP_STATUS:
            problems.append("%s: unknown status %r" % (name, gap.get("status")))
            continue
        if not gap.get("reason"):
            problems.append("%s: a figure with no candidate must say why" % name)
            continue
        if gap.get("status") == "published, not registered" and not gap.get("missing"):
            problems.append("%s: the row must say what is published and not locked in" % name)
            continue
        gaps.append({
            "chapter": ledger.get("chapter_key"),
            "row": row.get("id"),
            "printed": grouped(canonical_number(row.get("corpus_value")) or row.get("corpus_value")),
            "unit": row.get("unit"),
            "status": gap.get("status"),
            "reason": gap.get("reason"),
            "missing": gap.get("missing"),
        })

    gaps.sort(key=lambda item: (GAP_STATUS.index(item["status"]), str(item["chapter"]), str(item["row"])))
    return rows, gaps, problems


def render_substitutions(data, rows, gaps):
    """Return the page that pairs invented figures with published values."""
    def e(text):
        return html.escape("" if text is None else str(text))

    sources = data.get("sources") or []
    workbook = sum(1 for row in rows if row["source_kind"] == "Workbook")
    register = len(rows) - workbook
    missing = sum(1 for gap in gaps if gap["status"] == "no published value")
    unregistered = sum(1 for gap in gaps if gap["status"] == "published, not registered")
    worst = rows[0]["factor"] if rows else None

    table = []
    for index, row in enumerate(rows):
        # The largest difference is the case a reader must see first, so it is
        # set larger than the rest.
        size = ' style="font-size:1.45rem"' if index == 0 and row["factor"] == worst else ""
        table.append(
            "        <tr data-ratio=\"%s\" data-source=\"%s\">\n"
            "          <td data-label=\"Chapter and example\"><code>%s</code><br><span class=\"small\">%s</span></td>\n"
            "          <td data-label=\"Figure today\"><code>%s</code> %s</td>\n"
            "          <td data-label=\"Published value\"><code>%s</code> %s<br><span class=\"small\">%s</span></td>\n"
            "          <td data-label=\"Source\"><strong>%s</strong><br><span class=\"small\">%s</span></td>\n"
            "          <td data-label=\"Where\">%s<br><span class=\"small\">%s</span></td>\n"
            "          <td data-label=\"Difference\"><strong%s>%s×</strong><br><span class=\"small\">%s</span></td>\n"
            "          <td data-label=\"Example result\"><code>%s</code> → <strong>%s</strong> %s<br><span class=\"small\">published value in place</span></td>\n"
            "          <td data-label=\"Reproducible\">sourced<br><code>%s</code></td>\n"
            "        </tr>" % (
                e(row["factor"]), e(row["source_kind"]),
                e(row["chapter"]), e(row["example"]),
                e(row["printed"]), e(row["printed_unit"]),
                e(row["real"]), e(row["real_unit"]), e(row["note"]),
                e(row["source_kind"]), e(row["source_id"]),
                e(row["where"]), e(row["where_detail"]),
                size, e(row["factor"]), e(row["direction"]),
                e(row["printed"]), e(row["real"]), e(row["printed_unit"]),
                e(row["expression"])))

    gap_rows = []
    for gap in gaps:
        gap_rows.append(
            "        <tr data-status=\"%s\">\n"
            "          <td data-label=\"Chapter\"><code>%s</code></td>\n"
            "          <td data-label=\"Figure\"><code>%s</code> %s</td>\n"
            "          <td data-label=\"Status\">%s</td>\n"
            "          <td data-label=\"Why, and what is missing\">%s%s</td>\n"
            "        </tr>" % (
                e(gap["status"]), e(gap["chapter"]),
                e(gap["printed"]), e(gap["unit"]),
                e(gap["status"]),
                e(gap["reason"]),
                (" <span class=\"small\">%s</span>" % e(gap["missing"])) if gap.get("missing") else ""))

    source_items = []
    for source in sources:
        source_items.append(
            "      <li><strong>%s</strong> (%s) — %s, SHA-256 <code>%s</code></li>"
            % (e(source.get("id")), e(source.get("kind")), e(source.get("title")),
               e(source.get("sha256"))))

    return (
        "<!doctype html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        "  <meta charset=\"utf-8\">\n"
        "  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "  <title>Substitutions · Scope 3 in Telecommunications</title>\n"
        "  <meta name=\"description\" content=\"Every invented figure with a published value beside it, and every figure with none: the cell or page, the fold difference, the example result, and the reason a figure has no value.\">\n"
        "  <link rel=\"canonical\" href=\"https://avvohacker.github.io/telecom-scope3-transition/substitutions.html\">\n"
        "  <meta property=\"og:type\" content=\"website\">\n"
        "  <meta property=\"og:title\" content=\"Substitutions\">\n"
        "  <meta property=\"og:url\" content=\"https://avvohacker.github.io/telecom-scope3-transition/substitutions.html\">\n"
        "  <link rel=\"stylesheet\" href=\"assets/style.css?v=20261209a\">\n"
        "</head>\n"
        "<body>\n"
        "  <header class=\"site-header\">\n"
        "    <a class=\"site-title\" href=\"index.html\">Scope 3 in Telecommunications</a>\n"
        "    <nav>\n"
        "      <a href=\"findings.html\">Findings</a>\n"
        "      <a href=\"verification.html\">Verification</a>\n"
        "      <a href=\"estimates.html\">Estimates</a>\n"
        "      <a href=\"method.html\">Method</a>\n"
        "      <a href=\"corpus.html\">Corpus</a>\n"
        "      <a href=\"sources.html\">Sources</a>\n"
        "      <a href=\"data.html\">Data</a>\n"
        "      <a href=\"gaps.html\">Gaps</a>\n"
        "      <a href=\"search.html\">Search</a>\n"
        "      <a href=\"about.html\">About</a>\n"
        "    </nav>\n"
        "  </header>\n"
        "\n"
        "  <main>\n"
        "    <p class=\"kicker\">Numbers · Substitutions</p>\n"
        "    <h1>What a published value would change</h1>\n"
        "    <p class=\"lede\">The published values of the corpus, in two lists. The first pairs a figure with a published value for the same quantity, read from a DESNZ workbook cell or from a recorded report page, and shows it in place of the value the chapter printed. There is no worked-example result here: a result that depended on an invented input has been removed from the chapters, so the column shows the sourced value itself, not an example arithmetic built on it. The second lists figures with no candidate and says why. It is a page of sources: it changes no figure, no ledger and no verdict.</p>\n"
        "\n"
        "    <div class=\"stats-strip\" aria-label=\"The candidates and the gaps\">\n"
        "      <div class=\"stat\"><span class=\"stat-value\">%d</span><span class=\"stat-label\">Workbook cells</span><span class=\"stat-note\">a cell of the DESNZ file</span></div>\n"
        "      <div class=\"stat\"><span class=\"stat-value\">%d</span><span class=\"stat-label\">Register values</span><span class=\"stat-note\">a page of a registered report</span></div>\n"
        "      <div class=\"stat\"><span class=\"stat-value\">%d</span><span class=\"stat-label\">No published value</span><span class=\"stat-note\">a definition or a hypothetical input</span></div>\n"
        "      <div class=\"stat\"><span class=\"stat-value\">%d</span><span class=\"stat-label\">Published, not registered</span><span class=\"stat-note\">the value exists; we hold none</span></div>\n"
        "    </div>\n"
        "\n"
        "    <section>\n"
        "      <h2>Result</h2>\n"
        "      <p>%d figures have a published value beside them: %d in the workbook and %d in a registered report. The other %d are listed below with a reason. The first table is ordered by the fold difference, the largest first. The Example result column shows the printed value and the published value side by side; it is not a worked-example calculation, because no invented example result remains in the corpus.</p>\n"
        "      <p class=\"small\">The nearest value is not a recommendation. Two values can measure the same quantity at different distances from the invented figure, and the example can name a use the value does not: a recipe that names no haul, fuel or class cannot be settled by one cell. Read the note in the value column before deciding.</p>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>Figures with a published value</h2>\n"
        "      <div class=\"table-scroll\">\n"
        "        <table class=\"company-table wide-table\" id=\"substitution-table\">\n"
        "          <thead>\n"
        "            <tr>\n"
        "              <th scope=\"col\">Chapter and example</th>\n"
        "              <th scope=\"col\">Figure today</th>\n"
        "              <th scope=\"col\">Published value</th>\n"
        "              <th scope=\"col\">Source</th>\n"
        "              <th scope=\"col\">Where</th>\n"
        "              <th scope=\"col\">Difference</th>\n"
        "              <th scope=\"col\">Example result</th>\n"
        "              <th scope=\"col\">Reproducible</th>\n"
        "            </tr>\n"
        "          </thead>\n"
        "          <tbody>\n"
        "%s\n"
        "          </tbody>\n"
        "        </table>\n"
        "      </div>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>Figures with no candidate</h2>\n"
        "      <p>Two reasons, and only one of them can be closed by this corpus. <strong>No published value</strong> means no document can state the figure: it is a unit identity, such as the relation between a kilowatt-hour and a megawatt-hour, or a quantity no published document reports for this purpose. <strong>Published, not registered</strong> means a value of that kind is published in the world — a factor per euro, per cubic metre, per device or per site — and the source register holds no document that states it. The second is work that can be done: find the source, record the page, and the figure becomes a candidate.</p>\n"
        "      <div class=\"table-scroll\">\n"
        "        <table class=\"company-table wide-table\" id=\"substitution-gaps\">\n"
        "          <thead>\n"
        "            <tr>\n"
        "              <th scope=\"col\">Chapter</th>\n"
        "              <th scope=\"col\">Figure</th>\n"
        "              <th scope=\"col\">Status</th>\n"
        "              <th scope=\"col\">Why, and what is missing</th>\n"
        "            </tr>\n"
        "          </thead>\n"
        "          <tbody>\n"
        "%s\n"
        "          </tbody>\n"
        "        </table>\n"
        "      </div>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>How the page is built</h2>\n"
        "      <p>The values come from these documents, each held by a card whose SHA-256 the page records:</p>\n"
        "      <ul class=\"source-list\">\n"
        "%s\n"
        "      </ul>\n"
        "      <p>The choice of value and the arithmetic of each example are recorded in <code>docs/numbers/substitutions.json</code>; <code>tools/check_numbers.py --substitutions</code> builds this page from that file and from the ledgers. It reads a workbook cell when the file is present and fails if the cell holds another value. It reads a report page from the text recorded for it, checks the quotation against the card's hash, the page and the line, and fails if the line does not carry the value. It fails when a candidate row is not a sourced figure, so no invented example result can re-enter through this page.</p>\n"
        "      <p class=\"small\">No ledger is edited. The figure stays exactly as the chapter prints it, and a chapter that is <code>partial</code> on the coverage page stays <code>partial</code>: this page adds a source, not a verdict.</p>\n"
        "    </section>\n"
        "\n"
        "    <footer>\n"
        "      <p>Version 0.6 · 4 December 2026 · <a href=\"https://github.com/avvohacker/telecom-scope3-transition/blob/main/LICENSE\">All rights reserved</a>.</p>\n"
        "      <p><a href=\"data.html\">Data</a> · <a href=\"cite.html\">Cite</a> · <a href=\"numbers-coverage.html\">Coverage</a> · <a href=\"method.html\">Method</a></p>\n"
        "    </footer>\n"
        "  </main>\n"
        "</body>\n"
        "</html>\n"
    ) % (workbook, register, missing, unregistered,
         len(rows), workbook, register, len(gaps),
         "\n".join(table), "\n".join(gap_rows), "\n".join(source_items))


# --------------------------------------------------------------------------
# Entry point
# --------------------------------------------------------------------------


def load_json(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def run_coverage(args):
    """Write or check the single table that shows every chapter at once."""
    registry = load_json(os.path.join(args.root, "docs", "numbers", "ledgers.json"))
    listed = {}
    problems = []
    for item in registry["ledgers"]:
        chapter = item.get("chapter")
        if chapter not in listed:
            listed[chapter] = item
        else:
            problems.append("chapter %s is listed twice" % chapter)
        if not os.path.exists(os.path.join(args.root, item.get("ledger") or "")):
            problems.append("chapter %s names a ledger that is not there: %s"
                            % (chapter, item.get("ledger")))
        if item.get("page") and not os.path.exists(os.path.join(args.root, item["page"])):
            problems.append("chapter %s names a page that is not there: %s"
                            % (chapter, item["page"]))

    entries = []
    # Every document of the corpus, chapters and reference documents alike, so
    # that a file with figures and no ledger cannot stay out of sight.
    paths = sorted(glob.glob(os.path.join(args.root, "corpus", "**", "*.md"), recursive=True))
    for path in paths:
        chapter = os.path.relpath(path, args.root)
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
        item = listed.get(chapter)
        ledger = None
        if item:
            ledger = load_json(os.path.join(args.root, item["ledger"]))
        entries.append({"chapter": chapter, "text": text, "ledger": ledger,
                        "ledger_path": (item or {}).get("ledger"),
                        "page": (item or {}).get("page")})
    for chapter in listed:
        if chapter not in [entry["chapter"] for entry in entries]:
            problems.append("the register names %s, which is not a chapter" % chapter)

    if problems:
        for problem in problems:
            print("FAIL: " + problem, file=sys.stderr)
        return 1

    rows = coverage_table(entries)
    problems = method_document_problems(rows)
    if problems:
        for problem in problems:
            print("FAIL: " + problem, file=sys.stderr)
        return 1
    rendered = render_coverage(rows)
    counts = collections.Counter(row["verdict"] for row in rows)
    with_figures = sum(1 for row in rows if row["verdict"] != "no figures")
    summary = "%d covered out of %d with figures (%d partial, %d with no ledger); " \
              "%d method or context documents with no figures" % (
        counts.get("covered", 0), with_figures, counts.get("partial", 0),
        counts.get("none", 0), counts.get("no figures", 0))

    path = os.path.join(args.root, args.coverage)
    if args.check:
        if not os.path.exists(path):
            print("FAIL: the page is missing: " + args.coverage, file=sys.stderr)
            return 1
        with open(path, "r", encoding="utf-8") as handle:
            committed = handle.read()
        if committed != rendered:
            print("FAIL: the coverage page is stale: run python3 tools/check_numbers.py --coverage "
                  + args.coverage, file=sys.stderr)
            return 1
        print("OK: the coverage page matches the ledger register. " + summary)
        return 0
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(rendered)
    print("OK: wrote %s. %s" % (args.coverage, summary))
    return 0


def run_substitutions(args):
    """Write or check the page that pairs invented figures with published values."""
    path = os.path.join(args.root, args.substitutions)
    data = load_json(os.path.join(args.root, "docs", "numbers", "substitutions.json"))
    registry = load_json(os.path.join(args.root, "docs", "numbers", "ledgers.json"))
    ledgers = {}
    evidence = load_evidence(os.path.join(args.root, "docs", "numbers", "substitutions.evidence.json"))
    for item in registry["ledgers"]:
        ledger = load_json(os.path.join(args.root, item["ledger"]))
        ledgers[item["ledger"]] = ledger
        if ledger.get("evidence"):
            evidence.update(load_evidence(os.path.join(args.root, ledger["evidence"])))

    rows, gaps, problems = substitution_rows(data, ledgers, evidence, args.root)
    if problems:
        for problem in problems:
            print("FAIL: " + problem, file=sys.stderr)
        return 1

    rendered = render_substitutions(data, rows, gaps)
    workbook = sum(1 for row in rows if row["source_kind"] == "Workbook")
    summary = ("%d published values (%d workbook, %d register); %d figures with no candidate "
               "(%d no published value, %d published but not registered)"
               % (len(rows), workbook, len(rows) - workbook, len(gaps),
                  sum(1 for gap in gaps if gap["status"] == "no published value"),
                  sum(1 for gap in gaps if gap["status"] == "published, not registered")))

    if args.check:
        if not os.path.exists(path):
            print("FAIL: the page is missing: " + args.substitutions, file=sys.stderr)
            return 1
        with open(path, "r", encoding="utf-8") as handle:
            committed = handle.read()
        if committed != rendered:
            print("FAIL: the substitutions page is stale: run python3 tools/check_numbers.py "
                  "--substitutions " + args.substitutions, file=sys.stderr)
            return 1
        print("OK: the substitutions page matches the data file. " + summary)
        return 0
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(rendered)
    print("OK: wrote %s. %s" % (args.substitutions, summary))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check a chapter's numbers against its source cards.")
    parser.add_argument("--ledger", default=DEFAULT_LEDGER)
    parser.add_argument("--page", default=DEFAULT_PAGE)
    parser.add_argument("--root", default=ROOT)
    parser.add_argument("--check", action="store_true", help="compare the page with the ledger, write nothing")
    parser.add_argument("--coverage", default=None,
                        help="write the coverage table of every chapter instead of one page")
    parser.add_argument("--substitutions", default=None,
                        help="write the page that pairs invented figures with published cells")
    args = parser.parse_args(argv)

    if args.coverage:
        return run_coverage(args)
    if args.substitutions:
        return run_substitutions(args)

    ledger_path = os.path.join(args.root, args.ledger)
    page_path = os.path.join(args.root, args.page)
    ledger = load_json(ledger_path)
    chapter_path = os.path.join(args.root, ledger["chapter"])
    with open(chapter_path, "r", encoding="utf-8") as handle:
        chapter_text = handle.read()

    evidence = load_evidence(os.path.join(args.root, ledger["evidence"])) if ledger.get("evidence") else None
    records = load_record_ids(os.path.join(args.root, ledger["records_file"])) if ledger.get("records_file") else None

    problems = validate(ledger, chapter_text, load_card_digests(args.root), args.root,
                        evidence=evidence, records=records)
    if problems:
        for problem in problems:
            print("FAIL: " + problem, file=sys.stderr)
        print("FAIL: %d problem(s) in %s" % (len(problems), args.ledger), file=sys.stderr)
        return 1

    rows_href = os.path.relpath(os.path.join(args.root, ROWS_REL),
                                os.path.dirname(page_path)).replace(os.sep, "/")
    rendered = render(ledger, verification_summary_ids(), rows_href)
    counts, _, cells, pages = summarise(ledger)
    summary = ("%d rows: %d matches, %d differs, %d not verifiable; %d worksheet cells named"
               % (len(ledger["rows"]), counts.get("matches", 0), counts.get("differs", 0),
                  counts.get("not verifiable", 0), cells))
    if pages:
        summary += "; %d read on a page" % pages
    origins = collections.Counter(row.get("origin") for row in ledger["rows"] if row.get("origin"))
    if origins:
        summary += "; %d autonomous, %d derived, %d invented" % (
            origins.get("autonomous", 0), origins.get("derived", 0), origins.get("invented", 0))

    if args.check:
        if not os.path.exists(page_path):
            print("FAIL: the page is missing: " + args.page, file=sys.stderr)
            return 1
        with open(page_path, "r", encoding="utf-8") as handle:
            committed = handle.read()
        if committed != rendered:
            print("FAIL: the page is stale: run python3 tools/check_numbers.py", file=sys.stderr)
            return 1
        print("OK: ledger consistent and the page matches it. " + summary)
        return 0

    with open(page_path, "w", encoding="utf-8") as handle:
        handle.write(rendered)
    print("OK: wrote %s. %s" % (args.page, summary))
    return 0


if __name__ == "__main__":
    sys.exit(main())
