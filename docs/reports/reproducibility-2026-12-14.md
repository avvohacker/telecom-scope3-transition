# Clean-clone reproduction — 2026-12-14

Question: does the committed state at `fdbca3562127681bb3b3e5db387cf883f5834440` rebuild from a fresh clone, with the same commands the Pages workflow runs, and does `git status` stay clean?

**Answer: no.** Every check passes, and 44 of 45 ran exactly as the workflow runs them, but one generated file differs: `docs/reports/ledger-values.md` loses one row. A second file, `docs/reports/verify-sources.md`, is re-dated by the network job; that one is a live snapshot, not a build output.

## The clone

- `git clone https://github.com/avvohacker/telecom-scope3-transition.git /tmp/repro` (outside the development workspace, nothing copied from it), then `git checkout fdbca3562127681bb3b3e5db387cf883f5834440`. `git rev-parse HEAD` printed that SHA and `git status` was empty.
- Dependencies: `python3 -m venv /tmp/venv` and `python3 -m pip install -r requirements.txt`, the only dependency file. Python 3.12.3 and Node 24.22.1, the versions the workflow sets up.
- The site has no build step. The workflow's `build` job uploads the `docs/` folder (`path: docs`); `docs/.nojekyll` is present, so GitHub Pages runs no Jekyll build. Locally, `docs/` holds 35 HTML pages and `tools/check_site_structure.py` checks them.

## The commands and their numbers

`validate` job, in order:

| # | Command | Exit | Figure printed |
|---:|---|---:|---|
| 1 | `python3 tools/build_corpus.py --check` | 0 | 28 documents, 339 chunks, 89 bibliography keys |
| 2 | `python3 tools/validate_corpus_exports.py` | 0 | 339 chunks, 28 documents, 89 keys |
| 3 | `python3 tools/build_corrections.py --check` | 0 | 33 corrections |
| 4 | `python3 tools/export_tables.py --check` | 0 | 153 rows, 12 tables |
| 5 | `python3 tools/check_tables.py` | 0 | 153 rows, 12 tables |
| 6 | `python3 tools/build_reference_pages.py --check` | 0 | bibliography.html and glossary.html current |
| 7 | `python3 tools/check_site_structure.py` | 0 | 35 HTML pages, 879 local links, 2 JSON-LD blocks |
| 8 | `python3 tools/build_sources.py --check` | 0 | 3 source outputs up to date |
| 9 | `cmp sources/index.json docs/sources/index.json` | 0 | identical (no output) |
| 10 | `python3 tools/build_status.py --check` | 0 | number blocks up to date |
| 11 | `python3 tools/lint_citations.py` | 0 | 89 keys, all cited |
| 12 | `python3 tools/check_bibliography_access.py` | 0 | 89 entries: 84 with evidence, 5 with access condition |
| 13 | `python3 tools/lint_key_sources.py --check --fail-on-unused` | 0 | 25 documents, 140 keys, 0 unused |
| 14 | `python3 tools/check_numbers.py --check` | 0 | 11 rows, 11 matches |
| 15 | `check_numbers.py --check --ledger docs/numbers/scope3-totals.json --page docs/numbers-scope3.html` | 0 | 23 rows, 23 matches |
| 16 | `check_numbers.py --check --ledger docs/numbers/calculation-recipes.json --page docs/numbers-recipes.html` | 0 | 21 rows, 21 matches |
| 17 | `check_numbers.py --check --ledger docs/numbers/esrs-e1-1.json --page docs/numbers-e1-1.html` | 0 | 0 rows |
| 18 | `check_numbers.py --check --ledger docs/numbers/data-centres.json --page docs/numbers-data-centres.html` | 0 | 3 rows, 3 matches |
| 19 | `check_numbers.py --check --ledger docs/numbers/renewables.json --page docs/numbers-renewables.html` | 0 | 1 row, 1 match |
| 20 | `check_numbers.py --check --ledger docs/numbers/company-data-cards.json --page docs/numbers-company-cards.html` | 0 | 68 rows, 67 matches, 1 not verifiable |
| 21 | `check_numbers.py --check --ledger docs/numbers/cat1.json --page docs/numbers-cat1.html` | 0 | 0 rows |
| 22 | `check_numbers.py --check --ledger docs/numbers/cat3.json --page docs/numbers-cat3.html` | 0 | 3 rows, 3 matches |
| 23 | `check_numbers.py --check --ledger docs/numbers/verification.json --page docs/numbers-verification.html` | 0 | 28 rows, 26 matches, 1 differs, 1 not verifiable |
| 24 | `check_numbers.py --check --ledger docs/numbers/cat2.json --page docs/numbers-cat2.html` | 0 | 0 rows |
| 25 | `check_numbers.py --check --ledger docs/numbers/cat11.json --page docs/numbers-cat11.html` | 0 | 1 row, 1 match |
| 26 | `check_numbers.py --check --ledger docs/numbers/net12.json --page docs/numbers-net12.html` | 0 | 2 rows, 1 match, 1 not verifiable |
| 27 | `check_numbers.py --check --ledger docs/numbers/en21.json --page docs/numbers-en21.html` | 0 | 0 rows |
| 28 | `check_numbers.py --check --ledger docs/numbers/dn09.json --page docs/numbers-dn09.html` | 0 | 0 rows |
| 29 | `check_numbers.py --check --ledger docs/numbers/in11.json --page docs/numbers-in11.html` | 0 | 0 rows |
| 30 | `check_numbers.py --check --ledger docs/numbers/es22.json --page docs/numbers-es22.html` | 0 | 0 rows |
| 31 | `check_numbers.py --check --ledger docs/numbers/bib.json --page docs/numbers-bib.html` | 0 | 2 rows, 0 matches, 2 not verifiable |
| 32 | `check_numbers.py --check --coverage docs/numbers-coverage.html` | 0 | 6 covered of 10 with figures |
| 33 | `check_numbers.py --check --substitutions docs/substitutions.html` | 0 | 3 published values |
| 34 | `python3 tools/inventory_numbers.py --check` | 0 | 2 reports up to date |
| 35 | `python3 tools/verify_values.py --text-dir .verify/text --check` | 0 | declared arithmetic applied: 0 |
| 36 | `python3 tools/check_site_exports.py` | 0 | 12 exports in `docs/dist/v0.6/` |
| 37 | versioned exports: `cmp` of 12 files, `cmp` of `corpus.md` with `docs/llms-full.txt`, `sha256sum -c` | 0 | exports ok at v0.6 |

