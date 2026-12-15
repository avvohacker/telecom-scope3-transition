#!/usr/bin/env bash
# Run the repository's external checks (second family) in one go.
#
# These checks need network access or external packages (OCR, pymupdf) or
# artefacts that are not shipped in a clean clone. They never run from
# check_all.sh. Run this script explicitly when you want them.
#
# Each check's outcome is recorded in docs/reports/external-checks-status.json
# by tools/run_external_checks.py (date, run id and per-check result), which
# is the file the site and the guide read. The script exits 1 if any check
# failed.
set -euo pipefail

cd "$(dirname "$0")"

python3 tools/run_external_checks.py "$@"
