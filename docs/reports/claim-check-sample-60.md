# Claim-check sample re-check (60 supported rows)

Date: 2026-12-15.

This report re-checks a second sample of sixty rows that carried the verdict
`supported` at the time of selection, as if they were new. The original
verdict was not consulted before the re-check; it was compared only
afterwards. The twenty rows of `docs/reports/claim-check-sample-20.md` were
excluded from this draw.

## Extraction criterion (reproducible)

Population: the rows of `docs/reports/claim-check-queue.json` whose `verdict`
field equals `"supported"` and whose order is not in the first sample
(196 rows at the date above).

Selection (Python 3, standard library only):

```python
import json, random
d = json.load(open("docs/reports/claim-check-queue.json"))
checked = {7, 8, 9, 29, 31, 36, 38, 47, 71, 76, 79, 84, 97, 150, 199,
           215, 228, 238, 254, 255}
supported = [c["order"] for c in d["checks"]
             if c.get("verdict") == "supported" and c["order"] not in checked]
random.seed(99)
sample = sorted(random.sample(supported, 60))
```

Anyone running this exact snippet against the same input file obtains the same
sixty order numbers:

`2, 14, 16, 20, 35, 37, 39, 54, 55, 59, 63, 68, 82, 85, 89, 92, 93, 98,
106, 109, 113, 131, 140, 145, 146, 151, 153, 154, 155, 160, 170, 171,
181, 192, 194, 201, 205, 210, 214, 216, 217, 220, 223, 226, 231, 232,
235, 239, 242, 251, 252, 259, 262, 267, 268, 272, 276, 282, 284, 286`

## Results

Counts: 59 confirm the prior verdict `supported`; 1 diverges (order 201).