`test-python` job:

| # | Command | Exit | Figure printed |
|---:|---|---:|---|
| 38 | `python3 -m pip install -r requirements.txt` | 0 | 13 pinned packages |
| 39 | `python3 -m unittest discover -s tests -p 'test_*.py'` | 0 | 379 tests, OK, 1 skipped |
| 40 | `python3 -m unittest tests/test_check_dates.py -v` then `! grep -q skipped` | 0 | 8 tests, 0 "skipped" |
| 41 | `python3 tools/ocr_image_pages.py --pdf unused.pdf --pages 1 --output /tmp/unused.txt --check-imports` | 0 | OCR packages import OK |
| 42 | `python3 tools/verify_ledger_values.py --text-dir .verify/text` | 0 | ok 66, ok-ocr 7, mismatch 2, mismatch-ocr 0 |
| 43 | `node --test "tests/**/*.js"` | 0 | 3 pass, 0 fail |

`verify-sources` job (network):

| # | Command | Exit | Figure printed |
|---:|---|---:|---|
| 44 | `verify_sources.py --chunk-size 35 --chunk-index 0..3 --timeout 15` and the merge script | 0 | 140 of 140 cards checked, 0 unchecked; ok 95, ok-external 26, ok-page 4, mismatch 2, no-file 3, unreachable 10 |

`git status` after the `validate` job: empty (0 lines). After the `test-python` job: one line, `M docs/reports/ledger-values.md`.

## The file that differs: `docs/reports/ledger-values.md`

- Command: `python3 tools/verify_ledger_values.py --text-dir .verify/text`, the step "Check ledger OCR verdict counts". The tool writes this page on every run (`SUMMARY_PATH`, no `--check`).
- What changes: the regenerated page is the committed page minus one row, the `sba-sustainability-report-2025` line. One deletion, nothing else.
- Why: the tool's page template carries two fixed rows, `bib-02` and `eq-18`; the committed page has a third, `sba-sustainability-report-2025`, added on 2026-12-11 as the history of a mismatch the owner settled (the card now prints the report's `0.8 MWh/tower`). The generator was not given that row, and no `--check` guards this page, so the difference is silent: the step still passes because the OCR counts are 7 and 0 as expected.
- Consequence: the committed state of this one file cannot be produced by the tool. Every other generated page reproduces byte for byte under its `--check`.

## The second file: `docs/reports/verify-sources.md`

The network job copies its merged report over this file. A run today writes date 2026-12-14, 140 of 140 checked, the verdicts above, and the plain merged table; the committed file is the 2026-12-12 snapshot with 139 of 140 and hand-written prose. The workflow writes this file but never commits it, so the committed copy is a dated snapshot by design. This is a difference in the file, not a defect in the build: the check depends on what the publishers answer that day.

**This file must not be stable.** It is a network snapshot: each run re-dates it and lists that day's answers, so a difference here is normal and no check should hold it fixed. Nothing in the offline build reads it.

## Real failures and environmental failures

