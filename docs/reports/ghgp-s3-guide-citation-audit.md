# GHG Protocol Technical Guidance for Calculating Scope 3 Emissions citation audit

Date: 2026-12-17.

Base `main` SHA: `7cbb98a84c25b66acff6ea9f296c2ee0fee4643d`.

Source: the 6 bracketed citations to `GHGP-S3-GUIDE` in `corpus/` at the base SHA; the held file `.verify/sources/ghgp-s3-guide.pdf` (182 pages, SHA-256 `d231248e0d64a9b500164ca45bba1509020e54de813a9fb97439d5ee02265432`); the extracted text `.verify/text/ghgp-s3-guide.pdf` (text file `.verify/text/ghgp-s3-guide.txt`).

## Method

Edition. The held file is the 2013 Technical Guidance for Calculating Scope 3 Emissions, the supplement to the Corporate Value Chain (Scope 3) Accounting and Reporting Standard, 182 pages, SHA-256 `d231248e0d64a9b500164ca45bba1509020e54de813a9fb97439d5ee02265432`. The source card (`sources/ghgp/ghgp-scope3-calculation-guidance-2013.md`) describes the same file.

Page rule. The extracted text marks each PDF page as `===== PAGE n =====`. The held copy prints the page number in square brackets in the running header or footer on its numbered pages (PDF p. 11 prints `[11]`, PDF p. 22 prints `[22]`). In this copy the printed page equals the PDF page (printed p. n = PDF p. n). The cover and unnumbered opening pages print no number.

Sections. The held copy names its sections and methods in quotes (for example "Data quality", "Spend-based method", "Supplier-specific method", "Selecting calculation methods", "Box [1.1]"). The corpus cites these section names. The table below records the section name the corpus writes and the section and printed page where the passage is.