| # | Order | Verdict | Notes |
|---:|---:|---|---|
| 1 | 2 | confirm | CELLNEX-2025 pp. 67 and 100 print 1,421,442 MWh over 113,801 sites; the 12.5 MWh per site is the document's own arithmetic, labelled as such. |
| 2 | 14 | confirm | GHGP-CORP ch. 3 prints the equity-share and operational-control approaches. |
| 3 | 16 | confirm | CKH-GHG p. 2 prints the GSMA/GeSI/ITU default position for TowerCo passive assets and sub-metered or agreement-based sharing. |
| 4 | 20 | confirm | GHGP-S3 §5.4 prints that the categories are designed to be mutually exclusive for one reporting company. |
| 5 | 35 | confirm | GHGP-S3 §5.5 Category 1 prints "cradle-to-gate" up to receipt by the reporting company. |
| 6 | 37 | confirm | GHGP-ICT ch. 2 prints the TNS method built on the Product Standard, including functional unit and boundary. |
| 7 | 39 | confirm | GSMA-MNZ-2026 p. 33 prints Category 2 at 15% of operators' Scope 3, second to Category 1. |
| 8 | 54 | confirm | GHGP-S3 §5.5 Category 12 prints waste disposal and treatment of products sold at end of life. |
| 9 | 55 | confirm | GHGP-S3 §5.5 Category 13 prints operation of assets owned and leased to others, not already in Scope 1 or 2. |
| 10 | 59 | confirm | GHGP-S3 §5.5 Category 11 prints that use of sold products includes the end user's Scope 1 and 2. |
| 11 | 63 | confirm | PCAF Part A p. 41 prints market value for listed equity and book value for corporate bonds. |
| 12 | 68 | confirm | GSMA-MNZ-2026 p. 25 prints energy per unit data and the need for broader indicators such as energy per connection, with varying definitions. |
| 13 | 82 | confirm | GSMA-MNZ-2026 p. 33 prints the four categories above 70% and Category 1 at 37%, Category 2 at 15%. |
| 14 | 85 | confirm | ITU-T L.1470 §9 prints the 1.5°C trajectories in support of the IPCC 1.5°C report and science-based targets. |
| 15 | 89 | confirm | ESRS-2026-1563 prints application from FY2027, E1-6 for climate targets and E1-8 for gross Scope 1, 2 and 3. |
| 16 | 92 | confirm | GHGP-S3 Table 3.1 prints total Scope 3 reported separately by category. |
| 17 | 93 | confirm | DESNZ-2026 "UK electricity" row 25 prints 0.13096 kgCO2e/kWh. |
| 18 | 98 | confirm | DESNZ-2026 "Waste disposal" rows 52 and 59 print 520.58 and 9.00687 kgCO2e per tonne. |
| 19 | 106 | confirm | CSRD-2026-470 Art. 2(5)(a) and Art. 29a(1) print the consolidated threshold test for parent undertakings. |
| 20 | 109 | confirm | ESRS-2026-1563 ESRS E1-6 paras. 23-24 print the target disclosures under ESRS 2 GDR-T. |
| 21 | 113 | confirm | ESRS-2026-1563 ESRS E1-6 AR 16 prints the target boundary consistent with E1-8. |
| 22 | 131 | confirm | CSRD-2026-470 Art. 2(4)(b) and Art. 19a(3) print the protected-undertaking definition. |
| 23 | 140 | confirm | ESRS-2026-1563 ESRS E1-8 AR 24 prints the Scope 3 screen, significant categories, annual update and three-year refresh. |
| 24 | 145 | confirm | ESRS-2026-1563 ESRS 1 para. 91 prints the partial-scope relief and its exclusion for E1-8. |
| 25 | 146 | confirm | CSRD-2026-470 Art. 19a and ESRS E1-1 paras. 11-13 print the scope and transition-plan disclosures. |
| 26 | 151 | confirm | TPT pp. 15-16, 21 print the five elements of the framework. |
| 27 | 153 | confirm | IFRS S2 para. 14(a)(i), (v) print current and anticipated business-model changes and how targets are achieved. |
| 28 | 154 | confirm | ESRS-2026-1563 ESRS E1-8 paras. 29-31 print the gross Scope 1, 2 and 3 inventory including significant categories and method. |
| 29 | 155 | confirm | ESRS-2026-1563 ESRS E1-6 paras. 23-24 print the climate targets, coverage and method. |
| 30 | 160 | confirm | GHGP-S3 §5.4 Table 5.4 and §5.5 Categories 2 and 3 print the Scope 1, 2 and 3 placement of data-centre items. |
| 31 | 170 | confirm | GHGP-S3 §7.3 prints that primary and secondary data may be used and their types, sources and quality must be described. |
| 32 | 171 | confirm | GHGP-S3 §5.5 Categories 5 and 12 print decommissioning waste as Category 5 and end-of-life treatment of sold products as Category 12. |
| 33 | 181 | confirm | ESRS-2026-1563 ESRS E1-6 para. 23 and E1-8 para. 29 print the split between targets and the gross inventory. |
| 34 | 192 | confirm | GSMA-MNZ-2026 p. 14 (PDF p. 16) prints Scope 3 at 73% of mobile-industry emissions. |
| 35 | 194 | confirm | DT-AR-2025 p. 133 prints the retrospective adjustment of 2024 figures and the 51% of Scope 3 in categories 1, 2 and 4 not yet adjusted. |
| 36 | 201 | DIVERGE | See below. |
| 37 | 205 | confirm | GSMA-MNZ-2026 p. 14 prints Scope 3 at about three-quarters of industry emissions. |
| 38 | 210 | confirm | GSMA-MNZ-2026 p. 14 prints Scope 3 at about three-quarters of industry emissions. |
| 39 | 214 | confirm | TIM-AR-2025 printed p. 188 prints that the market-based approach is the main reference. |
| 40 | 216 | confirm | TIM-SR-2023 printed p. 141 prints Scope 3 of 1,928,756 tCO2e for 2023. |
| 41 | 217 | confirm | TIM-AR-2025 printed p. 188 and TIM-SR-2023 printed p. 140 print the location-based Scope 2 values cited. |
| 42 | 220 | confirm | GSMA-MNZ-2026 p. 14 prints Scope 3 at 73%. |
| 43 | 223 | confirm | ATT-GHG-2025 printed pp. 2 and 9 print the ten Scope 3 rows for 2025 and the operational-control approach. |
| 44 | 226 | confirm | ATT-2025 printed p. 13 and the KPI footnote print the 2024 restatement for a data-methodology adjustment. |
| 45 | 231 | confirm | VERIZON-2024 printed p. 18 and VERIZON-2025 printed p. 1 print the location-based Scope 2 values cited. |
| 46 | 232 | confirm | GSMA-MNZ-2026 p. 14 prints Scope 3 at 73%; VERIZON-2025 printed p. 1 prints the Scope 3 and Scope 1-2 values used. |
| 47 | 235 | confirm | T-MOBILE-2025 p. 3 prints Category 1 at 1,616,043 and Category 2 at 1,039,801 against total Scope 3 of 4,991,221; GSMA p. 33 prints 37% and 15%. |
| 48 | 239 | confirm | CELLNEX-2024 printed p. 186 and CELLNEX-2025 printed p. 101 print the location-based Scope 2 values cited. |
| 49 | 242 | confirm | GSMA-MNZ-2026 p. 14 prints Scope 3 at 73%; CELLNEX-2025 printed p. 101 prints the Scope 1, market-based Scope 2 and Scope 3 values used. |
| 50 | 251 | confirm | GHGP-S3 Glossary printed p. 135 (PDF p. 137) prints the activity-data times emission-factor definition. |
| 51 | 252 | confirm | PCAF Part A ch. 5 printed pp. 41-42 and 69 print the attribution factor and its two denominators. |
| 52 | 259 | confirm | GHGP-CORP ch. 3 printed p. 17 prints the equity-share approach. |
| 53 | 262 | confirm | GHGP-S2 §4.1.1 printed p. 25 prints the location-based method definition. |
| 54 | 267 | confirm | GHGP-CORP ch. 4 printed p. 25 prints the Scope 1 definition. |
| 55 | 268 | confirm | GHGP-S2 ch. 1 printed p. 5 prints the Scope 2 definition. |
| 56 | 272 | confirm | GHGP-S2 Appendix B printed p. 96 prints transmission and distribution losses in Category 3. |
| 57 | 276 | confirm | GHGP-S3-GUIDE "Selecting calculation methods" prints that more specific methods yield higher quality but cost more. |
| 58 | 282 | confirm | GHGP-ISO-2026 printed p. 10 prints the consultation draft estimated for Q2 2027 and publication for Q4 2028. |
| 59 | 284 | confirm | GHGP-ISO-2026 printed p. 1 prints the consolidated Corporate Standard v3.0 integrating the entity-level standards. |
| 60 | 286 | confirm | GHGP-S3-GUIDE printed p. 16 prints the supplier-specific method as collecting product-level cradle-to-gate data from suppliers. |

