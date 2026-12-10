# Clean-clone reproduction proof — 2026-12-10

Everything claimed tonight was re-measured in a fresh clone, outside
the working workspace, with nothing copied in. The clone was made from
`https://github.com/avvohacker/telecom-scope3-transition.git` and
checked out at `3ba7054cae7988319880f522032eba799a9cdd7a` (the `main`
head at clone time). Environment: Python 3.12.3, Node v24.22.1 (the
same major versions the workflow sets up).

## Most important result, first

**One committed number does not reproduce in a clean clone.** The
ledger check (`tools/verify_ledger_values.py --text-dir .verify/text`)
prints `ok-ocr: 0 / mismatch-ocr: 7` in the clean clone, while the
committed `docs/reports/ledger-values.md` claims `ok-ocr 7 /
mismatch-ocr 0`. The same command in the long-lived workspace also
prints `ok-ocr: 0 / mismatch-ocr: 7`: the committed report was produced
in an environment where OCR (optical character recognition: reading
text from page images) was available, and neither the clean clone nor
the current workspace reproduces that state. `rapidocr_onnxruntime`
(the OCR library one tool imports) is not installed by any workflow
step and no dependency manifest in the repository pins it; the OCR
verdicts depend on whatever happens to be installed locally. The run
rewrites the committed reports (2 files, 10 lines), so the committed
`ok-ocr 7` rows are **not reproducible from the repository alone**.
Every other number below reproduces exactly.

A second, lesser point: `.verify/` (852 MB, 3,898 tracked files,
including the 50 extracted source texts and two committed virtual
environments) is tracked in git, so a clean clone is not minimal —
but it is clean: no `node_modules`, no `__pycache__`, no untracked
files were present, and nothing was copied from the workspace.

## Results, command by command

| What | Exact command | Exited | Printed figure |
|---|---|---|---|
| Install dependencies | *(none exists, none run)* | — | No `package.json`, `requirements.txt`, `pyproject.toml` or lockfile is tracked; the workflow installs nothing (`setup-python`/`setup-node` only). Tools import the standard library, except the OCR tool noted above. |
| Python suite | `python3 -m unittest discover -s tests -p 'test_*.py'` | 0 | `Ran 250 tests in 3.424s` / `OK` |
| Node suite | `node --test "tests/**/*.js"` | 0 | `tests 3, pass 3, fail 0` |
| Table/prose coherence | `python3 tools/check_table_prose.py --check` | 0 | `OK: 155 coinciding, 0 diverging, 234 not comparable.` |
| Ledger values | `python3 tools/verify_ledger_values.py --text-dir .verify/text` | 0 | `ok: 66`, `ok-ocr: 0`, `mismatch: 2`, `mismatch-ocr: 7`, `not-locatable: 0`, `not-locatable-ocr: 0`, `never-verified: 0`; `declared arithmetic: cases 12 applied 12`; `cards with a value reading (coverage): 28 of 94; raw: 28 ocr: 2 hash+bytes: 64` |
| Coverage | `python3 tools/check_numbers.py --check --coverage docs/numbers-coverage.html` | 0 | `OK: the coverage page matches the ledger register. 6 covered out of 10 with figures (4 partial, 0 with no ledger); 19 method or context documents with no figures` |
| Corpus build check | `python3 tools/build_corpus.py --check` | 0 | `OK: 28 documents, 339 chunks, 87 bibliography keys, all cited; dist/corpus.jsonl, dist/bibliography.json, dist/manifest.json, dist/routing.json and dist/corpus.md are current.` |
| Source register check | `python3 tools/build_sources.py --check` | 0 | `3 source outputs are up to date` |
| Corrections check | `python3 tools/build_corrections.py --check` | 0 | `OK: 33 corrections in …/dist/corrections.json.` |
| Site structure | `python3 tools/check_site_structure.py` | 0 | `OK: 34 HTML pages, 772 local links, 2 JSON-LD blocks; IDs are unique.` |
| Citations | `python3 tools/lint_citations.py` | 0 | `OK: every citation resolves and all 87 bibliography keys are cited` |

## Live site versus the clean clone, byte for byte

Every file committed under `docs/` at `3ba7054` (177 files) was
fetched from `https://avvohacker.github.io/telecom-scope3-transition/`
and compared with the committed bytes (git blob hash against the hash
of the served bytes):

- **177 identical, 0 differ, 0 missing.**

The deploy of `3ba7054` concluded `success` at 22:58:44Z, so at the
time of comparison the published site served exactly the commit the
clean clone was checked out at. (This report itself, once pushed,
will be the one file by which `main` is ahead of the site until its
own deploy lands.)

## What this proves and what it does not

- Reproduced from the repository alone: the 250-test Python suite,
  the 3-test Node suite, the 155/0/234 coherence counts, the coverage
  counts (6 of 10, 4 partial, 19 no figures), and the live-site bytes.
- Not reproduced: the 7 `ok-ocr` verdicts in the committed ledger
  report, which need an OCR installation the repository does not
  declare. In both the clean clone and the current workspace those 7
  rows come out `mismatch-ocr` instead. The rows themselves did not
  change; only the verdict label that depends on the local OCR setup
  differs. Fixing that (pinning the OCR dependency or regenerating the
  report without OCR) is an owner decision; this proof changes no
  committed report.