| Item | Class | Detail |
|---|---|---|
| `docs/reports/ledger-values.md` differs | **real** | Deterministic: every run of the workflow step drops the same row. The committed file is not reproducible. |
| `docs/reports/verify-sources.md` differs | **real difference, network cause** | The job re-dates a live report; the workflow does not commit it. Nothing in the offline build depends on it. |
| `import cv2` fails with `libxcb.so.1` | environmental | `pip install -r requirements.txt` brings `opencv-python` through `rapidocr-onnxruntime`; that build needs `libxcb1`, absent in this container. The pinned `opencv-python-headless` works; after unloading the transitive `opencv-python`, steps 41 and 42 passed. The CI runner has `libxcb1`. |
| Jekyll | environmental, not needed | Jekyll is not installed and no step uses it: `docs/.nojekyll` turns the Jekyll build off, and the workflow uploads `docs/` as it stands. |
| `configure-pages`, artifact delete, `upload-pages-artifact`, `deploy-pages` | environmental | GitHub-only steps: they need the Pages API, `GITHUB_TOKEN` and `jq`, and a deployment environment. They build and publish nothing beyond the `docs/` folder. |
| `git clone` and `pip install` | environmental | They need the network; both succeeded here. |
| 1 test skipped in the suite | not a failure | The date guard runs alone in step 40 and shows 0 "skipped", which is the workflow's own guard. |

## Verdict

At `fdbca35`: not reproducible, by one file, `docs/reports/ledger-values.md`. Everything else rebuilds and checks clean, and `git status` stays empty after the `validate` job. Nothing was changed in the development workspace during the test.

## After the test: the generator now writes the row (2026-12-14)

The gap this test found was closed the same day, after the clone was measured:

- `tools/verify_ledger_values.py` builds the `sba-sustainability-report-2025` row from `SBA_HISTORY_REASON`, a constant in the tool; the page prints the same sentence. The row no longer lives only in the hand-edited page, so a regeneration cannot delete the decision.
- The tool has `--check`: it writes nothing and exits 1 when the summary or a per-ledger report differs from the tree. `--fail-on-mismatch` keeps the old "exit 1 on a mismatch" meaning.
- The `validate` job runs `python3 tools/verify_ledger_values.py --check`, after the source-archive numbers.
- Measured on 2026-12-14: deleting the row from the page makes `--check` exit 1 and name the file; re-running the tool without `--check` puts the row back and leaves `git status` empty for the page.

`docs/reports/verify-sources.md` stays as it is: it is a network snapshot, and no check should hold it stable.

## Second test at `b69e3011` — 2026-12-14 (green)

Date of the test: 2026-12-14. Commit tested: `b69e3011dd22ba497e9bc471562d0deffe8eb826`.

A new clone, outside the development workspace, with nothing copied from it: `git clone https://github.com/avvohacker/telecom-scope3-transition.git /tmp/repro2`, then `git checkout b69e3011dd22ba497e9bc471562d0deffe8eb826`. `git rev-parse HEAD` printed that SHA, and `git status --porcelain` printed nothing before the first step (1.5 GB, full history). Python 3.12.3, no package installed: these checks read text files.

Scope: the commands that write or compare generated files, that is the `--check` steps of the build. `check_numbers.py --check` is left out on purpose: it reads the pages and the ledgers and writes no file.

| # | Command | Exit | Last line printed | `git status --porcelain` after |
|---:|---|---:|---|---|
| 1 | `python3 tools/build_corpus.py --check` | 0 | `OK: 28 documents, 339 chunks, 89 bibliography keys, all cited; dist/corpus.jsonl, dist/bibliography.json, dist/manifest.json, dist/routing.json and dist/corpus.md are current.` | empty |
| 2 | `python3 tools/build_corrections.py --check` | 0 | `OK: 33 corrections in /tmp/repro2/dist/corrections.json.` | empty |
| 3 | `python3 tools/export_tables.py --check` | 0 | `OK: 153 rows across 12 tables; CSV, JSON and SHA-256 checksums match.` | empty |
| 4 | `python3 tools/build_reference_pages.py --check` | 0 | `OK: bibliography.html and glossary.html are current.` | empty |
| 5 | `python3 tools/build_sources.py --check` | 0 | `3 source outputs are up to date` | empty |
| 6 | `python3 tools/build_status.py --check` | 0 | `the published number blocks are up to date` | empty |
| 7 | `python3 tools/verify_ledger_values.py --check` | 0 | `the ledger value reports are up to date` | empty |
| 8 | `python3 tools/lint_key_sources.py --check --fail-on-unused` | 0 | `OK: 25 documents, 140 listed keys; every listed key is registered and resolves to a card, every cited key is in its list, 0 unused key(s) reported.` | empty |
| 9 | `python3 tools/inventory_numbers.py --check` | 0 | `2 reports are up to date` | empty |
| 10 | `python3 tools/verify_values.py --text-dir .verify/text --check` | 0 | `  declared arithmetic applied: 0` | empty |
| 11 | `python3 tools/verify_ledger_values.py --text-dir .verify/text` | 0 | `summary: /tmp/repro2/docs/reports/ledger-values.md` | empty |

Step 11 is the write run of the tool that failed the first test: it wrote the summary and the 17 per-ledger reports again, and the page kept the `sba-sustainability-report-2025` row (1 occurrence). The file's modification time is 2026-12-14 16:29:37, so the write happened, and `git status --porcelain` was empty afterwards, untracked files included.

**Verdict of the second test: reproducible, yes. Files that change: none.** Step 7 fails if the page ever diverges from the generator again, and the `validate` job runs it on every push.

`docs/reports/verify-sources.md` is out of this test: it is a network snapshot (see above), so any run that re-checks the sources re-dates it.
