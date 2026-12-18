# PCAF Global GHG Accounting and Reporting Standard, Part A: Financed Emissions citation audit

Date: 2026-12-17.

Base `main` SHA: `c44b6d54594d87455bcc40165899a561fba603dc`.

Source: the 5 bracketed citations to `PCAF` in `corpus/` at the base SHA; the held file `.verify/sources/pcaf.pdf` (209 pages, SHA-256 `7c2b6b9725df9723e2837a42faf96cb5af8d821a7936b401d6ca58fbcc394a2c`); the extracted text `.verify/text/pcaf.txt`.

## Method

Edition. The held file is the PCAF Global GHG Accounting and Reporting Standard, Part A: Financed Emissions, third edition, December 2025, 209 pages, SHA-256 `7c2b6b9725df9723e2837a42faf96cb5af8d821a7936b401d6ca58fbcc394a2c`. The source card (`sources/pcaf/pcaf-2025.md`) describes the same file.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The held copy prints the page number in the running header on its numbered pages (PDF p. 41 prints `41`, PDF p. 67 prints `67`). In this copy the printed page equals the PDF page (printed p. n = PDF p. n).

Sections. The held copy names its chapters and sections (for example "Attribution of emissions", "5.1 Listed equity and corporate bonds", "5.3 Project finance"). The corpus cites chapter numbers and section titles. The table below records the reference the corpus writes and the section and printed page where the passage is.

The table has one row for each bracketed citation to `PCAF` in `corpus/`: 5 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the chapter, section or page the corpus writes. "Reference where the passage is" is the section and printed page in the held copy. "Source text" is copied from the printed page, up to 20 words, in double quotes. Outcome: `ok` = the cited reference prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/02-scope3-categories.md:80` | Category 15 follows the money. Equity and debt in joint ventures and funds belong there, not in Category 1. | Part A, "Attribution of emissions", p. 41 | not printed anywhere in the standard | (no passage) | passage not found | The standard prints no such claim: "joint ventures" appears only in the Scope 1/2 consolidation context, not in Category 15. The sentence is editorial. New open proposal 1. |
| `corpus/reference/glossary.md:25` | Attribution factor: the share of a borrower's or investee's emissions assigned to the financier, usually the ratio of the amount invested to the enterprise value or total project cost | Part A, ch. 5 | ch. 5, "Attribution of emissions", printed p. 41 | "the financial institution accounts for a portion of the annual emissions of the financed company determined by the ratio between the institution's outstanding amount (numerator) and the value of the financed company (denominator). This ratio is called the attribution factor." | ok | The chapter prints the attribution factor definition. |
| `corpus/reference/glossary.md:55` | Financed emissions: emissions associated with loans and investments, reported in Scope 3 Category 15 | Part A, ch. 5 | ch. 5, printed pp. 40-41 and 446-458 | "scope 3 category 15 (investments)" | ok | The standard prints the Category 15 (investments) scope throughout. |
| `corpus/11-cat15-investments.md:56` | For listed equity, the outstanding amount is the market value of the shares held; for corporate bonds, the book value of the debt | Part A, "Attribution of emissions", p. 41 | "Attribution of emissions", printed p. 41 | "the value of outstanding listed equity is defined based on its market value (i.e., market price times number of shares), and the value of outstanding corporate bonds is defined based on the book value of the debt that the borrower owes to the lender." | ok | p. 41 prints both clauses verbatim. |
| `corpus/20-calculation-recipes.md:176` | For project finance, use outstanding project debt or equity divided by total project cost | Part A, "Attribution of emissions", p. 41 | "Attribution of emissions", printed p. 67 (section 5.3 Project finance) | "This portion is determined by the attribution factor, which is the ratio between the institution's outstanding amount (numerator) and the total equity and debt of the financed project (denominator)." | page wrong | p. 41 (section 5.1) prints the listed-equity and corporate-bond attribution; the project-finance attribution is on p. 67 (section 5.3). The cited page is corrected to p. 67. Note: the standard's denominator is "total equity and debt of the financed project", not "total project cost"; the wording differs. |

## Register locators checked the same way

`corpus/reference/verification.md` names `PCAF` with locators in correction rows. None of those rows was edited in this turn.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 3 |
| `page wrong` | 1 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 1 |
| **Total** | **5** |

References corrected in this turn: **1**.

- `corpus/20-calculation-recipes.md:176`: `[PCAF, Part A, "Attribution of emissions", p. 41]` becomes `[PCAF, Part A, "Attribution of emissions", p. 67]` (`page wrong`; p. 41 (section 5.1) prints the listed-equity and corporate-bond attribution; the project-finance attribution is on p. 67 (section 5.3)).

Rows left untouched: the 3 `ok` rows keep their locators; the 1 `passage not found` row keeps its locator (the standard prints no passage for it).

## Open proposals (text before and after; no existing proposal text was changed in this turn)

1. `corpus/02-scope3-categories.md:80`, new open proposal (remove the unsupported claim; the standard prints no such passage):
   Before: `- **Category 15 follows the money.** Equity and debt in joint ventures and funds belong there, not in Category 1. [PCAF, Part A, "Attribution of emissions", p. 41]`
   After: (remove the sentence; no source in the held corpus prints the claim)

Files touched: `docs/reports/pcaf-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `corpus/20-calculation-recipes.md` (line 176, locator only). The claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged.
