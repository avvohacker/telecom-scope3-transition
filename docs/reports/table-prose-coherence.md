# Table and prose coherence check

Date: 2026-12-10. Tool: `tools/check_table_prose.py`. No value was changed by this check.

## Result

| Result | Quantities |
|---|---:|
| Coincides (table and prose, same value) | 155 |
| Diverges (table and prose, different values) | 0 |
| Not comparable (reason given) | 234 |

A quantity with a row in `docs/numbers/verification-summary.md` uses that row as its reference; the row id and its summary status are named in every list. Coincidence between the corpus occurrences does not change the summary verdict: several coinciding quantities below are `not-verifiable` against their source.

Normalisations applied before any comparison: thousands separators (commas, and spaces in the research table); kgCO2eq read as kgCO2e; MtCO2e and ktCO2e converted to tCO2e by the identities the corpus states; comparison at the coarser of the two printed precisions. Fiscal-year labels are never merged with calendar years. Anything needing a further transformation is listed as not comparable, with the reason.

Zero diverging quantities is a finding, not an assumption: every labelled quantity that appears in both a table and prose agrees at its printed precision once the stated perimeter, vintage and derivation tags are respected. The apparent divergences a reader can spot by eye are each explained in the card prose itself (a plan perimeter against an inventory perimeter, a restated vintage, a category sum against a printed total, a rounding precision) and are listed as not comparable with that reason, so they stay visible.

Two older discrepancies are not new findings and are not revised here. The old average-car value 0.16591 stays in the verification table as the superseded register value; the prose gives the corrected 0.17265 and the summary records vr-09 as mismatch. The consumed-electricity total 0.14396 is the DESNZ printed total; the worksheet cells sum to 0.14395, which the verification chapter states openly (rounding aside). The 100 tCO2e figure behind eq-18/bib-02 is a rounding precision, not a measured quantity, and stays mismatch in the summary.

## Change since the first pass (3e67985)

| | First pass | This pass |
|---|---:|---:|
| Coincides | 115 | 155 |
| Diverges | 0 | 0 |
| Not comparable | 274 | 234 |

43 quantities moved from not comparable to coincides by a declared mechanical rule; none moved to diverges. Every moved quantity is listed here with its rule, its summary row where one anchors it, and both places. Quantities that needed a non-mechanical transformation did not move.

| Quantity | Rule | Summary row(s) | Table place(s) | Prose place(s) |
|---|---|---|---|---|
| 1.162 mtco2e | exact-token | (none) | corpus/reference/company-data-cards.md:47 | corpus/reference/company-data-cards.md:242 |
| 115 mtco2e | exact-token | (none) | corpus/reference/verification.md:104; corpus/reference/verification.md:244 | corpus/reference/company-data-cards.md:302; corpus/reference/company-data-cards.md:32 |
| 16 mtco2e | exact-token | (none) | corpus/reference/verification.md:128; corpus/reference/verification.md:247 | corpus/13-renewables-self-generation.md:80 |
| 160 mtco2e | exact-token | (none) | corpus/reference/verification.md:176; corpus/reference/verification.md:253 | corpus/14-circular-economy.md:66 |
| 20 mtco2e | exact-token | (none) | corpus/reference/verification.md:177; corpus/reference/verification.md:253 | corpus/14-circular-economy.md:66 |
| 29.5 mtco2e | exact-token | (none) | corpus/reference/verification.md:183; corpus/reference/verification.md:249 | corpus/00-telecom-value-chain.md:68 |
| 3.835 mtco2e | exact-token | (none) | corpus/reference/company-data-cards.md:46 | corpus/reference/company-data-cards.md:222 |
| 310 mtco2e | exact-token | (none) | corpus/reference/verification.md:106; corpus/reference/verification.md:244 | corpus/reference/company-data-cards.md:302; corpus/reference/company-data-cards.md:32 |
| 7.832 mtco2e | exact-token | (none) | corpus/reference/company-data-cards.md:46; corpus/reference/company-data-cards.md:64 | corpus/reference/company-data-cards.md:224 |
| 1025455 tco2e | header-unit | ora-03 | corpus/reference/company-data-cards.md:158 | corpus/reference/company-data-cards.md:164 |
| 1036537 tco2e | header-unit | tef-01 | corpus/reference/company-data-cards.md:138 | corpus/reference/company-data-cards.md:146 |
| 1063777 tco2e | header-unit | ora-01 | corpus/reference/company-data-cards.md:156 | corpus/reference/company-data-cards.md:164 |
| 1104385 tco2e | header-unit | ora-02 | corpus/reference/company-data-cards.md:157 | corpus/reference/company-data-cards.md:164 |
| 1715200 tco2e | header-unit | eq-11 | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| 2478700 tco2e | header-unit | eq-03 | corpus/reference/company-data-cards.md:288 | corpus/reference/company-data-cards.md:294 |
| 2482200 tco2e | header-unit | eq-02 | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| 2536000 tco2e | header-unit | eq-01 | corpus/reference/company-data-cards.md:286 | corpus/reference/company-data-cards.md:294 |
| 2618452 tco2e | header-unit | tmus-01 | corpus/reference/company-data-cards.md:250 | corpus/reference/company-data-cards.md:256; corpus/reference/company-data-cards.md:260 |
| 264179 tco2e | header-unit | eq-09, vr-20 | corpus/reference/company-data-cards.md:288; corpus/reference/verification.md:87 | corpus/reference/company-data-cards.md:294 |
| 273263 tco2e | header-unit | eq-08, vr-19 | corpus/reference/company-data-cards.md:287; corpus/reference/verification.md:87 | corpus/reference/company-data-cards.md:294 |
| 273970 tco2e | header-unit | eq-07, vr-18 | corpus/reference/company-data-cards.md:286; corpus/reference/verification.md:87 | corpus/reference/company-data-cards.md:294 |
| 288926 tco2e | header-unit | cx-08 | corpus/reference/company-data-cards.md:268 | corpus/reference/company-data-cards.md:272; corpus/reference/company-data-cards.md:274 |
| 302249 tco2e | header-unit | tim-04 | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:202 |
| 31853 tco2e | header-unit | tim-05 | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:206 |
| 331703 tco2e | header-unit | cx-05 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:274 |
| 3335994 tco2e | header-unit | vz-03 | corpus/reference/company-data-cards.md:232 | corpus/reference/company-data-cards.md:238 |
| 346207 tco2e | header-unit | cx-02 | corpus/reference/company-data-cards.md:266 | corpus/reference/company-data-cards.md:274 |
| 350081 tco2e | header-unit | tim-03 | corpus/reference/company-data-cards.md:195 | corpus/reference/company-data-cards.md:202 |
| 3511076 tco2e | header-unit | vz-01 | corpus/reference/company-data-cards.md:230 | corpus/reference/company-data-cards.md:238 |
| 3596917 tco2e | header-unit | vz-02 | corpus/reference/company-data-cards.md:231 | corpus/reference/company-data-cards.md:238 |
| 3736800 tco2e | header-unit | dt-05 | corpus/reference/company-data-cards.md:104 | corpus/reference/company-data-cards.md:110 |
| 3979565 tco2e | header-unit | dt-03 | corpus/reference/company-data-cards.md:102 | corpus/reference/company-data-cards.md:110 |
| 4002218 tco2e | header-unit | dt-04 | corpus/reference/company-data-cards.md:103 | corpus/reference/company-data-cards.md:110 |
| 4479117 tco2e | header-unit | att-02 | corpus/reference/company-data-cards.md:213 | corpus/reference/company-data-cards.md:220 |
| 4553005 tco2e | header-unit | att-03 | corpus/reference/company-data-cards.md:214 | corpus/reference/company-data-cards.md:220 |
| 456936 tco2e | header-unit | cx-01 | corpus/reference/company-data-cards.md:266 | corpus/reference/company-data-cards.md:280 |
| 4816513 tco2e | header-unit | att-01 | corpus/reference/company-data-cards.md:212 | corpus/reference/company-data-cards.md:220 |
| 6037157 tco2e | header-unit | tmus-02 | corpus/reference/company-data-cards.md:248 | corpus/reference/company-data-cards.md:256 |
| 705207 tco2e | header-unit | tef-03 | corpus/reference/company-data-cards.md:140 | corpus/reference/company-data-cards.md:146 |
| 721983 tco2e | header-unit | tef-02 | corpus/reference/company-data-cards.md:139 | corpus/reference/company-data-cards.md:146 |
| 803745 tco2e | header-unit | cx-06 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:274; corpus/reference/company-data-cards.md:276 |
| 824286 tco2e | header-unit | cx-07 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:280 |
| 9733536 tco2e | header-unit | dt-02 | corpus/reference/company-data-cards.md:103 | corpus/reference/company-data-cards.md:110 |

## Anchors since the second pass (02bb227)

| | Second pass | This pass |
|---|---:|---:|
| Coincides | 155 | 155 |
| Diverges | 0 | 0 |
| Not comparable | 234 | 234 |

An anchor is a ledger row that states the same quantity with its document and page. Rule A anchors a mass quantity printed in MtCO2e or ktCO2e when exactly one ledger row for the same company, in the same chapter, converts to the printed value rounded at the printed precision. Anchoring does not move a quantity between categories; it records which quantities had no anchor and what was done with each.

Of the 28 quantities with no anchor in the second pass, 4 are anchored by Rule A and 2 are listed as unprovenanced in `docs/reports/unprovenanced-numbers.md`, with corpus place, document and page as cited, and the words around the number.

| Quantity | Anchored by | Ledger row value |
|---|---|---|
| 0.032 mtco2e | tim-05 | 31853 tCO2e |
| 0.264 mtco2e | eq-09 | 264179 tCO2e |
| 1.624 mtco2e | eq-15 | 1623917 tCO2e |
| 11.999 mtco2e | vz-05 | 11999234 tCO2e |

Of the 32 quantities that occur only in prose, 32 carry a summary row and 0 are listed as unprovenanced. None of the 32 is listed as unprovenanced.

The guard `test_unprovenanced_guard` fails when a quantity with no anchor and no summary row is missing from `docs/reports/unprovenanced-numbers.md`.

