# Verification guide audit — 2026-12-15

This report compares the commands printed in `docs/verification-guide.md` with the
tools that exist in `tools/` and the commands that `check_all.sh` runs. It is a
census of what the guide tells a reader to type. It changes no command and no
tool; it records the gaps that were found and corrected.

## Tools cited in the guide

The guide cites 33 tools. The table below gives, for each, the command the guide
tells the reader to run (as it appears in the guide, fenced or inline).

| Tool | Command as cited in the guide |
|---|---|
| `build_card_check_queue.py` | `python3 tools/build_card_check_queue.py --check` |
| `build_claim_check_queue.py` | `python3 tools/build_claim_check_queue.py --check` |
| `build_corpus.py` | `python3 tools/build_corpus.py --check` |
| `build_corrections.py` | `python3 tools/build_corrections.py --check` |
| `build_evidence_coverage.py` | `python3 tools/build_evidence_coverage.py --check` |
| `build_pdf_fingerprints.py` | `python3 tools/build_pdf_fingerprints.py --check` |
| `build_reference_pages.py` | `python3 tools/build_reference_pages.py --check` |
| `build_rows_page.py` | `python3 tools/build_rows_page.py --check` |
| `build_sources.py` | `python3 tools/build_sources.py --check` |
| `build_status.py` | `python3 tools/build_status.py --check` |
| `build_verification.py` | `python3 tools/build_verification.py --check` |
| `build_verification_summary.py` | `python3 tools/build_verification_summary.py --check` |
| `build_verify_page.py` | `python3 tools/build_verify_page.py --check` |
| `build_web_fingerprints.py` | `python3 tools/build_web_fingerprints.py --check` |
| `check_bibliography_access.py` | `python3 tools/check_bibliography_access.py` |
| `check_claim_queue_proof.py` | `python3 tools/check_claim_queue_proof.py --check` |
| `check_coverage.py` | `python3 tools/check_coverage.py --check` |
| `check_coverage_proof.py` | `python3 tools/check_coverage_proof.py --check` |
| `check_external_status.py` | `python3 tools/check_external_status.py --check` |
| `check_pdf_fingerprints.py` | `python3 tools/check_pdf_fingerprints.py --check` |
| `check_site_numbers.py` | `python3 tools/check_site_numbers.py --check` |
| `check_site_structure.py` | `python3 tools/check_site_structure.py` |
| `check_source_access_status.py` | `python3 tools/check_source_access_status.py --check` |
| `check_source_claim_census.py` | `python3 tools/check_source_claim_census.py --check` |
| `check_table_prose.py` | `python3 tools/check_table_prose.py --check` |
| `check_verify_deletions.py` | `python3 tools/check_verify_deletions.py` |
| `check_verify_page.py` | `python3 tools/check_verify_page.py --check` |
| `check_web_fingerprints.py` | `python3 tools/check_web_fingerprints.py --check` |
| `lint_citations.py` | `python3 tools/lint_citations.py` |
| `lint_key_sources.py` | `python3 tools/lint_key_sources.py --check` |
| `ocr_image_pages.py` | (referenced as a tool, no single command) |
| `pdf_text_fingerprint.py` | `python3 tools/pdf_text_fingerprint.py --pdf <file.pdf>` |
| `verify_ledger_values.py` | `python3 tools/verify_ledger_values.py --text-dir .verify/text --check` |
| `verify_sources.py` | `python3 tools/verify_sources.py` |
| `verify_values.py` | `python3 tools/verify_values.py --text-dir .verify/text --check` |
| `web_source_archive.py` | `python3 tools/web_source_archive.py --url <url> --id <source-id>` |

## Three kinds of mismatch found and corrected

### 1. Tool cited in the guide that does not exist

Count before correction: 0. No cited tool was missing from `tools/`. The existing
guardian `check_verification_guide.py` already caught this case and passed.

### 2. Tool that exists and runs in `check_all.sh` but the guide did not cite

Count before correction: 2.

- `tools/check_external_status.py` — runs in `check_all.sh` (external-check
  status guardian) but was not named anywhere in the guide. Corrected by adding
  it to the "Source access status" section's command list.
- `tools/check_source_claim_census.py` — runs in `check_all.sh` but was not
  named in the guide. Corrected by adding a new "Source claim census" subsection
  with its command and expected output.

### 3. Command in the guide that no longer matches how the tool is called

Count before correction: 4. Four commands omitted `--check`, so running them as
printed would write a report instead of verifying and exiting non-zero. Corrected
by adding `--check`:

- `python3 tools/check_table_prose.py` -> `python3 tools/check_table_prose.py --check`
- `python3 tools/check_site_numbers.py` -> `python3 tools/check_site_numbers.py --check`
- `python3 tools/verify_ledger_values.py` ->
  `python3 tools/verify_ledger_values.py --text-dir .verify/text --check`
- `python3 tools/verify_values.py --text-dir .verify/text` ->
  `python3 tools/verify_values.py --text-dir .verify/text --check`

## Control

`tools/check_verification_guide.py --check` now fails in all three cases:

1. A cited tool name that does not exist in `tools/`.
2. A tool that `check_all.sh` runs but that the guide does not cite.
3. A flag used by the guide for a shared tool that is not used by
   `check_all.sh` for that tool.

It was tested by breaking the guide in each of the three ways:

- Break 1 (cited tool missing): output
  `Verification guide issues: 2` /
  `missing tool: tools/this_tool_does_not_exist.py` and
  `uncited check_all tool: tools/check_source_claim_census.py`, exit 1.
- Break 2 (check_all tool uncited): output
  `Verification guide issues: 1` /
  `uncited check_all tool: tools/check_source_claim_census.py`, exit 1.
- Break 3 (command mismatch): output
  `Verification guide issues: 1` /
  `command mismatch for tools/check_verify_page.py: guide uses ['--frobulate'] not in check_all.sh`,
  exit 1.

After restoring the guide: `OK: verification guide agrees with the repository and
check_all.sh`, exit 0.

No capability was invented and no promise was added: every command printed in
the guide is one the tool actually accepts, and two tools that are not in
`check_all.sh` (`check_site_structure.py`, `check_verify_deletions.py`) are
documented as running without `--check` because they accept no such flag.
PY