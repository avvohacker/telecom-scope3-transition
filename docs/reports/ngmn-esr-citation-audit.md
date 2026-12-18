# NGMN-ESR citation audit

Date: 2026-12-18.

Base `main` SHA: `b7329342ffb701945438a1c1740f8e12af4ba85d`.

Source: the 3 bracketed citations to `NGMN-ESR` in `corpus/` at the base SHA; the held file `.verify/sources/ngmn.pdf` (29 pages, SHA-256 `acccba65fc21e87b6d334400c80abfce227cb89a51c2285137fb8014fa026487`); the extracted text `.verify/text/ngmn.txt`; the source card `sources/ngmn/ngmn-esr.md`; the bibliography entry `NGMN-ESR`.

## Method

Edition. The held file is NGMN Alliance, *Environmental Sustainability and Reporting*, version 1.0, 20 May 2025, 29 pages, SHA-256 `acccba65fc21e87b6d334400c80abfce227cb89a51c2285137fb8014fa026487`. The source card and bibliography entry describe the same file.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The held copy prints the page number in the footer on its numbered pages (for example PDF p. 15 prints `15`). In this copy the printed page equals the PDF page (printed p. n = PDF p. n). The cover (PDF p. 1) prints no number. This was verified page by page on the cited page 15 and on the surrounding pages.

Sections. The held copy names its sections in headings: `01 INTRODUCTION`, `02 ENVIRONMENTAL SUSTAINABILITY AND REPORTING CHALLENGES` with subsections `2.1` (industry-wide), `2.2` (MNO challenges, printed p. 11), `2.2.1`-`2.2.4`, `2.3` (network equipment manufacturer challenges, starting on printed p. 15), and `03`-`09`. The corpus cites `§2.2`. The table below records the section name the corpus writes and the section and printed page where the passage is.

The table has one row for each bracketed citation to `NGMN-ESR` in `corpus/`: 3 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section and page the corpus writes. "Reference where the passage is" is the section and printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/01-scopes-boundaries-consolidation.md:65` | Contracts should state who measures and reports the energy (combined citation with `ITU-SUP57, Category 8`) | `§2.2, p. 15` | `§2.2` (printed p. 15; the passage sits in `§2.2.4`) | p. 15: "For more ease, the split can be mentioned on the legally binding contract between the lessor and the tenant." / "In this case, such split emissions should not be counted in scopes 1 and 2 for the tower company, but in scope 3.8 'upstream leased assets' for the operator." | passage not found | The cited page and section print the contract-split idea and the Category 8 assignment, but print no "who measures, who reports the energy" wording; that wording is editorial. The claim-check queue records this citation as unsupported (order 17). New open proposal 1: drop the `NGMN-ESR` citation, keep `ITU-SUP57, Category 8`. |
| `corpus/08-other-upstream.md:112` | State in the lease who measures, who reports and how the share is calculated. Without it, emissions can disappear between lessor and lessee. | `§2.2, p. 15` | `§2.2` (printed p. 15; the passage sits in `§2.2.4`) | p. 15: "For emissions not related to operator's own supplied equipment on leased sites and shared among lessees, the split should be made in accordance with the relative use by the different lessees or tenants." / "For more ease, the split can be mentioned on the legally binding contract between the lessor and the tenant." | passage not found | The cited page and section print the split rule and the contract mention, but print no "who measures, who reports, how the share is calculated" wording and no "disappear" wording; both are editorial. The claim-check queue records the "disappear" sentence as overstated (order 51). New open proposal 2: drop the `NGMN-ESR` citation. |
| `corpus/09-downstream-non-use.md:79` | Write the reporting responsibility into the lease. | `§2.2, p. 15` | `§2.2` (printed p. 15; the passage sits in `§2.2.4`) | p. 15: "For more ease, the split can be mentioned on the legally binding contract between the lessor and the tenant." / "In this case, such split emissions should not be counted in scopes 1 and 2 for the tower company, but in scope 3.8 'upstream leased assets' for the operator." | ok | The cited page and section print the contract mention and the Category 8 assignment, which is the reporting responsibility the sentence asks to write into the lease. The claim-check queue records this citation as supported (order 56). |

## Register locators checked the same way

`corpus/reference/verification.md` names `NGMN-ESR` in 0 bracketed locator rows (the only mention is a prose note on line 54 about a removed cooling share, which carries no locator and no register row). No register locator to check.

The claim-check queue (orders 17, 51 and 56), the proposal sheet, the signature sheet, the bibliography and the source card were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 2 |
| **Total** | **3** |

References corrected in this turn: **0**. The cited page (printed p. 15 = PDF p. 15) and section (`§2.2`, which contains the passage through `§2.2.4`) are already correct; no locator was wrong.

## Open proposals

1. `corpus/01-scopes-boundaries-consolidation.md:65`, new open proposal (the held copy prints no "who measures, who reports the energy" wording): before: `... Contracts should state who measures and reports the energy. [ITU-SUP57, Category 8] [NGMN-ESR, §2.2, p. 15]`; after: `... Contracts should state who measures and reports the energy. [ITU-SUP57, Category 8]` (drop the `NGMN-ESR` citation). The `ITU-SUP57` citation is unaffected and is not in this audit's scope.

2. `corpus/08-other-upstream.md:112`, new open proposal (the held copy prints no "who measures, who reports, how the share is calculated" or "emissions can disappear" wording): before: `State in the lease who measures, who reports and how the share is calculated. Without it, emissions can disappear between lessor and lessee. [NGMN-ESR, §2.2, p. 15]`; after: `State in the lease who measures, who reports and how the share is calculated. Without it, emissions can disappear between lessor and lessee.` (drop the `NGMN-ESR` citation).

The claim-check queue, the proposal sheet, the signature sheet, the bibliography, the source card and the verification register were checked and left unchanged. The corpus was not edited in this turn and its exports were not regenerated (no locator changed).

Files touched: `docs/reports/ngmn-esr-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added).
", "instructions": "Citation audit report for NGMN-ESR: 3 bracketed citations, 1 ok, 2 passage not found, 0 locators corrected, 2 new open proposals."}