## Source-text anchors since the third pass (c11326e)

Each of the 24 quantities listed as unprovenanced in the third pass was searched in the text of the document its card declares as source, in point and comma decimal forms, with and without thousands separators, and with the unit written out. Sources print tonnes or ktCO2e; the card prints MtCO2e rounded, so a source figure anchors the card figure when, converted at 1 MtCO2e = 1,000,000 tCO2e and rounded at the card precision, it equals the card figure on a page that labels the scope. The search record, with pages checked per document, is `docs/reports/source-text-evidence.json`. 22 of the 24 were found and are anchored; 2 were searched and not found, and the register states how many pages were checked for each.

| Quantity | Document | Page | Source figure |
|---|---|---|---|
| 0.094 mtco2e | TMOBILE-2025 | 3 | 94,243 tCO2e, Scope 1 emissions, 2025 column |
| 0.129 mtco2e | TELEFONICA-AR-2025 | 104 | 129,432 tCO2e, Scopes 1+2 (market-based method), 2025 column |
| 0.24 mtco2e | DT-AR-2025 | 133 | 240,165 tCO2e, Scope 1 and 2 (market-based), 2025 |
| 0.27 mtco2e | VODAFONE-AR-2025 | 41 | 0.27 million tonnes CO2e, Total Scope 1 and Scope 2 (market-based), continuing operations, FY25; also p.12 summary table |
| 0.603 mtco2e | CELLNEX-2025 | 101 | 603,073 tCO2e, Total Gross indirect (Scope 3) GHG emissions, 2025 column |
| 0.65 mtco2e | BT-AR-2025 | 73 | 649,572 tCO2e, SBTi Scope 1 & 2 worldwide (location-based), FY25 column, p.73 (printed p.71) |
| 0.852 mtco2e | ORANGE-URD-2025 | 381 | 851,608 tons CO2eq, GHG emissions from scopes 1 and 2 (market based), 2025 (PDF page 383, printed p.381) |
| 1.95 mtco2e | VODAFONE-AR-2025 | 58 | 1.95 million tonnes CO2e, Total Scope 2 location-based, Group total column |
| 11.005 mtco2e | AT&T corporate-responsibility KPI table | 1 | 11,004,731 MT CO2e, Scope 3 GHG emissions, 2023 column (11.005 MtCO2e at card precision) |
| 2.07 mtco2e | VODAFONE-AR-2025 | 58 | 2.07 million tonnes CO2e, Total Scope 2 location-based, Vodafone column |
| 2.17 mtco2e | VODAFONE-AR-2025 | 41 | 2.17 million tonnes CO2e, Scope 1 and Scope 2 (location-based), from continuing operations, FY25 |
| 2.202 mtco2e | TIM-AR-2025 | 188 | 2,202,376.07 tCO2eq, Gross Scope 3 GHG emissions, 2025 column |
| 2.224 mtco2e | TIM-CTP-2026 | 16 | 2.223,5 ktCO2e, FY25 total, chart p.16 (2.224 MtCO2e at card precision); PDF page 20 |
| 2.465 mtco2e | VERIZON-2024 | 18 | 2,464,848 tCO2e, Scope 1+2, 2023 |
| 2.8 mtco2e | TELEFONICA-AR-2025 | 104 | 2,800,109 tCO2e, Scope 3 significant categories, 2025 column |
| 2.854 mtco2e | BT-AR-2025 | 73 | 2,853,536 tCO2e, Scope 3 emissions, FY25 column, p.73 (printed p.71) |
| 2223.5 ktco2e | TIM-CTP-2026 | 16 | 2.223,5 ktCO2eq, FY25 total bar, chart p.16 (printed in Italian decimal-comma form) |
| 2302.8 ktco2e | TIM-CTP-2026 | 16 | 2.302,8 ktCO2eq, FY24 baseline total bar, chart p.16 (printed in Italian decimal-comma form) |
| 4.055 mtco2e | ORANGE-URD-2025 | 381 | 4,054,932 tons CO2eq, scope 3 (market based), 2025 (PDF page 383, printed p.381) |
| 4.991 mtco2e | TMOBILE-2025 | 3 | 4,991,221 tCO2e, Total Scope 3 emissions, 2025 column |
| 8.507 mtco2e | DT-AR-2025 | 133 | 8,507,234 tCO2e, Scope 3 (total), 2025 |
| 8.54 mtco2e | AT&T corporate-responsibility KPI table | 1 | 8,540,371 MT CO2e, Scope 3 GHG emissions, 2024 column (8.540 MtCO2e at card precision) |

Searched and not found: 0.005 mtco2e (CELLNEX-2025, 424 pages checked), 2.193 mtco2e (TIM-CTP-2026, 30 pages checked).

## Why quantities stay not comparable

Counted by cause, largest first. A quantity stays here when no declared mechanical rule joins its two places, or when only one place exists.

| Cause | Quantities |
|---|---:|
| occurs only in tables (company card; no prose restatement) | 135 |
| token quantity occurs only in prose (no table occurrence) | 32 |
| table only, and no ledger row anchors it | 20 |
| unit in header or sentence, token scan finds no joined occurrence | 16 |
| same quantity, different stated perimeter, vintage or derivation | 9 |
| verification restatement with no prose occurrence in its chapter | 9 |
| prose only, and no ledger row anchors it | 8 |
| research cell and ledger row name different perimeters | 2 |
| the 100 tCO2e figure is a rounding precision, not a measured quantity; | 1 |
| the audit (docs/reports/research-source-audit.md) already records this | 1 |
| the verification row states a range, not one value | 1 |

## Diverging quantities

None. Every labelled quantity that appears in both a table and prose agrees at its printed precision, except where a stated perimeter, vintage or derivation makes the occurrences different quantities (listed under not comparable).

## Coinciding quantities

