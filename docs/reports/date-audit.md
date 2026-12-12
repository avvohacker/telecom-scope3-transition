# The dates the site presents as the time of its data

*Measured on 2026-12-12 at `main` = `20b0981`, before the fixes in this commit. Every last-commit date below comes from `git log -1 --format=%cs -- <path>`; a row-changing commit is found by comparing the parsed JSON of a commit with its parent.*

A date here is a claim of freshness. Two ways to be wrong: a date **understates** when the data behind it changed after the date, and a date **overstates** when it claims a check that did not happen. Understating was found; no overstating date was found.

## 1. The check dates on the number pages

Each page prints `Checked on <date> against ...`. The date is the hand-typed `checked_on` field of the ledger the page is generated from, and the sentence covers every row of that ledger. A ledger whose rows changed after the date prints a date that understates the check.

| Ledger | Page | Said before | Now | Rows last changed | Verdict |
|---|---|---|---|---|---|
| `docs/numbers/bib.json` | `docs/numbers-bib.html` | 2026-12-09 | 2026-12-10 | 2026-12-10 | understated, fixed |
| `docs/numbers/calculation-recipes.json` | `docs/numbers-recipes.html` | 2026-12-09 | 2026-12-11 | 2026-12-11 | understated, fixed |
| `docs/numbers/cat1.json` | `docs/numbers-cat1.html` | 2026-12-09 | 2026-12-11 | 2026-12-11 | understated, fixed |
| `docs/numbers/cat11.json` | `docs/numbers-cat11.html` | 2026-12-09 | 2026-12-11 | 2026-12-11 | understated, fixed |
| `docs/numbers/cat2.json` | `docs/numbers-cat2.html` | 2026-12-09 | 2026-12-09 | 2026-12-09 | current |
| `docs/numbers/cat3.json` | `docs/numbers-cat3.html` | 2026-12-09 | 2026-12-09 | 2026-12-09 | current |
| `docs/numbers/company-data-cards.json` | `docs/numbers-company-cards.html` | 2026-12-09 | 2026-12-11 | 2026-12-11 | understated, fixed |
| `docs/numbers/data-centres.json` | `docs/numbers-data-centres.html` | 2026-12-09 | 2026-12-11 | 2026-12-11 | understated, fixed |
| `docs/numbers/dn09.json` | `docs/numbers-dn09.html` | 2026-12-09 | 2026-12-09 | 2026-12-09 | current |
| `docs/numbers/emission-factors.json` | `docs/numbers.html` | 2026-12-09 | 2026-12-10 | 2026-12-10 | understated, fixed |
| `docs/numbers/en21.json` | `docs/numbers-en21.html` | 2026-12-09 | 2026-12-11 | 2026-12-11 | understated, fixed |
| `docs/numbers/es22.json` | `docs/numbers-es22.html` | 2026-12-09 | 2026-12-09 | 2026-12-09 | current |
| `docs/numbers/esrs-e1-1.json` | `docs/numbers-e1-1.html` | 2026-12-09 | 2026-12-09 | 2026-12-09 | current |
| `docs/numbers/in11.json` | `docs/numbers-in11.html` | 2026-12-09 | 2026-12-11 | 2026-12-11 | understated, fixed |
| `docs/numbers/net12.json` | `docs/numbers-net12.html` | 2026-12-09 | 2026-12-10 | 2026-12-10 | understated, fixed |
| `docs/numbers/renewables.json` | `docs/numbers-renewables.html` | 2026-12-09 | 2026-12-11 | 2026-12-11 | understated, fixed |
| `docs/numbers/scope3-totals.json` | `docs/numbers-scope3.html` | 2026-12-09 | 2026-12-09 | 2026-12-09 | current |
| `docs/numbers/verification.json` | `docs/numbers-verification.html` | 2026-12-09 | 2026-12-11 | 2026-12-11 | understated, fixed |
| `docs/numbers/substitutions.json` | none: the substitutions page does not print it | 2026-12-09 | 2026-12-09 | 2026-12-09 | current, and not presented |

Twelve of the nineteen ledger fields were older than the last row change, all by one or two days: the pages said 2026-12-09 while rows were added or rewritten on 2026-12-10 and 2026-12-11. Six of the eighteen pages were current, and the substitutions ledger, which no page prints, was current too.

