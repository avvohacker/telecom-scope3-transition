#!/usr/bin/env python3
"""Check the numerical values in docs/values.json against extracted source text.

Each entry names its source card, the page that holds the value and the value
itself. This tool does not download anything and does not read PDF bytes: a
PDF keeps its text in compressed streams, so a byte scan reports false
mismatches, and the repository adds no PDF library. Supply the extracted text
instead, one file per source key, named after the key in lower case:

    <text-dir>/<key>.txt

The text may mark pages with lines such as `===== PDFPAGE 94 =====`; when it
does, only the entry's `pdf_page` is searched. Without markers the whole file
is searched and the verdict says so.

The check is anchored. The number must stand near the entry it belongs to,
not anywhere on the page. The anchor comes from the source card: the line in
`sources/**/<key>.md` that states the value, or, when the card does not state
it, the entry's `workbook_sheet`/`workbook_line`/`unit` fields. A match needs
one shared phrase from that anchor, or at least two shared words, within 240
characters of the printed number. If the card gives no anchor at all, the
verdict is `not-locatable` and the detail says why.

Verdicts:
  ok             - the value is on the declared page near its anchor, or
                   (with a declared `rounding`) the page holds the source
                   number near the anchor and rounding it to the declared
                   places gives the value
  mismatch       - the page text exists, the value (or its rounded source)
                   is absent, or it is on the page away from the anchor
  not-locatable  - the page text exists, but the source card gives no anchor
                   for this value; the detail names the reason
  never-verified - no text file, or no `pdf_page` on the entry

Rounding (opt-in, per entry): an entry may declare

    "rounding": {"source_decimals": 5, "declared_decimals": 2}

meaning: the source prints 5 decimal places and this register declares
2. The check then also accepts a printed number with exactly
`source_decimals` decimal places whose value, rounded half-up to
`declared_decimals` places, equals the declared value exactly. A
printed number with a different count of decimal places never matches
by this route: that is a different number, not a rounding.

Usage:
    python3 tools/verify_values.py --text-dir /tmp/text
    python3 tools/verify_values.py --text-dir /tmp/text --only tele2-2025-s3-total
    python3 tools/verify_values.py --text-dir /tmp/text --output-markdown docs/reports/verify-values.md
"""

import argparse
import datetime
import json
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_VALUES_PATH = os.path.join(PROJECT_ROOT, "docs", "values.json")
DECLARED_ARITH_PATH = os.path.join(PROJECT_ROOT, "docs", "numbers", "declared-arith.json")
SOURCES_DIR = os.path.join(PROJECT_ROOT, "sources")

PAGE_MARKER = re.compile(r"^===== PDFPAGE (\d+) =====$", re.MULTILINE)
NUMBER_TOKEN = re.compile(r"\d[\d.,]*\d|\d")
WORD_TOKEN = re.compile(r"[a-z][a-z0-9-]{1,}|\d{1,4}")

# One anchor window and one threshold for every entry. Do not lower them to
# make a value pass: a value that does not meet them is a real finding.
ANCHOR_WINDOW = 240
ANCHOR_MIN_TERMS = 2

ANCHOR_STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "these", "those",
    "are", "was", "were", "has", "have", "had", "its", "their", "they",
    "them", "into", "over", "under", "about", "than", "then", "also",
    "such", "each", "per", "all", "any", "not", "but", "can", "may",
    "will", "would", "could", "should", "been", "being", "more", "most",
    "less", "least", "pdf", "page", "of", "in", "on", "to", "by", "as",
    "at", "is", "it", "be", "or", "an", "a",
}

# A unit or a column name is not a label. A row of another table can share
# "kgCO2e" or "row" with the anchor; that alone must not make the value ok.
WEAK_ANCHOR_TERMS = {
    "row", "column", "table", "sheet", "value", "unit", "kgco2e",
    "tco2e", "co2e", "co2eq", "tonne", "tonnes", "kwh", "mwh",
}


