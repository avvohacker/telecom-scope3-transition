#!/usr/bin/env bash
# Run the repository's offline checks (first family) in one go.
# These checks need only the repository, Python 3 and Node.
# Checks that need network or external packages (OCR, downloads) live
# in check_all_external.sh and are never run from here.
set -euo pipefail

cd "$(dirname "$0")"

run_check() {
  local label="$1"
  shift
  local start end rc
  start=$(date +%s)
  set +e
  "$@"
  rc=$?
  set -e
  end=$(date +%s)
  echo "CHECK: ${label} — exit ${rc} — $((end - start))s"
  return "${rc}"
}

run_check "coverage register" python3 tools/check_coverage.py --check
run_check "coverage proof" python3 tools/check_coverage_proof.py --check
run_check "claim-queue proof" python3 tools/check_claim_queue_proof.py --check
run_check "verification guide audit" python3 tools/check_verification_guide.py --check
run_check "verify page up to date" python3 tools/build_verify_page.py --check
run_check "verify page contents" python3 tools/check_verify_page.py --check
run_check "external status" python3 tools/check_external_status.py --check
run_check "source access status" python3 tools/check_source_access_status.py --check
run_check "source claim census" python3 tools/check_source_claim_census.py --check
run_check "signature sheet vs corpus" python3 tools/check_signature_sheet.py --check
run_check "Python unit tests" python3 -m unittest discover -s tests -p 'test_*.py'
run_check "Node unit tests" node --test "tests/**/*.js"
