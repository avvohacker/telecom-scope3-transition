#!/usr/bin/env bash
# Run the repository's local checks in one go.
set -euo pipefail

cd "$(dirname "$0")"

python3 tools/check_coverage.py --check
python3 tools/check_coverage_proof.py --check
python3 tools/check_claim_queue_proof.py --check
python3 tools/check_verification_guide.py --check
python3 tools/check_pdf_fingerprints.py --check
python3 tools/check_web_fingerprints.py --check
python3 tools/build_verify_page.py --check
python3 tools/check_verify_page.py --check
python3 -m unittest discover -s tests -p 'test_*.py'
node --test "tests/**/*.js"
