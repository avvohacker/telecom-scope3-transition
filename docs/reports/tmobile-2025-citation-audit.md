# TMOBILE-2025 citation audit

Date: 2026-12-16.

Base `main` SHA: `b77a7db6573c87f5d2dbdba7b6ee385a4c99fb49`.

Source: the 11 bracketed citations to `TMOBILE-2025` in `corpus/` at the base SHA; the held PDF `.verify/probe/tmobile.pdf` (219,398 bytes, 5 pages, SHA-256 `9dc3380bcf904ad9973ef8bd586c212f906712a0a94126fc3e840ef52d6144a5`; card `sources/tmobile/tmobile-2025.md`; rights `© T-Mobile US, Inc., 2026. All rights reserved.`). The source is T-Mobile US, Inc., 2025 Corporate Responsibility Data Tables, 2026 edition. `TMOBILE-2025` is tied at 11 citations with `CELLNEX-2025` and `TIM-AR-2025`; it is the next source with no citation audit in `docs/reports/` and is chosen because the held 5-page PDF hash matches the card and the citations are concentrated on one page.

## Method

Edition. The held PDF is the 5-page 2026 edition, SHA-256 `9dc3380b…144a5`. The card records 219,398 bytes, 5 pages and the same hash. The rights notice is unchanged; this audit copies only short quotations and changes no rights notice.

Page rule. Read with PyMuPDF on all 5 pages: every page prints its own number in the footer as `1`, `2`, `3`, `4` and `5`, including PDF p. 1 (`1`), PDF p. 3 (`3`), PDF p. 4 (`4`) and PDF p. 5 (`5`). The printed page coincides with the PDF page for all 5 pages: printed page = PDF page. There is no offset and no unnumbered page. The audit writes printed pages and names the PDF page (the same number).

Sections. Page 3 is the environmental data table, headed `ENVIRONMENTAL` and `Emissions (MT CO₂e)`, with columns for 2025, 2024, 2023, 2022 and 2020: Scope 1; Scope 2 market-based and location-based; Scope 3 Categories 1-7, 9, 11 (direct and indirect use-phase), 12 and 15; total Scope 3; total Scope 1, 2 and 3 on market and location bases; and goal progress. Footnotes 2 (recast), 3 (2020 baseline) and 4 (net-zero goal excludes Scope 3 Category 11 indirect use-phase) are printed on p. 3. Page 4 carries the energy, product lifecycle management, water and waste tables and footnotes 5-8; footnote 7 is the renewable electricity procurement note. Page 3 prints 2025, 2024 and 2023 location-based Scope 2 values of 2,618,452, 2,808,693 and 3,031,681 tCO2e. Page 3 prints 50% goal progress and net zero by 2040; the 5-page PDF prints no 55% or 90% target. Page 3 prints no 98.1%, 98.15%, 95.21% or 95.28% share.

Claim-check record. The queue has no record keyed `TMOBILE-2025`. Orders 234 and 235 are keyed `GSMA-MNZ-2026` and mention `TMOBILE-2025` only in their `quote` and `source_page` fields; no queue sentence cites `TMOBILE-2025`, so no queue record was edited.

Signature sheet. No row in `docs/reports/signature-sheet.md` mentions `TMOBILE-2025` or lines 48, 66, 70 or 248-260 of `corpus/reference/company-data-cards.md`; no signature-sheet row was changed.

