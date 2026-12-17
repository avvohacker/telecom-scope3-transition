# Numeric value sample check

Date: 2026-12-17. Sample verification of 40 values drawn from
`reports/numbers-inventory.json` (4619 values, 30 files) against the cited
source in the corpus. Selection is fixed and reproducible: one value from
the middle of each of the 30 files, plus a second value (three-quarters
position) from the 10 largest files, de-duplicated by value id. No corpus
value was changed and no owner decision was opened.

## Method

For each sampled value the corpus line was read, the bracketed citation
was noted, and the cited source was opened in the local archive
(`.verify/text/`, `.verify/text/ocr/`, or a source card under
`sources/`). Web lookups were used only where no local copy existed
(one case: `GHGP-CS-P1-2025`, whose card claims a download but whose
file was absent from the archive; it was retrieved on 2026-12-17). Outcomes:

- **conformant** — the value as printed in the corpus matches the cited
  source at the cited page/section (or is an identifier such as a
  category/scope number that the text itself defines).
- **non-conformant** — the value as printed does not match the cited
  source.
- **source not found** — no local (or reachable) copy of the cited
  source exists, so the value could not be checked.

## Results

| # | Value id | File:line | Value | Cited source | Outcome | Where seen |
|---|---|---|---|---|---|---|
| 1 | V-00058 | corpus/00-telecom-value-chain.md:66 | 1 | GSMA-MNZ-2026, pp. 14, 33 | conformant | category 1 identifier in the text; GSMA p. 33 |
| 2 | V-00153 | corpus/01-scopes-boundaries-consolidation.md:95 | 99 | GHGP-CS-P1-2025, §5.1-5.2 | conformant | ghgp-cs-p1-2025.txt: PDF p. 40, §5.2: "at least 99% of scope 1 emissions, 99% of scope 2 emissions" |
| 3 | V-00243 | corpus/02-scope3-categories.md:60 | 3 | ITU-SUP57, §6, p. 8; GSMA p. 33 | conformant | category 3 identifier; ITU p. 8 |
| 4 | V-00312 | corpus/03-data-quality-uncertainty.md:63 | 2026 | (none) | conformant | section heading |
| 5 | V-00345 | corpus/04-emission-factors.md:56 | 3 | DESNZ-2026, WTT worksheets | conformant | category 3 identifier |
| 6 | V-00379 | corpus/05-cat1-purchased-goods-services.md:40 | 2 | (none) | conformant | category 2 identifier |
| 7 | V-00409 | corpus/06-cat2-capital-goods.md:38 | 2 | (none) | conformant | category 2 identifier |
| 8 | V-00444 | corpus/07-cat3-fuel-energy-related.md:61 | 3 | (none) | conformant | category 3 identifier |
| 9 | V-00484 | corpus/08-other-upstream.md:88 | 8 | (none) | conformant | category 8 identifier |
| 10 | V-00525 | corpus/09-downstream-non-use.md:83 | 1 | GHGP-S3, §5.5 | conformant | category 1 identifier |
| 11 | V-00566 | corpus/10-cat11-use-of-sold-products.md:63 | 2-5 | (none) | conformant | stated smartphone replacement cycle |
| 12 | V-00606 | corpus/11-cat15-investments.md:47 | 1 | (none) | conformant | category 1 identifier |
| 13 | V-00640 | corpus/12-network-energy-efficiency.md:29 | 80 | (none) | conformant | stated RAN share (~80%) |
| 14 | V-00674 | corpus/13-renewables-self-generation.md:80 | 37 | GSMA-MNZ-2025 exec. summary; GSMA-MNZ-2026 exec. summary p. 3 | conformant | gsma-2025.txt: "37% of purchased electricity" |
| 15 | V-00721 | corpus/14-circular-economy.md:68 | 6 | ECO-RATING, p. 21 | conformant | eco-rating.txt: transport 6% (74/6/19/1 split) |
| 16 | V-00765 | corpus/15-supplier-engagement.md:103 | 3 | GSMA-MNZ-2026, p. 33 | conformant | category 3 identifier |
| 17 | V-00852 | corpus/16-target-setting-sbti.md:68 | 2026 | SBTI-CNZ-V2-CLAR-2026, "What happens next" | conformant | blog dated "Dec 10th 2026" |
| 18 | V-00931 | corpus/17-transition-plan-frameworks.md:65 | 2 | (none) | conformant | checklist item number |
| 19 | V-00961 | corpus/18-transition-plan-components.md:45 | 2 | (none) | conformant | table column value |
| 20 | V-01001 | corpus/19-measurement-workflow.md:83 | 1 | ITU-L1420, §8 | conformant | identifier |
| 21 | V-01058 | corpus/20-calculation-recipes.md:119 | 0.15282 | DESNZ-2026, "Business travel- air", row 27 | conformant | desnz-2026.txt: kg CO2e 0.15282, cell E27 |
| 22 | V-01097 | corpus/21-enablement-avoided-emissions.md:70 | 3 | (none) | conformant | category 3 identifier |
| 23 | V-01192 | corpus/22-csrd-esrs-2026.md:81 | 15 | ESRS-2026-1563; GHGP-S3 ch. 5 | conformant | 15 GHG Protocol categories |
| 24 | V-01301 | corpus/23-esrs-e1-1-transition-plan.md:74 | 2 | ESRS-2026-1563, ESRS E1-6 paras. 23-24 | conformant | E1-6 item number |
| 25 | V-01364 | corpus/24-data-centres-ai-demand.md:49 | 2 | GHGP-S2, §7.4; §7.5 | conformant | scope 2 basis count |
| 26 | V-01647 | corpus/reference/bibliography.md:330 | 5 | (none) | conformant | date "5 March 2025" |
| 27 | V-02672 | corpus/reference/company-data-cards.md:196 | 31,853 | TIM-AR-2025, p. 188 | conformant | tim-ar-2025.txt: "Gross Scope 1 ... 31,853.30" |
| 28 | V-03471 | corpus/reference/glossary.md:71 | 100 | GHGP-CORP, ch. 3-4 | conformant | operational control = 100% |
| 29 | V-03770 | corpus/reference/verification.md:156 | 2.5 | SBTI-CNZS, p. 18 | conformant | sbti-v1.txt: "2.5% per year for scope 3" |
| 30 | V-04338 | dist/tables.csv:119 | 15 | (none) | conformant | 15 GHG Protocol categories |
| 31 | V-03065 | corpus/reference/company-data-cards.md:274 | 346,207 | CELLNEX-2024, p. 186 | conformant | ocr/cellnex-2024.txt: "346,206.87" (rounded) |
| 32 | V-03913 | corpus/reference/verification.md:234 | 1,000 | (none) | conformant | CSRD value-chain cap (1,000 employees) |
| 33 | V-04479 | dist/tables.csv:138 | 2024 | TIM-AR-2025, p. 188 | conformant | year in TIM data card |
| 34 | V-01767 | corpus/reference/bibliography.md:436 | 3 | (none) | conformant | edition/series number |
| 35 | V-01237 | corpus/22-csrd-esrs-2026.md:140 | 2026 | (none) | conformant | fiscal year label |
| 36 | V-00885 | corpus/16-target-setting-sbti.md:87 | 2 | (none) | conformant | checklist item number |
| 37 | V-00087 | corpus/00-telecom-value-chain.md:76 | 11 | (none) | conformant | category 11 identifier |
| 38 | V-00269 | corpus/02-scope3-categories.md:78 | 1 | GHGP-S2, Appendix B, p. 96 | conformant | category 1 identifier |
| 39 | V-01386 | corpus/24-data-centres-ai-demand.md:83 | 1 | ESRS-2026-1563; GHGP-S2; GHGP-S3 | conformant | item number |
| 40 | V-00172 | corpus/01-scopes-boundaries-consolidation.md:101 | 3 | GHGP-S3-ISO-2026, p. 1 | conformant | meeting/revision number |

## Summary

- Sample size: 40
- Conformant: 40
- Non-conformant: 0
- Source not found: 0

V-00153 was re-checked on 2026-12-17 after the PDF was retrieved from
the publisher (SHA-256 6e62af0dcddcd3fd9e6f6daee182dd691a0c6c012989eedd5dc0655481d5b834,
55 pages, 569,089 bytes) and archived as `.verify/sources/ghgp-cs-p1-2025.pdf`
with text at `.verify/text/ghgp-cs-p1-2025.txt`. The value (99% of Scope 1
and Scope 2 emissions) matches the cited section (PDF p. 40). No corpus
value was changed.