| Quantity | Summary row(s) | Table place(s) | Prose place(s) |
|---|---|---|---|
| 0.01299 kgco2e per kwh | c3-02, cr-13, ef-02, vr-03 | corpus/reference/verification.md:199 | corpus/04-emission-factors.md:54; corpus/07-cat3-fuel-energy-related.md:55 |
| 0.13 kwh | bib-01, c12-05, vr-23 | corpus/reference/verification.md:246; corpus/reference/verification.md:288 | corpus/12-network-energy-efficiency.md:35; corpus/reference/bibliography.md:453 |
| 0.13096 kgco2e per kwh | cr-09, ef-01, s3-09, s3-10, s3-13, s3-14, s3-15, s3-16, s3-17, s3-18, vr-01 | corpus/reference/verification.md:197 | corpus/04-emission-factors.md:54; corpus/20-calculation-recipes.md:42 |
| 0.17265 kgco2e per vehicle-kilometre | ef-06, s3-20, s3-21, s3-22, vr-07, vr-08 | corpus/reference/verification.md:52 | corpus/04-emission-factors.md:54 |
| 0.18231 kgco2e per kwh | ef-04, vr-04 | corpus/reference/verification.md:200 | corpus/04-emission-factors.md:54 |
| 1025455 tco2e | ora-03 | corpus/reference/company-data-cards.md:158 | corpus/reference/company-data-cards.md:164 |
| 1036537 tco2e | tef-01 | corpus/reference/company-data-cards.md:138 | corpus/reference/company-data-cards.md:146 |
| 1063777 tco2e | ora-01 | corpus/reference/company-data-cards.md:156 | corpus/reference/company-data-cards.md:164 |
| 1104385 tco2e | ora-02 | corpus/reference/company-data-cards.md:157 | corpus/reference/company-data-cards.md:164 |
| 1715200 tco2e | eq-11 | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| 2.58354 kgco2e per litre | cr-10, ef-05, vr-05 | corpus/reference/verification.md:201 | corpus/04-emission-factors.md:54; corpus/20-calculation-recipes.md:54 |
| 2087363 tco2e | bt-04, vr-21 | corpus/reference/verification.md:88 | corpus/reference/company-data-cards.md:184; corpus/reference/company-data-cards.md:329 |
| 2478700 tco2e | eq-03 | corpus/reference/company-data-cards.md:288 | corpus/reference/company-data-cards.md:294 |
| 2482200 tco2e | eq-02 | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| 2536000 tco2e | eq-01 | corpus/reference/company-data-cards.md:286 | corpus/reference/company-data-cards.md:294 |
| 2618452 tco2e | tmus-01 | corpus/reference/company-data-cards.md:250 | corpus/reference/company-data-cards.md:256; corpus/reference/company-data-cards.md:260 |
| 264179 tco2e | eq-09, vr-20 | corpus/reference/company-data-cards.md:288; corpus/reference/verification.md:87 | corpus/reference/company-data-cards.md:294 |
| 273263 tco2e | eq-08, vr-19 | corpus/reference/company-data-cards.md:287; corpus/reference/verification.md:87 | corpus/reference/company-data-cards.md:294 |
| 273970 tco2e | eq-07, vr-18 | corpus/reference/company-data-cards.md:286; corpus/reference/verification.md:87 | corpus/reference/company-data-cards.md:294 |
| 288926 tco2e | cx-08 | corpus/reference/company-data-cards.md:268 | corpus/reference/company-data-cards.md:272; corpus/reference/company-data-cards.md:274 |
| 300 twh | c12-01, vr-13 | corpus/reference/verification.md:113; corpus/reference/verification.md:246 | corpus/12-network-energy-efficiency.md:21 |
| 302249 tco2e | tim-04 | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:202 |
| 31853 tco2e | tim-05 | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:206 |
| 331703 tco2e | cx-05 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:274 |
| 3335994 tco2e | vz-03 | corpus/reference/company-data-cards.md:232 | corpus/reference/company-data-cards.md:238 |
| 346207 tco2e | cx-02 | corpus/reference/company-data-cards.md:266 | corpus/reference/company-data-cards.md:274 |
| 350081 tco2e | tim-03 | corpus/reference/company-data-cards.md:195 | corpus/reference/company-data-cards.md:202 |
| 3511076 tco2e | vz-01 | corpus/reference/company-data-cards.md:230 | corpus/reference/company-data-cards.md:238 |
| 3596917 tco2e | vz-02 | corpus/reference/company-data-cards.md:231 | corpus/reference/company-data-cards.md:238 |
| 3736800 tco2e | dt-05 | corpus/reference/company-data-cards.md:104 | corpus/reference/company-data-cards.md:110 |
| 3979565 tco2e | dt-03 | corpus/reference/company-data-cards.md:102 | corpus/reference/company-data-cards.md:110 |
| 4002218 tco2e | dt-04 | corpus/reference/company-data-cards.md:103 | corpus/reference/company-data-cards.md:110 |
| 415 twh | dc-01, vr-15 | corpus/reference/verification.md:213 | corpus/24-data-centres-ai-demand.md:33 |
| 4479117 tco2e | att-02 | corpus/reference/company-data-cards.md:213 | corpus/reference/company-data-cards.md:220 |
| 4553005 tco2e | att-03 | corpus/reference/company-data-cards.md:214 | corpus/reference/company-data-cards.md:220 |
| 456936 tco2e | cx-01 | corpus/reference/company-data-cards.md:266 | corpus/reference/company-data-cards.md:280 |
| 4816513 tco2e | att-01 | corpus/reference/company-data-cards.md:212 | corpus/reference/company-data-cards.md:220 |
| 485 twh | dc-03, vr-17 | corpus/reference/verification.md:215 | corpus/24-data-centres-ai-demand.md:33 |
| 54 twh | rn-01, vr-14 | corpus/reference/verification.md:127; corpus/reference/verification.md:247 | corpus/13-renewables-self-generation.md:80 |
| 6037157 tco2e | tmus-02 | corpus/reference/company-data-cards.md:248 | corpus/reference/company-data-cards.md:256 |
| 705207 tco2e | tef-03 | corpus/reference/company-data-cards.md:140 | corpus/reference/company-data-cards.md:146 |
| 721983 tco2e | tef-02 | corpus/reference/company-data-cards.md:139 | corpus/reference/company-data-cards.md:146 |
| 77.2 kgco2e | c11-10, vr-22 | corpus/reference/verification.md:188; corpus/reference/verification.md:252; corpus/reference/verification.md:59 | corpus/10-cat11-use-of-sold-products.md:76 |
| 803745 tco2e | cx-06 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:274; corpus/reference/company-data-cards.md:276 |
| 824286 tco2e | cx-07 | corpus/reference/company-data-cards.md:267 | corpus/reference/company-data-cards.md:280 |
| 945 twh | dc-02, vr-16 | corpus/reference/verification.md:214 | corpus/24-data-centres-ai-demand.md:33 |
| 9733536 tco2e | dt-02 | corpus/reference/company-data-cards.md:103 | corpus/reference/company-data-cards.md:110 |
| UK grid electricity, generated (DESNZ 2026) | ef-01, cr-09, vr-01 | - | - |
| UK grid electricity, generated, rounded to two decimals | ef-09 | - | - |
| UK grid electricity, generated, per MWh and per GWh (derived from the two-decimal rounding) | ef-10, ef-11 | - | - |
| Average car, diesel column (DESNZ 2026) | ef-06, vr-07, vr-08, vr-47 | - | - |
| UK electricity, consumed, printed total (methodology paper) | ef-03, vr-02 | - | - |
| TIM Scope 2 location-based, 2023 | tim-06, tim-07, tim-08 | - | - |
| 27% (percent, verification section 4.1) | - | - | - |
| 73% (percent, verification section 4.1) | - | - | - |
| 92% (percent, verification section 4.1) | - | - | - |
| 60% (percent, verification section 4.1) | - | - | - |
| 300 twh | - | - | - |
| 0.13 kwh | - | - | - |
| 1% (percent, verification section 4.1) | - | - | - |
| 15% (percent, verification section 4.1) | - | - | - |
| 87% (percent, verification section 4.1) | - | - | - |
| 54 twh | - | - | - |
| 16 mtco2e | - | - | - |
| 37% (percent, verification section 4.1) | - | - | - |
| 100% (percent, verification section 4.1) | - | - | - |
| 57% (percent, verification section 4.1) | - | - | - |
| 26% (percent, verification section 4.1) | - | - | - |
| 16% (percent, verification section 4.1) | - | - | - |
| 29.5 mtco2e | - | - | - |
| 50% (percent, verification section 4.1) | - | - | - |
| 46% (percent, verification section 4.1) | - | - | - |
| 4% (percent, verification section 4.1) | - | - | - |
| 80% (percent, verification section 4.1) | - | - | - |
| 77.2 kgco2e | - | - | - |
| 76% (percent, verification section 4.1) | - | - | - |
| 11% (percent, verification section 4.1) | - | - | - |
| 20 mtco2e | - | - | - |
| 25% (percent, verification section 4.1) | - | - | - |
| AT&T, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:212 | corpus/reference/company-data-cards.md:220 |
| AT&T, 2023, Scope 3 | - | corpus/reference/company-data-cards.md:212 | corpus/reference/company-data-cards.md:224 |
| AT&T, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:213 | corpus/reference/company-data-cards.md:220 |
| AT&T, 2024, Scope 3 | - | corpus/reference/company-data-cards.md:213 | corpus/reference/company-data-cards.md:224 |
| AT&T, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:313 | corpus/reference/company-data-cards.md:222 |
| AT&T, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:313 | corpus/reference/company-data-cards.md:222 |
| AT&T, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:313 | corpus/reference/company-data-cards.md:222 |
| AT&T, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:313 | corpus/reference/company-data-cards.md:222 |
| AT&T, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:214 | corpus/reference/company-data-cards.md:220 |
| AT&T, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:214; corpus/reference/company-data-cards.md:313; corpus/reference/company-data-cards.md:46 | corpus/reference/company-data-cards.md:222 |
| BT Group, FY25, Scope 3 share | - | corpus/reference/company-data-cards.md:176; corpus/reference/company-data-cards.md:311; corpus/reference/company-data-cards.md:44 | corpus/reference/company-data-cards.md:182; corpus/reference/company-data-cards.md:184 |
| BT Group, FY25, Scope 3 share (market-based, derived) | - | corpus/reference/company-data-cards.md:311 | corpus/reference/company-data-cards.md:184 |
| Cellnex, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:316 | corpus/reference/company-data-cards.md:278 |
| Cellnex, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:316 | corpus/reference/company-data-cards.md:278 |
| Cellnex, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:316 | corpus/reference/company-data-cards.md:278 |
| Cellnex, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:316 | corpus/reference/company-data-cards.md:278 |
| Cellnex, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:268 | corpus/reference/company-data-cards.md:272 |
| Cellnex, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:268; corpus/reference/company-data-cards.md:316; corpus/reference/company-data-cards.md:49 | corpus/reference/company-data-cards.md:278 |
| Deutsche Telekom, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:307 | corpus/reference/company-data-cards.md:112 |
| Deutsche Telekom, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:307 | corpus/reference/company-data-cards.md:112 |
| Deutsche Telekom, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:307 | corpus/reference/company-data-cards.md:112 |
| Deutsche Telekom, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:307 | corpus/reference/company-data-cards.md:112 |
| Deutsche Telekom, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:104; corpus/reference/company-data-cards.md:307; corpus/reference/company-data-cards.md:40 | corpus/reference/company-data-cards.md:112 |
| Equinix, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:286 | corpus/reference/company-data-cards.md:294 |
| Equinix, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:287 | corpus/reference/company-data-cards.md:294 |
| Equinix, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:288 | corpus/reference/company-data-cards.md:294 |
| Equinix, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:288; corpus/reference/company-data-cards.md:317; corpus/reference/company-data-cards.md:50 | corpus/reference/company-data-cards.md:296 |
| Orange, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:156 | corpus/reference/company-data-cards.md:164 |
| Orange, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:157 | corpus/reference/company-data-cards.md:164 |
| Orange, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:310 | corpus/reference/company-data-cards.md:166 |
| Orange, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:310 | corpus/reference/company-data-cards.md:166 |
| Orange, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:310 | corpus/reference/company-data-cards.md:166 |
| Orange, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:158 | corpus/reference/company-data-cards.md:164 |
| Orange, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:158; corpus/reference/company-data-cards.md:310; corpus/reference/company-data-cards.md:43 | corpus/reference/company-data-cards.md:166 |
| T-Mobile US, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:315 | corpus/reference/company-data-cards.md:258 |
| T-Mobile US, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:315 | corpus/reference/company-data-cards.md:258 |
| T-Mobile US, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:315 | corpus/reference/company-data-cards.md:258 |
| T-Mobile US, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:315 | corpus/reference/company-data-cards.md:258 |
| T-Mobile US, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:250; corpus/reference/company-data-cards.md:315; corpus/reference/company-data-cards.md:48 | corpus/reference/company-data-cards.md:258 |
| TIM, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:194 | corpus/reference/company-data-cards.md:202 |
| TIM, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:195 | corpus/reference/company-data-cards.md:202 |
| TIM, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:312 | corpus/reference/company-data-cards.md:204 |
| TIM, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:312 | corpus/reference/company-data-cards.md:204 |
| TIM, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:312 | corpus/reference/company-data-cards.md:204 |
| TIM, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:312 | corpus/reference/company-data-cards.md:204 |
| TIM, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:196 | corpus/reference/company-data-cards.md:202 |
| TIM, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:196; corpus/reference/company-data-cards.md:312; corpus/reference/company-data-cards.md:45 | corpus/reference/company-data-cards.md:204 |
| Telefónica, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:309 | corpus/reference/company-data-cards.md:148 |
| Telefónica, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:309 | corpus/reference/company-data-cards.md:148 |
| Telefónica, 2025, Category 15 share | - | corpus/reference/company-data-cards.md:309 | corpus/reference/company-data-cards.md:148 |
| Telefónica, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:309 | corpus/reference/company-data-cards.md:148 |
| Telefónica, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:140; corpus/reference/company-data-cards.md:309; corpus/reference/company-data-cards.md:42 | corpus/reference/company-data-cards.md:148 |
| Verizon, 2023, Scope 1+2 (market) | - | corpus/reference/company-data-cards.md:230 | corpus/reference/company-data-cards.md:242 |
| Verizon, 2023, Scope 2 location | - | corpus/reference/company-data-cards.md:230 | corpus/reference/company-data-cards.md:238 |
| Verizon, 2024, Scope 2 location | - | corpus/reference/company-data-cards.md:231 | corpus/reference/company-data-cards.md:238 |
| Verizon, 2025, Category 1 share | - | corpus/reference/company-data-cards.md:314 | corpus/reference/company-data-cards.md:240 |
| Verizon, 2025, Category 1+2 share | - | corpus/reference/company-data-cards.md:314 | corpus/reference/company-data-cards.md:240 |
| Verizon, 2025, Category 2 share | - | corpus/reference/company-data-cards.md:314 | corpus/reference/company-data-cards.md:240 |
| Verizon, 2025, Scope 1+2 (market) | - | corpus/reference/company-data-cards.md:232 | corpus/reference/company-data-cards.md:242 |
| Verizon, 2025, Scope 2 location | - | corpus/reference/company-data-cards.md:232 | corpus/reference/company-data-cards.md:238 |
| Verizon, 2025, Scope 3 share | - | corpus/reference/company-data-cards.md:232; corpus/reference/company-data-cards.md:314; corpus/reference/company-data-cards.md:47 | corpus/reference/company-data-cards.md:240 |
| Vodafone, FY25, Category 15 share | - | corpus/reference/company-data-cards.md:308 | corpus/reference/company-data-cards.md:130 |
| Vodafone, FY25, Scope 3 share | - | corpus/reference/company-data-cards.md:122; corpus/reference/company-data-cards.md:308; corpus/reference/company-data-cards.md:41 | corpus/reference/company-data-cards.md:130 |
| Telenor Scope 3 total 1 097 573 (s3-01) | s3-01 | docs/research/operators-scope3-2025.md:7 | - |
| Telia Scope 3 total 579 277 (s3-02) | s3-02 | docs/research/operators-scope3-2025.md:8 | - |
| Tele2 Scope 3 total 240 827 (s3-03) | s3-03 | docs/research/operators-scope3-2025.md:10 | - |
| Chunghwa Scope 3 total 1 706 690 (s3-05) | s3-05 | docs/research/operators-scope3-2025.md:11 | - |
| 1.162 mtco2e | - | corpus/reference/company-data-cards.md:47 | corpus/reference/company-data-cards.md:242 |
| 115 mtco2e | - | corpus/reference/verification.md:104; corpus/reference/verification.md:244 | corpus/reference/company-data-cards.md:302; corpus/reference/company-data-cards.md:32 |
| 16 mtco2e | - | corpus/reference/verification.md:128; corpus/reference/verification.md:247 | corpus/13-renewables-self-generation.md:80 |
| 160 mtco2e | - | corpus/reference/verification.md:176; corpus/reference/verification.md:253 | corpus/14-circular-economy.md:66 |
| 20 mtco2e | - | corpus/reference/verification.md:177; corpus/reference/verification.md:253 | corpus/14-circular-economy.md:66 |
| 29.5 mtco2e | - | corpus/reference/verification.md:183; corpus/reference/verification.md:249 | corpus/00-telecom-value-chain.md:68 |
| 3.835 mtco2e | - | corpus/reference/company-data-cards.md:46 | corpus/reference/company-data-cards.md:222 |
| 310 mtco2e | - | corpus/reference/verification.md:106; corpus/reference/verification.md:244 | corpus/reference/company-data-cards.md:302; corpus/reference/company-data-cards.md:32 |
| 7.832 mtco2e | - | corpus/reference/company-data-cards.md:46; corpus/reference/company-data-cards.md:64 | corpus/reference/company-data-cards.md:224 |

