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
    not only copied from the ledger.

The generated page is `docs/numbers.html`, built from the ledger. `--check`
compares the page with the ledger and writes nothing, which is how continuous
integration keeps the page from drifting.

Usage:
    python3 tools/check_numbers.py [--ledger PATH] [--page PATH] [--check]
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

VERDICTS = ("matches", "differs", "not verifiable")
KINDS = ("source", "arithmetic", "illustrative")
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
PER = (r"kWh|MWh|GWh|TWh|tonne-kilometres?|tonne-km|t-km|tonnes?|t|litres?|litre|L|"
       r"vehicle-kilometres?|passenger-km|euros?|EUR|km")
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
    if not rows:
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
        card = row.get("card")
        if card:
            if card not in card_digests:
                problems.append("%s: card %s is not in the register" % (rid, card))
            elif row.get("file") and ledger.get("source_file_sha256") \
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
        if row.get("verdict") == "not verifiable" and not row.get("reason"):
            problems.append("%s: a not verifiable row must say why" % rid)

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


def summarise(ledger):
    counts = collections.Counter(row.get("verdict") for row in ledger["rows"])
    kinds = collections.Counter(row.get("kind") for row in ledger["rows"])
    cells = sum(1 for row in ledger["rows"] if row.get("sheet") and row.get("cell"))
    return counts, kinds, cells


def render(ledger):
    counts, kinds, cells = summarise(ledger)
    rows = ledger["rows"]
    total = len(rows)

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
        table.append(
            "        <tr data-verdict=\"%s\">\n"
            "          <td><code>%s</code></td>\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "          <td>%s<br><span class=\"small\">%s</span></td>\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "          <td>%s</td>\n"
            "        </tr>" % (
                e(verdict), e(row["corpus_value"]), e(row["unit"]), source_html,
                e(row.get("page") or ""), detail, card_html,
                e(verdict), note_html))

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
        "  <link rel=\"stylesheet\" href=\"assets/style.css?v=20261204b\">\n"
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
        "      <p>Checked on %s against the file held by card <code>%s</code>, SHA-256 <code>%s</code>. %d rows: %d match the source, %d differ, %d cannot be verified. %d rows name a worksheet cell; the rest are arithmetic on the factors above them, or an input the chapter marks illustrative.</p>\n"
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
        (r"<title>.*?</title>", e(meta.get("title"))),
        (r'<p class="kicker">.*?</p>', '<p class="kicker">%s</p>' % e(meta.get("kicker"))),
        (r"<h1>.*?</h1>", "<h1>%s</h1>" % e(meta.get("heading"))),
        (r'<p class="lede">.*?</p>', '<p class="lede">%s</p>' % e(meta.get("lede"))),
    ):
        if meta.get("title"):
            page = re.sub(pattern, value.replace("\\", "\\\\"), page, count=1, flags=re.S)

    if cells:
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
    return page


# --------------------------------------------------------------------------
# Coverage of the whole corpus
# --------------------------------------------------------------------------

# One row per chapter, so a chapter with no ledger is visible instead of
# missing. Nothing is covered unless every quantity in the chapter is checked
# against a source or a formula, and no row of its ledger is unsourced.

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


