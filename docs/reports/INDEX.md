# Reports index — start here

Date: 2026-12-10. One row per report file in `docs/reports/`, newest
topic first, audits and generators together. Every date below is
2026-12-10 unless a report states otherwise. “Numbers from” names the
file that produces the count in the outcome column; a report that
changes no value says so.

## Decisions for the owner

1. **CI concurrency fix — decided 2026-12-11.** The owner chose queued runs:
   `cancel-in-progress: false` with the per-branch group, so a push waits for
   the run ahead of it instead of killing it. Applied in
   `.github/workflows/pages.yml`. Known limit: GitHub keeps one run running and
   one waiting per group, so a third push in a row replaces the waiting one.
   Discussion: [ci-cancellation.md](ci-cancellation.md).
2. **Four DESNZ emission factors — decided 2026-12-11: print them.**
   `520.58 kgCO2e per tonne` (s3-11), `9.00687 kgCO2e per tonne`
   (s3-06/07/08), `0.07835 kgCO2e per tonne-kilometre` (s3-19),
   `0.15282 kgCO2e per passenger-kilometre` (s3-23). Recipes 7, 8 and 9
   now state each factor with its unit and its worksheet row, and each
   value has a ledger row and a register row, so a reader can redo the
   arithmetic. Discussion: [table-prose-coherence.md](table-prose-coherence.md),
   section “Factor gaps closed”.
3. **Equinix precision `100 tCO2e` is not printed by any official
   Equinix document.** Rows `bib-02` and `eq-18` publish it as a
   rounding precision and stay `mismatch`; no value was changed. The
   document value is `100 tCO2e`. The declared source, the *2025
   Sustainability Data Summary*, p. 3, prints no figure for it and says
   only: “Due to rounding, some of the totals and breakouts may differ.”
   The 2023-2025 cells on that page are multiples of 100, so `100` is
   compatible with them, but the source refers to a note and not to a
   printed number. Page read again on 2026-12-11. The two options are at
   the end of the classification report.
   Discussion: [ledger-values-classification.md](ledger-values-classification.md);
   see also [ledger-values.md](ledger-values.md).
4. **The orphan list is down to six numbers, and each one is a decision.**
   The census in [site-numbers.md](site-numbers.md) now applies six
   declared shape rules before it calls a number an orphan. Of the 624
   orphans in `beeb0ac`, 165 are excluded by shape, 295 move to declared
   text because a locator, a card key, a bibliography key or a publisher
   names the source, and 158 are masked as structure; 6 remain. The
   register holds 613 numbers, declared text 783. No value was changed.
   The test `tests/test_site_numbers.py` fails if a page gains a number
   that none of the four lists holds, and it exercises every rule on a
   matching and a non-matching block.
5. **Six numbers on the published pages have no register row and no source
   in their block.** The owner decides whether to register, attribute or
   leave each one; the census does not add a value. Page and sentence:
   `glossary.html` 80%, "The RAN typically accounts for about 80% of
   network energy use."; `numbers-cat1.html` 37%, "The 37% Category 1
   share is a percentage, not a unit-bearing quantity, so it has no row";
   `numbers-coverage.html` 29.5 MtCO2e, "Industry and national shares only,
   including 29.5 MtCO2e for France"; `numbers-en21.html` 0.17 kgCO2e,
   "The car factor is written as 0.17 kgCO2e per kilometre with no fuel
   named"; `numbers-in11.html` 30%, "The 30% stake is carried in the
   formula, not in a row of its own"; `numbers-renewables.html` 1 MWh,
   "The 1 MWh in the instruments table is a definition of a certificate,
   not a measurement." The nearest register row is more than 25% away in
   every case, or absent. Ruled 2026-12-11: two are structural and need no
   source — a formula value (30% in `numbers-in11.html`) and a definition
   (1 MWh in `numbers-renewables.html`) — and the census now counts them as
   declared structural. Two of the four claims about the world now name their
   document and page in the site's normal form and are registered for their
   page (37%, GSMA-MNZ-2026, printed p. 33; 29.5 MtCO2e, ADEME-ARCEP, p. 4).
   One sentence left the site for want of a source (the RAN 80% claim in
   `glossary.html`); the 0.17 figure was already gone, and the note that
   remains makes no claim about the world. Discussion: [site-numbers.md](site-numbers.md).
6. **The `exact-token` rule counts two range bounds as quantities.** The
   audit in [orphan-rules-audit.md](orphan-rules-audit.md) re-read 10 of the
   43 rows moved by `header-unit` and `exact-token`. Nine are right; one is
   wrong: `20 MtCO2e` is the upper bound of `10-20 MtCO2e` at
   `corpus/reference/verification.md:177` and `:253`, not a quantity. The
   same error can hit `160 MtCO2e`, the upper bound of `80-160 MtCO2e` at
   `corpus/reference/verification.md:176` and `:253`: 2 of the 9
   `exact-token` rows. No rule was changed. The owner decides whether to
   exclude range bounds and whether to re-read the 27 `header-unit` rows not
   in the sample.
7. **Which row count is the official one.** The readings differ:
   132 rows in the 17 ledgers, 128 rows on the 8 pages that carry
   published values, 155 rows on all 18 number pages, 75 published
   values. The audits keep all readings and choose none. Discussion:
   [site-page-ledger-audit.md](site-page-ledger-audit.md) and
   [declared-counts-audit.md](declared-counts-audit.md), section
   “Ambiguous, left to the owner”.
8. **The 75 `row-<id>` links leave the site.** They are absolute links to the
   GitHub-rendered `docs/numbers/verification-summary.md`, not internal
   anchors. The audit in [row-anchors.md](row-anchors.md) read the 34 live
   pages: 143 ids, 0 of them `row-`, and 75 row links. On the site 0 links
   resolve; at the GitHub destination all 75 resolve; all 75 row ids exist in
   the register, so 0 are register errors and 75 are publication gaps if the
   intent is an on-site anchor. No site page was changed. The owner decided to
   publish the summary as a site page: `rows.html` carries the anchors, and a
   served-page check on 2026-12-11 finds 163 row ids, 75 of 75 anchors holding,
   0 missing and 0 on the wrong row (see the same report). The number pages
   still link to the GitHub summary, so a click on a number page still leaves
   the site. Decided 2026-12-11: the 75 links now stay on the site, the