def normalize_number(text):
    """Normalize a printed number for comparison.

    - groups of three digits after a separator are thousands: 1.097.573,
      5,710,423 and 1,706,690.1409 are 1097573, 5710423 and 1706690.1409;
    - a single separator with digits after it is a decimal point: 0.27 and
      6.61 stay 0.27 and 6.61;
    - a bare integer is its own value: 1097573 stays 1097573.

    Separators in groups of three are read as thousands by convention, so
    240,827 and 240.827 both mean 240827.

    Returns a float, or None if the text is not a number.
    """
    if text is None:
        return None
    text_clean = re.sub(r"[^\d.,]", "", str(text)).strip(".,")
    if not text_clean:
        return None
    grouped = re.fullmatch(r"(\d{1,3}(?:[.,]\d{3})+)(?:[.,](\d+))?", text_clean)
    if grouped:
        whole = re.sub(r"[.,]", "", grouped.group(1))
        decimals = grouped.group(2)
        return float(whole + "." + decimals if decimals else whole)
    decimal = re.fullmatch(r"\d+[.,]\d+", text_clean)
    if decimal:
        return float(text_clean.replace(",", "."))
    if re.fullmatch(r"\d+", text_clean):
        return float(text_clean)
    return None


def numbers_in(text):
    """Yield the normalized numbers printed in a text."""
    for token in re.findall(r"\d[\d.,]*\d|\d", text):
        value = normalize_number(token)
        if value is not None:
            yield value


def page_text(text, page):
    """Return the text of one marked page, or None when the text has no markers."""
    markers = list(PAGE_MARKER.finditer(text))
    if not markers:
        return None
    for index, marker in enumerate(markers):
        if int(marker.group(1)) != page:
            continue
        end = markers[index + 1].start() if index + 1 < len(markers) else len(text)
        return text[marker.end():end]
    return ""


def _rounding_places(entry):
    """Return (source_decimals, declared_decimals) or None.

    The declaration must be well formed: two non-negative integers with
    declared <= source. Anything else is ignored, so a malformed field
    can never widen a match.
    """
    spec = entry.get("rounding")
    if not isinstance(spec, dict):
        return None
    source_places = spec.get("source_decimals")
    declared_places = spec.get("declared_decimals")
    if not (isinstance(source_places, int) and isinstance(declared_places, int)):
        return None
    if isinstance(source_places, bool) or isinstance(declared_places, bool):
        return None
    if source_places < 0 or declared_places < 0 or declared_places > source_places:
        return None
    return source_places, declared_places


def _printed_decimals(token):
    """Decimal places as printed in one token, under normalize_number rules.

    Groups of three are thousands (0 decimals, or the tail length when a
    final group is not three digits); a single separator followed by
    other digits is a decimal point.
    """
    cleaned = re.sub(r"[^\d.,]", "", str(token)).strip(".,")
    if not cleaned:
        return None
    grouped = re.fullmatch(r"(\d{1,3}(?:[.,]\d{3})+)(?:[.,](\d+))?", cleaned)
    if grouped:
        return len(grouped.group(2)) if grouped.group(2) else 0
    if re.fullmatch(r"\d+[.,]\d+", cleaned):
        sep = max(cleaned.rfind("."), cleaned.rfind(","))
        return len(cleaned) - sep - 1
    if re.fullmatch(r"\d+", cleaned):
        return 0
    return None


def _rounding_hits(text, source_places, declared_places, target):
    """Printed numbers with exactly `source_places` decimals whose
    half-up rounding to `declared_places` equals Decimal(target).

    Returns (value, start, end) tuples so the caller can check the anchor.
    """
    if target is None:
        return []
    quantum = Decimal(1).scaleb(-declared_places)
    wanted = Decimal(str(target))
    hits = []
    for match in NUMBER_TOKEN.finditer(text):
        token = match.group()
        if _printed_decimals(token) != source_places:
            continue
        value = normalize_number(token)
        if value is None:
            continue
        if Decimal(str(value)).quantize(quantum, rounding=ROUND_HALF_UP) == wanted:
            hits.append((value, match.start(), match.end()))
    return hits


def _word_tokens(text):
    """Lower-case words and short numbers, in order, with punctuation dropped."""
    return WORD_TOKEN.findall(text.lower())


def _drop_number(text, target):
    """Remove every printed token that normalizes to `target` from a line."""
    pieces = []
    last = 0
    for match in NUMBER_TOKEN.finditer(text):
        if normalize_number(match.group()) == target:
            pieces.append(text[last:match.start()])
            pieces.append(" ")
            last = match.end()
    pieces.append(text[last:])
    return "".join(pieces)


