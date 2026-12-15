#!/usr/bin/env bash
# Run the repository's external checks (second family) in one go.
# These checks need network access or external packages (OCR, pymupdf)
# or artefacts that are not shipped in a clean clone. They never run
# from check_all.sh. Run this script explicitly when you want them.
set -euo pipefail

cd "$(dirname "$0")"

# PDF fingerprints: needs pymupdf and the held PDFs under .verify/
python3 tools/check_pdf_fingerprints.py --check

# Web fingerprints: needs .web-archive/ (gitignored, not shipped)
python3 tools/check_web_fingerprints.py --check

# Source verification: downloads 138 files over the network
python3 tools/verify_sources.py

# Ledger values: needs the OCR stack and .verify/text/ocr/
python3 tools/verify_ledger_values.py --text-dir .verify/text

# Value verification: needs extracted text files under .verify/text/
python3 tools/verify_values.py --text-dir .verify/text
