#!/usr/bin/env bash
# Run the repository's offline checks in one go.
# This script is the single source of truth for the offline family: both the
# publishing workflow and the offline-checks workflow call it. Checks that
# need network or external packages beyond requirements.txt live in
# check_all_external.sh and stay out of here.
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

# --- corpus and site structure ---
run_check "corpus build" python3 tools/build_corpus.py --check
run_check "corpus exports" python3 tools/validate_corpus_exports.py
run_check "correction log" python3 tools/build_corrections.py --check
run_check "table exports" python3 tools/export_tables.py --check
run_check "table export check" python3 tools/check_tables.py
run_check "reference pages" python3 tools/build_reference_pages.py --check
run_check "site structure" python3 tools/check_site_structure.py
run_check "source import register" python3 tools/build_sources.py --check
run_check "published register copy" cmp sources/index.json docs/sources/index.json
run_check "published source-archive numbers" python3 tools/build_status.py --check
run_check "ledger value report" python3 tools/verify_ledger_values.py --check
run_check "citation resolution" python3 tools/lint_citations.py
run_check "coverage register" python3 tools/check_coverage.py --check
run_check "coverage proof" python3 tools/check_coverage_proof.py --check
run_check "claim-queue proof" python3 tools/check_claim_queue_proof.py --check
run_check "proposal quotes" python3 tools/check_proposal_quotes.py --check
run_check "verification guide audit" python3 tools/check_verification_guide.py --check
run_check "PDF fingerprints" python3 tools/check_pdf_fingerprints.py --check
run_check "web fingerprints" python3 tools/check_web_fingerprints.py --check
run_check "verify page up to date" python3 tools/build_verify_page.py --check
run_check "verify page contents" python3 tools/check_verify_page.py --check
run_check "external status" python3 tools/check_external_status.py --check
run_check "bibliography access" python3 tools/check_bibliography_access.py
run_check "key sources" python3 tools/lint_key_sources.py --check --fail-on-unused
run_check "source access status" python3 tools/check_source_access_status.py --check
run_check "source registry parity" python3 tools/check_source_registry_parity.py --check
run_check "published claims" python3 tools/check_published_claims.py --check
run_check "published claims review integrity" python3 tools/check_published_claims_review.py
run_check "source claim census" python3 tools/check_source_claim_census.py --check
run_check "signature sheet vs corpus" python3 tools/check_signature_sheet.py --check

# --- numbers ---
run_check "chapter numbers" python3 tools/check_numbers.py --check
run_check "scope3 totals numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/scope3-totals.json --page docs/numbers-scope3.html
run_check "calculation recipes numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/calculation-recipes.json --page docs/numbers-recipes.html
run_check "ESRS E1-1 numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/esrs-e1-1.json --page docs/numbers-e1-1.html
run_check "data-centre numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/data-centres.json --page docs/numbers-data-centres.html
run_check "renewables numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/renewables.json --page docs/numbers-renewables.html
run_check "company data cards numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/company-data-cards.json --page docs/numbers-company-cards.html
run_check "Category 1 numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/cat1.json --page docs/numbers-cat1.html
run_check "Category 3 numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/cat3.json --page docs/numbers-cat3.html
run_check "verification register numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/verification.json --page docs/numbers-verification.html
run_check "Category 2 numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/cat2.json --page docs/numbers-cat2.html
run_check "Category 11 numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/cat11.json --page docs/numbers-cat11.html
run_check "network-efficiency numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/net12.json --page docs/numbers-net12.html
run_check "enablement numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/en21.json --page docs/numbers-en21.html
run_check "downstream non-use numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/dn09.json --page docs/numbers-dn09.html
run_check "Category 15 numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/in11.json --page docs/numbers-in11.html
run_check "CSRD/ESRS numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/es22.json --page docs/numbers-es22.html
run_check "bibliography numbers" python3 tools/check_numbers.py --check --ledger docs/numbers/bib.json --page docs/numbers-bib.html
run_check "coverage table numbers" python3 tools/check_numbers.py --check --coverage docs/numbers-coverage.html
run_check "substitution page numbers" python3 tools/check_numbers.py --check --substitutions docs/substitutions.html
run_check "numeric value inventory" python3 tools/inventory_numbers.py --check
run_check "numeric values vs sources" python3 tools/verify_values.py --text-dir .verify/text --check
run_check "versioned site exports" bash -c 'python3 tools/check_site_exports.py; version=$(python3 -c "import json; print(\"v\" + json.load(open(\"dist/manifest.json\"))[\"corpus_version\"])"); for file in corpus.jsonl manifest.json routing.json bibliography.json corrections.json corpus.md tables.csv tables.json tables.schema.json tables.sha256 corpus.schema.json; do cmp "dist/$file" "docs/dist/$version/$file"; done; cmp dist/corpus.md docs/llms-full.txt; sha256sum -c "docs/dist/$version/checksums.sha256"'

# --- unit tests ---
run_check "Python unit tests" python3 -m unittest discover -s tests -p 'test_*.py'
run_check "Node unit tests" node --test "tests/**/*.js"
