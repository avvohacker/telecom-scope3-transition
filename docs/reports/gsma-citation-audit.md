# GSMA Mobile Net Zero 2026 citation audit

Date: 2026-12-16.

Base `main` SHA: `b889b642418f0ef171f8e8a02ef593c16852b6fd`.

Source: the 44 page-bearing citations to `GSMA-MNZ-2026` in `corpus/` at the base SHA; the extracted text `.verify/text/gsma-2026.txt`; the PDF `.verify/sources/gsma-2026.pdf` (SHA-256 `e229a2f82965cf65960abdc8442e4ae560712a847426855e31db26c5d97f4e30`).

## Method

The `===== PDFPAGE n =====` marker in the extracted text is the PDF page number. The printed page is the PDF page minus two, read from the footer: PDF p. 16 prints "Mobile Net Zero 2026 14" and PDF p. 35 prints "Mobile Net Zero 2026 33", so printed p. 14 = PDF p. 16 and printed p. 33 = PDF p. 35. The corpus cites the printed page, as `corpus/reference/verification.md` states ("Where the publisher provides printed page numbers, the locator uses them"); the old records write it as "printed p. 33 (PDF p. 35)".

One row per page-bearing citation to `GSMA-MNZ-2026` in the corpus: 44 rows. "Fragment" is the phrase or figure the citation supports. "Source text" is copied from the printed page (PDF page + 2), up to 20 words, in double quotes. Outcome: `ok` = the page prints the fragment; `page wrong` = another page prints it and the footer proves the page; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = the page and the text print no such passage.