generator writing `rows.html#row-<id>`, and a browser click on each one lands
on the row with that id, 75 of 75.
9. **The 12 unreachable or no-file sources keep their status; the retry is
   recorded.** The audit in [source-retry.md](source-retry.md) tried all 12
   again on 2026-12-11 with one method: 0 served a valid PDF from the
   registered URL, 10 answered HTTP 403 and 2 answered HTML. Three hold a
   dated archive copy that answered 200 with a valid PDF today, and each
   SHA-256 matches the card. Two of the 12 are cited with a number:
   `cordella-2021` supports **77.2 kgCO2e** per smartphone, which stays
   verifiable today through the archive; `iso-30134-2` supports the 12-month
   PUE definition and has no public copy. The other 10 support no number and
   are archive problems, not data problems. No status was changed. The owner
   decides whether to record the archive reads as evidence and whether a 403
   paywall or bot challenge should count as `unreachable`.
10. **The 28 `not-verifiable` rows are triaged, not reclassified.**
   [not-verifiable-triage.md](not-verifiable-triage.md) returns to each
   declared page and reads the held file: 21 rows are `tool-limit` (the
   figure is printed and a direct page read finds it; the card's text extract
   was missing), 4 are `missing-in-source` (the source prints the parts, not
   the total; the sums are exact), and 3 are `unresolved` (the GSMA report is
   locked and no held document prints 0.13 kWh/GB). No ledger status or value
   changed. The owner decides whether to record the page reads as evidence,
   whether to keep the derived totals as declared arithmetic, and whether to
   obtain the GSMA PDF.
11. **The 66 cards without a direct value reading are inventoried, not read.**
   [card-figure-inventory.md](card-figure-inventory.md) opens the held file of
   each of the 66 of the 94 `ok` cards that carry no direct value reading: 63
   are `has-figures`, 2 are `text-only` (`ckh-ghg`, `ifrs-s2`) and 1 is
   `unreadable` (`jrc-2020`, the publisher rejects automated clients). Of the
   63, 8 already have at least one figure cited with a page in a report or in a
   ledger row, and 55 have none. No figure was read and no value changed. The
   owner decides whether the 55 are the next reading queue and whether the 2
   text cards are closed without a read.
12. **Two placings were corrected in the card, not in the page.** The card is our
   note and the document is the evidence, so the owner ruled on 2026-12-11 that
   the card was wrong. No page and no published value changed.
    - `itu-l1037`: the card said clause 8, “Handling: collection to final
      disposal”, was on p. 10; the page prints that heading on printed p. 7
      (PDF p. 13; clause 8.1 “Collection” on printed p. 8).
    - `orange-climate-transition-plan-2025`: the card said “6.5 Mt GHG in
      2020”, “around 5.4 Mt GHG in 2024, almost 18% below 2020” and “around
      33% reduction between 2020 and 2030” were on p. 15; the page prints all
      three on p. 14 (PDF p. 14).
   Both cards now carry the printed page: `itu-l1037` p. 7 (PDF p. 13) and
   `orange-climate-transition-plan-2025` p. 14. No locator elsewhere repeated the
   old page: no ledger row and no register row names either card.
   Discussion: [card-reading.md](card-reading.md).

## Reports

