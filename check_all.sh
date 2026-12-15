#!/usr/bin/env bash
# Run the repository's offline checks (first family) in one go.
# These checks need only the repository, Python 3 and Node.
# Checks that need network or external packages (OCR, downloads) live
# in check_all_external.sh and are never run from here.
set -euo pipefail

cd "$(dirname "$0")"

python3 tools/check_coverage.py --check
python3 tools/check_coverage_proof.py --check
python3 tools/check_claim_queue_proof.py --check
python3 tools/check_verification_guide.py --check
python3 tools/build_verify_page.py --check
python3 tools/check_verify_page.py --check
python3 tools/check_external_status.py --check
python3 tools/check_source_access_status.py --check
python3 tools/check_source_claim_census.py --check
python3 tools/check_signature_sheet.py --check
python3 -m unittest discover -s tests -p 'test_*.py'
node --test "tests/**/*.js"