| File and line | Fragment the citation supports | Page cited | PDF page | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/00-telecom-value-chain.md:21` | operational emissions were about 27% ... while about 73% came from the value chain (Scope 3) | p. 14 | p. 16 | "Operational emissions account for 27% of the industry’s carbon footprint (Figure 6)." | ok | — |
| `corpus/00-telecom-value-chain.md:57` | covering 116 operators and 85% of mobile connections | Executive summary, p. 3 | p. 5 | "This report analyses climate disclosure data from 116 operators representing 85% of all mobile connections." | ok | — |
| `corpus/00-telecom-value-chain.md:57` | four categories account for more than 70% of operator Scope 3 emissions | p. 33 | p. 35 | "More than 70% of operators’ Scope 3 emissions came from just four categories" | ok | — |
| `corpus/00-telecom-value-chain.md:66` | Six categories (1, 2, 3, 8, 11 and 15) account for about 92% of Scope 3 | p. 14 | p. 16 | "92% of Scope 3 emissions came from six categories: 1) Purchased goods and services" | ok | — |
| `corpus/00-telecom-value-chain.md:66` | around 60% of operators disclose at least ten categories | p. 33 | p. 35 | "including nearly 60% of operators disclosing 10 or more categories, up from 40% in 2020" | ok | — |
| `corpus/00-telecom-value-chain.md:80` | an industry aggregate covering 116 operators and 85% of mobile connections | Executive summary, p. 3 | p. 5 | "This report analyses climate disclosure data from 116 operators representing 85% of all mobile connections." | ok | — |
| `corpus/00-telecom-value-chain.md:80` | the 2026 edition covers 116 operators and 85% | Executive summary, p. 3 | p. 5 | "This report analyses climate disclosure data from 116 operators representing 85% of all mobile connections." | ok | — |
| `corpus/02-scope3-categories.md:60` | Categories 1, 2, 3 and 11 account for more than 70% ... 8 and 15 material where applicable | p. 33 | p. 35 | "Categories 8 (upstream leased assets) and 15 (investments) each accounted for around 10% of all Scope 3 emissions" | ok | — |
| `corpus/05-cat1-purchased-goods-services.md:23` | Category 1 is ... about 37% of Scope 3 in the GSMA 2026 analysis | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | ok | — |
| `corpus/06-cat2-capital-goods.md:25` | Category 2 is about 15% of operator Scope 3 ..., second only to Category 1 | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | ok | — |
| `corpus/11-cat15-investments.md:23` | Category 15 accounted for around 10% of Scope 3 where it applied | p. 33 | p. 35 | "Categories 8 (upstream leased assets) and 15 (investments) each accounted for around 10% of all Scope 3 emissions" | ok | — |
| `corpus/12-network-energy-efficiency.md:21` | consumed around 300 TWh of electricity in 2024, about 1% of global electricity use | p. 22 | p. 24 | "consumed around 300 terawatt-hours (TWh) of electricity in 2024, or around 1% of global electricity use." | ok | — |
| `corpus/12-network-energy-efficiency.md:21` | around three-quarters of operators' electricity use is consumed in fixed and mobile access networks | p. 22 | p. 24 | "on average, three-quarters of electricity use was consumed in fixed and mobile access networks" | ok | — |
| `corpus/12-network-energy-efficiency.md:21` | Data transmission energy intensity fell by an average of 15% per year between 2019 and 2025 across 18 operators | p. 25 | p. 27 | "the energy intensity of data transmission fell by an average of 15% per year between 2019 and 2025" | ok | — |
| `corpus/12-network-energy-efficiency.md:23` | Efficiency is the main reason operational emissions have decoupled from traffic growth | Executive summary, p. 3 | p. 5 | "operators cut emissions by 13% even as mobile connections rose 10% and data traffic more than quadrupled." | passage not found | p. 3 prints the 13%, 10% and x4 figures but names renewable energy as the main driver of reductions. Needs a source for the efficiency claim or a rewrite; queue order 67 is `overstated`. |
| `corpus/12-network-energy-efficiency.md:48` | warns that definitions vary across operators | p. 25 | p. 27 | "need for a broader set of indicators to track real-world progress in energy efficiency, such as energy per connection" | passage not found | p. 25 prints energy per unit data, the need for a broader set (energy per connection or coverage) and company-wide or network-wide reporting; it does not print a warning that definitions vary. Needs a source for that clause; queue order 68 records `supported`. |
| `corpus/13-renewables-self-generation.md:80` | location-based emissions remain the physical reality | Executive summary, p. 3 | p. 5 | "electricity from renewables has more than doubled from 10% in 2019 to 24% in 2024." | passage not found | p. 3 prints the 24% renewable share (10% in 2019) and no location-based statement. Needs a source for the conclusion or a rewrite; queue order 74 is `overstated`. |
| `corpus/15-supplier-engagement.md:21` | about 37% and 15% respectively, or 52% together | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/15-supplier-engagement.md:103` | Categories 1 and 2 alone are 52% of Scope 3 | p. 33 | p. 35 | "More than 70% of operators’ Scope 3 emissions came from just four categories" | figure not printed | 52% is not printed: it is 37% + 15% (register line 267, code D). Needs a page that prints the sum; the four-category 70% is printed. |
| `corpus/16-target-setting-sbti.md:50` | Scope 3 is far above 40% of the total, so a Scope 3 target is mandatory | Executive summary, p. 3 | p. 5 | "with the remaining three-quarters coming from its value chain (Scope 3)." | figure not printed | 40% is not printed as a Scope 3 trigger. Needs the SBTi Corporate Net-Zero Standard V1.3.2, C4, printed p. 33 (PDF p. 35) (claim-replacements.md:1020); p. 3 prints the three-quarters share only; queue order 83 is `overstated`. |
| `corpus/16-target-setting-sbti.md:70` | Categories 1 and 2 alone are 52% of Scope 3 | p. 33 | p. 35 | "More than 70% of operators’ Scope 3 emissions came from just four categories" | figure not printed | 52% is not printed: it is 37% + 15% (register line 267, code D). Needs a page that prints the sum; the four-category 70% is printed. |
| `corpus/reference/company-data-cards.md:112` | against the GSMA aggregate of 73% | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:112` | against the GSMA's approximate 37%, 15% and 52% | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/reference/company-data-cards.md:130` | against 73% for the GSMA aggregate | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:130` | above the GSMA's approximate 10% where Category 15 applies | p. 33 | p. 35 | "Categories 8 (upstream leased assets) and 15 (investments) each accounted for around 10% of all Scope 3 emissions" | ok | — |
| `corpus/reference/company-data-cards.md:148` | against 73% for the GSMA aggregate | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:148` | against the GSMA's approximate 52% | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/reference/company-data-cards.md:166` | against 73% for the GSMA aggregate | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:166` | against the GSMA's approximate 52% | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/reference/company-data-cards.md:184` | against 73% for the GSMA aggregate | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:184` | against the GSMA's approximate 37%, 15% and 52% of Scope 3 | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/reference/company-data-cards.md:204` | against 73% for the GSMA aggregate | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:204` | against the GSMA's approximate 37%, 15% and 52% | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/reference/company-data-cards.md:222` | below the GSMA aggregate of 73% | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:222` | against the GSMA's approximate 37%, 15% and 52% | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/reference/company-data-cards.md:240` | against 73% for the GSMA aggregate | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:240` | against the GSMA's approximate 37%, 15% and 52% | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/reference/company-data-cards.md:258` | against 73% for the GSMA aggregate | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:258` | close to the GSMA's 52% | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/reference/company-data-cards.md:278` | against 73% for the GSMA aggregate | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:278` | against the GSMA's approximate 37%, 15% and 52% | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |
| `corpus/reference/company-data-cards.md:296` | against 73% for the GSMA aggregate | p. 14 | p. 16 | "Figure 6 Mobile industry emissions by scope, 2024 Scope 2 (market-based) 25% Scope 3 73% Scope 1 2%" | ok | — |
| `corpus/reference/company-data-cards.md:302` | 115 MtCO2e operational, 310 MtCO2e Scope 3 and a 27%/73% split | p. 14 | p. 16 | "Value chain emissions (Scope 3) were an estimated 310 MtCO₂e or around three-quarters of the industry’s total emissions." | ok | — |
| `corpus/reference/company-data-cards.md:302` | The GSMA's approximate Scope 3 category shares are 37% ... 15% ... 52% ... 10% each for Categories 8 and 15 ... more than 70% across Categories 1, 2, 3 and 11 | p. 33 | p. 35 | "with Category 1 accounting for 37% and Category 2 for 15%." | figure not printed | 52% is not printed: it is the sum of 37% + 15% (register line 267 marks it D). Needs a page that prints the 52% share, or keep it as declared arithmetic. |

## Register locators checked the same way

`corpus/reference/verification.md` also names `GSMA-MNZ-2026` with page locators in three correction rows. They are not bracketed citations, so they are outside the 44-row count: row 47 cites printed pp. 14 and 33 (PDF pp. 16 and 35) for the 92% and 60% clauses; row 48 cites printed p. 14 and the Executive summary, p. 3 (PDF pp. 16 and 5); row 49 cites printed p. 22 (PDF p. 24). All three match the printed pages: `ok`.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 27 |
| `page wrong` | 0 |
| `figure not printed` | 14 |
| `passage not found` | 3 |
| **Total** | **44** |

Citations corrected in this turn: **0**. No row has outcome `page wrong`, so no page number was changed.

Files touched: `docs/reports/gsma-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `docs/corpus.html` (`dateModified` moved from 2026-12-15 to 2026-12-16, the day `corpus/` last changed, so `tests/test_check_dates.py` passes). No corpus file, citation or sentence changed.
