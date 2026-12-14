#!/usr/bin/env python3
"""Extract text from a PDF with the declared procedure and print its fingerprint.

Declared procedure (fixed so a reader can reproduce it byte for byte):

  Program : pymupdf (Python package `pymupdf`, imported as `fitz`)
  Version : 2.2
  Options : default text extraction, `page.get_text()` with no arguments,
            pages in document order, joined by a single "\\n", no trailing
            newline added.
  Output  : SHA-256 of the extracted text encoded as UTF-8.

The text itself is never printed by default: only its fingerprint. Pass
--print-text to emit the text on stdout (for local verification only; do not
commit it).

Usage:
    python3 tools/pdf_text_fingerprint.py --pdf path/to/file.pdf
    python3 tools/pdf_text_fingerprint.py --pdf path/to/file.pdf --json
    python3 tools/pdf_text_fingerprint.py --pdf path/to/file.pdf --print-text
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=FutureWarning)

TOOL_NAME = "pymupdf"
TOOL_VERSION = "2.2"
IMPORT_NAME = "fitz"
JOINER = "\n"


def extract_text(pdf_path):
    """Return the text extracted with the declared procedure."""
    try:
        import fitz
    except ImportError as exc:  # pragma: no cover - environment guard
        raise SystemExit("pymupdf (fitz) is required: %s" % exc)
    doc = fitz.open(str(pdf_path))
    parts = [page.get_text() for page in doc]
    doc.close()
    return JOINER.join(parts)


def fingerprint(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def procedure():
    return {
        "program": TOOL_NAME,
        "import": IMPORT_NAME,
        "version": TOOL_VERSION,
        "options": "page.get_text() with no arguments, pages in document order, "
                   "joined by a single newline, no trailing newline",
        "joiner": repr(JOINER),
        "encoding": "utf-8",
        "hash": "sha256",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pdf", required=True, help="path to the PDF file")
    parser.add_argument("--json", action="store_true", help="print JSON")
    parser.add_argument("--print-text", action="store_true",
                        help="also print the extracted text (local use only)")
    args = parser.parse_args(argv)

    pdf_path = Path(args.pdf)
    if not pdf_path.is_file():
        print("file not found: %s" % pdf_path, file=sys.stderr)
        return 2
    text = extract_text(pdf_path)
    fp = fingerprint(text)
    if args.json:
        print(json.dumps({
            "pdf": str(pdf_path),
            "fingerprint": fp,
            "chars": len(text),
            "procedure": procedure(),
        }, indent=2))
    else:
        print(fp)
    if args.print_text:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
