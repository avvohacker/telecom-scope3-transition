# IHS-2025 citation audit

Date: 2026-12-18.

Base `main` SHA: `d657aa4acfbc659344be0d08142a8e6e55e3dfe2`.

Source: the 2 bracketed citations to `IHS-2025` in `corpus/` at the base SHA; the held file `.verify/lotto8/ihs-2025-sustainability-report.pdf` (8,925,517 bytes, SHA-256 `82609c9af573fa658a93f58a58e28f3318d73f5df188707690d560f21dbfca75`) and its extracted text `.verify/lotto8/txt/ihs-2025-sustainability-report.txt` (216,830 bytes, SHA-256 `748ac8f5cb71081ebdd2bff8773d03174c4ea626e2609ed72b52887e068bbbbb`); the bibliography entry `IHS-2025` (`corpus/reference/bibliography.md`). The held file is IHS Holding Limited, *2025 Sustainability Report*, published May 2026, 67 pages.

## Method

Edition. The held PDF is the 2025 Sustainability Report, 67 pages, SHA-256 `82609c9a…fca75`; the bibliography entry describes the same file. No source card exists for this key.

Page rule. The extracted text marks each PDF page as `===== PAGE n =====`. The PDF carries a printed page number in the footer: PDF page 2 prints `1`, PDF page 4 prints `3`, PDF page 30 prints `29`, PDF page 31 prints `30`. Thus for every numbered page **printed page = PDF page − 1**; all 67 pages were checked and carry the expected number. Page 1 is the cover and carries no printed number; it is not cited. The corpus cites `p. 4` and `p. 31`, which are PDF page numbers; the passages print on printed pages 3 and 30 (and the diesel-for-customers passage on printed page 29). This audit uses the printed page.

Sections. The report has no chapter numbers in the footer beyond the running head "2025 Sustainability Report" and the section names in the table of contents: Introduction and overview (printed p. 1), Environment and climate change (printed p. 27) with "Energy consumption and emissions" (printed p. 30) and "Our carbon footprint" (printed p. 30), among others. The cited passages are running text and a table, not figures.

Claim-check record. The claim-check queue contains 4 records keyed `IHS-2025` (orders 100 and 101 in `docs/reports/proposal-sheet.md`); they are records and were not edited. The signature sheet contains no row for `IHS-2025`. The proposal sheet carries 2 rows (proposals 100 and 101, `awaiting approval`) that mention `IHS-2025`; no proposal text was changed. The bibliography and the source card (none) were checked and left unchanged.

The table has one row for each bracketed citation to `IHS-2025` in `corpus/`: 2 rows. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes at the base SHA. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/20-calculation-recipes.md:141` | IHS Towers reports 3,833,903 MWh over 37,590 towers, which is 102.0 MWh per tower by the same arithmetic, of which 3,426,268 MWh is diesel burned at the towers. | p. 4; p. 31 | printed p. 3 (tower count, PDF p. 4); printed p. 30 (energy total 3,833,903 MWh and diesel 3,426,268 MWh, PDF p. 31) | printed p. 3 (PDF p. 4): "As of December 31, 2025, our tower count of 37,590 positions us as one of the largest independent tower operators in the world by tower count."; printed p. 30 (PDF p. 31): "In 2025, the Group's total energy consumption was 3,833,903 MWh" and the table row "Diesel (tower) ... 3,426,268". | page wrong | The corpus cited PDF page numbers (4 and 31); the passages print on printed pages 3 and 30. The locator was corrected to `p. 3; p. 30`. The 102.0 MWh per tower figure is derived arithmetic (3,833,903 / 37,590) and is printed on no page; the corpus states it is "by the same arithmetic", so it is reported as derived, not as a printed figure. |
| `corpus/20-calculation-recipes.md:145` | IHS Towers carries the diesel it generates for its tenants. | p. 31 | printed p. 29 (PDF p. 30) | printed p. 29 (PDF p. 30): "we have traditionally used diesel generators to provide the consistent power to our towers and sites that our customers need." | page wrong | The corpus cited PDF page 31; the passage prints on printed page 29 (PDF page 30). The locator was corrected to `p. 29`. |

## Register locators checked the same way

`corpus/reference/verification.md` contains no row naming `IHS-2025`, so no register locator was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 0 |
| `page wrong` | 2 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **2** |

References corrected in this turn: **2**. Both bracketed citations at `corpus/20-calculation-recipes.md` were corrected from PDF page numbers to printed page numbers: line 141 from `[IHS-2025, p. 4; p. 31]` to `[IHS-2025, p. 3; p. 30]`, and line 145 from `[IHS-2025, p. 31]` to `[IHS-2025, p. 29]`. The corpus was edited and its exports were regenerated. The claim-check queue, the proposal sheet (proposals 100 and 101, `awaiting approval`), the signature sheet, the bibliography and the source card (none) were checked and left unchanged.

## Open proposals

None opened. Both bracketed citations are supported by the held copy after the page correction: line 141's printed figures (3,833,903 MWh, 37,590 towers, 3,426,268 MWh diesel) print on printed pages 3 and 30, and the 102.0 MWh per tower is derived arithmetic that the corpus labels as such; line 145's diesel-for-customers passage prints on printed page 29. The existing proposals 100 and 101 in `docs/reports/proposal-sheet.md` (state `awaiting approval`) mention `IHS-2025` and were not edited.

Files touched: `docs/reports/ihs-2025-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `corpus/20-calculation-recipes.md` (lines 141 and 145), and the regenerated exports `dist/corpus.jsonl`, `dist/corpus.md`, `dist/manifest.json`, `dist/routing.json`, `docs/dist/v0.6/corpus.jsonl`, `docs/dist/v0.6/corpus.md`, `docs/dist/v0.6/manifest.json`, `docs/dist/v0.6/routing.json`, `docs/dist/v0.6/checksums.sha256` and `docs/llms-full.txt`.