| Report | Date | Question in one sentence | Outcome in numbers | Numbers from |
|---|---|---|---|---|
| [ghgp-s3-citation-audit.md](ghgp-s3-citation-audit.md) | 2026-12-16 | Do the section, table, box and page cited for GHGP-S3 match the held e-reader copy, and does that section print the passage? | 62 citations to GHGP-S3: 55 `ok`, 1 `page wrong` (ch. 1, p. 28 becomes p. 5 in `corpus/reference/glossary.md:85`), 3 `section wrong` (Table 5.4 becomes Table 5.1 in `24-data-centres-ai-demand.md:23`; Box 5.3 becomes Box 5.4 in `24-data-centres-ai-demand.md:55`; §5.5 becomes §5.4 in `glossary.md:67`), 0 `figure not printed`, 3 `passage not found` (24-data-centres-ai-demand.md:65, :73, :77); 4 references corrected; the 8 register locators in `corpus/reference/verification.md` are 7 `ok` and 1 open (row 145, ch. 11 does not name the consolidation approach) | `.verify/text/ghgp-s3.txt` page by page against `.verify/sources/ghgp-s3.pdf` (printed page = PDF page − 2, from the bracketed running header or footer; chapter opening pages unnumbered); `corpus/reference/verification.md`; `docs/reports/claim-check-queue.json`; `docs/reports/claim-replacements.md` |
| [itu-sup57-citation-audit.md](itu-sup57-citation-audit.md) | 2026-12-16 | Do the section and page cited for ITU-SUP57 match the printed page of the held copy, and does that page print the passage? | 13 citations to ITU-SUP57: 9 `ok`, 1 `page wrong` (Category 12, p. 64 becomes p. 66), 1 `section wrong` (Category 11, p. 58 becomes §6, p. 8), 2 `passage not found` (01-scopes-boundaries-consolidation.md:61, 18-transition-plan-components.md:54); 2 references corrected; the 4 register locators in `corpus/reference/verification.md` are `ok` | `.verify/text/itu-sup57.txt` page by page against `.verify/sources/itu-sup57.pdf` (printed page = PDF page, from the footer; opening pages unnumbered); `corpus/reference/verification.md`; `docs/reports/claim-check-queue.json`; `docs/reports/claim-replacements.md` |
| [gsma-citation-audit.md](gsma-citation-audit.md) | 2026-12-16 | Does every page number cited for GSMA-MNZ-2026 match the printed page of the report, and does that page print the figure? | 44 page-bearing citations: 27 `ok`, 0 `page wrong`, 14 `figure not printed` (the 52% share on p. 33 and the 40% trigger on p. 3), 3 `passage not found` (12-network-energy-efficiency.md:23 and :48, 13-renewables-self-generation.md:80); 0 citations corrected; the 3 register locators in `corpus/reference/verification.md` are also `ok` | `.verify/text/gsma-2026.txt` page by page against `.verify/sources/gsma-2026.pdf` (printed page = PDF page − 2, from the footer); `corpus/reference/verification.md`; `docs/reports/claim-check-queue.json`; `docs/reports/claim-replacements.md` |
| [claim-groups-review.md](claim-groups-review.md) | 2026-12-14 | Can the 60 unsupported claim rows be signed in groups instead of one by one? | 60 rows in 6 groups by cause: wrong locator 16 (change the locator), wrong document 4 (cite the one that carries it), value 5 (put the printed value), clause rewritten 10, added element dropped 10, our reading unlinked 15; every row in one group, total checked by the script | `tools/check_claim_groups.py` over `docs/reports/claim-check-queue.json`; the reasons, quotes and pages recorded for each row |
| [claim-triage-2026-12-14.md](claim-triage-2026-12-14.md) | 2026-12-14 | Which of the 81 unsupported rows of the claim queue can be closed without the owner? | 272 rows, 191 `supported`: group 1 `locator wrong` 14, each already corrected and 9 of them re-read in the source text; group 2 `overstated` 42 + `unsupported` 18 = 60 to rewrite or remove; group 3 `not checkable` 4; 3 `covered` rows repeat a section; no correction applied in this pass | `docs/reports/claim-check-queue.json` (272 checks); `build_claim_check_queue.py --check`; SHA-256 of the 52 held files the records name; the extracted texts in `.verify/text/` |
| [reproducibility-2026-12-14.md](reproducibility-2026-12-14.md) | 2026-12-14 | Does the committed state at `fdbca35` rebuild from a fresh clone with the workflow's commands, and does `git status` stay clean? | 45 commands, 44 pass; 1 real difference: `docs/reports/ledger-values.md` lost the hand-added `sba-sustainability-report-2025` row because the generator's template held only `bib-02` and `eq-18`; `docs/reports/verify-sources.md` is re-dated by the network job; environmental: `libxcb` for the transitive `opencv-python` and the GitHub-only Pages steps; not reproducible at `fdbca35`, fixed the same day: the generator now writes the SBA row from a constant and has `--check`, and the `validate` job runs it | `/tmp/repro` clone at `fdbca3562127681bb3b3e5db387cf883f5834440`; `requirements.txt`; the 37 `validate` steps, the 5 `test-python` steps, the `test-node` step and the four `verify-sources` blocks; `git status` after each job |
| [claim-replacements.md](claim-replacements.md) | 2026-12-14 | Which chapter sentences needed an owner decision after the first claim checks, and were the approved replacements applied? | 64 sections: 3 `applied` in commit `386e22a0cfd1075756eee737d7877052c7e734fc` (rows 2, 7, 8) and 61 `awaiting approval` (rows 13, 15, 22, 24, 25, 28, 30, 31, 41, 44, 49, 58, 65, 70, 71, 72, 75, 79, 81, 84, 85, 86, 89, 98, 99, 100, 101, 103, 105, 106, 122, 123, 126, 127, 128, 136, 137, 155, 160, 163, 164, 165, 166, 167, 170, 171, 173, 175, 177, 180, 181, 182, 183, 184, 185, 198, 200, 217, 243, 259, 262); each section gives the sentence as it stands, the proposed sentence, the deciding page and the evidence | [claim-check-queue.json](claim-check-queue.json); the held PDFs named in each section |
| [card-download-list.md](card-download-list.md) | 2026-12-14 | Where can the 31 blocked cards be got, and which publisher serves each file? | 31 blocked cards: 30 `pubblico` with a direct URL whose byte count equals the card's, 0 `istituzionale`, 1 `non trovato` (the JRC file served today has 183 pages, not the 197 the card records); one row per card with title, publisher, year, pages, place and the byte check | Card front matter; the `Content-Length` of each file URL on 2026-12-14; [card-check-queue.md](card-check-queue.md) |
| [claim-replacements-review.md](claim-replacements-review.md) | 2026-12-14 | Which of the 61 pending replacement proposals can be signed off quickly, and by what kind of defect? | 61 awaiting proposals in four groups: 19 citation moves, 31 shortenings, 8 removals or rewrites, 3 to review; one row per proposal with the row number, the old sentence in three words and the change; the counts are checked against `claim-replacements.md` by `tests/test_claim_replacements_review.py` | `claim-replacements.md` section states; the reads in [claim-check-queue.json](claim-check-queue.json) |
| [signature-sheet.md](signature-sheet.md) | 2026-12-15 | Signature sheet for the 40 sentences verified by a value or OCR read: each appears once with its group, full text and SHA-256, so a signature binds to the exact text | 40 sentences; hash computed on the sentence after normalising whitespace; checked by `tools/check_signature_sheet.py` | `docs/reports/evidence-coverage.md`; the chapter files under `corpus/` |
| [quote-fidelity.md](quote-fidelity.md) | 2026-12-15 | Quote fidelity: do the words in quotation marks in citation locators appear in the held archive text? | 54 quoted citations: 51 identical, 0 punctuation-only, 1 different in some words, 0 not found, 2 not available (no held archive text); 1 source changed (SBTi); checked by `tools/check_quote_fidelity.py` | `corpus/**/*.md` citation locators; the files in `.verify/text/` |
| [locator-plausibility.md](locator-plausibility.md) | 2026-12-15 | Locator plausibility: does a cited page or section exist in the held archive text? | 52 checkable citations: 52 plausible, 0 out of range, 0 implausible; 2 not available (Ericsson); checked by `tools/check_locator_plausibility.py` | `corpus/**/*.md` citation locators with page or section; the files in `.verify/text/` |
| [proposal-quote-check.md](proposal-quote-check.md) | 2026-12-15 | Which proposal quotations moved page or were not found, and how do the ten not-found rows split into source-unreadable, missing-text and owner-decision groups? | 68 proposals: 6 page labels corrected (69, 94, 102, 166, 172, 186), 0 moved; remaining 3 `not found`, 0 `source unreadable`, 3 `passage to decide`; PDF text layers verified rows 60, 91, 173 and the DESNZ workbook verified row 32 | `tools/check_proposal_quotes.py` over `docs/reports/proposal-sheet.md`; `.verify/text/`, `.verify/sources/ghgp-ict.pdf`, `.verify/sources/itu-l1420.pdf`, `.verify/desnz-2026.xlsx` |
| [quote-decisions.md](quote-decisions.md) | 2026-12-15 | Which six proposal quotations remain unresolved, and which correction options does the owner have for each? | 6 waiting proposals after the 5 citation fixes: 3 `not found` (73, 77, 129) and 3 `passage to decide` (175, 177, 182); 0 different punctuation; one entry per proposal with sheet text, ledger quote, source text, mismatch and three options | `tools/check_proposal_quotes.py` over `docs/reports/proposal-sheet.md`; `docs/reports/claim-check-queue.json`; held archive texts under `.verify/` |
| [signature-reconciliation.md](signature-reconciliation.md) | 2026-12-15 | Why do the proposal sheet and the review page disagree, row by row, and which list can be signed? | 68 sheet rows vs 43 page rows, 14 shared identifiers: 54 sheet rows absent from page (32 awaiting under another identifier, 11 applied, 2 to decide, 9 no section) and 29 page rows absent from sheet (29 awaiting under another identifier); 0 of 14 shared identifiers match by content; 1 row in “Da capire” (149) | `docs/reports/proposal-sheet.md`; `docs/reports/claim-replacements-review.md`; `docs/reports/claim-replacements.md`; `docs/reports/claim-check-queue.json`; git history at `bdf8981`, `fdbca35`, `64fab4a`, `c8d0d7a` |
| [proposal-sheet.md](proposal-sheet.md) | 2026-12-15 | Proposal sheet for the 61 claim replacements awaiting approval: each appears once with its location, exiting text, entering text and SHA-256 of both, plus a diff of the changed words | 61 proposals; exiting text checked against the corpus, entering text checked against the exiting text; checked by `tools/check_signature_sheet.py` | `docs/reports/claim-replacements.md`; `docs/reports/claim-replacements-review.md` |
| [claim-check-remaining-supported.md](claim-check-remaining-supported.md) | 2026-12-15 | Do the 136 supported claim rows outside the two seeded samples still support their sentences? | 136 rows in 7 blocks; 0 divergence and 0 verdict changes; cumulative 3 of 216 rows diverged (1.4%) | `docs/reports/claim-check-queue.json`; the source reads recorded in the report |
| [claim-check-sample-20.md](claim-check-sample-20.md) | 2026-12-15 | Do a seeded sample of 20 supported rows still support their sentences on a fresh read? | 20 rows (seed 42): 18 confirm, 2 diverge (orders 215, 254) and change to `overstated`; divergence 2/20 = 10% | `docs/reports/claim-check-queue.json`; the source reads recorded in the report |
| [claim-check-sample-60.md](claim-check-sample-60.md) | 2026-12-15 | Do a second seeded sample of 60 supported rows still support their sentences? | 60 rows (seed 99): 59 confirm, 1 diverges (order 201) and changes to `overstated`; combined 80 rows: 77 confirm, 3 diverge (3.75%) | `docs/reports/claim-check-queue.json`; the source reads recorded in the report |
| [not-checkable-resolution.md](not-checkable-resolution.md) | 2026-12-15 | Can the five not-checkable rows be resolved from public documents? | 5 rows: 3 become `supported` (10, 207, 280), 2 become `locator wrong` (136, 211), 0 remain `not checkable`; 3 archive files added | `docs/reports/claim-check-queue.json`; public publisher and EUR-Lex texts named in the report |
| [claim-check-queue.md](claim-check-queue.md) | 2026-12-14 | Which chapter sentences cite a held source, and do the words match the page they name? | 272 sentences: 3 quoted on a published numbers page, 247 chapter body, 22 glossary; all 272 are checked: 191 `supported`, 42 `overstated`, 18 `unsupported`, 4 `not checkable`, 14 `locator wrong`, 3 `covered`; the queue is complete; generated and validated by `tools/build_claim_check_queue.py`, with `--check` guarded by `tests/test_claim_check_queue.py` | `corpus/**/*.md` inline citations; `sources/**/*.md` `corpus_keys`; the files in `.verify/` by SHA-256; the two hundred and seventy reads in [claim-check-queue.json](claim-check-queue.json) |
| [published-claims.md](published-claims.md) | 2026-12-15 | Verbatim leak check of unsupported/overstated claims into published pages | 63 claims: 18 unsupported, 45 overstated; 0 unsupported verbatim; 18 overstated verbatim | `tools/check_published_claims.py` |
| [published-claims-review.md](published-claims-review.md) | 2026-12-15 | Review sheet for the 18 overstated leaks with SHA-256 fingerprints | 18 entries; 2 glossary + 16 table cells; integrity check | `tools/check_published_claims_review.py` |
| [card-check-queue.md](card-check-queue.md) | 2026-12-14 | Which source cards hold a file and are cited by the corpus but have never been read page by page, and in what order should someone read them? | 97 cards hold a file and carry no page-level check, cited or not: 68 are cited by the corpus and 29 are not, which is why the queue no longer filters on citation; 46 of the 97 have no tracked file at HEAD with the card's SHA-256, 14 of the 16 rows read on 2026-12-14 were read from a copy the object database or the checkout holds at another path or edition, and one row changed from no to yes at HEAD because the page now reads a quoted SHA-256 without its quotes; the queue prints 97 rows, 95 `checked`, 0 `open`, 2 `blocked` (a row whose file is not found by SHA-256 is blocked by the data, not by a person; 30 of the 95 were read on 2026-12-14, 25 from a file downloaded into `.verify/sources/` and four from text the reader extracted from a PDF a browser took, kept as `.verify/sources/<card>.txt`; Ericsson still refuses a browser session, and the JRC card waits on its owner), and is rebuilt by `tools/build_card_check_queue.py` from the cards, the corpus, the ledgers and the object database, with `--check` guarded by `tests/test_card_check_queue.py` | Card front matter; `key_sources` and `[KEY, ...]` citations; `docs/numbers-*.html` anchors; `git ls-tree -r -l HEAD -- .verify` and the SHA-256 of each blob; the reads themselves are kept in [card-check-queue.json](card-check-queue.json) |
| [card-content-errors.md](card-content-errors.md) | 2026-12-14 | Which cards say something the document does not say, and what does the document say instead? | 3 cards: 1 open (`esrs-vc-2026-1560` prints "five categories of voluntary standard datapoints" that the Standard does not have) and 2 corrected on 2026-12-14 (`connect-europe-2026` now describes *State of Digital Communications 2026* and `oecd-networks` OECD Paper No. 372, the documents the repository holds; their corpus citations are supported at p. 69 and p. 17, and the keys are unchanged); no corpus sentence was changed; the open end state is the owner's decision | The card-check queue reads of 2026-12-14; the held files in `.verify/sources/` by SHA-256 |
| [evidence-coverage.md](evidence-coverage.md) | 2026-12-14 | Which published sentences rest on a source someone read, and which rest on a card nobody opened or a document we do not hold? | 342 citations in 25 chapters: 326 checked (286 on a page-level check, 40 on a value or OCR read), 0 never opened, 9 on a document the repository does not hold, 7 not resolvable because no card declares the key; 6 chapters carry at least one uncovered citation; the six uncovered keys were then read against the card that holds each document: 0 keys were renamed, 5 were already named by their card and stay uncovered because no file is held, and 1 is to correct (`GHGP-S3-ISO-2026` names the 8 October 2026 Scope 3 TWG presentation; the card that holds the 29 July 2026 plan is a different document, and the presentation now has its own card, `ghgp-s3-twg-2026-10-08`, which carries no corpus key because the cover says do not cite, so the 7 citations stay uncovered and their audit is in [draft-citation-audit.md](draft-citation-audit.md)), and `tests/test_evidence_coverage.py` fails when a total at the top differs from the sum of the chapter rows or a decision does not match the cards and citations | The card-check queue (page-level reads and blocks); the register of value and OCR reads; the source cards' `id` and `corpus_keys` lists; the chapter citations, read with the rules of `tools/lint_citations.py`; [evidence-reconciliation.json](evidence-reconciliation.json), the decisions on the uncovered keys; [build_evidence_coverage.py](../../tools/build_evidence_coverage.py), which writes the page and recomputes the sums |
| [draft-citation-audit.md](draft-citation-audit.md) | 2026-12-14 | Which of the 7 citations to the 8 October 2026 Scope 3 TWG presentation does the deck support, and what does the deck say about citing it? | 7 citations on one line of one chapter: 7 supported, 0 not; the deck's cover prints `Working draft, do not cite`, 38 of its 39 pages print `Draft for TWG discussion` and 23 print `CONFIDENTIAL`; whether to remove the citations or the sentences is left to the owner | Page text of `S3-ISOGHGPConsolidation-Meeting2-Presentation-20261008.pdf` (39 pages, 840,018 bytes, SHA-256 `544b8e6f26a26435f65514d4f61a9c5fb0c9c78791bea054bed95828200d91c8`), read page by page; [evidence-coverage.md](evidence-coverage.md); [evidence-reconciliation.json](evidence-reconciliation.json) |
| [coverage-proof-audit.md](coverage-proof-audit.md) | 2026-12-14 | Does every row of the coverage register carry the proof for its outcome? | First run: 7 rows positive without page and quote, 0 negative without what the passage treats, 0 not verifiable without the missing document; after completion: 0 of every type | [evidence-coverage.md](evidence-coverage.md); [draft-citation-audit.md](draft-citation-audit.md); [check_coverage_proof.py](../../tools/check_coverage_proof.py) |
| [claim-queue-proof-audit.md](claim-queue-proof-audit.md) | 2026-12-14 | Does every row of the claim-check queue carry the proof for its verdict? | First run: 0 positive without page or source page, 0 positive without exact quote, 0 negative without what the passage treats, 0 not checkable without the missing document; guardian passes | [claim-check-queue.json](claim-check-queue.json); [check_claim_queue_proof.py](../../tools/check_claim_queue_proof.py) |
| [pdf-fingerprints.md](pdf-fingerprints.md) | 2026-12-14 | SHA-256 of the text extracted from each held PDF, with the declared procedure, so a reader can compare their own extraction | 140 source cards: 76 with a held PDF and a fingerprint, 64 without a held PDF (metadata-only, externally verified, web page, no public document, or no matching file); the extracted text is not shipped | [pdf_text_fingerprint.py](../../tools/pdf_text_fingerprint.py); [build_pdf_fingerprints.py](../../tools/build_pdf_fingerprints.py); [check_pdf_fingerprints.py](../../tools/check_pdf_fingerprints.py) |
| [web-fingerprints.md](web-fingerprints.md) | 2026-12-14 | Normalized-content fingerprint of each cited web source, with retrieval timestamp and HTTP status, so a reader can compare their own fetch | 14 web sources: 6 answered 200 and carry a fingerprint, 8 answered 403 and carry no fingerprint; the archived text is not shipped | [web_source_archive.py](../../tools/web_source_archive.py); [build_web_fingerprints.py](../../tools/build_web_fingerprints.py); [check_web_fingerprints.py](../../tools/check_web_fingerprints.py) |
| [source-access-status.md](source-access-status.md) | 2026-12-15 | For each of the 8 sources the fetcher could not read (HTTP 403) and the 6 PDFs whose recorded SHA-256 was in question, whether the document is verifiable today and how | 14 sources: 6 verified, 4 verified via archive copy, 4 not verifiable without access, 0 different edition; no citation, corpus page, number or conclusion changed | [check_source_access_status.py](../../tools/check_source_access_status.py) |
| [source-claim-census.md](source-claim-census.md) | 2026-12-15 | Census of published claims that rest on the 8 sources that are not publicly verifiable, grouped by source, with a single-source vs. multiple-source count and a ranking | 8 sources: 3 with published claims (4 claims total, 3 single-source), 5 with no published claim; no claim modified | [check_source_claim_census.py](../../tools/check_source_claim_census.py) |
| [verification-guide-audit.md](verification-guide-audit.md) | 2026-12-15 | Census of the tools and commands cited in the verification guide, compared with the tools that exist and with check_all.sh; three kinds of mismatch found and corrected | 33 tools cited; 0 missing, 2 uncited check_all tools added, 4 commands given --check; control extended | [check_verification_guide.py](../../tools/check_verification_guide.py) |
| [retirement-candidates.md](retirement-candidates.md) | 2026-12-12 | For each of the 21 source cards the register calls retirement candidates, is it cited, is a file held, when was it last checked, and what is the end state? | 21 rows: 1 `retire`, 10 `keep-as-unverified`, 10 `verify-first`, 0 `unknown`; the 21 are cited in 10 files, held as a file 20 times, and the list itself was a hand-kept file of 2026-12-08 that no tool recomputed, so 18 of the 21 carry an `ok` or `ok-external` verdict; on 2026-12-12 the register began to compute the list from the corpus and prints 36 cards (the 36th is `ghgp/ghgp-s3-twg-2026-10-08.md`, added on 2026-12-14 and cited by nothing because its key is not attached), with 0 held back by a recorded decision; the ten checks named for the next turn were run on 2026-12-12 and gave 9 `confirmed` and 1 `contradicted` (`att-ghg-2025`); the card that first read `not checkable` was then read from `.verify/l7/mds9148v.pdf` and confirmed, because the file was held under a name that does not carry the card key | Front matter of `sources/**/*.md`; `key_sources` and `[KEY, ...]` citations in `corpus/**/*.md`; `corpus/reference/bibliography.md`; [verification-state.json](../sources/verification-state.json) |
| [date-audit.md](date-audit.md) | 2026-12-12 | Do the dates the site prints as the time of its data match the commits behind that data? | 51 dates found, 34 understating, 0 overstating: 12 of the 19 ledger `checked_on` fields and the corpus page `dateModified` were fixed, 21 chapter review dates are left as unknown, and `tests/test_check_dates.py` now fails on a stale hand-typed date | `git log -1 --format=%cs` per ledger, chapter and corpus; the ledgers and their last row change |
| [verify-directory.md](verify-directory.md) | 2026-12-12 | What is the `.verify/` directory that 3,900 tracked files sit in, and what does the decision about it turn on? | 884,677,384 bytes at HEAD, 88.9% of the tracked files; 3,610 files and 327 MB are two Python virtual environments whose `pyvenv.cfg` names another chat workspace; nothing in the repository creates them; a guard now fails a staged deletion, and the two decision paths are written out and not run | `git ls-tree -r -l HEAD -- .verify`; `requirements.txt`; the workflow steps that read `.verify/text` |
| [unused-key-audit.md](unused-key-audit.md) | 2026-12-12 | Why does a chapter list a key its own text never cites, and what is the right end state for each one? | 29 rows: 27 `trim`, 1 `cite` (`SBTI-CNZS` in chapter 17), 1 `keep-and-explain` (`ITU-SUP57` in chapter 19), 0 `move`; 28 keys arrived with the file in `ab5c699`, and 1 lost its only sentence in `8c17409` | `tools/lint_key_sources.py` rule 3; `git log -S` and `git log -G` per chapter |
| [card-reading.md](card-reading.md) | 2026-12-11 | Do the figures of the 55 unread cards match the page they come from, and can the figures be checked at all? | 55 cards, 185 figures: 108 match, 0 differ (the SBA card's `1.2 MWh per tower` was corrected to the printed `0.8` on 2026-12-11), 75 rows where the card names no figure, 1 image-only table, 1 note row (a Cellnex site total that is our arithmetic, and says so), 0 placings differ (all five corrected on 2026-12-11, the three remaining ones this round); the cards are 22 `readable`, 32 `no figure named`, 1 `image-only`, 0 `not opened`; 52 cards rest on a read page, 3 partly, 0 on nothing; 0 documents unopened | Page text of the declared file, page by page (PyPDF); twenty-seven files fetched again with matching SHA-256, and the ESRS file opened by a Cellar route; [check_card_reading.py](../../tools/check_card_reading.py) recounts every total from [card-reading.json](card-reading.json) |
| [card-figure-inventory.md](card-figure-inventory.md) | 2026-12-11 | Which of the 66 cards without a direct value reading hold images or printed-value tables, and how many? | 63 `has-figures`, 2 `text-only`, 1 `unreadable`; of the 63, 8 have a cited figure and 55 have none; 66 files: 35 already held, 30 re-fetched with matching SHA-256, 1 unavailable | SHA-256 match against `docs/sources/verification.md`; per-page inventory with PyMuPDF; [card-figure-inventory.json](card-figure-inventory.json) |
| [card-figure-inventory.json](card-figure-inventory.json) | 2026-12-11 | Which card has how many images and value tables? (data file) | 66 rows with measured pages, images, tables, figures, class and citation | Same run as the report above |
| [not-verifiable-triage.md](not-verifiable-triage.md) | 2026-12-11 | What do the 28 `not-verifiable` rows mean: a tool limit, a missing number or an undecided case? | 21 `tool-limit` (figure printed; direct page read finds it), 4 `missing-in-source` (derived totals the source does not print; sums exact), 3 `unresolved` (GSMA report locked, no held copy of 0.13 kWh/GB) | Page-level reread of the held PDFs, page text and KPI table; [not-verifiable-triage.json](not-verifiable-triage.json) |
| [source-retry.md](source-retry.md) | 2026-12-11 | Are the 9 `unreachable` and 3 `no-file` sources still unreachable today, and does any of them support a published number? | 12 retried: 0 valid PDFs from the registered URL (10 HTTP 403, 2 HTML), 3 archive copies 200 `%PDF` with matching SHA-256; 2 cited with a number, 1 published value (**77.2 kgCO2e**), 0 unverifiable today; 3 `no-file` are links to pages, not empty files; added later the same day: 14 routes tried for `esrs-2023-2772`, 1 file returned (6,104,209 bytes, matching SHA-256) from the Cellar manifestation address | Live HTTP GET on 2026-12-11, 02:12-02:25 UTC; archive fallback; [retry-2026-12-11.json](../sources/retry-2026-12-11.json); Cellar content negotiation for the ESRS file |
| [row-anchors.md](row-anchors.md) | 2026-12-11 | Do the `row-<id>` links on the published pages reach a row anchor on the served site, and does the row exist in the register? | First pass: 34 live pages, 143 ids, 0 `row-` ids; 75 row links, 0 internal; 0 resolve on the site, 75 resolve on GitHub; 75 publication gaps, 0 register errors. After `rows.html` was published: served page HTTP 200, 35,809 bytes, SHA-256 equal to the local file, 163 `row-` ids (163 local); 75 anchors checked, 75 hold, 0 missing, 0 wrong row, 75 link targets answer HTTP 200; 163 of 163 fragments followed in a browser; 8 origin pages byte-identical; full list in [row-anchors.json](row-anchors.json) | Live site over HTTPS; served `rows.html` and the 8 number pages that carry the links; GitHub-rendered `docs/numbers/verification-summary.md`; `docs/numbers/*.json` |
| [orphan-rules-audit.md](orphan-rules-audit.md) | 2026-12-11 | Did the `header-unit` and `exact-token` rules move the right quantities, for the reason they declare? | 10 sampled rows: 9 right, 1 wrong (`20 MtCO2e` is a range bound); 2 of 9 `exact-token` rows are range bounds; 7 of 34 `header-unit` rows sampled | `docs/reports/table-prose-coherence.md`; source PDFs and the AT&T KPI page named in the ledger rows |
| [site-numbers.md](site-numbers.md) | 2026-12-11 | Does every number on a published page exist in the value register, or is it declared text, a build shape or an orphan? | 639 in the register / 793 declared text / 165 excluded by shape / 6 orphans / 3827 structural tokens excluded; 34 pages read; 624 orphans in `beeb0ac` before the rules; full lists in [site-numbers.json](site-numbers.json) | `tools/check_site_numbers.py` over `docs/*.html`, `docs/values.json` and the ledgers |
| [ci-cancellation.md](ci-cancellation.md) | 2026-12-10 | Why do runs of `main` rarely finish, and which job is interrupted? | Last 30 runs on `main`: 24 `success`, 5 `cancelled`, 1 running; all 5 cancellations hit only `verify-sources`; the deploy of `1ffb24f` was cancelled after 11 seconds | `.github/workflows/pages.yml`; GitHub Actions run history |
| [published-gap.md](published-gap.md) | 2026-12-10 | Which commit does the published site serve, and how far behind `main` is it? | At 22:48Z: deployed `1ffb24f`, 2 commits behind `main`, `ci-cancellation.md` answering 404; at 22:49Z: gap 0 against `9b274d0`, all 174 files under `docs/` byte-identical | Live site responses; `docs/` at each commit |
| [table-prose-coherence.md](table-prose-coherence.md) | 2026-12-10 | Do table values and prose values of the same quantity agree? | 155 coincide / 0 diverge / 89 truly not comparable / 135 table only / 10 unit unknown = 389 compared; of the 20 table-only quantities with no ledger row: 4 anchored by register row, 14 in declared source text, 2 searched and not found; 4 named DESNZ factors print no value | `tools/check_table_prose.py` over `corpus/` and `docs/numbers/*.json` |
| [unprovenanced-numbers.md](unprovenanced-numbers.md) | 2026-12-10 | Which prose numbers have no ledger row or summary row anchoring them? | Of 24 searched quantities: 22 anchored in their declared source, 2 searched and not found (`0.005 mtco2e`, `2.193 mtco2e`); 0 prose numbers left unlisted | `docs/reports/source-text-evidence.json`; `docs/numbers/verification-summary.md` |
| [source-text-evidence.json](source-text-evidence.json) | 2026-12-10 | Where in each declared source text was each searched number found or not found? | 24 entries with method and page counts (data file for the report above) | Searches recorded by `tools/check_table_prose.py` pass four |
| [number-row-verdicts.md](number-row-verdicts.md) | 2026-12-10 | Does every row on the 18 number pages carry a verification status? | 155 rows: 124 `ok` / 3 `mismatch` / 28 `not-verifiable`; 0 rows silent | `docs/numbers/verification-summary.md` |
| [published-summary-links.md](published-summary-links.md) | 2026-12-10 | Does every published number link to its verification-summary row? | 75 of 75 published numbers link; 155 summary rows in total | `docs/numbers/verification-summary.md`; the 8 number pages |
| [site-page-ledger-audit.md](site-page-ledger-audit.md) | 2026-12-10 | Does each published number agree between its ledger row and its page table row? | 75 published numbers followed; the one disagreeing aggregate (“72 rows” vs 68) was corrected; four row-count readings kept (132 / 128 / 155 / 75) | `docs/numbers/*.json` ledgers; the 18 number pages |
| [declared-counts-audit.md](declared-counts-audit.md) | 2026-12-10 | Does every count declared in README, docs and site pages match the file that produces it? | Contradicted counts corrected (examples: 136 → 138 source cards; 162 → 149 rows across 12 tables; emission factors 18 → 11 rows); ambiguous counts left to the owner | Manifests, table export, ledgers, source cards (`sources/`), address report |
| [ledger-values.md](ledger-values.md) | 2026-12-10 | Does each of the 75 published ledger values stand near its source anchor? | 66 `ok` / 7 `ok-ocr` / 2 `mismatch` / 0 `mismatch-ocr`; the 2 mismatches are the Equinix `100 tCO2e` precision rows | `tools/verify_ledger_values.py`; `docs/numbers/*.json` (17 ledgers) |
| [ledger-values-classification.md](ledger-values-classification.md) | 2026-12-10 | Why did the first raw check flag 20 rows, and what remains open? | Of 20 flagged rows: 18 now `ok` or `ok-ocr` (4 rounding, 7 derived, 7 image rows), 2 remain `mismatch` (Equinix `100`) | Source texts in `.verify/text`; source cards in `sources/` |
| [ledger-values-mutation.md](ledger-values-mutation.md) | 2026-12-10 | Does the ledger check catch a deliberately changed value? | 2 rows multiplied by 10 (`dt-01`, `tef-01`): both caught as `mismatch` after the change; 0 false `ok` left | Run on a copy (`/tmp/ledger-mutation`), not on repository data |
| [ledger-values-coverage.json](ledger-values-coverage.json) | 2026-12-10 | Which cards carry a value card, and which carry OCR text? (data file) | Keys: `value_cards`, `ocr_cards`, `ocr_note` | Manually maintained register beside `ledger-values.md` |
| [verify-values.md](verify-values.md) | 2026-12-10 | Does each card-declared value stand near its anchor in the extracted source text? | 23 entries on 6 cards, all `ok` | `tools/verify_values.py`; `docs/values.json` |
| [verify-values-backlog.md](verify-values-backlog.md) | 2026-12-10 | Which of the 88 hash+bytes cards still need an extracted text, in what priority? | 88 cards: 24 feed at least one published ledger row, 64 feed none; mutation check caught before and after the fix (2 of 2) | `docs/values.json`; `docs/research/operators-scope3-2025.md`; the 17 ledgers |
| [external-checks-status.json](external-checks-status.json) | 2026-12-15 | Machine-readable record of the last run of the external (second-family) checks: date, run id, one row per check, and the list not executable in CI | 5 checks run; date and run id must agree with `docs/how-to-verify.html` | `tools/run_external_checks.py`; `docs/how-to-verify.html` |
| [verify-sources.md](verify-sources.md) | 2026-12-10 | Can every registered source address still be fetched, and does it match? | 138 of 138 cards checked: 94 `ok` / 19 `ok-external` / 4 `ok-page` / 1 `mismatch` / 17 `unreachable` / 3 `no-file`; 0 not checked | `tools/verify_sources.py` over `sources/index.json` |
| [priority-texts.md](priority-texts.md) | 2026-12-10 | Were the 17 priority source texts downloaded intact? | 17 of 17 downloaded with HTTP 200 and matching byte count and SHA-256; 0 failures | Downloads in `.verify/text/`; byte counts and hashes in the report |
| [ocr-second-reading.md](ocr-second-reading.md) | 2026-12-10 | Do the seven OCR ledger values read identically under an independent rendering? | 7 of 7 confirmed twice (200 dpi and 400 dpi re-readings equal the committed 300 dpi reading, digit for digit); 0 differ; 0 impossible; Cellnex page sums check to 0.00 | Re-renderings of `.verify/ten2/orange-urd-2025.pdf` p. 383 and `.verify/lotto8/cellnex-iar-2024.pdf` p. 186 with `tools/ocr_image_pages.py` |
| [clean-clone-reproduction.md](clean-clone-reproduction.md) | 2026-12-10 | Does a fresh clone at the `main` head reproduce every number claimed tonight? | Python suite 250 OK; Node 3 pass; coherence 155/0/234; coverage 6 of 10 (4 partial, 19 no figures); live site 177 of 177 files byte-identical; exception: ledger `ok-ocr 7` does not reproduce (clean clone prints `ok-ocr: 0 / mismatch-ocr: 7`) | Fresh clone at `3ba7054`; `docs/` as served live |
| [research-source-audit.md](research-source-audit.md) | 2026-12-10 | Do the totals in `docs/research/` have a source page behind them? | 2 totals remain without a source page (KDDI `10 370 447`; Chunghwa `1 787 620`); neither removed nor replaced | Citations in `docs/research/operators-scope3-2025.md`; the two source documents |

## Per-ledger value reports (`ledger-values/`)

One file per ledger, produced by the same run as
[ledger-values.md](ledger-values.md). Each lists its ledger JSON, its
site page and the verdict of every row; the outcome column gives the
row count and verdict counts from the file itself.

| Report | Date | Question in one sentence | Outcome in numbers | Numbers from |
|---|---|---|---|---|
| [bib.md](ledger-values/bib.md) | 2026-12-10 | Do the bibliography ledger values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/bib.json` |
| [calculation-recipes.md](ledger-values/calculation-recipes.md) | 2026-12-10 | Do the calculation-recipe values stand near their anchors? | 8 rows: 8 `ok` | `docs/numbers/calculation-recipes.json` |
| [cat1.md](ledger-values/cat1.md) | 2026-12-10 | Do the Category 1 values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/cat1.json` |
| [cat11.md](ledger-values/cat11.md) | 2026-12-10 | Do the Category 11 values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/cat11.json` |
| [cat2.md](ledger-values/cat2.md) | 2026-12-10 | Do the Category 2 values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/cat2.json` |
| [cat3.md](ledger-values/cat3.md) | 2026-12-10 | Do the Category 3 values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/cat3.json` |
| [company-data-cards.md](ledger-values/company-data-cards.md) | 2026-12-10 | Do the company data-card values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/company-data-cards.json` |
| [data-centres.md](ledger-values/data-centres.md) | 2026-12-10 | Do the data-centre values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/data-centres.json` |
| [dn09.md](ledger-values/dn09.md) | 2026-12-10 | Do the downstream non-use values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/dn09.json` |
| [emission-factors.md](ledger-values/emission-factors.md) | 2026-12-10 | Do the emission-factor values stand near their anchors? | 1 row: 1 `ok` | `docs/numbers/emission-factors.json` |
| [en21.md](ledger-values/en21.md) | 2026-12-10 | Do the enablement values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/en21.json` |
| [es22.md](ledger-values/es22.md) | 2026-12-10 | Do the CSRD/ESRS values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/es22.json` |
| [esrs-e1-1.md](ledger-values/esrs-e1-1.md) | 2026-12-10 | Do the ESRS E1-1 values stand near their anchors? | 0 rows: 0 in every verdict | `docs/numbers/esrs-e1-1.json` |
| [in11.md](ledger-values/in11.md) | 2026-12-10 | Do the Category 15 values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/in11.json` |
| [net12.md](ledger-values/net12.md) | 2026-12-10 | Do the network-efficiency values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/net12.json` |
| [renewables.md](ledger-values/renewables.md) | 2026-12-10 | Do the renewables values stand near their anchors? | 1 row: 1 `ok` | `docs/numbers/renewables.json` |
| [verification.md](ledger-values/verification.md) | 2026-12-10 | Do the verification-register values stand near their anchors? | Per-file verdict counts in the file’s summary block | `docs/numbers/verification.json` |

Coverage note: the guard test `tests/test_reports_index.py` fails when
a file under `docs/reports/` (other than this index) is missing from
this index, so a new report cannot stay unlisted.