## Not comparable quantities

| Quantity | Reason | Places |
|---|---|---|
| 0.03682 kgco2e per kwh [c3-01, cr-12, ef-07, vr-10] | occurs only in prose; no table occurrence to compare | corpus/04-emission-factors.md:56 (prose); corpus/07-cat3-fuel-energy-related.md:55 (prose); corpus/reference/verification.md:207 (prose) |
| 0.07835 kgco2e per tonne-kilometre [s3-19] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 0.15282 kgco2e per passenger-kilometre [s3-23] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 0.16591 kgco2e per vehicle-kilometre [vr-09] | occurs only in tables; no prose occurrence to compare | corpus/reference/verification.md:52 (table) |
| 0.5 mwh per site [cr-61] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 0.61101 kgco2e per litre [c3-03, cr-11, ef-08, vr-11] | occurs only in prose; no table occurrence to compare | corpus/04-emission-factors.md:56 (prose); corpus/07-cat3-fuel-energy-related.md:55 (prose); corpus/20-calculation-recipes.md:54 (prose); corpus/reference/verification.md:207 (prose) |
| 1.9 mwh per site [cr-60] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 100 tco2e [bib-02, eq-18] | the 100 tCO2e figure is a rounding precision, not a measured quantity; the summary already records eq-18/bib-02 as mismatch | corpus/reference/bibliography.md:411 (prose); corpus/reference/company-data-cards.md:28 (prose); corpus/reference/company-data-cards.md:290 (prose); corpus/reference/company-data-cards.md:294 (prose); corpus/reference/company-data-cards.md:347 (prose) |
| 10141734 tco2e [dt-01] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:110 (prose) |
| 102 mwh [cr-83] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:138 (prose) |
| 1097573 tco2e [s3-01] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 11 mwh per site [cr-58] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:138 (prose) |
| 113801 sites [cr-64] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 1162229 tco2e [vz-06] | occurs only in tables; no prose occurrence to compare | corpus/reference/company-data-cards.md:232 (table) |
| 11999234 tco2e [vz-05] | occurs only in tables; no prose occurrence to compare | corpus/reference/company-data-cards.md:232 (table) |
| 12.5 mwh [cr-82] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:138 (prose) |
| 13161463 tco2e [vz-07] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 1421442 mwh [cr-63] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:138 (prose) |
| 1441900 tco2e [eq-12] | occurs only in tables; no prose occurrence to compare | corpus/reference/company-data-cards.md:287 (table) |
| 1623917 tco2e [eq-15] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:294 (prose) |
| 1706690.1409 tco2e [s3-05] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 17830 tco2e [tef-06] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 18189022 tco2e [vz-04] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:238 (prose) |
| 1862225 tco2e [bt-02] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:184 (prose); corpus/reference/company-data-cards.md:329 (prose) |
| 1888096 tco2e [eq-16] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:294 (prose) |
| 2 mwh per site [cr-59] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 2.075 kgco2e per litre [vr-06] | occurs only in tables; no prose occurrence to compare | corpus/reference/verification.md:202 (table) |
| 2005643 tco2e [tef-05] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 2025399.85 tco2e [tim-01] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:202 (prose) |
| 207907 tco2e [bt-05] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:184 (prose) |
| 2170925.37 tco2e [tim-02] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:202 (prose) |
| 220544 tco2e [bt-06] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:184 (prose) |
| 225138 tco2e [bt-03] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:184 (prose); corpus/reference/company-data-cards.md:329 (prose) |
| 234018 tco2e [eq-14] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:294 (prose) |
| 240827 tco2e [s3-03] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 2691172 tco2e [bt-07] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:186 (prose) |
| 2817939 tco2e [tef-07] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 290 twh [vr-12] | occurs only in tables; no prose occurrence to compare | corpus/reference/verification.md:130 (table) |
| 2947371 tco2e [tef-08] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 297577.28 tco2e [cx-04] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:274 (prose); corpus/reference/company-data-cards.md:276 (prose) |
| 30161 tco2e [eq-13] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:294 (prose) |
| 3345937 tco2e [bt-09] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:186 (prose) |
| 3426268 mwh [cr-69] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:138 (prose) |
| 35060 tco2e [tef-04] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:150 (prose) |
| 37590 towers [cr-67] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 3833903 mwh [cr-66] | occurs only in prose; no table occurrence to compare | corpus/20-calculation-recipes.md:138 (prose) |
| 414708.87 tco2e [cx-03] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:274 (prose) |
| 520.58 kgco2e per tonne [s3-11, s3-12] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 53.1 mwh per site [cr-62] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 5392175 tco2e [s3-04] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 579277 tco2e [s3-02] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 59111 tco2e [bt-01] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:182 (prose) |
| 6.61 mtco2e [vod-01] | occurs only in tables; no prose occurrence to compare | corpus/reference/company-data-cards.md:122 (table); corpus/reference/company-data-cards.md:41 (table); corpus/reference/company-data-cards.md:59 (table) |
| 654765 tco2e [bt-08] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:186 (prose) |
| 7831938 tco2e [att-04] | occurs only in prose; no table occurrence to compare | corpus/reference/company-data-cards.md:224 (prose) |
| 9.00687 kgco2e per tonne [s3-06, s3-07, s3-08] | the unit is carried by the table header or the sentence, so the token scan finds no occurrence with value and unit together | - |
| 115 mtco2e | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 310 mtco2e | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 37% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 15% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 4% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 1.4% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 160 mtco2e | the verification row states a range, not one value | - |
| 33% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 45% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| 7% (percent, verification section 4.1) | the verification restatement has no prose occurrence with this value and unit in the referenced chapter | - |
| AT&T, 2023, Scope 1+2 (market) | occurs only in tables; table value(s) 4228354 have no ledger row | corpus/reference/company-data-cards.md:212 (table-three-year); corpus/reference/company-data-cards.md:212 (table-three-year, inventory) |
| AT&T, 2023, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:212 (table-three-year); corpus/reference/company-data-cards.md:212 (table-three-year, inventory) |
| AT&T, 2023, Total | occurs only in tables; table value(s) 15233085 have no ledger row | corpus/reference/company-data-cards.md:212 (table-three-year); corpus/reference/company-data-cards.md:212 (table-three-year, inventory) |
| AT&T, 2024, Scope 1+2 (market) | occurs only in tables; table value(s) 4148777 have no ledger row | corpus/reference/company-data-cards.md:213 (table-three-year); corpus/reference/company-data-cards.md:213 (table-three-year, inventory) |
| AT&T, 2024, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:213 (table-three-year); corpus/reference/company-data-cards.md:213 (table-three-year, inventory) |
| AT&T, 2024, Total | occurs only in tables; table value(s) 12689148 have no ledger row | corpus/reference/company-data-cards.md:213 (table-three-year); corpus/reference/company-data-cards.md:213 (table-three-year, inventory) |
| AT&T, 2025, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:46 (table-summary); corpus/reference/company-data-cards.md:46 (table-summary, inventory) |
| AT&T, 2025, Scope 1+2 (market) | occurs only in tables; table value(s) 3834951 have no ledger row | corpus/reference/company-data-cards.md:214 (table-three-year); corpus/reference/company-data-cards.md:214 (table-three-year, inventory) |
| AT&T, 2025, Scope 3 | the occurrences carry different tags (inventory, sum of category lines); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:214 (table-three-year, inventory); corpus/reference/company-data-cards.md:224 (prose, inventory); corpus/reference/company-data-cards.md:224 (prose, sum of category lines); corpus/reference/company-data-cards.md:313 (table-gsma, inventory); corpus/reference/company-data-cards.md:46 (table-summary, inventory); corpus/reference/company-data-cards.md:64 (table-target, inventory) |
| AT&T, 2025, Total | occurs only in tables; table value(s) 11666888 have no ledger row | corpus/reference/company-data-cards.md:214 (table-three-year); corpus/reference/company-data-cards.md:214 (table-three-year, inventory) |
| BT Group, FY23, Scope 1+2 (location) | occurs only in tables; table value(s) 681719 have no ledger row | corpus/reference/company-data-cards.md:174 (table-three-year); corpus/reference/company-data-cards.md:174 (table-three-year, inventory) |
| BT Group, FY23, Scope 3 | occurs only in tables; table value(s) 3360519 have no ledger row | corpus/reference/company-data-cards.md:174 (table-three-year); corpus/reference/company-data-cards.md:174 (table-three-year, inventory) |
| BT Group, FY23, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:174 (table-three-year); corpus/reference/company-data-cards.md:174 (table-three-year, inventory) |
| BT Group, FY23, Total | occurs only in tables; table value(s) 4042238 have no ledger row | corpus/reference/company-data-cards.md:174 (table-three-year); corpus/reference/company-data-cards.md:174 (table-three-year, inventory) |
| BT Group, FY24, Scope 1+2 (location) | occurs only in tables; table value(s) 680353 have no ledger row | corpus/reference/company-data-cards.md:175 (table-three-year); corpus/reference/company-data-cards.md:175 (table-three-year, inventory) |
| BT Group, FY24, Scope 3 | occurs only in tables; table value(s) 3132656 have no ledger row | corpus/reference/company-data-cards.md:175 (table-three-year); corpus/reference/company-data-cards.md:175 (table-three-year, inventory) |
| BT Group, FY24, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:175 (table-three-year); corpus/reference/company-data-cards.md:175 (table-three-year, inventory) |
| BT Group, FY24, Total | occurs only in tables; table value(s) 3813009 have no ledger row | corpus/reference/company-data-cards.md:175 (table-three-year); corpus/reference/company-data-cards.md:175 (table-three-year, inventory) |
| BT Group, FY25, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:44 (table-summary); corpus/reference/company-data-cards.md:44 (table-summary, inventory) |
| BT Group, FY25, Scope 1+2 (location) | the occurrences carry different tags (BT-AR-2026 restatement, inventory); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:176 (table-three-year, inventory); corpus/reference/company-data-cards.md:186 (prose, BT-AR-2026 restatement) |
| BT Group, FY25, Scope 3 | the occurrences carry different tags (BT-AR-2026 restatement, inventory); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:176 (table-three-year, inventory); corpus/reference/company-data-cards.md:186 (prose, BT-AR-2026 restatement); corpus/reference/company-data-cards.md:311 (table-gsma, inventory); corpus/reference/company-data-cards.md:44 (table-summary, inventory); corpus/reference/company-data-cards.md:62 (table-target, inventory) |
| BT Group, FY25, Total | the occurrences carry different tags (BT-AR-2026 restatement, inventory); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:176 (table-three-year, inventory); corpus/reference/company-data-cards.md:186 (prose, BT-AR-2026 restatement) |
| Cellnex, 2023, Scope 1+2 (market) | occurs only in tables; table value(s) 42227 have no ledger row | corpus/reference/company-data-cards.md:266 (table-three-year); corpus/reference/company-data-cards.md:266 (table-three-year, inventory) |
| Cellnex, 2023, Scope 2 location | occurs only in tables | corpus/reference/company-data-cards.md:266 (table-three-year); corpus/reference/company-data-cards.md:266 (table-three-year, inventory) |
| Cellnex, 2023, Scope 3 | occurs only in tables; table value(s) 414709 have no ledger row | corpus/reference/company-data-cards.md:266 (table-three-year); corpus/reference/company-data-cards.md:266 (table-three-year, inventory) |
| Cellnex, 2023, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:266 (table-three-year); corpus/reference/company-data-cards.md:266 (table-three-year, inventory) |
| Cellnex, 2023, Total | occurs only in tables | corpus/reference/company-data-cards.md:266 (table-three-year); corpus/reference/company-data-cards.md:266 (table-three-year, inventory) |
| Cellnex, 2024, Scope 1+2 (market) | occurs only in tables; table value(s) 20541 have no ledger row | corpus/reference/company-data-cards.md:267 (table-three-year); corpus/reference/company-data-cards.md:267 (table-three-year, inventory) |
| Cellnex, 2024, Scope 2 location | occurs only in tables | corpus/reference/company-data-cards.md:267 (table-three-year); corpus/reference/company-data-cards.md:267 (table-three-year, inventory) |
| Cellnex, 2024, Scope 3 | occurs only in tables | corpus/reference/company-data-cards.md:267 (table-three-year); corpus/reference/company-data-cards.md:267 (table-three-year, inventory) |
| Cellnex, 2024, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:267 (table-three-year); corpus/reference/company-data-cards.md:267 (table-three-year, inventory) |
| Cellnex, 2024, Total | occurs only in tables | corpus/reference/company-data-cards.md:267 (table-three-year); corpus/reference/company-data-cards.md:267 (table-three-year, inventory) |
| Cellnex, 2025, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:49 (table-summary); corpus/reference/company-data-cards.md:49 (table-summary, inventory) |
| Cellnex, 2025, Scope 1+2 (market) | occurs only in tables; table value(s) 5165 have no ledger row | corpus/reference/company-data-cards.md:268 (table-three-year); corpus/reference/company-data-cards.md:268 (table-three-year, inventory) |
| Cellnex, 2025, Scope 3 | occurs only in tables; table value(s) 603073 have no ledger row | corpus/reference/company-data-cards.md:268 (table-three-year); corpus/reference/company-data-cards.md:268 (table-three-year, inventory); corpus/reference/company-data-cards.md:316 (table-gsma); corpus/reference/company-data-cards.md:316 (table-gsma, inventory); corpus/reference/company-data-cards.md:49 (table-summary); corpus/reference/company-data-cards.md:49 (table-summary, inventory); corpus/reference/company-data-cards.md:67 (table-target); corpus/reference/company-data-cards.md:67 (table-target, inventory) |
| Cellnex, 2025, Total | occurs only in tables; table value(s) 608238 have no ledger row | corpus/reference/company-data-cards.md:268 (table-three-year); corpus/reference/company-data-cards.md:268 (table-three-year, inventory) |
| Deutsche Telekom, 2023, Scope 1+2 (market) | occurs only in tables; table value(s) 257559 have no ledger row | corpus/reference/company-data-cards.md:102 (table-three-year); corpus/reference/company-data-cards.md:102 (table-three-year, inventory) |
| Deutsche Telekom, 2023, Scope 2 location | occurs only in tables | corpus/reference/company-data-cards.md:102 (table-three-year); corpus/reference/company-data-cards.md:102 (table-three-year, inventory) |
| Deutsche Telekom, 2023, Scope 3 | occurs only in tables; table value(s) 10360124 have no ledger row | corpus/reference/company-data-cards.md:102 (table-three-year); corpus/reference/company-data-cards.md:102 (table-three-year, inventory) |
| Deutsche Telekom, 2023, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:102 (table-three-year); corpus/reference/company-data-cards.md:102 (table-three-year, inventory) |
| Deutsche Telekom, 2023, Total | occurs only in tables; table value(s) 10617683 have no ledger row | corpus/reference/company-data-cards.md:102 (table-three-year); corpus/reference/company-data-cards.md:102 (table-three-year, inventory) |
| Deutsche Telekom, 2024, Scope 1+2 (market) | occurs only in tables; table value(s) 252568 have no ledger row | corpus/reference/company-data-cards.md:103 (table-three-year); corpus/reference/company-data-cards.md:103 (table-three-year, inventory) |
| Deutsche Telekom, 2024, Scope 2 location | occurs only in tables | corpus/reference/company-data-cards.md:103 (table-three-year); corpus/reference/company-data-cards.md:103 (table-three-year, inventory) |
| Deutsche Telekom, 2024, Scope 3 | occurs only in tables | corpus/reference/company-data-cards.md:103 (table-three-year); corpus/reference/company-data-cards.md:103 (table-three-year, inventory) |
| Deutsche Telekom, 2024, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:103 (table-three-year); corpus/reference/company-data-cards.md:103 (table-three-year, inventory) |
| Deutsche Telekom, 2024, Total | occurs only in tables; table value(s) 9986103 have no ledger row | corpus/reference/company-data-cards.md:103 (table-three-year); corpus/reference/company-data-cards.md:103 (table-three-year, inventory) |
| Deutsche Telekom, 2025, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:40 (table-summary); corpus/reference/company-data-cards.md:40 (table-summary, inventory) |
| Deutsche Telekom, 2025, Scope 1+2 (market) | occurs only in tables; table value(s) 240165 have no ledger row | corpus/reference/company-data-cards.md:104 (table-three-year); corpus/reference/company-data-cards.md:104 (table-three-year, inventory) |
| Deutsche Telekom, 2025, Scope 2 location | occurs only in tables | corpus/reference/company-data-cards.md:104 (table-three-year); corpus/reference/company-data-cards.md:104 (table-three-year, inventory) |
| Deutsche Telekom, 2025, Scope 3 | occurs only in tables; table value(s) 8507234 have no ledger row | corpus/reference/company-data-cards.md:104 (table-three-year); corpus/reference/company-data-cards.md:104 (table-three-year, inventory); corpus/reference/company-data-cards.md:307 (table-gsma); corpus/reference/company-data-cards.md:307 (table-gsma, inventory); corpus/reference/company-data-cards.md:40 (table-summary); corpus/reference/company-data-cards.md:40 (table-summary, inventory); corpus/reference/company-data-cards.md:58 (table-target); corpus/reference/company-data-cards.md:58 (table-target, inventory) |
| Deutsche Telekom, 2025, Total | occurs only in tables; table value(s) 8747399 have no ledger row | corpus/reference/company-data-cards.md:104 (table-three-year); corpus/reference/company-data-cards.md:104 (table-three-year, inventory) |
| Equinix, 2023, Scope 1+2 (market) | occurs only in tables | corpus/reference/company-data-cards.md:286 (table-three-year); corpus/reference/company-data-cards.md:286 (table-three-year, inventory) |
| Equinix, 2023, Scope 3 | occurs only in tables; table value(s) 1234100 have no ledger row | corpus/reference/company-data-cards.md:286 (table-three-year); corpus/reference/company-data-cards.md:286 (table-three-year, inventory) |
| Equinix, 2023, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:286 (table-three-year); corpus/reference/company-data-cards.md:286 (table-three-year, inventory) |
| Equinix, 2023, Total | occurs only in tables; table value(s) 1508100 have no ledger row | corpus/reference/company-data-cards.md:286 (table-three-year); corpus/reference/company-data-cards.md:286 (table-three-year, inventory) |
| Equinix, 2024, Scope 1+2 (market) | occurs only in tables | corpus/reference/company-data-cards.md:287 (table-three-year); corpus/reference/company-data-cards.md:287 (table-three-year, inventory) |
| Equinix, 2024, Scope 3 | occurs only in tables | corpus/reference/company-data-cards.md:287 (table-three-year); corpus/reference/company-data-cards.md:287 (table-three-year, inventory) |
| Equinix, 2024, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:287 (table-three-year); corpus/reference/company-data-cards.md:287 (table-three-year, inventory) |
| Equinix, 2024, Total | occurs only in tables | corpus/reference/company-data-cards.md:287 (table-three-year); corpus/reference/company-data-cards.md:287 (table-three-year, inventory) |
| Equinix, 2025, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:50 (table-summary); corpus/reference/company-data-cards.md:50 (table-summary, inventory) |
| Equinix, 2025, Scope 1+2 (market) | occurs only in tables | corpus/reference/company-data-cards.md:288 (table-three-year); corpus/reference/company-data-cards.md:288 (table-three-year, inventory) |
| Equinix, 2025, Scope 3 | the occurrences carry different tags (inventory, inventory (report, tonne precision)); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:288 (table-three-year, inventory); corpus/reference/company-data-cards.md:294 (prose, inventory (report, tonne precision)); corpus/reference/company-data-cards.md:317 (table-gsma, inventory); corpus/reference/company-data-cards.md:50 (table-summary, inventory); corpus/reference/company-data-cards.md:68 (table-target, inventory) |
| Equinix, 2025, Total | the occurrences carry different tags (inventory, inventory (report, tonne precision)); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:288 (table-three-year, inventory); corpus/reference/company-data-cards.md:294 (prose, inventory (report, tonne precision)) |
| Orange, 2023, Scope 1+2 (market) | occurs only in tables; table value(s) 981036 have no ledger row | corpus/reference/company-data-cards.md:156 (table-three-year); corpus/reference/company-data-cards.md:156 (table-three-year, inventory) |
| Orange, 2023, Scope 3 | occurs only in tables; table value(s) 4742048 have no ledger row | corpus/reference/company-data-cards.md:156 (table-three-year); corpus/reference/company-data-cards.md:156 (table-three-year, inventory) |
| Orange, 2023, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:156 (table-three-year); corpus/reference/company-data-cards.md:156 (table-three-year, inventory) |
| Orange, 2023, Total | occurs only in tables; table value(s) 5723084 have no ledger row | corpus/reference/company-data-cards.md:156 (table-three-year); corpus/reference/company-data-cards.md:156 (table-three-year, inventory) |
| Orange, 2024, Scope 1+2 (market) | occurs only in tables; table value(s) 1030064 have no ledger row | corpus/reference/company-data-cards.md:157 (table-three-year); corpus/reference/company-data-cards.md:157 (table-three-year, inventory) |
| Orange, 2024, Scope 3 | occurs only in tables; table value(s) 4330724 have no ledger row | corpus/reference/company-data-cards.md:157 (table-three-year); corpus/reference/company-data-cards.md:157 (table-three-year, inventory) |
| Orange, 2024, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:157 (table-three-year); corpus/reference/company-data-cards.md:157 (table-three-year, inventory) |
| Orange, 2024, Total | occurs only in tables; table value(s) 5360789 have no ledger row | corpus/reference/company-data-cards.md:157 (table-three-year); corpus/reference/company-data-cards.md:157 (table-three-year, inventory) |
| Orange, 2025, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:43 (table-summary); corpus/reference/company-data-cards.md:43 (table-summary, inventory) |
| Orange, 2025, Scope 1+2 (market) | occurs only in tables; table value(s) 851608 have no ledger row | corpus/reference/company-data-cards.md:158 (table-three-year); corpus/reference/company-data-cards.md:158 (table-three-year, inventory) |
| Orange, 2025, Scope 3 | occurs only in tables; table value(s) 4054932 have no ledger row | corpus/reference/company-data-cards.md:158 (table-three-year); corpus/reference/company-data-cards.md:158 (table-three-year, inventory); corpus/reference/company-data-cards.md:310 (table-gsma); corpus/reference/company-data-cards.md:310 (table-gsma, inventory); corpus/reference/company-data-cards.md:43 (table-summary); corpus/reference/company-data-cards.md:43 (table-summary, inventory); corpus/reference/company-data-cards.md:61 (table-target); corpus/reference/company-data-cards.md:61 (table-target, inventory) |
| Orange, 2025, Total | occurs only in tables; table value(s) 4906540 have no ledger row | corpus/reference/company-data-cards.md:158 (table-three-year); corpus/reference/company-data-cards.md:158 (table-three-year, inventory) |
| T-Mobile US, 2023, Scope 1+2 (market) | occurs only in tables; table value(s) 289364 have no ledger row | corpus/reference/company-data-cards.md:248 (table-three-year); corpus/reference/company-data-cards.md:248 (table-three-year, inventory) |
| T-Mobile US, 2023, Scope 3 | occurs only in tables; table value(s) 5747794 have no ledger row | corpus/reference/company-data-cards.md:248 (table-three-year); corpus/reference/company-data-cards.md:248 (table-three-year, inventory) |
| T-Mobile US, 2023, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:248 (table-three-year); corpus/reference/company-data-cards.md:248 (table-three-year, inventory) |
| T-Mobile US, 2023, Total | occurs only in tables | corpus/reference/company-data-cards.md:248 (table-three-year); corpus/reference/company-data-cards.md:248 (table-three-year, inventory) |
| T-Mobile US, 2024, Scope 1+2 (market) | occurs only in tables; table value(s) 251298 have no ledger row | corpus/reference/company-data-cards.md:249 (table-three-year); corpus/reference/company-data-cards.md:249 (table-three-year, inventory) |
| T-Mobile US, 2024, Scope 3 | occurs only in tables; table value(s) 5073675 have no ledger row | corpus/reference/company-data-cards.md:249 (table-three-year); corpus/reference/company-data-cards.md:249 (table-three-year, inventory) |
| T-Mobile US, 2024, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:249 (table-three-year); corpus/reference/company-data-cards.md:249 (table-three-year, inventory) |
| T-Mobile US, 2024, Total | occurs only in tables; table value(s) 5324973 have no ledger row | corpus/reference/company-data-cards.md:249 (table-three-year); corpus/reference/company-data-cards.md:249 (table-three-year, inventory) |
| T-Mobile US, 2025, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:48 (table-summary); corpus/reference/company-data-cards.md:48 (table-summary, inventory) |
| T-Mobile US, 2025, Scope 1+2 (market) | occurs only in tables; table value(s) 94243 have no ledger row | corpus/reference/company-data-cards.md:250 (table-three-year); corpus/reference/company-data-cards.md:250 (table-three-year, inventory) |
| T-Mobile US, 2025, Scope 2 location | occurs only in tables | corpus/reference/company-data-cards.md:250 (table-three-year); corpus/reference/company-data-cards.md:250 (table-three-year, inventory) |
| T-Mobile US, 2025, Scope 3 | occurs only in tables; table value(s) 4991221 have no ledger row | corpus/reference/company-data-cards.md:250 (table-three-year); corpus/reference/company-data-cards.md:250 (table-three-year, inventory); corpus/reference/company-data-cards.md:315 (table-gsma); corpus/reference/company-data-cards.md:315 (table-gsma, inventory); corpus/reference/company-data-cards.md:48 (table-summary); corpus/reference/company-data-cards.md:48 (table-summary, inventory); corpus/reference/company-data-cards.md:66 (table-target); corpus/reference/company-data-cards.md:66 (table-target, inventory) |
| T-Mobile US, 2025, Total | occurs only in tables; table value(s) 5085464 have no ledger row | corpus/reference/company-data-cards.md:250 (table-three-year); corpus/reference/company-data-cards.md:250 (table-three-year, inventory) |
| TIM, 2023, Scope 1+2 (market) | occurs only in tables; table value(s) 336687 have no ledger row | corpus/reference/company-data-cards.md:194 (table-three-year); corpus/reference/company-data-cards.md:194 (table-three-year, inventory) |
| TIM, 2023, Scope 3 | occurs only in tables; table value(s) 1928756 have no ledger row | corpus/reference/company-data-cards.md:194 (table-three-year); corpus/reference/company-data-cards.md:194 (table-three-year, inventory) |
| TIM, 2023, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:194 (table-three-year); corpus/reference/company-data-cards.md:194 (table-three-year, inventory) |
| TIM, 2023, Total | occurs only in tables; table value(s) 2265443 have no ledger row | corpus/reference/company-data-cards.md:194 (table-three-year); corpus/reference/company-data-cards.md:194 (table-three-year, inventory) |
| TIM, 2024, Scope 1+2 (market) | occurs only in tables; table value(s) 152944 have no ledger row | corpus/reference/company-data-cards.md:195 (table-three-year); corpus/reference/company-data-cards.md:195 (table-three-year, inventory) |
| TIM, 2024, Scope 3 | occurs only in tables; table value(s) 2170925 have no ledger row | corpus/reference/company-data-cards.md:195 (table-three-year); corpus/reference/company-data-cards.md:195 (table-three-year, inventory) |
| TIM, 2024, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:195 (table-three-year); corpus/reference/company-data-cards.md:195 (table-three-year, inventory) |
| TIM, 2024, Total | occurs only in tables; table value(s) 2323869 have no ledger row | corpus/reference/company-data-cards.md:195 (table-three-year); corpus/reference/company-data-cards.md:195 (table-three-year, inventory) |
| TIM, 2025, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:45 (table-summary); corpus/reference/company-data-cards.md:45 (table-summary, inventory) |
| TIM, 2025, Scope 1+2 (market) | occurs only in tables | corpus/reference/company-data-cards.md:196 (table-three-year); corpus/reference/company-data-cards.md:196 (table-three-year, inventory) |
| TIM, 2025, Scope 3 | the occurrences carry different tags (inventory, plan); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:196 (table-three-year, inventory); corpus/reference/company-data-cards.md:312 (table-gsma, inventory); corpus/reference/company-data-cards.md:45 (table-summary, inventory); corpus/reference/company-data-cards.md:63 (table-target, plan) |
| TIM, 2025, Total | the occurrences carry different tags (inventory, plan); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:196 (table-three-year, inventory); corpus/reference/company-data-cards.md:63 (table-target, plan) |
| Telefónica, 2023, Scope 1+2 (market) | occurs only in tables; table value(s) 337119 have no ledger row | corpus/reference/company-data-cards.md:138 (table-three-year); corpus/reference/company-data-cards.md:138 (table-three-year, inventory) |
| Telefónica, 2023, Scope 2 location | occurs only in tables | corpus/reference/company-data-cards.md:138 (table-three-year); corpus/reference/company-data-cards.md:138 (table-three-year, inventory) |
| Telefónica, 2023, Scope 3 | occurs only in tables; table value(s) 1970583 have no ledger row | corpus/reference/company-data-cards.md:138 (table-three-year); corpus/reference/company-data-cards.md:138 (table-three-year, inventory) |
| Telefónica, 2023, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:138 (table-three-year); corpus/reference/company-data-cards.md:138 (table-three-year, inventory) |
| Telefónica, 2023, Total | occurs only in tables; table value(s) 2307702 have no ledger row | corpus/reference/company-data-cards.md:138 (table-three-year); corpus/reference/company-data-cards.md:138 (table-three-year, inventory) |
| Telefónica, 2024, Scope 1+2 (market) | occurs only in tables; table value(s) 150500 have no ledger row | corpus/reference/company-data-cards.md:139 (table-three-year); corpus/reference/company-data-cards.md:139 (table-three-year, inventory) |
| Telefónica, 2024, Scope 2 location | occurs only in tables | corpus/reference/company-data-cards.md:139 (table-three-year); corpus/reference/company-data-cards.md:139 (table-three-year, inventory) |
| Telefónica, 2024, Scope 3 | occurs only in tables; table value(s) 2775774 have no ledger row | corpus/reference/company-data-cards.md:139 (table-three-year); corpus/reference/company-data-cards.md:139 (table-three-year, inventory) |
| Telefónica, 2024, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:139 (table-three-year); corpus/reference/company-data-cards.md:139 (table-three-year, inventory) |
| Telefónica, 2024, Total | occurs only in tables; table value(s) 2926275 have no ledger row | corpus/reference/company-data-cards.md:139 (table-three-year); corpus/reference/company-data-cards.md:139 (table-three-year, inventory) |
| Telefónica, 2025, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:42 (table-summary); corpus/reference/company-data-cards.md:42 (table-summary, inventory) |
| Telefónica, 2025, Scope 1+2 (market) | occurs only in tables; table value(s) 129432 have no ledger row | corpus/reference/company-data-cards.md:140 (table-three-year); corpus/reference/company-data-cards.md:140 (table-three-year, inventory) |
| Telefónica, 2025, Scope 2 location | occurs only in tables | corpus/reference/company-data-cards.md:140 (table-three-year); corpus/reference/company-data-cards.md:140 (table-three-year, inventory) |
| Telefónica, 2025, Scope 3 | the occurrences carry different tags (including categories 5, 12 and 14, inventory); the card prose states the perimeter, vintage or derivation difference, so the values are not the same quantity | corpus/reference/company-data-cards.md:140 (table-three-year, inventory); corpus/reference/company-data-cards.md:150 (prose, including categories 5, 12 and 14); corpus/reference/company-data-cards.md:309 (table-gsma, inventory); corpus/reference/company-data-cards.md:42 (table-summary, inventory); corpus/reference/company-data-cards.md:60 (table-target, inventory) |
| Telefónica, 2025, Total | occurs only in tables; table value(s) 2929541 have no ledger row | corpus/reference/company-data-cards.md:140 (table-three-year); corpus/reference/company-data-cards.md:140 (table-three-year, inventory) |
| Verizon, 2023, Scope 3 | occurs only in tables; table value(s) 15124184 have no ledger row | corpus/reference/company-data-cards.md:230 (table-three-year); corpus/reference/company-data-cards.md:230 (table-three-year, inventory) |
| Verizon, 2023, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:230 (table-three-year); corpus/reference/company-data-cards.md:230 (table-three-year, inventory) |
| Verizon, 2023, Total | occurs only in tables; table value(s) 17589032 have no ledger row | corpus/reference/company-data-cards.md:230 (table-three-year); corpus/reference/company-data-cards.md:230 (table-three-year, inventory) |
| Verizon, 2024, Scope 1+2 (market) | occurs only in tables; table value(s) 1724394 have no ledger row | corpus/reference/company-data-cards.md:231 (table-three-year); corpus/reference/company-data-cards.md:231 (table-three-year, inventory) |
| Verizon, 2024, Scope 3 | occurs only in tables; table value(s) 13743238 have no ledger row | corpus/reference/company-data-cards.md:231 (table-three-year); corpus/reference/company-data-cards.md:231 (table-three-year, inventory) |
| Verizon, 2024, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:231 (table-three-year); corpus/reference/company-data-cards.md:231 (table-three-year, inventory) |
| Verizon, 2024, Total | occurs only in tables; table value(s) 15467632 have no ledger row | corpus/reference/company-data-cards.md:231 (table-three-year); corpus/reference/company-data-cards.md:231 (table-three-year, inventory) |
| Verizon, 2025, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:47 (table-summary); corpus/reference/company-data-cards.md:47 (table-summary, inventory) |
| Verizon, 2025, Scope 3 | occurs only in tables | corpus/reference/company-data-cards.md:232 (table-three-year); corpus/reference/company-data-cards.md:232 (table-three-year, inventory); corpus/reference/company-data-cards.md:314 (table-gsma); corpus/reference/company-data-cards.md:314 (table-gsma, inventory); corpus/reference/company-data-cards.md:47 (table-summary); corpus/reference/company-data-cards.md:47 (table-summary, inventory); corpus/reference/company-data-cards.md:65 (table-target); corpus/reference/company-data-cards.md:65 (table-target, inventory) |
| Verizon, 2025, Total | occurs only in tables | corpus/reference/company-data-cards.md:232 (table-three-year); corpus/reference/company-data-cards.md:232 (table-three-year, inventory) |
| Vodafone, FY23, Scope 1+2 (market) | occurs only in tables; table value(s) 920000.00 have no ledger row | corpus/reference/company-data-cards.md:120 (table-three-year); corpus/reference/company-data-cards.md:120 (table-three-year, inventory) |
| Vodafone, FY23, Scope 3 | occurs only in tables; table value(s) 8210000.00 have no ledger row | corpus/reference/company-data-cards.md:120 (table-three-year); corpus/reference/company-data-cards.md:120 (table-three-year, inventory) |
| Vodafone, FY23, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:120 (table-three-year); corpus/reference/company-data-cards.md:120 (table-three-year, inventory) |
| Vodafone, FY23, Total | occurs only in tables; table value(s) 9130000.00 have no ledger row | corpus/reference/company-data-cards.md:120 (table-three-year); corpus/reference/company-data-cards.md:120 (table-three-year, inventory) |
| Vodafone, FY24, Scope 1+2 (market) | occurs only in tables; table value(s) 690000.00 have no ledger row | corpus/reference/company-data-cards.md:121 (table-three-year); corpus/reference/company-data-cards.md:121 (table-three-year, inventory) |
| Vodafone, FY24, Scope 3 | occurs only in tables; table value(s) 7170000.00 have no ledger row | corpus/reference/company-data-cards.md:121 (table-three-year); corpus/reference/company-data-cards.md:121 (table-three-year, inventory) |
| Vodafone, FY24, Scope 3 share | occurs only in tables | corpus/reference/company-data-cards.md:121 (table-three-year); corpus/reference/company-data-cards.md:121 (table-three-year, inventory) |
| Vodafone, FY24, Total | occurs only in tables; table value(s) 7860000.00 have no ledger row | corpus/reference/company-data-cards.md:121 (table-three-year); corpus/reference/company-data-cards.md:121 (table-three-year, inventory) |
| Vodafone, FY25, Scope 1+2 | occurs only in tables | corpus/reference/company-data-cards.md:41 (table-summary); corpus/reference/company-data-cards.md:41 (table-summary, inventory) |
| Vodafone, FY25, Scope 1+2 (market) | occurs only in tables; table value(s) 270000.00 have no ledger row | corpus/reference/company-data-cards.md:122 (table-three-year); corpus/reference/company-data-cards.md:122 (table-three-year, inventory) |
| Vodafone, FY25, Scope 3 | occurs only in tables; table value(s) 6610000.00 have no ledger row | corpus/reference/company-data-cards.md:122 (table-three-year); corpus/reference/company-data-cards.md:122 (table-three-year, inventory); corpus/reference/company-data-cards.md:308 (table-gsma); corpus/reference/company-data-cards.md:308 (table-gsma, inventory); corpus/reference/company-data-cards.md:41 (table-summary); corpus/reference/company-data-cards.md:41 (table-summary, inventory); corpus/reference/company-data-cards.md:59 (table-target); corpus/reference/company-data-cards.md:59 (table-target, inventory) |
| Vodafone, FY25, Total | occurs only in tables; table value(s) 6880000.00 have no ledger row | corpus/reference/company-data-cards.md:122 (table-three-year); corpus/reference/company-data-cards.md:122 (table-three-year, inventory) |
| KDDI Scope 3 total 5 060 794 (s3-04) [s3-04] | the cell prints a consolidated total (and a group total the audit already records as not printed in the source); ledger row s3-04 is the non-consolidated total, so the perimeter labels differ | docs/research/operators-scope3-2025.md:9 |
| KDDI Scope 3 total 10 370 447 (s3-04) [s3-04] | the cell prints a consolidated total (and a group total the audit already records as not printed in the source); ledger row s3-04 is the non-consolidated total, so the perimeter labels differ | docs/research/operators-scope3-2025.md:9 |
| Chunghwa Scope 3 total 1 787 620 (s3-05) [s3-05] | the audit (docs/reports/research-source-audit.md) already records this total as not printed in the source document; no ledger row anchors it | docs/research/operators-scope3-2025.md:11 |
| 0.005 mtco2e | table only, and no ledger row anchors it | corpus/reference/company-data-cards.md:49 (table) |
| 0.032 mtco2e | table only, and no ledger row anchors it; anchored by row tim-05 under Rule A (scale anchor), still not comparable | corpus/reference/company-data-cards.md:45 (table) |
| 0.094 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TMOBILE-2025, p. 3: 94,243 tCO2e, Scope 1 emissions, 2025 column), still not comparable | corpus/reference/company-data-cards.md:48 (table) |
| 0.129 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TELEFONICA-AR-2025, p. 104: 129,432 tCO2e, Scopes 1+2 (market-based method), 2025 column), still not comparable | corpus/reference/company-data-cards.md:42 (table) |
| 0.24 mtco2e | table only, and no ledger row anchors it; anchored in the source text (DT-AR-2025, p. 133: 240,165 tCO2e, Scope 1 and 2 (market-based), 2025), still not comparable | corpus/reference/company-data-cards.md:40 (table) |
| 0.264 mtco2e | table only, and no ledger row anchors it; anchored by row eq-09 under Rule A (scale anchor), still not comparable | corpus/reference/company-data-cards.md:50 (table) |
| 0.27 mtco2e | table only, and no ledger row anchors it; anchored in the source text (VODAFONE-AR-2025, p. 41: 0.27 million tonnes CO2e, Total Scope 1 and Scope 2 (market-based), continuing operations, FY25; also p.12 summary table), still not comparable | corpus/reference/company-data-cards.md:122 (table); corpus/reference/company-data-cards.md:41 (table) |
| 0.603 mtco2e | table only, and no ledger row anchors it; anchored in the source text (CELLNEX-2025, p. 101: 603,073 tCO2e, Total Gross indirect (Scope 3) GHG emissions, 2025 column), still not comparable | corpus/reference/company-data-cards.md:49 (table); corpus/reference/company-data-cards.md:67 (table) |
| 0.65 mtco2e | table only, and no ledger row anchors it; anchored in the source text (BT-AR-2025, p. 73: 649,572 tCO2e, SBTi Scope 1 & 2 worldwide (location-based), FY25 column, p.73 (printed p.71)), still not comparable | corpus/reference/company-data-cards.md:44 (table) |
| 0.852 mtco2e | table only, and no ledger row anchors it; anchored in the source text (ORANGE-URD-2025, p. 381: 851,608 tons CO2eq, GHG emissions from scopes 1 and 2 (market based), 2025 (PDF page 383, printed p.381)), still not comparable | corpus/reference/company-data-cards.md:43 (table) |
| 1.624 mtco2e | table only, and no ledger row anchors it; anchored by row eq-15 under Rule A (scale anchor), still not comparable | corpus/reference/company-data-cards.md:50 (table); corpus/reference/company-data-cards.md:68 (table) |
| 1.95 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (VODAFONE-AR-2025, p. 58: 1.95 million tonnes CO2e, Total Scope 2 location-based, Group total column), still not comparable | corpus/reference/company-data-cards.md:126 (prose) |
| 11.005 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (AT&T corporate-responsibility KPI table, p. 1: 11,004,731 MT CO2e, Scope 3 GHG emissions, 2023 column (11.005 MtCO2e at card precision)), still not comparable | corpus/reference/company-data-cards.md:224 (prose) |
| 11.999 mtco2e | table only, and no ledger row anchors it; anchored by row vz-05 under Rule A (scale anchor), still not comparable | corpus/reference/company-data-cards.md:47 (table); corpus/reference/company-data-cards.md:65 (table) |
| 2.07 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (VODAFONE-AR-2025, p. 58: 2.07 million tonnes CO2e, Total Scope 2 location-based, Vodafone column), still not comparable | corpus/reference/company-data-cards.md:126 (prose) |
| 2.17 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (VODAFONE-AR-2025, p. 41: 2.17 million tonnes CO2e, Scope 1 and Scope 2 (location-based), from continuing operations, FY25), still not comparable | corpus/reference/company-data-cards.md:126 (prose) |
| 2.193 mtco2e | table only, and no ledger row anchors it | corpus/reference/company-data-cards.md:63 (table) |
| 2.202 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TIM-AR-2025, p. 188: 2,202,376.07 tCO2eq, Gross Scope 3 GHG emissions, 2025 column), still not comparable | corpus/reference/company-data-cards.md:45 (table) |
| 2.224 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TIM-CTP-2026, p. 16: 2.223,5 ktCO2e, FY25 total, chart p.16 (2.224 MtCO2e at card precision); PDF page 20), still not comparable | corpus/reference/company-data-cards.md:63 (table) |
| 2.465 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (VERIZON-2024, p. 18: 2,464,848 tCO2e, Scope 1+2, 2023), still not comparable | corpus/reference/company-data-cards.md:242 (prose) |
| 2.8 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TELEFONICA-AR-2025, p. 104: 2,800,109 tCO2e, Scope 3 significant categories, 2025 column), still not comparable | corpus/reference/company-data-cards.md:42 (table); corpus/reference/company-data-cards.md:60 (table) |
| 2.854 mtco2e | table only, and no ledger row anchors it; anchored in the source text (BT-AR-2025, p. 73: 2,853,536 tCO2e, Scope 3 emissions, FY25 column, p.73 (printed p.71)), still not comparable | corpus/reference/company-data-cards.md:44 (table); corpus/reference/company-data-cards.md:62 (table) |
| 2223.5 ktco2e | prose only, and no ledger row anchors it; anchored in the source text (TIM-CTP-2026, p. 16: 2.223,5 ktCO2eq, FY25 total bar, chart p.16 (printed in Italian decimal-comma form)), still not comparable | corpus/reference/company-data-cards.md:72 (prose) |
| 2302.8 ktco2e | prose only, and no ledger row anchors it; anchored in the source text (TIM-CTP-2026, p. 16: 2.302,8 ktCO2eq, FY24 baseline total bar, chart p.16 (printed in Italian decimal-comma form)), still not comparable | corpus/reference/company-data-cards.md:72 (prose) |
| 4.055 mtco2e | table only, and no ledger row anchors it; anchored in the source text (ORANGE-URD-2025, p. 381: 4,054,932 tons CO2eq, scope 3 (market based), 2025 (PDF page 383, printed p.381)), still not comparable | corpus/reference/company-data-cards.md:43 (table); corpus/reference/company-data-cards.md:61 (table) |
| 4.991 mtco2e | table only, and no ledger row anchors it; anchored in the source text (TMOBILE-2025, p. 3: 4,991,221 tCO2e, Total Scope 3 emissions, 2025 column), still not comparable | corpus/reference/company-data-cards.md:48 (table); corpus/reference/company-data-cards.md:66 (table) |
| 8.507 mtco2e | table only, and no ledger row anchors it; anchored in the source text (DT-AR-2025, p. 133: 8,507,234 tCO2e, Scope 3 (total), 2025), still not comparable | corpus/reference/company-data-cards.md:40 (table); corpus/reference/company-data-cards.md:58 (table) |
| 8.54 mtco2e | prose only, and no ledger row anchors it; anchored in the source text (AT&T corporate-responsibility KPI table, p. 1: 8,540,371 MT CO2e, Scope 3 GHG emissions, 2024 column (8.540 MtCO2e at card precision)), still not comparable | corpus/reference/company-data-cards.md:224 (prose) |

## Limits of this check

- Token quantities without a ledger row are listed as not comparable (unanchored), even when a table and a prose occurrence share the value: identity is established only by a summary row, a Doc cross-reference, or a labelled company cell.
- Company prose that restates a table value in words (for example a share repeated in the closing bullets of the company file) is not scanned; the check compares the card tables with the card paragraphs.
- A diverging entry here is a defect to settle with a source, not a value to edit: corrections belong with the ledger row that anchors the quantity.