## 2. The chapter review dates

`last_reviewed` in each chapter's front matter is the date a person last reviewed the text. The site carries it in the JSON-LD blocks of `docs/data.html` and in the `corpus.jsonl` export. The column "last text change" is the newest commit that changed something other than the `key_sources` line, so the metadata trims of 2026-12-12 do not count as a text change.

| Chapter | `last_reviewed` | Last text change | Verdict |
|---|---|---|---|
| `00-telecom-value-chain.md` | 2026-12-03 | 2026-12-09 | understates, review date unknown |
| `01-scopes-boundaries-consolidation.md` | 2026-12-11 | 2026-12-11 | current |
| `02-scope3-categories.md` | 2026-12-05 | 2026-12-05 | current |
| `03-data-quality-uncertainty.md` | 2026-12-05 | 2026-12-05 | current |
| `04-emission-factors.md` | 2026-12-05 | 2026-12-09 | understates, review date unknown |
| `05-cat1-purchased-goods-services.md` | 2026-12-03 | 2026-12-09 | understates, review date unknown |
| `06-cat2-capital-goods.md` | 2026-12-05 | 2026-12-09 | understates, review date unknown |
| `07-cat3-fuel-energy-related.md` | 2026-12-05 | 2026-12-09 | understates, review date unknown |
| `08-other-upstream.md` | 2026-12-03 | 2026-12-04 | understates, review date unknown |
| `09-downstream-non-use.md` | 2026-12-03 | 2026-12-09 | understates, review date unknown |
| `10-cat11-use-of-sold-products.md` | 2026-12-03 | 2026-12-09 | understates, review date unknown |
| `11-cat15-investments.md` | 2026-12-05 | 2026-12-09 | understates, review date unknown |
| `12-network-energy-efficiency.md` | 2026-12-03 | 2026-12-09 | understates, review date unknown |
| `13-renewables-self-generation.md` | 2026-12-03 | 2026-12-12 | understates, review date unknown |
| `14-circular-economy.md` | 2026-12-03 | 2026-12-09 | understates, review date unknown |
| `15-supplier-engagement.md` | 2026-12-03 | 2026-12-04 | understates, review date unknown |
| `16-target-setting-sbti.md` | 2026-12-03 | 2026-12-12 | understates, review date unknown |
| `17-transition-plan-frameworks.md` | 2026-12-05 | 2026-12-12 | understates, review date unknown |
| `18-transition-plan-components.md` | 2026-12-03 | 2026-12-04 | understates, review date unknown |
| `19-measurement-workflow.md` | 2026-12-05 | 2026-12-12 | understates, review date unknown |
| `20-calculation-recipes.md` | 2026-12-11 | 2026-12-11 | current |
| `21-enablement-avoided-emissions.md` | 2026-12-03 | 2026-12-09 | understates, review date unknown |
| `22-csrd-esrs-2026.md` | 2026-12-04 | 2026-12-09 | understates, review date unknown |
| `23-esrs-e1-1-transition-plan.md` | 2026-12-04 | 2026-12-09 | understates, review date unknown |
| `24-data-centres-ai-demand.md` | 2026-12-04 | 2026-12-09 | understates, review date unknown |

Twenty-one chapters carry a review date older than their last text change. The date that would replace it is not recorded anywhere: a commit date proves an edit, not a review. Changing the field to the commit date would claim a review that did not happen, which is the worse error, so those dates were left as typed and are listed here as unknown. Four chapters, 01, 02, 03 and 20, are current.

## 3. The other dates on the site

| Date | Where | What it describes | Last commit of that thing | Verdict |
|---|---|---|---|---|
| 2026-12-12 | `docs/sources.html`, "Last automated check" | the register state in `docs/sources/verification-state.json` | 2026-12-12 | current |
| 2026-12-12 | `docs/sources/verification.md` header | the day the register file was generated by `tools/build_verification.py`, which writes `datetime.date.today()` | 2026-12-12 | current; generated, not hand-typed |
| 2026-12-12 | `README.md` source-status block and `sources/cycle-index.md` | the verification state, taken from the state file | 2026-12-12 | current; generated by `tools/build_status.py` |
| 2026-12-12 | `docs/corpus.html`, JSON-LD `dateModified` | the corpus under `corpus/` | 2026-12-12 | understated, fixed from 2026-12-05 |
| 2026-12-03 | `docs/corpus.html`, JSON-LD `datePublished` | the corpus release | 2026-12-12 | frozen: release date |
| 4 December 2026 | the footer of every site page, `Version 0.6` | the v0.6 release | 2026-12-12 | frozen: release date |
| 2026-12-09 | `extracted_on` in five `docs/numbers/*.evidence.json` | the day the source text behind a row was extracted | not presented on any page | factual record, left |

