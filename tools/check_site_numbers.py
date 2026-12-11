#!/usr/bin/env python3
"""Census of the numbers printed on the published site pages.

The corpus check (`check_table_prose.py`) compares a table value with the
prose of the same document. This tool runs the opposite direction: it reads
every published page under `docs/` and asks, for each number in the body and
in the tables, whether that number exists in the value register, is printed
as attributed text, or is an orphan.

Rules, in order:

* **structure** — a year, a page locator, a legal or standard reference, a
  row identifier, a version, a hash, an HTTP status code or a list ordinal
  is not a value and is excluded from every list.
* **register** — the number equals a registered value (`docs/values.json`,
  any ledger row's corpus or source value, a declared-arithmetic result or a
  substitution figure), with the same precision or inside the rounding the
  card declares (`round`). Units are converted inside a family (mass,
  energy, data) before the comparison.
* **text** — the number is not registered but stands inside a block that the
  page attributes to a source: a figure or section with a `Sources:` line,
  an inline citation key, or a link to the sources or bibliography page.
* **orphan** — none of the above. The report gives the page, the number, the
  sentence and where the number seems to come from. No value is changed.

Outputs: `docs/reports/site-numbers.md` and `docs/reports/site-numbers.json`.
`--check` fails when the committed report is stale or a page carries an
orphan that the report does not list.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES_GLOB = "docs/*.html"
MD_OUT = ROOT / "docs/reports/site-numbers.md"
JSON_OUT = ROOT / "docs/reports/site-numbers.json"
LEDGER_GLOB = "docs/numbers/*.json"

# --- page structure ---------------------------------------------------------

BOUNDARY = {
    "p", "li", "h1", "h2", "h3", "h4", "h5", "h6",
    "dd", "dt", "figcaption", "caption", "blockquote", "summary",
    "tr", "div", "section", "figure", "table", "ul", "ol",
    "main", "body",
}
SKIP = {"script", "style", "head", "nav", "header", "footer", "template", "svg", "pre"}

CITE_LINK = re.compile(r'href="(?:sources|bibliography)\.html', re.IGNORECASE)
SOURCES_LINE = re.compile(r"(?:^|\s)Sources?\s*:", re.IGNORECASE)
CITATION_KEY = re.compile(r"\[[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+(?:\s*,[^\]]*)?\]")


class BlockParser(HTMLParser):
    """Split a page into text blocks and remember where each block sits."""

    def __init__(self, raw):
        super().__init__(convert_charrefs=True)
        self.raw = raw
        self.line_offsets = [0]
        for line in raw.splitlines(keepends=True):
            self.line_offsets.append(self.line_offsets[-1] + len(line))
        self.blocks = []
        self.current = []
        self.block_start = None
        self.block_end = None
        self.skip_depth = 0
        self.has_cite = False

    def char_offset(self):
        line, col = self.getpos()
        return self.line_offsets[line - 1] + col

    def flush(self):
        text = " ".join("".join(self.current).split())
        if text:
            self.blocks.append(
                {
                    "text": text,
                    "start": self.block_start,
                    "end": self.block_end,
                    "cite": self.has_cite,
                }
            )
        self.current = []
        self.block_start = None
        self.block_end = None
        self.has_cite = False

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip_depth += 1
            return
        if self.skip_depth:
            return
        if tag in BOUNDARY:
            self.flush()
            self.block_start = self.char_offset()
            return
        if tag in ("td", "th", "br") and self.current:
            self.current.append(" ")
        for name, value in attrs:
            if name == "href" and value and CITE_LINK.search('href="%s"' % value):
                self.has_cite = True
        if tag == "a":
            href = dict(attrs).get("href") or ""
            if CITE_LINK.search('href="%s"' % href):
                self.has_cite = True

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip_depth = max(0, self.skip_depth - 1)
            return
        if self.skip_depth:
            return
        if tag in BOUNDARY:
            self.flush()

    def handle_data(self, data):
        if self.skip_depth:
            return
        if self.block_start is None:
            self.block_start = self.char_offset()
        self.block_end = self.char_offset() + len(data)
        self.current.append(data)


def parse_blocks(raw):
    parser = BlockParser(raw)
    parser.feed(raw)
    parser.close()
    parser.flush()
    return parser.blocks


def citation_scopes(raw):
    """Return character ranges that the page attributes to a source."""
    ranges = []
    for match in re.finditer(r"<figure\b.*?</figure>", raw, re.S | re.I):
        end = match.end()
        tail = re.match(r'\s*<p class="(?:cite|viz-note)"[^>]*>.*?</p>', raw[end:end + 900], re.S)
        if tail:
            end += tail.end()
        ranges.append((match.start(), end))
    for match in re.finditer(r"<section\b.*?</section>", raw, re.S | re.I):
        chunk = match.group(0)
        head = re.sub(r"<[^>]+>", " ", chunk[:600]).lower()
        if ('class="cite"' in chunk or "Sources:" in chunk
                or "estimate" in head or "estimat" in head):
            ranges.append((match.start(), match.end()))
    return ranges


def in_scopes(position, ranges):
    return any(start <= position < end for start, end in ranges)


# --- structural numbers -----------------------------------------------------

MONTHS = ("January|February|March|April|May|June|July|August|September|"
          "October|November|December")

STRUCTURAL = [
    # addresses and identifiers
    r"https?://\S+",
    r"\bdoi:\s*\S+",
    r"\b10\.\d{4,9}/\S+",
    r"\bSHA-?\d{3,4}\b",
    r"\b[a-f0-9]{7,}\b",
    r"\b(?:Regulations?|Directives?|Decisions?|Recommendations?)\s*\(?(?:EU|EC)\)?\s*\d{4}/\d+",
    r"\bOJ\s+L?,?\s*\d{4}/\d+",
    r"\b\d{4}/\d{1,4}(?:/[A-Z]{2,3})?\b",
    r"\b\d{1,2}\.\d{1,2}\.\d{4}\b",
    r"\bISO-IEC-\d+-\d+\b",
    r"\b[A-Z][A-Z0-9]*-\d{4}-\d{1,4}\b",
    r"\bForm\s+\d+-[A-Z]\b",
    r"\b(?:clauses?|articles?|paragraphs?)\s+\d+(?:\s*[-\u2013]\s*\d+)?",
    r"\bPhase\s+\d+",
    # dates and years
    r"\b\d{4}-\d{2}-\d{2}\b",
    r"\b\d{1,2} (?:" + MONTHS + r")\s+\d{4}\b",
    r"\b(?:" + MONTHS + r")\s+\d{1,2},?\s+\d{4}\b",
    r"\b(?:1[89]\d{2}|20\d{2}|21\d{2})\b",
    # locators and references
    r"\b(?:pp?|pages?)\.?\s*\d+(?:\s*[-\u2013]\s*\d+)?(?:\s*(?:,|and)\s*\d+)?",
    r"\b(?:section|sections|Art\.|\u00a7|row|rows|lines?|cell|footnote|"
    r"steps?|Category|categories|Scope|scopes|Tables?|Figures?|Fig\.|Annex|"
    r"Chapter|Part|question|box|Note)\s*\d+(?:[.\-\u2013]\d+)*"
    r"(?:\s*(?:,|and|or|&|/)\s*\d+(?:[.\-\u2013]\d+)*)*",
    r"\bPDF\s*(?:pp?|pages?)\.?\s*\d+(?:\s*[-\u2013]\s*\d+)?",
    r"\(\d{1,2}\)",
    r"\bISO(?:/IEC)?\s*\d+(?:[-\u2013]\d+)*",
    r"\bITU-T\s+[A-Z]\.\d+(?:\.\d+)*",
    r"\bGRI\s*\d+(?:-\d+)?",
    r"\bESRS\s+E\d+-\d+",
    r"\bE\d+-\d+\b",
    # identifiers, versions, hashes
    r"\b[a-z]{2,4}-\d{1,3}\b",
    r"\brow-[a-z0-9-]+\b",
    r"\bv\d+(?:\.\d+)+\b",
    r"\b(?:Version|version|versions)\s+\d+(?:\.\d+)+(?:/\d+(?:\.\d+)+)*",
    r"\b[0-9a-f]{16,}\b",
    # list ordinals, dimensions, times
    r"^\s*\d+[.)]\s",
    r"\b\d+\s*[\u00d7x]\s*\d+\b",
    r"\b\d{1,2}:\d{2}\b",
    # citation keys in square brackets
    r"\[[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+(?:\s*,[^\]]*)?\]",
]
STRUCTURAL = [re.compile(pattern) for pattern in STRUCTURAL]
STATUS_CODE = re.compile(r"\b(?:HTTP|status|code|answered|returned)\s*:?\s*\d{3}\b", re.I)
BARE_STATUS = re.compile(r"\b(?:403|404|410|429|500|502|503)\b")
STATUS_HINT = re.compile(r"\bHTTP\b|\bstatus\b|\bresponse\b", re.I)


def mask_structure(text):
    """Blank out structural tokens, keeping string length."""
    masked = text
    for pattern in STRUCTURAL:
        masked = pattern.sub(lambda m: " " * len(m.group(0)), masked)
    masked = STATUS_CODE.sub(lambda m: " " * len(m.group(0)), masked)
    if STATUS_HINT.search(text):
        masked = BARE_STATUS.sub(lambda m: " " * len(m.group(0)), masked)
    return masked


NUMBER = re.compile(r"(?<![\w.])(\d[\d,]*(?:\.\d+)?)(?![\w])")
UNIT_AFTER = re.compile(
    r"\s?(%|ktCO2e|MtCO2e|GtCO2e|tCO2e|kgCO2e|tCO2|kWh|MWh|GWh|TWh|Wh|kW|MW|GW|TW|"
    r"GB|TB|PB|kg|km|EUR|USD|GBP|million|billion|bn|thousand|per cent|percent)\b",
    re.I,
)
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def to_number(text):
    cleaned = text.replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


FAMILY = {
    "g": "mass", "kg": "mass", "t": "mass", "kt": "mass", "mt": "mass", "gt": "mass",
    "gco2e": "mass", "kgco2e": "mass", "tco2e": "mass", "tco2": "mass",
    "ktco2e": "mass", "mtco2e": "mass", "gtco2e": "mass",
    "wh": "energy", "kwh": "energy", "mwh": "energy", "gwh": "energy", "twh": "energy",
    "w": "energy", "kw": "energy", "mw": "energy", "gw": "energy", "tw": "energy",
    "byte": "data", "gb": "data", "tb": "data", "pb": "data",
}
SCALE = {
    "g": 1.0, "kg": 1e3, "t": 1e6, "kt": 1e9, "mt": 1e12, "gt": 1e15,
    "gco2e": 1.0, "kgco2e": 1e3, "tco2e": 1e6, "tco2": 1e6,
    "ktco2e": 1e9, "mtco2e": 1e12, "gtco2e": 1e15,
    "wh": 1.0, "kwh": 1e3, "mwh": 1e6, "gwh": 1e9, "twh": 1e12,
    "w": 1.0, "kw": 1e3, "mw": 1e6, "gw": 1e9, "tw": 1e12,
    "gb": 1e9, "tb": 1e12, "pb": 1e15,
    "%": 1.0, "percent": 1.0, "per cent": 1.0,
}


def unit_base(value, unit):
    """Return (base value, family) for a printed value and its unit."""
    if not unit:
        return value, "plain"
    key = unit.lower()
    if key in ("million",):
        return value * 1e6, "plain"
    if key in ("billion", "bn"):
        return value * 1e9, "plain"
    if key == "thousand":
        return value * 1e3, "plain"
    if key not in SCALE:
        return value, "plain"
    return value * SCALE[key], FAMILY.get(key, "plain")


# --- register ---------------------------------------------------------------

def load_register():
    """Return the value register as a list of entries with a unit and a tolerance."""
    entries = []

    def add(value, unit, tolerance, key, kind):
        number = to_number(str(value)) if not isinstance(value, (int, float)) else float(value)
        if number is None:
            return
        base, family = unit_base(number, unit)
        entries.append(
            {"value": base, "family": family, "unit": unit or "",
             "tol": abs(tolerance) * (unit_base(1.0, unit)[0] if unit else 1.0),
             "key": key, "kind": kind}
        )
        if family != "plain":
            # A table cell may print the bare number and name the unit in a
            # neighbouring column, so the printed number matches too.
            entries.append({"value": number, "family": "plain", "unit": "",
                            "tol": abs(tolerance), "key": key, "kind": kind})

    for entry in json.loads((ROOT / "docs/values.json").read_text(encoding="utf-8")):
        add(entry.get("value"), entry.get("unit"), 0.0, entry.get("id"), "value card")

    for path in sorted(ROOT.glob(LEDGER_GLOB)):
        if path.name in ("ledgers.json", "substitutions.json"):
            continue
        try:
            ledger = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if not isinstance(ledger, dict):
            continue
        for row in ledger.get("rows") or []:
            rounding = row.get("round")
            tolerance = 0.5 * 10 ** -int(rounding) if isinstance(rounding, int) else 0.0
            unit = row.get("unit")
            for field in ("corpus_value", "source_value", "value"):
                if row.get(field) is not None:
                    add(row.get(field), unit, tolerance, row.get("id"), "ledger row")
        for case_id, case in (ledger.get("cases") or {}).items():
            tolerance = case.get("tolerance", 0.0)
            add(case.get("result"), case.get("unit"), tolerance, case_id, "declared arithmetic")

    return entries


def match_register(value, unit, entries):
    base, family = unit_base(value, unit)
    for entry in entries:
        if entry["family"] == family and abs(base - entry["value"]) <= entry["tol"] + 1e-9:
            return entry
    # A table cell may print the bare number and name the unit elsewhere, and
    # a register unit such as `kgCO2e per kWh` is not in the scale table.
    for entry in entries:
        if entry["family"] == "plain" and abs(value - entry["value"]) <= entry["tol"] + 1e-9:
            return entry
    # A share may be printed as 80 or 0.8.
    if family == "%":
        for entry in entries:
            if entry["family"] == "%" and abs(base / 100.0 - entry["value"]) <= entry["tol"] + 1e-9:
                return entry
    return None


# --- census -----------------------------------------------------------------

def sentence_of(text, start, end):
    bounds = [0]
    for match in SENTENCE_SPLIT.finditer(text):
        bounds.append(match.end())
    bounds.append(len(text))
    for left, right in zip(bounds, bounds[1:]):
        if left <= start < right:
            return text[left:right].strip()
    return text


BUILD_COUNTS = {
    "indexed documents": "documents",
    "retrieval chunks": "chunks",
    "cited sources": "bibliography entries",
    "bibliography entries": "bibliography entries",
    "company cards": "company cards",
    "recorded corrections": "corrections",
    "findings": "findings",
}


COUNTER_HINT = re.compile(
    r"\b(?:rows?|documents?|quantities|match the source|covered out of|"
    r"cannot be verified|differ|entries)\b", re.I)
QUOTED = re.compile(r"[\u201c\u201d\"]")


def build_count_origin(sentence):
    lowered = sentence.lower()
    if COUNTER_HINT.search(sentence):
        return "count in the page summary, computed by the build from the ledgers"
    if QUOTED.search(sentence):
        return "quoted earlier claim, not a current value row"
    for label, name in BUILD_COUNTS.items():
        if label in lowered:
            return "count declared by the build output (%s in dist/)" % name
    if "version 0." in lowered or "version 0.0" in lowered:
        return "count inside the version history"
    if re.search(r"-row\b", lowered):
        return "count inside the version history (table export size)"
    return ""


def census():
    entries = load_register()
    pages = sorted(ROOT.glob(PAGES_GLOB))
    register = []
    text_numbers = []
    orphans = []
    excluded = 0
    counted = 0

    for path in pages:
        name = path.relative_to(ROOT / "docs").as_posix()
        raw = path.read_text(encoding="utf-8")
        scopes = citation_scopes(raw)
        version_page = "version" in raw.lower()
        for block in parse_blocks(raw):
            if version_page and re.fullmatch(r"\d+\.\d+", block["text"]):
                excluded += 1
                continue
            masked = mask_structure(block["text"])
            excluded += len(NUMBER.findall(block["text"])) - len(NUMBER.findall(masked))
            cited = block["cite"] or bool(SOURCES_LINE.search(block["text"]))
            if not cited and block["start"] is not None and in_scopes(block["start"], scopes):
                cited = True
            for match in NUMBER.finditer(masked):
                counted += 1
                value = to_number(match.group(1))
                if value is None:
                    excluded += 1
                    continue
                after = UNIT_AFTER.match(block["text"], match.end())
                unit = after.group(1) if after else ""
                sentence = sentence_of(block["text"], match.start(), match.end())
                occurrence = {
                    "page": name,
                    "number": match.group(1),
                    "unit": unit,
                    "sentence": sentence,
                    "block": block["text"][:400],
                }
                hit = match_register(value, unit, entries)
                if hit is not None:
                    occurrence["key"] = hit["key"]
                    register.append(occurrence)
                elif cited:
                    text_numbers.append(occurrence)
                else:
                    occurrence["origin"] = build_count_origin(sentence)
                    orphans.append(occurrence)

    for occurrence in orphans:
        if not occurrence["origin"]:
            occurrence["origin"] = "no register row and no declared source in the sentence"

    return {
        "schema": 1,
        "counts": {
            "pages": len(pages),
            "numbers": counted,
            "excluded": excluded,
            "register": len(register),
            "text": len(text_numbers),
            "orphans": len(orphans),
        },
        "register": register,
        "text": text_numbers,
        "orphans": orphans,
    }


def write_report(result):
    counts = result["counts"]
    lines = [
        "# Site numbers — register, text or orphan",
        "",
        "Date: 2026-12-11. One tool: "
        "`python3 tools/check_site_numbers.py`. It reads every published "
        "page under `docs/`, extracts each number in the body and in the "
        "tables, and asks three questions in order.",
        "",
        "1. **Register.** Does the number equal a registered value, with the "
        "same precision or inside the rounding the card declares?",
        "2. **Text.** Is the number inside a block that the page attributes "
        "to a source (a `Sources:` line, an inline citation key, a link to "
        "the sources or bibliography page)?",
        "3. **Orphan.** Neither. The list below is the result. No value is "
        "changed.",
        "",
        "Structural numbers are excluded from all three lists: years, page "
        "and section locators, legal and standard references, row "
        "identifiers, versions, hashes, HTTP status codes and list ordinals.",
        "",
        "## Counts",
        "",
        "| List | Numbers |",
        "|---|---:|",
        "| in the register | " + str(counts["register"]) + " |",
        "| declared text | " + str(counts["text"]) + " |",
        "| orphans | " + str(counts["orphans"]) + " |",
        "| structural, excluded | " + str(counts["excluded"]) + " |",
        "| number tokens read | " + str(counts["numbers"]) + " |",
        "",
        "Pages read: " + str(counts["pages"]) + ".",
        "The three lists are in `site-numbers.json`: `register`, `text` and "
        "`orphans`, one entry per number with its page and sentence. This "
        "page prints the orphan list in full and the other two per page.",
        "",
        "## Orphans",
        "",
    ]
    if result["orphans"]:
        lines += [
            "| Page | Number | Unit | Sentence | Where it seems to come from |",
            "|---|---:|---|---|---|",
        ]
        for item in result["orphans"]:
            sentence = item["sentence"].replace("|", "\\|")
            lines.append(
                "| `" + item["page"] + "` | " + item["number"] + " | "
                + (item["unit"] or " ") + " | " + sentence + " | "
                + item["origin"] + " |"
            )
    else:
        lines.append("None.")
    lines += [
        "",
        "## Per page",
        "",
        "| Page | Register | Text | Orphans |",
        "|---|---:|---:|---:|",
    ]
    pages = sorted({item["page"] for key in ("register", "text", "orphans")
                    for item in result[key]})
    for page in pages:
        lines.append(
            "| `" + page + "` | "
            + str(sum(1 for item in result["register"] if item["page"] == page)) + " | "
            + str(sum(1 for item in result["text"] if item["page"] == page)) + " | "
            + str(sum(1 for item in result["orphans"] if item["page"] == page)) + " |"
        )
    a = lines
    MD_OUT.write_text("\n".join(a) + "\n", encoding="utf-8")
    JSON_OUT.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true",
                        help="fail if the committed report is stale or lists a different set of orphans")
    args = parser.parse_args()
    result = census()
    if args.check:
        if not JSON_OUT.exists():
            print("missing " + str(JSON_OUT))
            return 1
        committed = json.loads(JSON_OUT.read_text(encoding="utf-8"))
        def key(item):
            return (item["page"], item["number"], item["unit"], item["sentence"])
        current = {key(item) for item in result["orphans"]}
        known = {key(item) for item in committed.get("orphans", [])}
        if current != known:
            for item in sorted(current - known):
                print("new orphan:", item)
            for item in sorted(known - current):
                print("stale orphan:", item)
            return 1
        if committed.get("counts") != result["counts"]:
            print("stale counts:", committed.get("counts"), "now:", result["counts"])
            return 1
        print("OK: " + str(len(current)) + " orphans match the committed report")
        return 0
    write_report(result)
    counts = result["counts"]
    print("pages:", counts["pages"], "numbers:", counts["numbers"])
    print("register:", counts["register"], "text:", counts["text"],
          "orphans:", counts["orphans"], "excluded:", counts["excluded"])
    print("report:", MD_OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