The table has one row for each bracketed citation to `TMOBILE-2025` in `corpus/`: 11 rows (line 256 carries two citations; lines 48, 66, 70, 248, 249, 250, 252, 254 and 260 carry one each). Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes at the base SHA. "Reference where the passage is" is the page in the held copy. "Source text" is copied from the printed page, up to 20 words, in double quotes. Outcome: `ok` = the reference points to the page that prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section prints the passage (0 here); `figure not printed` = a figure of the fragment is printed on no page of this source; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:48` | Summary row: 2025 Scope 3 4.991 MtCO2e, Scope 1+2 0.094 MtCO2e market, Scope 3 share 98.1% | p. 3 | p. 3 (PDF p. 3) | "Total Scope 3 emissions (sum of categories above) 4,991,221" | figure not printed | Page 3 prints 4,991,221 tCO2e and 94,243 tCO2e (market Scope 2 0); 98.1% is 4,991,221 / 5,085,464 = 98.147%, not printed. The table note at line 30 marks shares arithmetic (D). No locator change. |
| `corpus/reference/company-data-cards.md:66` | Target row: 2025 total Scopes 1–3 −50% (excludes Category 11 indirect use-phase); Scope 3 4.991 MtCO2e; data-table footnote | p. 3, data-table footnote | p. 3 (PDF p. 3), footnote 4 | "Net-zero emissions goal excludes Scope 3 Category 11 — Indirect Use-Phase." | ok | Page 3 prints 50% goal progress and footnote 4; 4.991 Mt is 4,991,221 tCO2e. The 55% and 90% targets are in TMOBILE-CRR-2025 p. 40, cited separately on the same row; p. 3 prints net zero by 2040, not 55% or 90%. |
| `corpus/reference/company-data-cards.md:70` | T-Mobile target: net zero by 2040, 55% reduction by 2030 across Scopes 1–3; 50% progress excludes Category 11 indirect use-phase | p. 3, data-table footnote | p. 3 (PDF p. 3) for 50% progress and footnote 4; no 55% target on any page | "Net-zero emissions goal excludes Scope 3 Category 11 — Indirect Use-Phase." | figure not printed | Page 3 prints net zero by 2040, 50% progress and footnote 4, but no 55% by 2030 (or 90%) anywhere in the 5-page PDF. The 55% target is in TMOBILE-CRR-2025 p. 40, cited at line 66, not in this citation; open proposal adds that citation or drops the 55% detail. |
| `corpus/reference/company-data-cards.md:248` | 2023 row: Scope 3 5,747,794; Scope 1+2 market 289,364; Scope 2 location n.v.; total market 6,037,157; share 95.21% | p. 3 | p. 3 (PDF p. 3) prints 3,031,681 location-based Scope 2, not n.v. | "Location-based Scope 2 emissions 2,618,452 2,808,693 3,031,681" | passage not found | Page 3 prints 2023 location-based Scope 2 3,031,681 tCO2e, so the `n.v.` cell is contradicted; 289,364 is 75,878 + 213,486 and 95.21% is 5,747,794 / 6,037,157, both arithmetic (D). Open proposal replaces `n.v.` with 3,031,681 and updates line 256. |
| `corpus/reference/company-data-cards.md:249` | 2024 row: Scope 3 5,073,675; Scope 1+2 market 251,298; Scope 2 location n.v.; total market 5,324,973; share 95.28% | p. 3 | p. 3 (PDF p. 3) prints 2,808,693 location-based Scope 2, not n.v. | "Location-based Scope 2 emissions 2,618,452 2,808,693 3,031,681" | passage not found | Page 3 prints 2024 location-based Scope 2 2,808,693 tCO2e, so the `n.v.` cell is contradicted; 251,298 is 75,935 + 175,363 and 95.28% is 5,073,675 / 5,324,973, both arithmetic (D). Open proposal replaces `n.v.` with 2,808,693 and updates line 256. |
| `corpus/reference/company-data-cards.md:250` | 2025 row: Scope 3 4,991,221; Scope 1+2 market 94,243; Scope 2 location 2,618,452; total market 5,085,464; share 98.15% | p. 3 | p. 3 (PDF p. 3) | "Location-based Scope 2 emissions 2,618,452" | figure not printed | All components are printed on p. 3; 98.15% is 4,991,221 / 5,085,464 = 98.147%, not printed. The table note at line 30 marks shares arithmetic (D). No locator change. |
| `corpus/reference/company-data-cards.md:252` | Perimeter: all years recast for 2025 acquisitions (Ka'ena, Vistar Media, Blis, UScellular wireless) and 2025 joint ventures (Lumos, Metronet); Scope 3 categories 1-7, 9, 11, 12, 15; 8, 10, 13, 14 not reported | p. 3 | p. 3 (PDF p. 3), footnote 2 and table | "Emissions data for prior years (2020-2025) has been recast" | ok | Footnote 2 names the four acquisitions and Lumos/Metronet; the table lists categories 1-7, 9, 11, 12 and 15 and no categories 8, 10, 13 or 14. No locator change. |
| `corpus/reference/company-data-cards.md:254` | Method: GHG Protocol; Scope 2 market and location; Category 11 direct and indirect; each Scope 3 category separately; all years recast to 2025 boundary | p. 3 | p. 3 (PDF p. 3), footnote 2 and table | "recast was made in accordance with the GHG Protocol Corporate Accounting and Reporting Standard" | ok | Footnote 2 prints the standard and recast; the table prints market and location Scope 2 and Category 11 direct and indirect separately. No locator change. |
| `corpus/reference/company-data-cards.md:256` (first citation) | The three-year environmental table is on p. 3 | p. 3 | p. 3 (PDF p. 3) | "Emissions (MT CO₂e)" | ok | Page 3 is the environmental table with 2025, 2024 and 2023 columns (also 2022 and 2020). No locator change. |
| `corpus/reference/company-data-cards.md:256` (second citation) | Recast note and renewable-procurement note are on the same page; 2023 and 2024 cells are n.v.; 2023 total 6,037,157 is one tonne below components | p. 3 | p. 3 for recast note and 2023 total; p. 4 footnote 7 for renewable-procurement note; p. 3 prints 2023/2024 location values | "For 2024 and prior years, renewable electricity procurement applied only to T-Mobile standalone operations" | page wrong | Page 4 footnote 7 prints the renewable-procurement note; p. 3 prints 3,031,681 and 2,808,693 for 2023/2024 location-based Scope 2, so the n.v. sentence is contradicted. Locator corrected to `pp. 3-4`; the text still says "same page" and n.v., so an open proposal rewrites it. |
| `corpus/reference/company-data-cards.md:260` | Market-based Scope 2 zero in 2025 because renewable procurement extended to all consolidated subsidiaries; location-based 2,618,452; 2024/2023 market figures include acquired businesses not covered | p. 3 | p. 3 for table values; p. 4 footnote 7 for procurement explanation | "this commitment was expanded to include all consolidated subsidiaries" | page wrong | Page 4 footnote 7 prints the procurement explanation and the acquired-business sentence; p. 3 prints 0 market-based, 2,618,452 location-based and the 2024/2023 market values. Locator corrected to `pp. 3-4`; 98.1% is arithmetic on p. 3 values (4,991,221 / 5,085,464), not printed. |

## Register locators checked the same way

`corpus/reference/verification.md` names `TMOBILE-2025` in two rows:

- Line 90, "T-Mobile US target boundary": the row cites `TMOBILE-2025, p. 3, data-table footnote` for the statement that the reported 50% reduction in total Scopes 1–3 excludes Category 11 indirect use-phase emissions. Page 3 prints 50% goal progress and footnote 4, "Net-zero emissions goal excludes Scope 3 Category 11 — Indirect Use-Phase." The row is `ok`; no register row was edited.
- Line 297, "T-Mobile US data tables": the row is a bibliographic note that the publisher's PDF returns HTTP 403 to automated clients and that the table was read from the publisher's PDF text. It carries no page locator; page 3 prints the environmental table. The row is `ok`; no register row was edited.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 4 |
| `page wrong` | 2 |
| `section wrong` | 0 |
| `figure not printed` | 3 |
| `passage not found` | 2 |
| **Total** | **11** |

Citations corrected in this turn: **2**.

- `corpus/reference/company-data-cards.md:256` (second citation): `[TMOBILE-2025, p. 3]` becomes `[TMOBILE-2025, pp. 3-4]` (`page wrong`; the renewable-procurement note is footnote 7 on p. 4, while the recast note and table are on p. 3).
- `corpus/reference/company-data-cards.md:260`: `[TMOBILE-2025, p. 3]` becomes `[TMOBILE-2025, pp. 3-4]` (`page wrong`; p. 4 footnote 7 prints the renewable-procurement explanation, while p. 3 prints the values).

Rows left untouched: the 4 `ok` rows keep their locators; the 3 `figure not printed` rows keep their locators; the 2 `passage not found` rows keep their locators and are listed below as open proposals. The second citation on line 256 has its locator corrected, but its text still needs the rewrite below.

Open proposals (text before and after; no existing proposal text was changed in this turn):

1. `corpus/reference/company-data-cards.md:70`, new open proposal:
   Before: `T-Mobile's target is net zero by 2040 with a 55% reduction by 2030 across Scopes 1–3, and its reported 50% progress excludes Category 11 indirect use-phase emissions, as its data-table footnote states [TMOBILE-2025, p. 3, data-table footnote];`
   After: `T-Mobile's target is net zero by 2040 with a 55% reduction by 2030 across Scopes 1–3 [TMOBILE-CRR-2025, p. 40], and its reported 50% progress excludes Category 11 indirect use-phase emissions, as its data-table footnote states [TMOBILE-2025, p. 3, data-table footnote];`
