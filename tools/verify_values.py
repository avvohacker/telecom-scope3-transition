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
  ok             - the value is in the declared page's text
  mismatch       - the page text exists and the value is not in it
  never-verified - no text file, or no `pdf_page` on the entry

Usage:
    python3 tools/verify_values.py --text-dir /tmp/text
    python3 tools/verify_values.py --text-dir /tmp/text --only tele2-2025-s3-total
"""

import argparse
import json
import os
import re
import sys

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


def check_value(entry, text):
    """Check one values.json entry against the text of its source.

    Returns a dict with the verdict and the evidence behind it.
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