def render_coverage(rows):
    counts = collections.Counter(row["verdict"] for row in rows)
    with_ledger = sum(1 for row in rows if row["ledger"])
    quantities = sum(row["quantities"] for row in rows)
    verified = sum(row["verified"] for row in rows)
    unverifiable = sum(row["unverifiable"] for row in rows)
    invented_quantities = sum(row["invented"] for row in rows)

    def e(text):
        return html.escape("" if text is None else str(text))

    table = []
    for row in rows:
        if row["page"]:
            # The page sits in docs/ beside the ledgers' pages, so the link is a
            # file name and not a path from the repository root.
            name = '<a href="%s"><code>%s</code></a>' % (e(os.path.basename(row["page"])), e(row["chapter"]))
        else:
            name = "<code>%s</code>" % e(row["chapter"])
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
                e(row["verdict"]), name, row["quantities"], row["verified"],
                str(row["unverifiable"]) if row["ledger"] else "&mdash;",
                str(row["invented"]) if row["ledger"] else "&mdash;",
                e(row.get("reason")) if row.get("reason") else "&mdash;", e(row["verdict"])))

    return (
        "<!doctype html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        "  <meta charset=\"utf-8\">\n"
        "  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "  <title>Number coverage · Scope 3 in Telecommunications</title>\n"
        "  <meta name=\"description\" content=\"One row per corpus chapter: how many unit-bearing quantities it holds, how many are checked against a source, and how many no source settles.\">\n"
        "  <link rel=\"canonical\" href=\"https://avvohacker.github.io/telecom-scope3-transition/numbers-coverage.html\">\n"
        "  <meta property=\"og:type\" content=\"website\">\n"
        "  <meta property=\"og:title\" content=\"Number coverage\">\n"
        "  <meta property=\"og:url\" content=\"https://avvohacker.github.io/telecom-scope3-transition/numbers-coverage.html\">\n"
        "  <link rel=\"stylesheet\" href=\"assets/style.css?v=20261204b\">\n"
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
        "    <p class=\"lede\">Every document of the corpus has a row here, chapters and reference documents alike. It gives the number of unit-bearing quantities the scanner finds, how many of them are checked against a source or a formula, how many no source settles, and the verdict for the chapter. A chapter with no ledger shows the verdict <code>none</code>, and a document with no unit-bearing quantity shows <code>no figures</code>: both are visible, not absent.</p>\n"
        "\n"
        "    <section>\n"
        "      <h2>Result</h2>\n"
        "      <p>%d documents, %d with a ledger: %d covered, %d partial, %d with no ledger, %d with no unit-bearing quantity. Across the corpus the scanner finds %d unit-bearing quantities, %d of them checked, %d with no source that settles them, and %d that stand on an example of our own and on nothing else.</p>\n"
        "      <p class=\"small\">A chapter is <code>covered</code> only when every quantity in it is checked and its ledger holds no unsourced row. An invented figure keeps a chapter at <code>partial</code> even when every other number matches, because an example is not evidence. The reason column says what keeps a document short: <code>invented factors</code> is a worked example of our own, <code>unread source</code> is a document no one could open, <code>no row</code> is a figure the ledger has not reached, and <code>mixed</code> is more than one of the three.</p>\n"
        "    </section>\n"
        "\n"
        "    <section>\n"
        "      <h2>Documents</h2>\n"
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
        "      <h2>How the table is built</h2>\n"
        "      <p>The table is generated by <code>tools/check_numbers.py --coverage</code> from the corpus and from the ledgers listed in <code>docs/numbers/ledgers.json</code>. The quantity count comes from the same scanner the check uses, so the numbers here and the numbers the check counts cannot drift. <code>--check</code> fails when the committed page and the ledgers disagree, and a chapter without a ledger is shown at once instead of staying invisible.</p>\n"
        "      <p class=\"small\">A document with no unit-bearing quantity has nothing to check; it shows zero and the verdict <code>no figures</code>. A document with figures and no ledger shows the verdict <code>none</code>.</p>\n"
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
        len(rows), with_ledger, counts.get("covered", 0), counts.get("partial", 0),
        counts.get("none", 0), counts.get("no figures", 0), quantities, verified,
        unverifiable, invented_quantities, "\n".join(table))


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
    rendered = render_coverage(rows)
    counts = collections.Counter(row["verdict"] for row in rows)
    summary = "%d documents: %d covered, %d partial, %d with no ledger, %d with no figures" % (
        len(rows), counts.get("covered", 0), counts.get("partial", 0),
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


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check a chapter's numbers against its source cards.")
    parser.add_argument("--ledger", default=DEFAULT_LEDGER)
    parser.add_argument("--page", default=DEFAULT_PAGE)
    parser.add_argument("--root", default=ROOT)
    parser.add_argument("--check", action="store_true", help="compare the page with the ledger, write nothing")
    parser.add_argument("--coverage", default=None,
                        help="write the coverage table of every chapter instead of one page")
    args = parser.parse_args(argv)

    if args.coverage:
        return run_coverage(args)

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

    rendered = render(ledger)
    counts, _, cells = summarise(ledger)
    summary = ("%d rows: %d matches, %d differs, %d not verifiable; %d worksheet cells named"
               % (len(ledger["rows"]), counts.get("matches", 0), counts.get("differs", 0),
                  counts.get("not verifiable", 0), cells))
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