## Divergence

### Order 201

Sentence (corpus/reference/company-data-cards.md:160):

> Scope 3 reporting covers 100% of consolidated revenue.
> `[ORANGE-URD-2025, pp. 381-392]`

Passage read (ORANGE-URD-2025, printed p. 381 / PDF p. 383):

> "The coverage rate for the reporting on Scope 3 is 100% of Orange's 2025
> consolidated revenues, with the exception of Orange Energia, which was
> disposed of in 2025."

Why it does not hold: the cited source supports the 100% figure only with an
explicit exception (Orange Energia, disposed in 2025). The sentence states
"100% of consolidated revenue" without that exception, so the cited source
says less than the sentence. Verdict changed from `supported` to
`overstated`; the sentence is left unchanged.

## Combined totals (this sample and the previous one)

| Sample | Seed | Rows | Confirm | Diverge | Divergence rate |
|---|---|---:|---:|---:|---:|
| 20-row (claim-check-sample-20.md) | 42 | 20 | 18 | 2 (215, 254) | 10.0% |
| 60-row (this report) | 99 | 60 | 59 | 1 (201) | 1.7% |
| Combined | - | 80 | 77 | 3 | 3.75% |

- Rows checked so far: 80 of the 216 `supported` rows that existed at the
  start of this work.
- Rows still not checked: 136 (the `supported` rows not yet drawn).
- `supported` count after the changes in this report: 213
  (`overstated` 46, `unsupported` 19, `not checkable` 5, `locator wrong` 0,
  `covered` 3; total 286).
- The combined divergence rate is 3.75% (3 of 80), not around 10%. The first
  sample alone was 10%; the larger sample pulls the rate down. On this
  evidence the `supported` verdicts are mostly reliable, and a full re-check
  of all 213 remaining supported rows is not warranted by the rate alone;
  the three divergent rows found (215, 254, 201) are listed above and have
  been changed to `overstated`.
- No published sentence was changed by this report.