2. `corpus/reference/company-data-cards.md:248`, new open proposal:
   Before: `| 2023 | 5,747,794 | 289,364 | n.v. | 6,037,157 | 95.21% | [TMOBILE-2025, p. 3] |`
   After: `| 2023 | 5,747,794 | 289,364 | 3,031,681 | 6,037,157 | 95.21% | [TMOBILE-2025, p. 3] |`
3. `corpus/reference/company-data-cards.md:249`, new open proposal:
   Before: `| 2024 | 5,073,675 | 251,298 | n.v. | 5,324,973 | 95.28% | [TMOBILE-2025, p. 3] |`
   After: `| 2024 | 5,073,675 | 251,298 | 2,808,693 | 5,324,973 | 95.28% | [TMOBILE-2025, p. 3] |`
4. `corpus/reference/company-data-cards.md:256`, new open proposal:
   Before: `the recast note and the renewable-procurement note are on the same page.` `The 2023 and 2024 cells are n.v. because the publisher's PDF returned HTTP 403 to automated retrieval in this pass, so no value could be read for those years; they are not inferred from the 2025 figure or from any other company's disclosure.` `[TMOBILE-2025, p. 3]`
   After: `the recast note is on p. 3 and the renewable-procurement note is footnote 7 on p. 4.` `The 2023 and 2024 location-based Scope 2 values, 3,031,681 and 2,808,693 tCO2e, are printed on p. 3; they are not inferred from the 2025 figure or from any other company's disclosure.` `[TMOBILE-2025, pp. 3-4]`

Files touched: `docs/reports/tmobile-2025-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `corpus/reference/company-data-cards.md` (lines 256 and 260, locators only), and the regenerated exports and control pages: `dist/corpus.jsonl`, `dist/corpus.md`, `dist/manifest.json`, `dist/routing.json`, `dist/tables.json`, `dist/tables.sha256`, `docs/dist/v0.6/corpus.jsonl`, `docs/dist/v0.6/corpus.md`, `docs/dist/v0.6/manifest.json`, `docs/dist/v0.6/routing.json`, `docs/dist/v0.6/tables.json`, `docs/dist/v0.6/tables.sha256`, `docs/dist/v0.6/checksums.sha256` and `docs/llms-full.txt`. The claim-check queue has no record keyed `TMOBILE-2025` and no queue file changed.
