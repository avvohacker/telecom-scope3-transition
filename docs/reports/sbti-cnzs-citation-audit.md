# SBTi Corporate Net-Zero Standard V1.3.2 citation audit

Date: 2026-12-18.

Base `main` SHA: `84547a9f70ff5aa1cd6def892ad21f6a0f131aca`.

Source: the 6 bracketed citations to `SBTI-CNZS` in `corpus/` at the base SHA; the held file `.verify/sources/sbti-v1.pdf` (SBTi Corporate Net-Zero Standard, V1.3.2, November 2026, 87 pages, SHA-256 `883b048989ff8e738d4b40f4595652c9e02a0bfff7df6fd5f6e9343e417533fd`); the extracted text `.verify/text/sbti-v1.txt`. Source card: `sources/sbti/sbti-cnzs-2026.md`.

Note: the audit used the extracted text `.verify/text/sbti-v1.txt`, produced from the held file with `pdftotext`.

## Method

Edition. The held file is the SBTi Corporate Net-Zero Standard, version 1.3.2, published November 2026, 87 pages. The source card describes the same file. The standard carries paragraph-style criteria numbered C1-C27 (and recommendations R1-R9) in section 5, plus sections 1-7 and appendices.

Page rule. The held copy prints its own page number at the foot of each page: PDF p. 1 is an unnumbered cover and PDF pp. 2-87 print `2` through `87`. Printed page = PDF page for PDF pp. 2-87. The audit used printed page = PDF page.

Sections. The standard cites criteria (C4, C6, C16, C17) and sections (§1, §1.2, §4.1). The table below records the reference the corpus writes and the printed page where the passage is.

The table has one row for each bracketed citation to `SBTI-CNZS` in `corpus/`: 6 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes. "Reference where the passage is" is the printed page (and criterion or section, where the corpus writes one) in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Citations

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/01-scopes-boundaries-consolidation.md:79` | Under the SBTi Corporate Net-Zero Standard the base year must not be earlier than 2015, and Scope 1 and 2 targets must share a base year; Scope 3 targets may use a different one if data justify it. | `C16, p. 21` | `§4.1, p. 21` | "3. The base year must be no earlier than 2015." "6. Scope 1 and scope 2 targets must use the same base year." "7. Scope 3 targets are recommended but not required to use the same base year..." | section wrong | Criterion C16 is printed on p. 38, not p. 21. The base-year rule prints on p. 21 as considerations 3, 6 and 7 of §4.1. Locator corrected to `§4.1, p. 21`. |
| `corpus/15-supplier-engagement.md:101` | Under V1.3.1, the SBTi accepts supplier engagement targets as a route to cover Scope 3 emissions, provided the target meets the applicable coverage threshold and timeframe. | `C17-C20` | `C6, p. 36; C17, p. 38` | "C6 - Scope 3 emissions coverage for near-term targets: Companies shall set one or more emission reduction near-term targets and/or supplier or customer engagement targets that..." | section wrong | Criteria C17-C20 cover target year, progress to date, level of ambition and absolute targets (pp. 38-39); they do not state that supplier engagement targets are a route to cover Scope 3. That route is stated by C6 on p. 36 (coverage threshold) and C17 on p. 38 (5-10 year timeframe). Locator corrected to `C6, p. 36; C17, p. 38`. |
| `corpus/16-target-setting-sbti.md:28` | V1.3.1 / V1.3.2 remains the applicable framework for target validation throughout 2026; available until 31 January 2028. | `§1` | not printed anywhere in the standard | (no matching passage) | passage not found | The standard (V1.3.2, November 2026) prints no statement that it remains applicable throughout 2026 or is available until 31 January 2028. §1 (pp. 8-9) covers the background to the standard, the SBTi and its purpose. The transition dates are not printed by this source. New open proposal. |
| `corpus/16-target-setting-sbti.md:48` | V1.3.1 requirements for a telecom operator: Scope 3 target trigger at 40% or more; near-term Scope 3 coverage at least 67%; long-term net-zero Scope 3 coverage at least 90%; near-term timeframe 5-10 years; long-term net zero by 2050; base year no earlier than 2015; Scope 1 and 2 ambition 1.5°C aligned; Scope 3 ambition near-term well-below 2°C, long-term 1.5°C; annual progress disclosure. | `C4-C20, pp. 18-28` | `C4-C20, pp. 35-39` | "C4 - ... C20 - Absolute targets: ..." | page wrong | Criteria C4-C20 are printed on pp. 35-39, not pp. 18-28. pp. 18-28 cover section 4 (the five-step process to set science-based targets, including the base-year considerations on p. 21). Locator corrected to `pp. 35-39`. |
| `corpus/17-transition-plan-frameworks.md:26` | SBTi Corporate Net-Zero Standard (the target-setting framework in the Target row of the framework table). | `§1.2, p. 8` | `§1.2, p. 8` | "1. BACKGROUND TO THE CORPORATE NET-ZERO STANDARD" "1.2 Purpose of the Corporate Net-Zero Standard" | ok | The cited page prints section 1 and heading 1.2. |
| `corpus/reference/glossary.md:29` | Base year must not be earlier than 2015. | `C16, p. 38` | `C16, p. 38` | "C16 - Base year: The base year shall be no earlier than 2015." | ok | The cited page prints criterion C16. |

## Register locators checked the same way

`corpus/reference/verification.md` names `SBTI-CNZS` in several rows. The following were checked against the held copy and not edited (register out of scope for this audit):

- Rows that cite `SBTI-CNZS, C4-C20, pp. 18-28` (if any) print the criteria on pp. 35-39, not pp. 18-28.
- Rows that cite `SBTI-CNZS, C16, p. 21` print the base-year rule on p. 21 (considerations 3, 6, 7) but criterion C16 is on p. 38.

The claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 1 |
| `section wrong` | 2 |
| `figure not printed` | 0 |
| `passage not found` | 1 |
| **Total** | **6** |

References corrected in this turn: **3** (the section label `C16` -> `§4.1` on p. 21 in `corpus/01-scopes-boundaries-consolidation.md`; the criteria range `C17-C20` -> `C6, p. 36; C17, p. 38` in `corpus/15-supplier-engagement.md`; the page range `pp. 18-28` -> `pp. 35-39` in `corpus/16-target-setting-sbti.md`). No register row, queue record, proposal or signature-sheet entry was changed.

## Open proposals

1. `corpus/16-target-setting-sbti.md:28`, new open proposal (the standard prints no statement that V1 remains applicable throughout 2026 or is available until 31 January 2028; the transition dates are not in the held copy):
   Before: `` `[SBTI-CNZS, §1]` `` (supporting "V1.3.1 / V1.3.2 | Remains the applicable framework for target validation throughout 2026; available until 31 January 2028")
   After: drop the `SBTI-CNZS` citation from this table row, or replace it with the SBTi announcement that states the transition dates; the standard itself does not print them.

Files touched: `corpus/01-scopes-boundaries-consolidation.md` (1 locator corrected), `corpus/15-supplier-engagement.md` (1 locator corrected), `corpus/16-target-setting-sbti.md` (1 locator corrected), `docs/reports/sbti-cnzs-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). The verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged. The corpus exports were not regenerated (no value changed).
PY