The register `docs/sources/verification.md` is generated in English since 2026-12-12: the
strings of `tools/build_verification.py` were translated and the file was regenerated from
them. Italian remains only where a document title is quoted in Italian, for example the TIM
transition-plan title in the bibliography, and a quotation keeps the language of its source.

There is no separate status page or health page on this site; the closest things are `docs/sources.html` (the register and its last automated check), `docs/verification.html` (the corrections list, which carries no check date at all), and the README status block that `tools/build_status.py` writes.

## 4. What was changed

The twelve ledger dates and the corpus page date were set to the date of the commit that last changed the thing they describe. That commit date is evidence; no date was picked.

| File | Was | Now |
|---|---|---|
| `docs/numbers/bib.json` | 2026-12-09 | 2026-12-10 |
| `docs/numbers/calculation-recipes.json` | 2026-12-09 | 2026-12-11 |
| `docs/numbers/cat1.json` | 2026-12-09 | 2026-12-11 |
| `docs/numbers/cat11.json` | 2026-12-09 | 2026-12-11 |
| `docs/numbers/company-data-cards.json` | 2026-12-09 | 2026-12-11 |
| `docs/numbers/data-centres.json` | 2026-12-09 | 2026-12-11 |
| `docs/numbers/emission-factors.json` | 2026-12-09 | 2026-12-10 |
| `docs/numbers/en21.json` | 2026-12-09 | 2026-12-11 |
| `docs/numbers/in11.json` | 2026-12-09 | 2026-12-11 |
| `docs/numbers/net12.json` | 2026-12-09 | 2026-12-10 |
| `docs/numbers/renewables.json` | 2026-12-09 | 2026-12-11 |
| `docs/numbers/verification.json` | 2026-12-09 | 2026-12-11 |
| `docs/corpus.html` (`dateModified`) | 2026-12-05 | 2026-12-12 |

The twelve pages were then regenerated with `tools/check_numbers.py`, so the sentence a reader sees carries the corrected date. The generated sentence is not edited by hand anywhere.

## 5. The check that stops the drift

`tests/test_check_dates.py` fails when a hand-typed date is older than the last commit that changed the data behind it, ignoring a commit that only rewrites the date line, so a corrected date cannot fail the guard on itself. It covers the nineteen `checked_on` fields, the `dateModified` of `docs/corpus.html` and the "Last automated check" date of `docs/sources.html`. The chapter review dates are deliberately outside it, for the reason given in section 2: the guard would demand a review date that nobody recorded.

It reads git history, so it skips in a shallow clone: a workflow checkout at depth 1 makes every path's last commit the checkout itself. The pull request and push runs therefore skip it, and it guards the person who types the date, on a full clone.

Seen failing on a copy of one ledger, with `checked_on` moved back to 2026-12-08, run through `CHECK_DATES_LEDGER_DIR=/tmp/date-demo`:

```
AssertionError: Lists differ: [('cat1.json', '2026-12-08', '2026-12-11')] != []
FAILED (failures=1)
```

and seen passing on the real tree, `Ran 8 tests ... OK`.

## 6. Counts

| Group | Dates | Wrong | Fixed | Not changed |
|---|---:|---:|---:|---:|
| Check dates on the number pages | 19 | 12 | 12 | 7 |
| Chapter review dates | 25 | 21 | 0 | 25 |
| Other site and generated dates | 7 | 1 | 1 | 6 |
| **Total** | **51** | **34** | **13** | **38** |

All 34 were understating. None was overstating. The 13 that could be fixed with evidence were fixed; the 21 chapter dates need a person to review the text and write the day they did it.