def _strong_word(word):
    """A label word, not a unit, a column name or a stopword."""
    return (not word.isdigit() and word not in ANCHOR_STOPWORDS
            and word not in WEAK_ANCHOR_TERMS)


def _phrases(words):
    """Adjacent word pairs that can serve as a phrase anchor.

    A pair made only of a unit or a column name (for example `kgCO2e per`)
    is not a label: another row can share it. At least one word must be a
    label word.
    """
    result = set()
    for first, second in zip(words, words[1:]):
        if first.isdigit() and second.isdigit():
            continue
        if not (_strong_word(first) or _strong_word(second)):
            continue
        result.add(first + " " + second)
    return result


def anchor_for(entry, card_text):
    """Return (anchor, None) or (None, reason).

    The entry's `anchor_line` wins: a ledger row can name the exact table row
    even when the card summarises the value in other words. When the entry has
    no `anchor_line`, the card's own line that states the value is the anchor.
    When the card does not state it, the entry's workbook locator is the
    anchor. A source card with neither cannot locate the value: the caller
    must say `not-locatable`, not `ok`.
    """
    value = entry.get("value")
    target = normalize_number(value)
    if target is None:
        return None, "value " + repr(value) + " is not a number"

    line = entry.get("anchor_line")
    if line:
        line = str(line)
    else:
        line = None
    if line is None and card_text:
        body = card_text
        if body.startswith("---"):
            parts = body.split("---", 2)
            if len(parts) >= 3:
                body = parts[2]
        for candidate in body.splitlines():
            if not candidate.strip():
                continue
            if any(normalize_number(token) == target
                   for token in NUMBER_TOKEN.findall(candidate)):
                line = candidate.strip()
                break

    if line is None:
        locator = " ".join(
            str(entry.get(name)) for name in ("workbook_sheet", "workbook_line")
            if entry.get(name)
        ).strip()
        if locator:
            line = " ".join(
                str(entry.get(name)) for name in ("workbook_sheet", "workbook_line", "unit")
                if entry.get(name)
            ).strip()
        elif card_text is None:
            return None, ("source card not found for citation key "
                          + str(entry.get("citation_key")))
        else:
            return None, "source card states no line with value " + str(value)

    cleaned = _drop_number(line, target)
    words = _word_tokens(cleaned)
    terms = {word for word in words if not word.isdigit() and word not in ANCHOR_STOPWORDS}
    phrases = _phrases(words)
    if not phrases and len(terms) < ANCHOR_MIN_TERMS:
        # A table row can be only years and numbers: "2025** 0.12943 ...
        # 0.14396". It is still the anchor the ledger names, so match the
        # row itself near the value instead of inventing label words.
        if entry.get("anchor_line"):
            return {"terms": set(), "phrases": set(), "line": line,
                    "line_only": True}, None
        return None, "anchor line for value " + str(value) + " has no usable words"
    return {"terms": terms, "phrases": phrases, "line": line}, None


def card_table_conflict(entry, card_text):
    """Return a card table row that contradicts the entry's value.

    Some workbook cards repeat a worksheet value in a Markdown table. When
    the entry names the worksheet and the unit, that row is the card's own
    claim. If the row has the same worksheet and unit but not the value, the
    card and the inventory disagree. The workbook locator must not hide that:
    a reader checks the card before the workbook.
    """
    sheet = str(entry.get("workbook_sheet") or "").strip()
    unit = str(entry.get("unit") or "").strip()
    target = normalize_number(entry.get("value"))
    if not card_text or not sheet or not unit or target is None:
        return None
    body = card_text
    if body.startswith("---"):
        parts = body.split("---", 2)
        if len(parts) >= 3:
            body = parts[2]
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue
        if cells[0].lower() != sheet.lower() or cells[-1].lower() != unit.lower():
            continue
        numbers = [normalize_number(token) for token in NUMBER_TOKEN.findall(stripped)]
        if not any(number == target for number in numbers):
            return stripped
    return None


def _window_matches(window, anchor):
    """Return the anchor terms and phrases that occur in one page window."""
    words = _word_tokens(window)
    terms = {word for word in words if not word.isdigit() and word not in ANCHOR_STOPWORDS}
    return anchor["terms"] & terms, anchor["phrases"] & _phrases(words)


