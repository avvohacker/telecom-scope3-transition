# BT-CRP-2025 citation audit

Date: 2026-12-18.

Base `main` SHA: `dee196e4ade68fea9718def41dc8e3fbf5118942`.

Source: the 1 bracketed citation to `BT-CRP-2025` in `corpus/` at the base SHA; the held file `.verify/ten2/bt-crp-2025.pdf` (12 pages, SHA-256 `e3d744e7aea0e8dd37368d13b24ec496e28d60b8bba16bac1ee344e23e50ae58`); the source card `sources/bt/bt-crp-2025.md`; the bibliography entry `BT-CRP-2025`.

## Method

Edition. The held file is titled "A better BT for all of us — A trusted leader in digital inclusion and sustainability", 12 pages, based on data for the year ended 31 March 2025, SHA-256 `e3d744e7aea0e8dd37368d13b24ec496e28d60b8bba16bac1ee344e23e50ae58`. The source card calls it "BT Group plc Corporate Responsibility Report 2025". The bibliography entry calls it "Carbon Reduction Plan 2025" with the category table on pp. 7-8, but the held document is the 12-page Corporate Responsibility Report, not the Carbon Reduction Plan; it is a narrative summary that points to the Annual Report (pp. 28-34) and the ESG Addendum for the emissions inventory. This audit uses the held file.

Page rule. The held copy prints its page number in the footer on every page (`1` to `12`). Printed page equals PDF page (PDF p. n prints `n`).

The table has one row for the single bracketed citation to `BT-CRP-2025` in `corpus/`. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes. "Reference where the passage is" is the page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited locator prints the fragment; `page wrong` = another page prints it; `section wrong` = another section, box or table prints it; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:184` | Absolute values: Category 1 = 1,862,225 tCO2e, Category 2 = 225,138 tCO2e, Category 1+2 = 2,087,363 tCO2e (presented in place of the 65.3% / 7.9% / 73.2% shares) | `pp. 7-8` | not printed anywhere in the held copy | "Accelerating progress towards net zero" (printed p. 7) / "Building towards a circular BT Group" (printed p. 8) | passage not found | The held file prints no Scope 3 category table and no "Category 1"/"Category 2"/"tCO2e" token on any of its 12 pages. Printed p. 7 carries the net zero dates and the SBTi approval of the targets; printed p. 8 carries circularity figures (3.1 million devices collected, 140,000 trade-ins, 57,000 repairs). The corpus already flags the category values as "not verified in this pass" and marks the category "not verifiable: the publisher serves the 2026 edition". The category table belongs to the Carbon Reduction Plan 2025, which the publisher now serves only as the 2026 edition; the held document is the Corporate Responsibility Report, which points to the Annual Report (pp. 28-34) and the ESG Addendum for the emissions inventory. No locator is corrected because the cited pages exist in the held copy but do not carry the passage. |

## Register locators checked the same way

`corpus/reference/verification.md` names `BT-CRP-2025` in 1 row (line 88, "BT category shares"). That row cites `BT-CRP-2025, pp. 7-8 (not verified in this pass)` for the absolute values 1,862,225 / 225,138 / 2,087,363 tCO2e. Outcome: `passage not found` (same as above; the held copy prints no category table). The row is left unchanged per the instruction not to edit the verification register.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 0 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 1 |
| **Total** | **1** |

References corrected in this turn: **0** (the single `passage not found` row keeps its locator because the held copy prints no passage for it).

## Open proposals (text before and after; no existing proposal text was changed in this turn)

1. `corpus/reference/company-data-cards.md:184`, new open proposal (the held copy prints none of the category values, and the category table is not in the Corporate Responsibility Report):
   Before: `` `[BT-CRP-2025, pp. 7-8, not verified in this pass]` ``
   After: `` `` `` (drop the `BT-CRP-2025` citation from the absolute-values sentence, which already stands on the recorded values; keep the "Category not verifiable" note)

Files touched: `docs/reports/bt-crp-2025-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). The corpus, the verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged. The corpus exports were not regenerated (no locator changed).
