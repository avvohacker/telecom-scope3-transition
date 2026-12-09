#!/usr/bin/env python3
"""Check the numerical values in docs/values.json against PDF text.

Each entry names its source card, the page that holds the value and the value
itself. This tool does not download anything and does not read PDF bytes: a
PDF keeps its text in compressed streams, so a byte scan reports false
mismatches, and the repository adds no PDF library. Supply the extracted text
instead, one file per source key, named after the key in lower case:

    <text-dir>/<key>.txt

The text may mark pages with lines such as `===== PDFPAGE 94 =====`; when it
does, only the entry's `pdf_page` is searched. Without markers the whole file
is searched and the verdict says so.

Verdicts:
  ok             - the value is in the declared page's text, or (with a
                   declared `rounding`) the page holds the source number
                   and rounding it to the declared places gives the value
  mismatch       - the page text exists and neither holds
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
"""

import argparse
import json
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_VALUES_PATH = os.path.join(PROJECT_ROOT, "docs", "values.json")

PAGE_MARKER = re.compile(r"^===== PDFPAGE (\d+) =====$", re.MULTILINE)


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
    half-up rounding to `declared_places` equals Decimal(target)."""
    if target is None:
        return []
    quantum = Decimal(1).scaleb(-declared_places)
    wanted = Decimal(str(target))
    hits = []
    for token in re.findall(r"\d[\d.,]*\d|\d", text):
        if _printed_decimals(token) != source_places:
            continue
        value = normalize_number(token)
        if value is None:
            continue
        if Decimal(str(value)).quantize(quantum, rounding=ROUND_HALF_UP) == wanted:
            hits.append(value)
    return hits


def check_value(entry, text):
    """Check one values.json entry against the text of its source.

    Returns a dict with the verdict and the evidence behind it.

    Without a `rounding` declaration the match is exact. With one, a
    printed number with exactly `source_decimals` decimal places also
    matches when rounding it (half-up) to `declared_decimals` places
    gives the declared value exactly.
    """
    value = entry["value"]
    page = entry.get("pdf_page")
    if page is None:
        return {"verdict": "never-verified", "matched_numbers": [],
                "detail": "no page specified"}
    if text is None:
        return {"verdict": "never-verified", "matched_numbers": [],
                "detail": "no extracted text supplied"}

    scoped = page_text(text, page)
    if scoped is None:
        searched, scope = text, "whole file (no page markers in the text)"
    else:
        searched, scope = scoped, "page " + str(page)

    target = normalize_number(value)
    numbers = list(numbers_in(searched))
    if target is not None and target in numbers:
        return {"verdict": "ok", "matched_numbers": [target],
                "detail": "value " + str(value) + " found in " + scope}

    places = _rounding_places(entry)
    if places is not None and target is not None:
        source_places, declared_places = places
        hits = _rounding_hits(searched, source_places, declared_places, target)
        if hits:
            return {"verdict": "ok", "matched_numbers": hits,
                    "detail": ("value " + str(value) + " is " + str(hits[0])
                               + " rounded to " + str(declared_places)
                               + " decimal places (source prints "
                               + str(source_places) + ") in " + scope)}
    return {"verdict": "mismatch", "matched_numbers": [],
            "detail": "value " + str(value) + " not found in " + scope}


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


def main():
    parser = argparse.ArgumentParser(description="Check values in docs/values.json against PDF text")
    parser.add_argument("--text-dir", default=None,
                        help="Directory holding <key>.txt files extracted from the source PDFs")
    parser.add_argument("--only", action="append", default=[],
                        help="Check only these entry ids from values.json")
    parser.add_argument("--check", action="store_true",
                        help="Exit 1 if any entry is a mismatch")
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
    for i, entry in enumerate(values, 1):
        text = None
        if args.text_dir:
            text = load_text(text_path(args.text_dir, entry))
        result = check_value(entry, text)
        results.append({"id": entry["id"], "citation_key": entry["citation_key"],
                        "value": entry["value"], "pdf_page": entry.get("pdf_page"),
                        "verdict": result["verdict"], "detail": result["detail"]})
        counts[result["verdict"]] = counts.get(result["verdict"], 0) + 1
        print("[" + str(i) + "/" + str(len(values)) + "] " + entry["citation_key"]
              + " " + str(entry["value"]) + " " + entry.get("unit", ""))
        print("  verdict: " + result["verdict"] + " - " + result["detail"])

    print("\nSUMMARY")
    for verdict in sorted(counts):
        print("  " + verdict + ": " + str(counts[verdict]))

    if args.check and counts.get("mismatch", 0):
        print("\n--check: exit 1 (" + str(counts["mismatch"]) + " mismatch(es))")
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