def _anchored(text, start, end, anchor):
    """True when the number at [start, end) stands near its anchor."""
    window = text[max(0, start - ANCHOR_WINDOW):min(len(text), end + ANCHOR_WINDOW)]
    if anchor.get("line_only"):
        flat = " ".join(anchor["line"].split())
        return flat in " ".join(window.split()), set(), set()
    term_hits, phrase_hits = _window_matches(window, anchor)
    strong_hits = {term for term in term_hits if term not in WEAK_ANCHOR_TERMS}
    near = bool(phrase_hits) or (len(term_hits) >= ANCHOR_MIN_TERMS and bool(strong_hits))
    return near, term_hits, phrase_hits


def _number_spans(text, target):
    """Return every (start, end) where the text prints `target`."""
    spans = []
    for match in NUMBER_TOKEN.finditer(text):
        if normalize_number(match.group()) == target:
            spans.append((match.start(), match.end()))
    return spans


def find_source_card(entry):
    """Return the text of the card for this entry's citation key, or None.

    An exact `id` match wins over a `corpus_keys` match. The DESNZ workbook
    card and the DESNZ methodology card both name DESNZ-2026, and the
    methodology card must not shadow the workbook.
    """
    key = str(entry.get("citation_key", "")).lower()
    if not key:
        return None
    corpus_match = None
    for root, dirs, files in os.walk(SOURCES_DIR):
        dirs.sort()
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            path = os.path.join(root, name)
            try:
                with open(path, "r", encoding="utf-8", errors="replace") as handle:
                    content = handle.read()
            except OSError:
                continue
            match = re.search(r"^---\n(.*?)\n---", content, re.DOTALL)
            if not match:
                continue
            front = match.group(1)
            key_match = re.search(r"^id\s*:\s*(.+)$", front, re.MULTILINE)
            if key_match and key_match.group(1).strip().strip("\"'") == key:
                return content
            corpus = re.search(r"^corpus_keys\s*:\s*\[(.*?)\]", front, re.MULTILINE)
            if corpus_match is None and corpus:
                keys = [item.strip().strip("\"'") for item in corpus.group(1).split(",")]
                if key.upper() in [item.upper() for item in keys]:
                    corpus_match = content
    return corpus_match


def source_url(card_text):
    """Return the direct source file URL (PDF or XLSX), else the card URL."""
    if not card_text:
        return None
    fallback = None
    for field in ("file_url", "url"):
        match = re.search(r"^" + field + r"\s*:\s*[\"']?(https?[^\s\"']+)", card_text,
                          re.MULTILINE)
        if not match:
            continue
        url = match.group(1)
        if fallback is None:
            fallback = url
        if re.search(r"\.(?:pdf|xlsx)(?:[?#]|$)", url, re.IGNORECASE):
            return url
    direct = re.search(r"https?://[^\s\"')]+\.(?:pdf|xlsx)", card_text, re.IGNORECASE)
    if direct:
        return direct.group(0)
    return fallback