The table has one row for each bracketed citation to `GHGP-S3-GUIDE` in `corpus/`: 6 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section name the corpus writes. "Reference where the passage is" is the section, box or page in the held copy. "Source text" is copied from the printed page, up to 20 words, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/24-data-centres-ai-demand.md:59` | Where a PCF is unavailable, use an average-data factor or a spend-based estimate and label it as such | "Data quality" | not printed anywhere in the guide; nearest related passage, Category 4, printed p. 70 | "Companies should use the average-data method where supply-chain specific data is unavailable." | passage not found | The guide prints the average-data method for unavailable data (p. 70, Category 4) but prints no "spend-based estimate" advice and no "label it as such" anywhere. The sentence is editorial. New open proposal 1. |
| `corpus/03-data-quality-uncertainty.md:51` | More specific data is not automatically more accurate; a supplier-specific footprint with a truncated boundary can be worse than a well-matched industry average | "Data quality" | Box [1.1], printed p. 22 | "Even though the supplier-specific and hybrid methods are more specific... they may not produce results that are a more accurate reflection..." | section wrong | The cited "Data quality" bullet on p. 11 names data quality as a selection criterion but prints no such passage. Box [1.1], "The difference between data specificity and data accuracy", printed p. 22, prints it. Locator corrected to `"Box [1.1]"`. |
| `corpus/reference/glossary.md:89` | Spend-based method: a Category 1 or 2 calculation method that multiplies expenditure by an emission factor per unit of currency, typically derived from environmentally extended input-output (EEIO) models | "Spend-based method" | "Spend-based method", printed p. 33 (Category 1) and pp. 65, 86 | "companies should apply the average spend-based method by collecting data on the economic value of purchased goods and services and multiplying them by the relevant EEIO emission factors." | ok | The section heading exists and prints the spend-based method with EEIO emission factors. |
| `corpus/reference/glossary.md:91` | Supplier-specific method: a calculation method that uses data provided by the supplier of a good or service, such as a verified product carbon footprint or supplier-level emissions allocated to the purchased quantity | "Supplier-specific method" | "Supplier-specific method", printed p. 24 (Category 1) and pp. 42, 45, 48, 74, 165, 166, 170 | "Supplier-specific product-level data is the most accurate because it relates to the specific good or service purchased by the reporting company..." | ok | The section heading exists and prints the supplier-specific method. |
| `corpus/04-emission-factors.md:38` | More specific methods generally produce higher-quality data but cost more to apply | "Selecting calculation methods" | "Selecting calculation methods", printed p. 11 | "more specific methods yield higher quality scope 3 emissions data whereas less specific methods yield lower quality scope 3 emissions data. However, the more specific methods are often more time and labor intensive." | ok | The section heading exists and prints the specificity-versus-effort trade-off. |
| `corpus/05-cat1-purchased-goods-services.md:80` | Spend-based methods are quick and complete but insensitive to supplier choice and efficiency. Use them for screening and for small, heterogeneous spend. | "Spend-based method" | not printed anywhere in the guide | "If the supplier-specific method, hybrid method, and average-data method are not feasible (e.g., due to data limitations), companies should apply the average spend-based method by collecting data on the economic value of purchased goods and services and multiplying them by the relevant EEIO emission factors." | passage not found | The guide prints the spend-based method (p. 33) and its EEIO-factor calculation, but prints no "quick and complete", "insensitive to supplier choice and efficiency" or "screening and small, heterogeneous spend" wording. The sentence is editorial. New open proposal 2. |

## Register locators checked the same way

`corpus/reference/verification.md` names `GHGP-S3-GUIDE` with locators in several correction rows (rows 152, 172, 173, 174 and others that cite the guide). None of those rows was edited in this turn; they use section names and pages that the held copy supports, and the guide's "Spend-based method", "Supplier-specific method" and "Selecting calculation methods" sections print the cited passages.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 3 |
| `page wrong` | 0 |
| `section wrong` | 1 |
| `figure not printed` | 0 |
| `passage not found` | 2 |
| **Total** | **6** |

References corrected in this turn: **1**.

- `corpus/03-data-quality-uncertainty.md:51`: `[GHGP-S3-GUIDE, "Data quality"]` becomes `[GHGP-S3-GUIDE, "Box [1.1]"]` (`section wrong`; the "Data quality" bullet on p. 11 names data quality as a selection criterion but prints no specificity-versus-accuracy passage; Box [1.1], "The difference between data specificity and data accuracy", printed p. 22, prints it).

Rows left untouched: the 3 `ok` rows keep their locators; the 2 `passage not found` rows keep their locators (the guide prints no passage for them).

## Open proposals (text before and after; no existing proposal text was changed in this turn)

1. `corpus/24-data-centres-ai-demand.md:59`, new open proposal (remove the unsupported advice; the guide prints no such passage):
   Before: `AI accelerators are the hard case. Their embodied emissions can be material per unit, their refresh cycles can be short, and supplier PCFs vary in boundary and format across vendors. Ask for a cradle-to-gate PCF per unit with the declared lifetime, utilisation assumption and boundary. Where a PCF is unavailable, use an average-data factor or a spend-based estimate and label it as such. [GHGP-S3-GUIDE, "Data quality"]`
   After: `AI accelerators are the hard case. Their embodied emissions can be material per unit, their refresh cycles can be short, and supplier PCFs vary in boundary and format across vendors. Ask for a cradle-to-gate PCF per unit with the declared lifetime, utilisation assumption and boundary. Where a PCF is unavailable, use the average-data method; where only spend data exists, use the spend-based method with EEIO factors. [GHGP-S3-GUIDE, "Spend-based method"]`

2. `corpus/05-cat1-purchased-goods-services.md:80`, new open proposal (remove the editorial wording; the guide prints no such passage):
   Before: `Spend-based methods are quick and complete but insensitive to supplier choice and efficiency. Use them for screening and for small, heterogeneous spend. [GHGP-S3-GUIDE, "Spend-based method"]`
   After: `Spend-based methods use EEIO emission factors and apply where supplier-specific, hybrid and average-data methods are not feasible. [GHGP-S3-GUIDE, "Spend-based method"]`

Files touched: `docs/reports/ghgp-s3-guide-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `corpus/03-data-quality-uncertainty.md` (line 51, locator only). The claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged. The corpus exports were not regenerated (they were already stale at the base SHA and are outside the scope of this turn).
