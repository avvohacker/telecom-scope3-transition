# ITU-L1420 citation audit

Date: 2026-12-18.

Base `main` SHA: `a4d9849e5026f99ea345d77e11392c2ec80d043b`.

Source: the 2 bracketed citations to `ITU-L1420` in `corpus/` at the base SHA; the held file `.verify/sources/itu-l1420.pdf` (283,088 bytes, SHA-256 `93f46f8372b79dd9d7ab6d9d8fb8980b02bfa730ce9bd5943741f639e83ae9a1`); the extracted text `.verify/text/itu-l1420.txt` (1,723 lines); the bibliography entry `ITU-L1420` (`corpus/reference/bibliography.md`). The held file is ITU-T Recommendation L.1420 (02/2012), *Methodology for energy consumption and greenhouse gas emissions impact assessment of information and communication technologies in organizations*, 34 pages, approved 6 February 2012. No source card exists for this key.

## Method

Edition. The held PDF is the 02/2012 edition, 34 pages, SHA-256 `93f46f83…e9a1`; the bibliography entry describes the same file (current edition; the 2021 dating was corrected to 02/2012). The PDF has no bookmark outline; the table of contents is printed on PDF page 5.

Page rule. The extracted text marks each PDF page as `===== PAGE n =====`. The PDF carries a printed page number in the footer: PDF page 7 prints `1` (Scope), PDF page 13 prints `7` (clause 8 heading). Thus for the numbered body **printed page = PDF page − 6**; the front matter (PDF pages 1-6) carries roman numerals (i, ii, iii, iv) and is not cited. All 34 pages were checked. This audit uses the printed page. The two citations cite sections (`§8`, `§7.2`) without page numbers; the report records the printed page on which each section begins.

Sections. The recommendation has two parts: clause 7 (*Evaluation of energy consumption and GHG impact of ICT activities in non-ICT organizations*), with 7.1 (use of ITU-T L.1410), 7.2 (aggregation of impacts from ICT goods, networks and services at an organizational level), 7.3 (organizational boundaries), 7.4 (operational boundaries); and clause 8 (*Evaluation of energy consumption and GHG impact of ICT organizations*), with 8.1 (general, scope 1/2/3 under ISO 14064-1), 8.2 (inventory design), 8.3 (quantification), 8.4 (annual assessment), 8.5 (base-year), 8.6 (uncertainty), 8.7 (quality management), 8.8 (reporting). No cited fragment relies on a figure; both passages are running text.

Claim-check record. The claim-check queue contains 4 records keyed `ITU-L1420` (orders 100 and 101 area); they are records and were not edited. The signature sheet contains no row for `ITU-L1420`. The proposal sheet carries 1 row (proposal 91, `awaiting approval`) that mentions `ITU-L1420` at `corpus/19-measurement-workflow.md:100`; no proposal text was changed. The bibliography and the source card (none) were checked and left unchanged. `corpus/reference/verification.md` contains no register row naming `ITU-L1420` (only two notes on dating and citation).

The table has one row for each bracketed citation to `ITU-L1420` in `corpus/`: 2 rows. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section the corpus writes at the base SHA. "Reference where the passage is" is the section and printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/19-measurement-workflow.md:83` | ITU-T L.1420 provides an organizational ICT methodology that supplements ISO 14064-1 and the GHG Protocol; it covers Scope 1, Scope 2 and, where assessed, Scope 3, and specifies base-year, recalculation and reporting requirements. | §8 | §8, printed p. 7 (PDF p. 13) | printed p. 7 (PDF p. 13), §8.1: "This GHG impact assessment shall follow [ISO 14064-1] for GHG emissions, and shall include scope 1 GHG emissions, scope 2 GHG emissions and should also include scope 3 GHG emissions."; §8.5 (base-year), §8.4 (annual assessment), §8.8 (reporting) print the remaining requirements. | ok | The cited section prints the scope coverage and the base-year, recalculation and reporting requirements. |
| `corpus/19-measurement-workflow.md:100` | L.1420 aggregates LCA results at organisational level, so per-network results can be summed under the organisational boundary and period instead of being re-estimated at each site. | §8 | §7.2, printed p. 5 (PDF p. 11) | printed p. 5 (PDF p. 11), §7.2: "When the selected product systems have been assessed as described above, the result needs to be aggregated to an organizational level." | section wrong | The aggregation of life-cycle assessment results at organizational level is printed in §7.2 (clause 7, *non-ICT organizations*), not in §8 (clause 8, *ICT organizations*). The locator was corrected from `§8` to `§7.2`. |

## Register locators checked the same way

`corpus/reference/verification.md` contains no register row naming `ITU-L1420`, so no register locator was checked (only two notes on dating and citation, lines 94-95).

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 1 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **2** |

References corrected in this turn: **1**. The bracketed citation at `corpus/19-measurement-workflow.md:100` was corrected from `[ITU-L1420, §8]` to `[ITU-L1420, §7.2]`, because the aggregation of life-cycle assessment results at organizational level is printed in §7.2 (printed p. 5, PDF p. 11), not in §8 (printed p. 7, PDF p. 13). The citation at line 83 keeps its locator. The corpus was edited and its exports were regenerated. The claim-check queue, the proposal sheet (proposal 91, `awaiting approval`), the signature sheet, the bibliography and the source card (none) were checked and left unchanged.

## Open proposals

None opened. Line 83 is supported by §8 (printed p. 7). Line 100 is supported by §7.2 (printed p. 5) after the locator correction. The existing proposal 91 in `docs/reports/proposal-sheet.md` (`awaiting approval`) mentions `ITU-L1420` at `corpus/19-measurement-workflow.md:100` and was not edited.

Files touched: `docs/reports/itu-l1420-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `corpus/19-measurement-workflow.md` (line 100), and the regenerated exports `dist/corpus.jsonl`, `dist/corpus.md`, `dist/manifest.json`, `dist/routing.json`, `docs/dist/v0.6/corpus.jsonl`, `docs/dist/v0.6/corpus.md`, `docs/dist/v0.6/manifest.json`, `docs/dist/v0.6/routing.json`, `docs/dist/v0.6/checksums.sha256` and `docs/llms-full.txt`.