def load_declared_arithmetic(path=None):
    """Load the declared arithmetic cases, discarding any malformed case.

    The file is the only place where a sum, a unit conversion or a rounding
    tolerance can widen an exact match. A malformed case is ignored, so it
    cannot turn a mismatch into an `ok`.
    """
    try:
        with open(path or DECLARED_ARITH_PATH, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return {}
    cases = data.get("cases") if isinstance(data, dict) else None
    if not isinstance(cases, dict):
        return {}
    valid = {}
    for key, case in cases.items():
        if not isinstance(case, dict):
            continue
        kind = case.get("kind")
        if kind not in ("sum", "conversion", "ratio", "rounding"):
            continue
        if normalize_number(case.get("result")) is None:
            continue
        if kind in ("sum", "conversion"):
            components = case.get("components")
            if not isinstance(components, list) or not components:
                continue
            if any(not isinstance(item, dict)
                   or normalize_number(item.get("value")) is None
                   for item in components):
                continue
            if kind == "conversion":
                divisor = normalize_number(case.get("divisor"))
                if divisor is None or divisor == 0:
                    continue
        elif kind == "ratio":
            fields_ok = True
            for field in ("numerator", "denominator"):
                item = case.get(field)
                if (not isinstance(item, dict)
                        or normalize_number(item.get("value")) is None):
                    fields_ok = False
            tolerance = normalize_number(case.get("tolerance", 0))
            if not fields_ok or tolerance is None or tolerance < 0:
                continue
            valid[str(key)] = case
            continue
        else:
            if normalize_number(case.get("source_value")) is None:
                continue
            if case.get("source_divisor") is not None:
                divisor = normalize_number(case.get("source_divisor"))
                if divisor is None or divisor == 0:
                    continue
            tolerance = normalize_number(case.get("tolerance"))
            if tolerance is None or tolerance < 0:
                continue
        valid[str(key)] = case
    return valid


def _declared_arithmetic(entry, case):
    """Apply one declared case and return (verdict, detail).

    The published value must equal the case's declared result. A sum must
    have remainder 0; a conversion must have remainder 0 after its divisor;
    a rounding must stay inside the declared tolerance. Any other remainder
    is a mismatch and names the remainder.
    """
    value = normalize_number(entry.get("value"))
    declared = normalize_number(case.get("result"))
    if value is None or declared is None:
        return "mismatch", "declared arithmetic has no numeric result"
    if value != declared:
        return ("mismatch", "declared arithmetic is for " + str(case.get("result"))
                + ", entry says " + str(entry.get("value")))
    kind = case.get("kind")
    if kind in ("sum", "conversion"):
        total = Decimal(0)
        components = case.get("components") or []
        for component in components:
            total += Decimal(str(normalize_number(component.get("value"))))
        if kind == "conversion":
            total = total / Decimal(str(normalize_number(case.get("divisor"))))
        difference = Decimal(str(value)) - total
        tolerance = normalize_number(case.get("tolerance", 0)) or 0
        if abs(difference) <= Decimal(str(tolerance)):
            return ("ok", "declared " + kind + " of " + str(len(components))
                    + " printed component(s) gives " + str(total)
                    + "; difference " + str(difference) + " within " + str(tolerance))
        return ("mismatch", "declared " + kind + " gives " + str(total)
                + "; remainder " + str(difference) + " is not declared")
    if kind == "ratio":
        numerator = Decimal(str(normalize_number(case["numerator"]["value"])))
        denominator = Decimal(str(normalize_number(case["denominator"]["value"])))
        total = numerator / denominator
        difference = Decimal(str(value)) - total
        tolerance = Decimal(str(normalize_number(case.get("tolerance", 0)) or 0))
        if abs(difference) <= tolerance:
            return ("ok", "declared ratio " + str(numerator) + " / "
                    + str(denominator) + " gives " + str(total)
                    + "; difference " + str(difference) + " within " + str(tolerance))
        return ("mismatch", "declared ratio gives " + str(total)
                + "; difference " + str(difference) + " is outside " + str(tolerance))
    source = normalize_number(case.get("source_value"))
    divisor = normalize_number(case.get("source_divisor")) or 1
    source = float(Decimal(str(source)) / Decimal(str(divisor)))
    tolerance = normalize_number(case.get("tolerance"))
    difference = Decimal(str(value)) - Decimal(str(source))
    if abs(difference) <= Decimal(str(tolerance)):
        return ("ok", "declared rounding: source " + str(source) + " to "
                + str(value) + "; difference " + str(difference)
                + " is within " + str(tolerance))
    return ("mismatch", "declared rounding: source " + str(source) + " to "
            + str(value) + "; difference " + str(difference)
            + " is outside " + str(tolerance))


def _check_value(entry, text, card_text=None, arithmetic=None):
    """Check one values.json entry against the text of its source.

    Returns a dict with the verdict and the evidence behind it.

    Without a `rounding` declaration the match is exact. With one, a
    printed number with exactly `source_decimals` decimal places also
    matches when rounding it (half-up) to `declared_decimals` places
    gives the declared value exactly. In both routes the number must
    stand near the anchor taken from the source card.
    """
    value = entry["value"]
    page = entry.get("pdf_page")
    declared = (arithmetic or {}).get(entry.get("id"))
    if (page is None or text is None) and declared \
            and declared.get("kind") != "rounding":
        verdict, detail = _declared_arithmetic(entry, declared)
        return {"verdict": verdict, "matched_numbers": [],
                "arithmetic": entry.get("id"),
                "detail": detail + " (case " + str(entry.get("id")) + ")"}
    if page is None:
        return {"verdict": "never-verified", "matched_numbers": [],
                "detail": "no page specified"}
    if text is None:
        return {"verdict": "never-verified", "matched_numbers": [],
                "detail": "no extracted text supplied"}

    conflict = card_table_conflict(entry, card_text)
    if conflict:
        return {"verdict": "mismatch", "matched_numbers": [],
                "detail": ("source card table states a different value for "
                           + str(entry.get("workbook_sheet")) + ": " + conflict)}

    anchor, reason = anchor_for(entry, card_text)
    if anchor is None:
        return {"verdict": "not-locatable", "matched_numbers": [],
                "detail": reason}

    scoped = page_text(text, page)
    if scoped is None:
        searched, scope = text, "whole file (no page markers in the text)"
    else:
        searched, scope = scoped, "page " + str(page)

    target = normalize_number(value)
    if target is None:
        return {"verdict": "not-locatable", "matched_numbers": [],
                "detail": "value " + repr(value) + " is not a number"}

    spans = _number_spans(searched, target)
    for start, end in spans:
        anchored, term_hits, phrase_hits = _anchored(searched, start, end, anchor)
        if anchored:
            return {"verdict": "ok", "matched_numbers": [target],
                    "detail": ("value " + str(value) + " found in " + scope
                               + " near the anchor: " + anchor["line"][:160])}

    places = _rounding_places(entry)
    if places is not None:
        source_places, declared_places = places
        hits = _rounding_hits(searched, source_places, declared_places, target)
        for hit, start, end in hits:
            anchored, term_hits, phrase_hits = _anchored(searched, start, end, anchor)
            if anchored:
                return {"verdict": "ok", "matched_numbers": [hit],
                        "detail": ("value " + str(value) + " is " + str(hit)
                                   + " rounded to " + str(declared_places)
                                   + " decimal places (source prints "
                                   + str(source_places) + ") in " + scope
                                   + " near the anchor: " + anchor["line"][:160])}

    if declared:
        if declared.get("kind") == "rounding":
            source_value = normalize_number(declared.get("source_value"))
            source_spans = (_number_spans(searched, source_value)
                            if source_value is not None else [])
            anchored_source = False
            for start, end in source_spans:
                if _anchored(searched, start, end, anchor)[0]:
                    anchored_source = True
                    break
            if not anchored_source:
                return {"verdict": "mismatch", "matched_numbers": [],
                        "arithmetic": entry.get("id"),
                        "detail": ("declared source value " + str(source_value)
                                   + " not found near the anchor in " + scope)}
        verdict, detail = _declared_arithmetic(entry, declared)
        return {"verdict": verdict, "matched_numbers": [],
                "arithmetic": entry.get("id"),
                "detail": detail + " (case " + str(entry.get("id")) + ")"}

    if spans:
        return {"verdict": "mismatch", "matched_numbers": [],
                "detail": ("value " + str(value) + " found in " + scope
                           + " but not near the anchor: " + anchor["line"][:160])}
    return {"verdict": "mismatch", "matched_numbers": [],
            "detail": "value " + str(value) + " not found in " + scope}


def check_value(entry, text, card_text=None, arithmetic=None, ocr=False):
    """Return the check result, with an `-ocr` suffix when OCR text is used.

    An OCR read can swap a digit, so it never returns a plain `ok`, `mismatch`
    or `not-locatable`. The caller must be able to see that the evidence is
    OCR, not a text layer.
    """
    result = _check_value(entry, text, card_text, arithmetic)
    if ocr and result["verdict"] in ("ok", "mismatch", "not-locatable"):
        result["verdict"] += "-ocr"
    return result


def text_path(text_dir, entry):
    """Where the extracted text of an entry's source lives."""
    return os.path.join(text_dir, entry["citation_key"].lower() + ".txt")


def load_text(path):
    """Read an extracted-text file, or return None when it is absent."""
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return None


def write_markdown_report(path, results, text_dir, counts):
    """Write the run as a Markdown report, with the missing texts at the end."""
    today = datetime.date.today().isoformat()
    lines = [
        "# Numerical value check — " + today,
        "",
        "Command: `python3 tools/verify_values.py --text-dir "
        + (text_dir or "(none)") + "`",
        "",
        "The check is anchored to the source card. A value away from its "
        "anchor is a mismatch, not an `ok`. A missing text file is "
        "`never-verified`.",
        "",
        "| ID | Citation key | Value | Page | Verdict | Detail |",
        "|---|---|---:|---:|---|---|",
    ]
    for result in results:
        detail = result["detail"].replace("|", "\\|")
        lines.append(
            "| " + result["id"] + " | " + result["citation_key"] + " | "
            + str(result["value"]) + " | " + str(result["pdf_page"]) + " | "
            + result["verdict"] + " | " + detail + " |"
        )

    lines += [
        "",
        "## Summary",
        "",
        "- ok: " + str(counts.get("ok", 0)),
        "- mismatch: " + str(counts.get("mismatch", 0)),
        "- not-locatable: " + str(counts.get("not-locatable", 0)),
        "- never-verified: " + str(counts.get("never-verified", 0)),
        "",
        "## Missing source texts",
        "",
    ]

    missing = {}
    for result in results:
        if result["verdict"] == "never-verified" and "no extracted text" in result["detail"]:
            missing.setdefault(result["citation_key"], []).append(result)

    if not missing:
        lines.append("None: every entry had an extracted text file.")
    else:
        for key in sorted(missing):
            entries = missing[key]
            card = find_source_card({"citation_key": key})
            url = source_url(card) or "(no file_url in the card)"
            text_file = os.path.join(text_dir or "", key.lower() + ".txt")
            lines.append(
                "- **" + key + "** — " + str(len(entries))
                + " entry/entries; text file missing: `" + text_file
                + "`; source: " + url
            )

    lines += [
        "",
        "A missing text is not a value finding. It means the repository has "
        "no extracted text for that source, so the value was not checked.",
        "",
    ]
    backlog_path = os.path.join(os.path.dirname(os.path.abspath(path)),
                                "verify-values-backlog.md")
    if os.path.exists(backlog_path):
        with open(backlog_path, "r", encoding="utf-8") as handle:
            backlog = handle.read().strip()
        if backlog:
            lines += [backlog, ""]
    report_dir = os.path.dirname(os.path.abspath(path))
    os.makedirs(report_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Check values in docs/values.json against source text")
    parser.add_argument("--text-dir", default=None,
                        help="Directory holding <key>.txt files extracted from the source PDFs")
    parser.add_argument("--only", action="append", default=[],
                        help="Check only these entry ids from values.json")
    parser.add_argument("--check", action="store_true",
                        help="Exit 1 if any entry is a mismatch or not-locatable")
    parser.add_argument("--output-markdown", default=None,
                        help="Write the run as a Markdown report")
    args = parser.parse_args()

    try:
        with open(DOCS_VALUES_PATH, "r", encoding="utf-8") as f:
            values = json.load(f)
    except Exception as exc:
        print("Error loading values from " + DOCS_VALUES_PATH + ": " + str(exc), file=sys.stderr)
        sys.exit(1)

    if args.only:
        values = [v for v in values if v["id"] in args.only]

    print("Checking " + str(len(values)) + " numerical values...")
    print("=" * 80)

    counts = {}
    results = []
    declarations = load_declared_arithmetic()
    for i, entry in enumerate(values, 1):
        text = None
        if args.text_dir:
            text = load_text(text_path(args.text_dir, entry))
        card_text = find_source_card(entry)
        result = check_value(entry, text, card_text, declarations)
        results.append({
            "id": entry["id"],
            "citation_key": entry["citation_key"],
            "value": entry["value"],
            "pdf_page": entry.get("pdf_page"),
            "verdict": result["verdict"],
            "detail": result["detail"],
            "arithmetic": result.get("arithmetic"),
        })
        counts[result["verdict"]] = counts.get(result["verdict"], 0) + 1
        print("[" + str(i) + "/" + str(len(values)) + "] " + entry["citation_key"]
              + " " + str(entry["value"]) + " " + entry.get("unit", ""))
        print("  verdict: " + result["verdict"] + " - " + result["detail"])

    print("\nSUMMARY")
    for verdict in sorted(counts):
        print("  " + verdict + ": " + str(counts[verdict]))
    print("  declared arithmetic applied: "
          + str(sum(1 for result in results if result.get("arithmetic"))))

    if args.output_markdown:
        write_markdown_report(args.output_markdown, results, args.text_dir, counts)
        print("\nMarkdown report: " + args.output_markdown)

    if args.check and (counts.get("mismatch", 0) or counts.get("not-locatable", 0)):
        print("\n--check: exit 1 (" + str(counts.get("mismatch", 0))
              + " mismatch(es), " + str(counts.get("not-locatable", 0))
              + " not-locatable)")
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
