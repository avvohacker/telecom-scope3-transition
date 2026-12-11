# Card reading, 2026-12-11

Date: 2026-12-11. Question: decision 11 left 55 cards whose figures nobody had
read. All fifty-five of them are read here, in the order [card-figure-inventory.md]
(card-figure-inventory.md) lists them: five batches of ten, and a last batch of fifteen. Each figure row gives
the value as the document prints it, the page it prints on (printed page and PDF
page), the page or place the card names, and whether the card's value matches. No
ledger row and no site page changed. Five card placings were corrected afterwards,
by the owner's rulings of 2026-12-11, and the cards now name the printed page (see
Placings corrected).

## Result

| Figures | Count |
|---|---:|
| Cards read | 55 |
| Figures registered in total | 185 |
| Card value matches the page | 108 |
| Card value differs from the page | 0 |
| No card value to compare (the card names no figure) | 75 |
| Image-only table (page opened, no text) | 1 |
| Card and page differ in something other than the figure | 1 |
| Page placings that differ from what the card says | 0 (0 figure rows) |
| Documents that could not be opened | 0 |

**Can the figures the cards name be checked against the text layer?**

| State | Cards |
|---|---:|
| `readable` | 22 |
| `no figure named` | 32 |
| `image-only` | 1 |
| `not opened` | 0 |

Fifty-two of the fifty-five cards rest on a read page. Three rest partly:
`ghgp-corp-2004`, because its counted tables are images; `malmodin-lunden-ict-em-2018`
and `ghgp-s3-p1-2026`, because their cards name tables or values and no page. No card
rests on nothing: `esrs-2023-2772` opened on 2026-12-11 by the route recorded in
[source-retry.md](source-retry.md), and the two pages the card names were then read.

## The fifty-five cards

Batch 1: `telefonica-ar-2024`, `sba-sustainability-report-2025`, `adem-arcep`,
`itu-l1470-2020`, `vantage-towers-sustainability-report-fy25`, `att-2025`,
`ghgp-corp-2004`, `ghgp-scope3-standard-2011`, `itu-l1480`,
`ghgp-product-standard-2011`.

Batch 2: `ghgp-scope2-guidance-2015`, `gsma-mnz-2024`, `pcaf-2025`, `itu-l1450`,
`itu-l1450-2025`, `telefonica-climate-action-plan-2026`, `itu-l1410`,
`gsma-esg-metrics-2024`, `ghgp-ict-sector-guidance-2017`,
`lunden-european-telecom-operators-2022`.

Batch 3, cards twenty-one to thirty: `unctad-der-2024`,
`ghgp-scope3-calculation-guidance-2013`, `cellnex-climate-transition-plan-2026`,
`ghgp-faq`, `tim-brasil-cdp-climate-response-2026`, `dt-cr-2025`,
`tpt-disclosure-framework-2023`, `american-tower-sustainability-report-2025`,
`gsmai-true-north-2024`, `itu-l1390`.

Batch 4, cards thirty-one to forty: `itu-sup64`, `sbti-cnzs-2026`,
`orange-climate-transition-plan-2025`, `sbti-cnzs-v2-2026`,
`malmodin-lunden-ict-em-2018`, `connect-europe-2026`, `sbti-ict-2020`,
`esrs-2023-2772`, `ghgp-s3-p1-2026`, `itu-e-2025`.

Batch 5, the last fifteen cards, in inventory order: `eu-dc-2024`, `itu-sup57-2023`,
`vodafone-climate-transition-plan-2025-2027`, `ecorating-methodology`,
`world-bank-greentel`, `ghgp-cs-p1-2025`, `ghgp-iso-2026`, `gsma-circ`,
`ifrs-transition-guidance`, `itu-l1037`, `itu-l1420-2012`, `ngmn-esr`,
`oecd-networks`, `sbti-cnzs-criteria-2026`, `sbti-near-term-criteria-2026`.
All fifty-five cards of the inventory are now read.

## Method

Each card names one file and its SHA-256. The thirteen downloads made for the first
three batches (2026-12-11) all answered HTTP 200 (the request succeeded) and matched
the checksum the card declares. The files of batch 4:

| Card | HTTP | Bytes | SHA-256 against the card |
|---|---:|---:|---|
| `itu-sup64` | 200 | 1,168,410 | matches `431e6ca1…524c8` |
| `sbti-cnzs-v2-2026` | 200 | 2,492,489 | matches `3f61766a…0a1d` |
| `connect-europe-2026` | 200 | 619,747 | matches `7c7f95ae…0c855` |
| `sbti-ict-2020` | 200 | 2,808,840 | matches `ac4b76e9…10a44` |
| `ghgp-s3-p1-2026` | 200 | 1,386,169 | matches `d3360067…146b9` |
| `esrs-2023-2772` | 200, 400, 202 | 662,651 | does **not** match: see Documents not opened |

`sbti-cnzs-2026`, `orange-climate-transition-plan-2025`, `malmodin-lunden-ict-em-2018`
and `itu-e-2025` needed no fetch in batch 4: each held file matched its card's hash
before it was read, so no fetch was repeated. The files of batch 5:

| Card | HTTP | Bytes | SHA-256 against the card |
|---|---:|---:|---|
| `itu-sup57-2023` | 200 | 1,142,323 | matches `e3f4a84d…38fd7` |
| `ecorating-methodology` | 200 | 907,587 | matches `d7fd6e9a…655af` |
| `ghgp-cs-p1-2025` | 200 | 569,089 | matches `6e62af0d…b834` |
| `ghgp-iso-2026` | 200 | 678,721 | matches `46c27c7d…d5184` |
| `gsma-circ` | 200 | 221,965 | matches `378e1857…f24eb` |
| `oecd-networks` | 200 | 3,873,082 | matches `49d4d31c…d912` |
| `sbti-cnzs-criteria-2026` | 200 | 395,701 | matches `a809cbd8…c54e9` |
| `sbti-near-term-criteria-2026` | 200 | 413,515 | matches `5224b460…24724` |

`eu-dc-2024`, `vodafone-climate-transition-plan-2025-2027`,
`world-bank-greentel`, `ngmn-esr`, `ifrs-transition-guidance`,
`itu-l1037` and `itu-l1420-2012` needed no fetch in batch 5: each held file matched
its card's hash before it was read. `esrs-2023-2772` was opened by the Cellar route
recorded in [source-retry.md](source-retry.md), with the card's 6,104,209 bytes and
SHA-256 `6ec2d176…b37d6`. The files of batch 3:

| Card | HTTP | Bytes | SHA-256 against the card |
|---|---:|---:|---|
| `unctad-der-2024` | 200 | 12,405,084 | matches `122eba07…f9fe4` |
| `ghgp-scope3-calculation-guidance-2013` | 200 | 2,134,603 | matches `d231248e…65432` |
| `dt-cr-2025` | 200 | 6,208,897 | matches `e3abed95…7d30` |
| `gsmai-true-north-2024` | 200 | 1,353,039 | matches `8d84fe68…11970` |
| `itu-l1390` | 200 | 1,487,891 | matches `0b43373f…38862` |

No fetch was repeated for a document that had already matched. `itu-l1450` and
`itu-l1450-2025` remain one file for two cards.

Every read is the text layer of the named page, extracted page by page with PyPDF
(a Python library that reads PDF pages). Where a figure sits in a chart, its label
is text on the page and is read the same way. A table that exists only as a picture
is reported `image-only`; no machine reading of an image was run.

## Figures

One row per figure. `Page prints` is where the figure is. `Card says page` is the
page, table or chapter the card names for it, or `-` when it names none. `State`:
`match`, `differ`, `no card value`, `image-only`, `note`.

| Card | Figure as the document prints it | Page prints (printed / PDF) | Card says page | Card says | State | Note |
|---|---|---|---|---|---|---|
| `telefonica-ar-2024` | Scope 1: 122,874 tCO2e (2024) | p. 206 / 433 | - | - | `no card value` | Table 3, GHG emissions breakdown |
| `telefonica-ar-2024` | Scope 2 (location-based method): 939,452 tCO2e | p. 206 / 433 | - | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Scope 2 (market-based method): 152,327 tCO2e | p. 206 / 433 | - | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Scope 1+2 (market-based method): 275,201 tCO2e | p. 206 / 433 | - | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Scope 3, significant categories: 1,962,411 tCO2e | p. 206 / 433 | - | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Total GHG emissions (Scope 1+2+3; market-based): 2,237,611 tCO2e | p. 206 / 433 | - | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Total energy consumption: 6,059,374 MWh (2024) | p. 206 / 433 | - | - | `no card value` | Table 2, energy consumption evolution |
| `sba-sustainability-report-2025` | we owned 46,328 towers (as of December 31, 2025) | p. 5 / 5 | - | 46,328 towers | `match` | also printed on p. 130 as IF-RE-000.A |
| `sba-sustainability-report-2025` | 17,394 wireless towers in the United States and its territories | p. 6 / 6 | - | 17,394 | `match` |  |
| `sba-sustainability-report-2025` | 28,934 towers in [nine countries, South Africa and Tanzania] | p. 6 / 6 | - | 28,934 | `match` |  |
| `sba-sustainability-report-2025` | each of our towers had an average of 1.8 tenants | p. 5 / 5 | - | 1.8 tenants per tower | `match` | also p. 130 |
| `sba-sustainability-report-2025` | Scope 1 9.3 (thousands of mtCO2e, 2025) | p. 112 / 114 | - | 9.3 | `match` | Table 6, Emissions |
| `sba-sustainability-report-2025` | Scope 2 (location-based) 22.6 | p. 112 / 114 | - | 22.6 location-based | `match` | Table 6 |
| `sba-sustainability-report-2025` | Scope 2 (market-based) 14.6 | p. 112 / 114 | - | 14.6 market-based | `match` | Table 6; the statement on p. 117 prints 14,643 t |
| `sba-sustainability-report-2025` | Total scope 1 and scope 2 (market-based) 23.9 | p. 112 / 114 | - | 23.9 | `match` | Table 6 |
| `sba-sustainability-report-2025` | Category 1: Purchased goods and services 45.3 | p. 112 / 114 | - | 45.3 | `match` | Table 6 |
| `sba-sustainability-report-2025` | Category 13: Downstream leased assets 127.5 | p. 112 / 114 | - | 127.5 | `match` | Table 6 |
| `sba-sustainability-report-2025` | Total scope 3 216.4 | p. 112 / 114 | - | 216.4 | `match` | Table 6 |
| `sba-sustainability-report-2025` | GHG intensity per tower 0.5 (mtCO2e) | p. 112 / 114 | - | 0.5 tCO2e per tower | `match` | Table 6 |
| `sba-sustainability-report-2025` | Total electricity consumption 54.5 (thousands of MWh) | p. 113 / 115 | - | 54.5 thousand MWh | `match` | Table 7, Energy |
| `sba-sustainability-report-2025` | Electricity from renewable sources 22.3 | p. 113 / 115 | - | 22.3 | `match` | Table 7 |
| `sba-sustainability-report-2025` | Electricity from non-renewable sources 32.1 | p. 113 / 115 | - | 32.1 | `match` | Table 7 |
| `sba-sustainability-report-2025` | Total fuel consumption 35.5 | p. 113 / 115 | - | 35.5 | `match` | Table 7 |
| `sba-sustainability-report-2025` | savings per U.S. tower are approximately 1.5-2.0 MWh annually, equivalent to nearly 1 metric tonne of CO2e | p. 89 / 91 | - | 1.5 to 2.0 MWh per U.S. tower per year | `match` |  |
| `sba-sustainability-report-2025` | More than 5,200 of our U.S. towers have LED lighting systems | p. 89 / 91 | - | more than 5,200 towers converted | `match` |  |
| `sba-sustainability-report-2025` | Electricity intensity per tower (MWh/towers) 0.8 | p. 113 / 115 | - | 0.8 MWh/tower, the printed intensity | `match` | The card published 1.2 MWh per tower, its own arithmetic on 54.5 thousand MWh over 46,328 towers, until the owner's ruling of 2026-12-11; Table 7 prints 0.8, and the card now names it. An earlier note left the difference to the owner. |
| `adem-arcep` | Téléphones 116 578 847 (2020) | p. 51 / 51 | - | - | `no card value` | Tableau récapitulatif, nombre d'unités |
| `adem-arcep` | Smartphones 69 600 000 (2020) | p. 51 / 51 | - | - | `no card value` | same table |
| `adem-arcep` | Objets connectés IoT 244 520 241 (2020) | p. 51 / 51 | - | - | `no card value` | same table; 776 083 961 for 2030 and 3 552 333 067 for 2050 |
| `itu-l1470-2020` | Emission factors including supply chain and grid losses, 2025: 0.351 kg CO2e/kWh (perspective A) | p. 6 / 14 | - | - | `no card value` | Table 1, electricity emission factors |
| `itu-l1470-2020` | Emission factors used for the SBT initiative, 2025: 0.281 kg CO2e/kWh (perspective B) | p. 6 / 14 | - | - | `no card value` | Table 1; the card names the two perspectives and no value |
| `itu-l1470-2020` | Mobile network electricity consumption 90 TWh, 48 Mt CO2e in both perspectives (2015) | p. 7 / 15 | - | - | `no card value` | Table 2, ICT sector baseline for 2015 |
| `vantage-towers-sustainability-report-fy25` | Towers 48 167 (count) | p. 10 / 10 | - | 48,167 towers | `match` | Our Global Footprint |
| `vantage-towers-sustainability-report-fy25` | 16 979 GBT sites | p. 8 / 8 | - | 16,979 ground-based towers | `match` |  |
| `vantage-towers-sustainability-report-fy25` | 29 424 RTT sites | p. 8 / 8 | - | 29,424 rooftop towers | `match` |  |
| `vantage-towers-sustainability-report-fy25` | 1 764 DAS and Small Cell sites | p. 8 / 8 | - | 1,764 DAS and small-cell sites | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Total Energy consumption 164 315 MWh | p. 46 / 46 | - | 164,315 MWh | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Renewable energy consumption 159 686 MWh | p. 46 / 46 | - | 159,686 MWh | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Non-renewable energy consumption 4 629 MWh | p. 46 / 46 | - | 4,629 MWh | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Total energy production 3 427 MWh | p. 46 / 46 | - | 3,427 MWh | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Scope 1 3 273 tCO2e | p. 46 / 46 | - | 3,273 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Scope 2 (Market-based) 165 tCO2e | p. 46 / 46 | - | 165 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Scope 3 338 575 tCO2e | p. 46 / 46 | - | 338,575 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Category 1 Goods & Services 26 383 | p. 46 / 46 | - | 26,383 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Category 2 Capital Goods 141 161 | p. 46 / 46 | - | 141,161 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Category 13 Downstream leased assets 120 022 | p. 46 / 46 | - | 120,022 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Category 15 Investments 35 543 | p. 46 / 46 | - | 35,543 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Total 342 014 tCO2e | p. 46 / 46 | - | 342,014 | `match` | p. 10 prints a footprint total of 342 016 and states that rounding makes the page total 2 units higher than the calculated value |
| `vantage-towers-sustainability-report-fy25` | GHG Footprint (2) 342 016 tCO2e | p. 10 / 10 | p. 10 | 342,014, the calculated value | `match` | the page prints: "due to rounding to whole numbers, the total shown on this page is 2 units higher than calculated value" (note 2, p. 10) |
| `att-2025` | Scope 1 0.53M (million MT CO2e, 2025 bar) | p. 13 / 13 | website KPI table | - | `no card value` | AT&T GHG inventory chart, labels read from the page |
| `att-2025` | Scope 2 (market-based) 3.31M | p. 13 / 13 | website KPI table | - | `no card value` | same chart |
| `att-2025` | Scope 3 7.83M | p. 13 / 13 | website KPI table | - | `no card value` | same chart; 0.53 + 3.31 + 7.83 = 11.67 |
| `att-2025` | Total reported emissions 11.67M (2025) | p. 13 / 13 | website KPI table | - | `no card value` | same chart |
| `att-2025` | 459,700 MT CO2e and 4,386,172 MT CO2e | p. 13 / 13 | p. 13 | - | `no card value` | the two callout figures on the page |
| `ghgp-corp-2004` | Table 1, Table 2, Figure 4 and the other counted tables are images: the text layer of the page holds no value | p. 30 / 30 | - | - | `image-only` | The page was opened and its text extracted; the table is a picture, so no figure is confirmed from it. |
| `ghgp-scope3-standard-2011` | Figure 5.4: coal mining 5 t CO2e; generator 100 t CO2e for 100 MWh; T&D losses 10 t CO2e; end user 90 t CO2e | p. 42 / 44 | - | - | `no card value` | the standard says all numbers are illustrative only; emission factor 1 t CO2e/MWh |
| `ghgp-scope3-standard-2011` | Emission factor of the electricity sold by Company B: 1 t CO2e/MWh | p. 42 / 44 | - | - | `no card value` | same figure |
| `itu-l1480` | avoided carbon emissions of 31.0 T over this lifetime (offshore wind turbine) | p. 115 / 125 | - | - | `no card value` | Table VII.6, quantification of effect 2.a.1.a) |
| `itu-l1480` | Emission factor 0.826 kgCO2e/km (light commercial vehicle, diesel, 7% biodiesel) | p. 115 / 125 | - | - | `no card value` | consequence 2.a.1.b, maintenance travel |
| `ghgp-product-standard-2011` | Coconuts 327,812 ha in 1988, 174,000 ha in 2008, difference -153,812 ha | p. 124 / 126 | - | - | `no card value` | Table B.2, worked example on land-use change |
| `ghgp-product-standard-2011` | % growth that can be covered by crop to crop conversion 27.4 | p. 124 / 126 | - | - | `no card value` | Table B.2 |
| `ghgp-scope2-guidance-2015` | U.S. operations 5,000 MWh: 1,000 MWh PPA with REC retention, 2,000 MWh REC bundled with energy, 1,000 MWh REC not bundled, 1,000 MWh remaining energy without contractual instruments, each at 0 mt CO2e | p. 51 / 53 | - | - | `no card value` | worked example in chapter 6, Calculating Emissions |
| `ghgp-scope2-guidance-2015` | total energy consumption 10,000 mwh; total scope 2 emissions for market-based method 2,250 mt co2e | p. 51 / 53 | - | - | `no card value` | same example; the card names the eight quality criteria and no value |
| `gsma-mnz-2024` | Operational emissions fell in most regions between 2019 and 2022, led by a 50% reduction in Europe | p. 6 / 6 | - | - | `no card value` |  |
| `gsma-mnz-2024` | operators reduced their emissions by 20-30% [North America, Latin America, Middle East and North Africa] | p. 6 / 6 | - | - | `no card value` |  |
| `gsma-mnz-2024` | the industry's overall emissions, including Scope 3, [must] fall by around 7% per year to 2030 | p. 6 / 6 | - | - | `no card value` |  |
| `gsma-mnz-2024` | combined Scope 1 and 2 (market-based) emissions fell 6% [2019-2022] | p. 6 / 6 | - | - | `no card value` |  |
| `gsma-mnz-2024` | the average connection consumed around 30 kWh in 2022 | p. 6 / 6 | - | - | `no card value` |  |
| `gsma-mnz-2024` | Operators disclosing to CDP purchased 50 TWh of renewable electricity in 2022 - one-third of their purchased electricity, up from 14% in 2019 | p. 6 / 6 | - | - | `no card value` |  |
| `pcaf-2025` | Table 5.1-1: for reports published in 2025 onwards, every NACE Level 2 sector [scope 3 required] | p. 41 / 41 | p. 41 | - | `no card value` | the table the card names is on the page it names |
| `pcaf-2025` | Table 5.1-2: score 1 = highest data quality, score 5 = lowest data quality | p. 46 / 46 | p. 46 | - | `no card value` | the table the card names is on the page it names |
| `itu-l1450` | Table X.3, company data: 229 TWh electricity; 30 TWh renewables; 111 Mt CO2e scope 2; 8.4 Mt CO2e scope 1; 3.3 Mt CO2e selected scope 3 | p. 83 / 91 | - | - | `no card value` | networks, 2020 baseline |
| `itu-l1450` | Table X.3, total: 270 TWh; 24 TWh renewables; 122 Mt CO2e scope 2; 18 Mt CO2e scope 1; 30 Mt CO2e scope 3 | p. 83 / 91 | - | - | `no card value` |  |
| `itu-l1450` | Table X.3, original study total: 244 TWh; 24 TWh; 106 Mt CO2e; 18 Mt CO2e; 30 Mt CO2e | p. 83 / 91 | - | - | `no card value` |  |
| `itu-l1450` | Table X.3, data centres: -23 TWh; -6 TWh renewables; -8.7 Mt CO2e scope 2; -0.8 Mt CO2e scope 1 | p. 83 / 91 | - | - | `no card value` | the study allocates data-centre load away from networks |
| `itu-l1450-2025` | Table X.3, total: 270 TWh and 122 Mt CO2e scope 2 for the sector baseline | p. 83 / 91 | - | - | `no card value` | same file and SHA-256 as itu-l1450; one fetch served both cards |
| `telefonica-climate-action-plan-2026` | Scope 1 61,860 tCO2e | p. 11 / 11 | p. 11 | 61,860 | `match` | 2025 inventory |
| `telefonica-climate-action-plan-2026` | Scope 2 (market) 17,864 tCO2e | p. 11 / 11 | p. 11 | 17,864 | `match` | 2025 inventory |
| `telefonica-climate-action-plan-2026` | Scope 3 2,373,258 tCO2e | p. 11 / 11 | p. 11 | 2,373,258 | `match` | 2025 inventory |
| `telefonica-climate-action-plan-2026` | Total GHG emissions 2,452,982 tCO2e | p. 11 / 11 | p. 11 | 2,452,982 | `match` | 2025 inventory |
| `telefonica-climate-action-plan-2026` | Category 1 1,555,706 tCO2e | p. 11 / 11 | - | - | `no card value` | the card says category 1 is the largest single line and names no value |
| `telefonica-climate-action-plan-2026` | 96.7% of total emissions are currently indirect emissions from Telefonica's value chain | p. 10 / 10 | - | 96.7% | `match` |  |
| `telefonica-climate-action-plan-2026` | Using the location-based method ... would have amounted to 575,478 tCO2e | p. 10 / 10 | p. 11 | 575,478 | `match` | the card places this figure on p. 11; the page that prints it is p. 10 |
| `telefonica-climate-action-plan-2026` | Reduce total emissions by 90% (-90%) and -56% [scope 3] | p. 8 / 8 | p. 8 | -90% for scopes 1 and 2 and -56% for scope 3 by 2030 | `match` | interim targets on the 2015 and 2016 bases |
| `itu-l1410` | 80 = (1-40%)x80+40%x((0x10+(1-0)x80x1/1)) | p. 112 / 124 | - | - | `no card value` | worked example of the 100/0 and 0/100 methods, Figure VI.1 |
| `itu-l1410` | 66 = (1-40%)x80+40%x((0.5x10+(1-0.5)x80x1/1)) | p. 112 / 124 | - | - | `no card value` | worked example of the 50/50 method, Figure VI.2 |
| `itu-l1410` | -35.55 = (1-0.5)x90%x(1-80x1/1) | p. 112 / 124 | - | - | `no card value` | same example |
| `gsma-esg-metrics-2024` | Environment KPI table: GSMA-ENV-01, 1.1a and 1.1b, science-based targets and net zero target [Yes/No] | p. 22 / 22 | - | - | `no card value` | the framework prints definitions and no measured value |
| `ghgp-ict-sector-guidance-2017` | ECD = 5,600 MWh/day >> EVoD = 17 MWh/day, 0.3 percent of the customer-domain energy use | p. 2-14 / 52 | - | - | `no card value` | screening test 1, telecommunications network services |
| `ghgp-ict-sector-guidance-2017` | EVoD = 1,000 Gbps x 4 kWh/day-Gbps = 4,000 kWh/day or 4 MWh/day, 0.07 percent | p. 2-14 / 52 | - | - | `no card value` | screening test 2 |
| `lunden-european-telecom-operators-2022` | Table 12, electricity consumption (TWh): 14.5 [ETNO Europe], 38.4 [EU-28], 39.5 [Europe-30], 2018 | p. 18 / 18 | - | 14.5 TWh, 38.4 TWh, 39.5 TWh | `match` |  |
| `lunden-european-telecom-operators-2022` | Table 12, total CO2 emissions (Mt): 3.36 [ETNO Europe], 13.5 [EU-28], 14 [Europe-30] | p. 18 / 18 | - | 3.36 Mt, 13.5 Mt, 14 Mt | `match` |  |
| `lunden-european-telecom-operators-2022` | Table 12, additional fuel and energy supply CO2e (scope 3) based on LCA (Mt CO2e): 0.67 [ETNO], 2.5 [Europe-30] | p. 18 / 18 | - | 0.67 Mt for ETNO Europe and 2.5 Mt for Europe-30 | `match` |  |
| `lunden-european-telecom-operators-2022` | EU-27 total electricity consumption estimated at about 29 TWh for 2020, covering about 865 million subscriptions | p. 19 / 19 | - | EU-27 estimated at 29 TWh for 2020 | `match` |  |
| `lunden-european-telecom-operators-2022` | Electricity consumption decreased 1% (from 14.5 TWh in 2018 to 14.3 TWh in 2020); renewable electricity rose from 10.3 to 12.2 TWh | p. 16 / 16 | - | ETNO operators' consumption fell from 14.5 to 14.3 TWh while renewable electricity rose from 10.3 to 12.2 TWh | `match` | also Table 13, 14,257 GWh and 12,200 GWh for 2020, p. 18 |
| `lunden-european-telecom-operators-2022` | operational carbon intensity of the operators equaled 6.6-kg CO2 eq per subscription (excluding embodied emissions) | p. 24 / 24 | - | 6.6 kgCO2e per subscription in 2018 | `match` |  |
| `lunden-european-telecom-operators-2022` | a total average of 26 kWh/subscription | p. 24 / 24 | - | 26 kWh per subscription | `match` |  |
| `lunden-european-telecom-operators-2022` | an average EU electricity emission factor of 0.3-kg CO2e/kWh | p. 17 / 17 | - | average EU factor of 0.3 kgCO2e/kWh | `match` |  |
| `unctad-der-2024` | Table III.1, Liu et al. (2020): 450-550 TWh in 2017; 600-800 TWh in 2020 (projection) | p. 79 / 109 | chapter III | - | `no card value` | the card names chapter III and no figure |
| `unctad-der-2024` | Table III.1, Hintemann (2020): 310-330 TWh in 2018 (400 TWh including cryptocurrency) | p. 79 / 109 | chapter III | - | `no card value` |  |
| `unctad-der-2024` | Table III.1, Hintemann and Hinterholzer (2022): 270-380 TWh in 2020 (350-500 TWh including cryptocurrency) | p. 79 / 109 | chapter III | - | `no card value` |  |
| `ghgp-scope3-calculation-guidance-2013` | Figure 1.1: the four calculation methods for category 1, supplier-specific, hybrid, average-data and spend-based [no value printed] | p. 21 / 21 | - | - | `no card value` | the card names no figure and no page for one |
| `ghgp-scope3-calculation-guidance-2013` | Figure 3.1: energy emission factors to use for category 3 [no value printed] | p. 43 / 43 | - | - | `no card value` |  |
| `cellnex-climate-transition-plan-2026` | GHG intensity per site (tCO2e/site, market-based): 1 tCO2e/site in the lowest country, 12 tCO2e/site in the highest | p. 11 / 13 | - | 1 to 12 tCO2e/site by country in 2025 | `match` | ten countries, each with its site count and its intensity |
| `cellnex-climate-transition-plan-2026` | the ten country site counts of p. 11 sum to 113,801 sites | p. 11 / 13 | - | 113,801 sites | `note` | Our reading - arithmetic: the page prints the ten country site counts and their intensities and no group total, so the card's site total is their sum. |
| `cellnex-climate-transition-plan-2026` | Scope 1 5,137 tCO2e, c.1% of the total, mainly generators, fleet and fugitive refrigerant | p. 12 / 12 | - | 5,137 tCO2e | `match` |  |
| `cellnex-climate-transition-plan-2026` | Scope 2 28 tCO2e, attributable to purchased district cooling | p. 12 / 12 | - | 28 tCO2e | `match` |  |
| `cellnex-climate-transition-plan-2026` | 400 GWh/year, 28% of 2025 electricity consumption, 10-year Virtual PPA signed in 2024 | p. 12 / 14 | p. 3 | 400 GWh/year power purchase agreement (PPA) to 2035 | `match` | the end year is printed on printed p. 3 (PDF p. 5): "PPA 400 GWh/year of renewable electricity until 2035"; the 400 GWh/year, the 28% and the 10-year term are printed on printed p. 12 (PDF p. 14) |
| `tim-brasil-cdp-climate-response-2026` | gross Scope 1 emissions 12,008.147 tCO2e for the year ended 31 December 2025 | p. 150 (PDF 151) / 151 | C7.6 | 12,008.147 tCO2e | `match` | the export prints its page numbers one lower than the PDF page |
| `tim-brasil-cdp-climate-response-2026` | location-based Scope 2 11,876.429 tCO2e, from 257,716.35 MWh purchased | p. 136 (PDF 137) / 137 | C7.7 | 11,876.429 tCO2e | `match` | the printed number is one lower than the PDF page, as on p. 150 |
| `tim-brasil-cdp-climate-response-2026` | market-based Scope 2 remained at zero | p. 103 (PDF 104) / 104 | C7.7 | 0 tCO2e | `match` |  |
| `dt-cr-2025` | Fixed line devices refurbishing 2,451,124 | p. 58 / 58 | p. 58 | 2,451,124 | `match` |  |
| `dt-cr-2025` | Mobile devices refurbishing 224,077 | p. 58 / 58 | p. 58 | 224,077 | `match` |  |
| `tpt-disclosure-framework-2023` | the Framework breaks five Elements down into 19 Sub-Elements | p. 21 / 21 | - | 19 sub-elements | `no card value` | the card names the count and no figure |
| `american-tower-sustainability-report-2025` | ~150,000 communications sites at 31 December 2025 | p. 3 / 3 | - | about 150,000 communications sites | `match` |  |
| `american-tower-sustainability-report-2025` | 42,000+ sites in the United States and Canada | p. 3 / 3 | - | 42,000+ in the United States and Canada | `match` |  |
| `american-tower-sustainability-report-2025` | 107,000+ sites in international markets | p. 3 / 3 | - | 107,000+ in international markets | `match` |  |
| `american-tower-sustainability-report-2025` | 30 data center facilities across 11 United States markets | p. 3 / 3 | - | 30 data-centre facilities | `match` |  |
| `american-tower-sustainability-report-2025` | 30% reduction in GHG emissions intensity per MWh procured or generated by 2035 from a 2025 base year | p. 2 / 2 | - | 30% reduction in greenhouse gas emissions intensity per MWh by 2035 | `match` |  |
| `american-tower-sustainability-report-2025` | 25% increase in on-site renewable energy generation over the same period | p. 2 / 2 | - | 25% increase in on-site renewable generation | `match` |  |
| `american-tower-sustainability-report-2025` | more than 20 countries | p. 2 / 2 | - | across 20+ countries | `match` |  |
| `american-tower-sustainability-report-2025` | 15% reduction in GHG emissions intensity relative to energy consumed company-wide since 2020 | p. 8 / 8 | - | 15% reduction in Scope 1 and 2 emissions intensity since 2020 | `match` |  |
| `american-tower-sustainability-report-2025` | ~133 GWh of on-site clean energy generated in 2025 | p. 8 / 8 | - | about 133 GWh of on-site clean energy generated in 2025 | `match` |  |
| `american-tower-sustainability-report-2025` | renewable capacity of approximately 147 MW across nearly 19,000 sites | p. 8 / 8 | - | renewable capacity at about 147 MW across nearly 19,000 sites | `match` |  |
| `american-tower-sustainability-report-2025` | approximately 25,500 sites equipped with lithium-ion batteries | p. 8 / 8 | - | lithium-ion batteries at about 25,500 sites | `match` |  |
| `gsmai-true-north-2024` | the industry accounts for around 1% of energy use worldwide | p. 3 / 5 | - | - | `no card value` | the card names no figure |
| `gsmai-true-north-2024` | around 115 megatonnes of carbon | p. 3 / 5 | - | - | `no card value` |  |
| `gsmai-true-north-2024` | a lower share of the global total (0.3%) than for energy | p. 3 / 5 | - | - | `no card value` |  |
| `itu-l1390` | Table III.1, traditional antenna: -101.63 dBm average RSRP, 6.56 average SINR, 79.19% LTE coverage ratio | p. 17 / 23 | - | - | `no card value` | appendix III worked example |
| `itu-l1390` | Table III.1, lens antenna: -94.33 dBm average RSRP, 11.75 average SINR, 99.25% LTE coverage ratio | p. 17 / 23 | - | - | `no card value` | same table |
| `itu-l1390` | clause 8 'Energy saving technologies for 5G RAN' heads the page printed 6 | p. 6 / 12 | p. 6 | - | `no card value` | the placing the card names for clause 8 is the page that prints it |
| `itu-l1390` | clause 9 'AI-based energy saving for 5G RAN' heads the page printed 8 | p. 8 / 14 | p. 9 | - | `no card value` | the card says clause 9 runs 'from p. 9'; the heading prints on printed p. 8 |
| `itu-sup64` | Table 8-3, operational boundaries in a passive shared base station site (operational control): electricity for supporting equipment is MOP Scope 2 and POP Scope 2; purchased goods and services is Scope 3 Category 1 for both | 11 / 17 | - | - | `no card value` | the card names no table and no page; Table 8-3 prints on printed p. 11 |
| `sbti-cnzs-2026` | cross-sector near-term ambition: linear reduction of 4.2% per year for scope 1 and scope 2, 2.5% per year for scope 3 | 18 / 18 | - | - | `no card value` | the card names the rates and no value; they print on p. 18 and again in Annex B, p. 57 |
| `orange-climate-transition-plan-2025` | -90% across scopes 1, 2 and 3 by 2040 against 2020 | 6 / 6 | p. 6 | 90% reduction across scopes 1, 2 and 3 by 2040 against 2020 | `match` |  |
| `orange-climate-transition-plan-2025` | the residual 10% of emissions sequestered by 2040 | 6 / 6 | p. 6 | sequestration of the residual 10% | `match` |  |
| `orange-climate-transition-plan-2025` | -30% for scopes 1 and 2 by 2025 against 2015 | 6 / 6 | p. 6 | -30% by 2025 on a 2015 base | `match` |  |
| `orange-climate-transition-plan-2025` | -14% for scope 3 by 2025 against 2018 | 6 / 6 | p. 6 | -14% by 2025 on a 2018 base | `match` |  |
| `orange-climate-transition-plan-2025` | -45% across all three scopes by 2030 against 2020 | 6 / 6 | - | - | `no card value` | the card does not name the 2030 interim target of -45% |
| `orange-climate-transition-plan-2025` | 6.5 Mt GHG in 2020 | 14 / 14 | p. 14 | 6.5 Mt in 2020 | `match` |  |
| `orange-climate-transition-plan-2025` | around 5.4 Mt GHG in 2024, almost 18% below 2020 | 14 / 14 | p. 14 | about 5.4 Mt in 2024, a reduction of almost 18% | `match` |  |
| `orange-climate-transition-plan-2025` | around 33% reduction between 2020 and 2030 from the identified levers | 14 / 14 | p. 14 | about 33% by 2030 against 2020 | `match` |  |
| `sbti-cnzs-v2-2026` | A.4: transition companies to net-zero scope 1 emissions by 2050 or sooner | 7 / 13 | - | - | `no card value` | the card names no page; section A.4 prints on printed p. 7 |
| `malmodin-lunden-ict-em-2018` | Table 6, ICT sector: 730 Mt CO2e, 1.4% of global emissions | 28 / 28 | Table 6 | 730 MtCO2e, 1.4% of global greenhouse gas emissions | `match` |  |
| `malmodin-lunden-ict-em-2018` | Table 6, ICT sector: 805 TWh, 3.6% of global electricity | 28 / 28 | Table 6 | 805 TWh, 3.6% of global electricity | `match` |  |
| `malmodin-lunden-ict-em-2018` | Table 6, user devices: 395 Mt CO2e and 340 TWh | 28 / 28 | Table 6 | user devices 395 Mt and 340 TWh | `match` |  |
| `malmodin-lunden-ict-em-2018` | Table 6, ICT networks: 180 Mt CO2e and 220 TWh | 28 / 28 | Table 6 | networks 180 Mt and 220 TWh | `match` |  |
| `malmodin-lunden-ict-em-2018` | Table 6, data centres and enterprise networks: 160 Mt CO2e and 245 TWh | 28 / 28 | Table 6 | data centres and enterprise networks 160 Mt and 245 TWh | `match` |  |
| `malmodin-lunden-ict-em-2018` | Table 6, E&M sector: 640 Mt CO2e, 1.2% of global emissions | 28 / 28 | Table 6 | E&M adds 640 Mt (1.2%) | `match` |  |
| `malmodin-lunden-ict-em-2018` | Table 6, E&M sector: 585 TWh, 2.8% of global electricity | 28 / 28 | Table 6 | E&M adds 585 TWh | `match` |  |
| `malmodin-lunden-ict-em-2018` | Table 7, ICT total carbon footprint: 620 Mt in 2007, 720 Mt in 2010, 730 Mt in 2015 | 28 / 28 | Table 7 | 620 Mt for 2007, 720 Mt for 2010 and 730 Mt for 2015 | `match` |  |
| `malmodin-lunden-ict-em-2018` | Table 7, carbon footprint per ICT subscription: 134 in 2007, 107 in 2010, 81 in 2015 kgCO2e | 28 / 28 | Table 7 | intensity falling from 134 to 81 kgCO2e per subscription | `match` |  |
| `connect-europe-2026` | up to EUR 148 billion for the Gigabit and 5G decade targets, if fixed and mobile networks are deployed independently | 5 / 6 | - | - | `no card value` | the card names no figure and no page |
| `connect-europe-2026` | a further EUR 26-79 billion for full coverage of transport paths | 5 / 6 | - | - | `no card value` |  |
| `connect-europe-2026` | total public and private investment needs of over EUR 200 billion for connectivity alone | 5 / 6 | - | - | `no card value` |  |
| `sbti-ict-2020` | C.2 fixed networks trajectory: 0.764 in 2023 and 0.359 in 2030 on a 2018 base | 20 / 20 | - | - | `no card value` | the card names the separate mobile, fixed and data-centre trajectories and no value |
| `esrs-2023-2772` | ESRS E1-6 paragraph 44, and the start of disclosure requirement E1-6 | 80 / 80 | p. 80 | E1-6 paragraph 44 sits on PDF page 80 and E1-6 starts on page 72 | `note` | not checked: the document could not be opened on 2026-12-11 (see Documents not opened) |
| `ghgp-s3-p1-2026` | at least 95% of total required scope 3 emissions reported, with a 5% exclusion threshold (Revision B1) | 7 / 7 | - | a 95% minimum coverage threshold, with de minimis exclusions inside the 5% cap | `match` | the card states the rule and names no page |
| `itu-e-2025` | Table 14, Zambia e-waste management costs: USD 504,480 in 2026, USD 1,160,065 in 2029 | 64 / 64 | - | - | `no card value` | the card names no figure and no page |
| `eu-dc-2024` | KPI definition WIN-POT, total potable water input in cubic metres | 10 / 10 | - | - | `no card value` | the card names no figure and no page |
| `itu-sup57-2023` | abbreviations and symbols: EEIO, Environmentally Extended Input-Output Analysis | 2 / 12 | - | - | `no card value` | the card names no figure and no page |
| `vodafone-climate-transition-plan-2025-2027` | net zero across the value chain by 2040 with an absolute reduction of at least 90% | 4 / 5 | - | net zero by 2040 with at least -90% from the base year | `match` | the card names no page |
| `vodafone-climate-transition-plan-2025-2027` | pathway table, total scope 1 and 2 (market-based): at least -90% in 2030, 2035 and 2040 against 2020 | 8 / 9 | - | at least -90% for scopes 1 and 2 by 2030 | `match` | the card names no page; the pathway table is on printed p. 8 |
| `vodafone-climate-transition-plan-2025-2027` | pathway table, total scope 3: -50% in 2030 against 2020 | 8 / 9 | - | -50% for scope 3 by 2030 | `match` |  |
| `vodafone-climate-transition-plan-2025-2027` | pathway table, base year (31 March 2020): total scope 1 and 2 market-based 1.70 MtCO2e | 8 / 9 | - | base-year scope 1 and 2 (market-based) 1.70 MtCO2e | `match` |  |
| `vodafone-climate-transition-plan-2025-2027` | pathway table, base year: total scope 3 5.05 MtCO2e | 8 / 9 | - | base-year scope 3 5.05 MtCO2e | `match` |  |
| `vodafone-climate-transition-plan-2025-2027` | FY24 total scope 1 and 2 emissions 0.69 MtCO2e | 9 / 10 | - | FY24 scope 1 and 2 0.69 MtCO2e | `match` |  |
| `vodafone-climate-transition-plan-2025-2027` | FY24 total scope 3 emissions 6.07 MtCO2e | 9 / 10 | - | FY24 scope 3 6.07 MtCO2e | `match` |  |
| `vodafone-climate-transition-plan-2025-2027` | pathway table, total scope 3: +20% in FY24 against 2020 | 8 / 9 | - | scope 3 rose 20% against the base year to FY24 | `match` |  |
| `ecorating-methodology` | 16 environmental impact categories and six circular economy and material efficiency criteria | 5 / 5 | - | 16 environmental impact areas and 6 material efficiency criteria | `match` | the card names the counts and no page; the page prints no page number |
| `ecorating-methodology` | single score scale from 0 (very poor) to 100 (very good) | 7 / 7 | - | a single Eco Rating score from 0 to 100 | `match` | the card names no page |
| `world-bank-greentel` | refurbished network equipment as a cost-effective alternative to new equipment, and Case 2: Egypt, refurbished network equipment | 13 / 17 | p. 13 | the refurbished-equipment and secondary-market passage is on p. 13 | `match` |  |
| `ghgp-cs-p1-2025` | a complete draft revised Corporate Standard to be released in mid-2026 for public consultation | 1 / 1 | - | - | `no card value` | the card states the release plan and names no page |
| `ghgp-iso-2026` | ISO 14064-1 named among the standards to be consolidated into one co-branded corporate standard | 4 / 4 | - | - | `no card value` | the card names no figure and no page |
| `gsma-circ` | by 2030, used mobile devices collected through operator take-back schemes at least 20% of new mobile devices distributed directly to customers | 2 / 2 | p. 2 | at least 20% by 2030 | `match` | the page prints no page number; the card places the target on p. 2 of a four-page file |
| `gsma-circ` | by 2030, 100% of used mobile devices collected through operator take-back schemes repaired, reused or recycled | 2 / 2 | p. 2 | 100% repaired, reused or recycled by 2030 | `match` |  |
| `ifrs-transition-guidance` | transition-plan disclosure: body(s) or individual(s) responsible for oversight | 17 / 17 | - | - | `no card value` | the card names no figure and no page; the page prints no page number |
| `itu-l1037` | clause 8 heading, Handling: collection, transportation, storage, dismantling, valorization and final disposal | 7 / 13 | p. 7 | clause 8 runs from p. 7 (PDF p. 13) | `match` | the card said p. 10 until 2026-12-11; the heading prints on printed p. 7 (PDF p. 13), and clause 8.1 Collection starts on printed p. 8 |
| `itu-l1037` | Appendix I, product information relevant for WEEE collection | 17 / 23 | p. 17 | Appendix I from p. 17 | `match` |  |
| `itu-l1420-2012` | operational boundaries to be defined for all selected ICT goods, networks and services | 5 / 11 | - | - | `no card value` | the card names no figure and no page |
| `ngmn-esr` | leased sites: use emissions of the operator's own equipment and the split of shared-site emissions between lessees | 15 / 15 | p. 15 | the leased-site allocation passage is in section 2.2, p. 15 | `match` |  |
| `oecd-networks` | business continuity management and continuous staff training as resilience measures | 4 / 4 | - | - | `no card value` | the card names no figure and no page |
| `sbti-cnzs-criteria-2026` | the letter C marks a criterion and the letter R marks a recommendation | 6 / 6 | p. 6 | the criteria use C and R prefixes | `match` | the page prints no page number; the card places the passage on p. 6 of a 25-page file |
| `sbti-near-term-criteria-2026` | version 5.3.1 in effect as of 14 April 2026 | 7 / 8 | p. 7 | the criteria are in effect from 14 April 2026 | `match` | the page prints no page number; the card places the sentence on p. 7 of a 24-page file |
| `esrs-2023-2772` | ESRS E1-6, gross scopes 1, 2, 3 and total GHG emissions: disclosure requirement heading | 72 / 72 | p. 72 | E1-6 starts on page 72 | `match` |  |
| `esrs-2023-2772` | E1-6 paragraph 44: disclosure in metric tonnes of CO2eq | 80 / 80 | p. 80 | E1-6 paragraph 44 sits on PDF page 80 | `match` |  |

## Page placings

No placing differs from what the card says. Five placings stood in the first
reading, and all five were corrected in the cards on 2026-12-11, by the owner's
ruling that the document is the evidence and the card is our note. The old reading
of each stays in Placings corrected, never deleted.

The three settled in this round, each read again from the text layer of the page:
the AT&T card sent the 2023-2025 values to the Corporate Responsibility KPIs table
on the publisher's website, while printed p. 13 prints them in the year-over-year
chart; Telefonica's location-based 575,478 tCO2e prints on p. 10, not on p. 11;
ITU L.1390 clause 9 heads printed p. 8 (PDF p. 14), and clause 9.1 follows on
printed p. 9.

Two more were settled in the first round: Orange's three declared values print on
p. 14, not p. 15; ITU-T L.1037 clause 8 heads printed p. 7 (PDF p. 13), not p. 10.

## Placings corrected

The owner ruled on 2026-12-11 that the card is our note and the document is the
evidence, so the card is what was wrong. Five cards were brought to the printed
page. No document, no ledger row and no published value was changed. The text
layer of the named page was read again before each change: ITU-T L.1037 PDF p. 13
carries "8 Handling: Collection, transportation, storage, dismantling, valorization
and final", with clause 8.1 Collection on PDF p. 14; the Orange plan PDF p. 14
carries "almost 18%, going from 6,5 Mt GHG to around 5,4 Mt GHG" and "around 33%";
the AT&T update PDF p. 13 prints the 2025 bars, Scope 1 0.53M, Scope 2 market-based
3.31M, Scope 3 7.83M and total 11.67M; the Telefonica plan PDF p. 10 prints "GHG
emissions in 2025 would have amounted to 575,478 tCO2e"; the Cellnex plan PDF p. 14
prints "10-year Virtual PPA signed in 2024 400 GWh/year | 28% of 2025 electricity
consumption", and PDF p. 5 prints "PPA 400 GWh/year of renewable electricity until
2035"; ITU L.1390 PDF p. 14 prints "9 AI-based energy saving for 5G RAN".

| Card | The card said | The page prints | What changed, and where |
|---|---|---|---|
| `itu-l1037` | clause 8, "Handling: collection to final disposal", on p. 10 | printed p. 7 (PDF p. 13); clause 8.1 Collection on printed p. 8 (PDF p. 14) | the card now says printed p. 7 and names PDF p. 13, in the clause list and in the quotation locator (`sources/itu/itu-l1037.md`); the reading row above and the placing table follow |
| `orange-climate-transition-plan-2025` | the three declared values on p. 15 | p. 14 (PDF p. 14), under 2.3 The 2030 carbon emissions trajectory | the card now says p. 14 (`sources/orange/orange-climate-transition-plan-2025.md`); the three reading rows above and the placing table follow |
| `att-2025` | the 2023-2025 values in the website KPI table | printed p. 13 (PDF p. 13), in the year-over-year chart, and no page was named for the website table | the card now names printed p. 13 and keeps the KPI table as a second published place (`sources/att/att-2025.md`); the four reading rows above follow |
| `telefonica-climate-action-plan-2026` | the location-based 575,478 tCO2e on p. 11 | printed p. 10 (PDF p. 10), in the note on the market-based method | the card now gives p. 10 for that figure and keeps the inventory on p. 11 (`sources/telefonica/telefonica-climate-action-plan-2026.md`); the reading row above follows |
| `itu-l1390` | clause 9 from p. 9 | the heading and opening paragraph on printed p. 8 (PDF p. 14); clause 9.1 AI technology on printed p. 9 (PDF p. 15) | the card now says printed p. 8 (PDF p. 14) and names p. 9 for 9.1 (`sources/itu/itu-l1390.md`); the placing is settled from the heading, not from where the numbered subsections start |
| `cellnex-climate-transition-plan-2026` | the 400 GWh PPA row on p. 5 | printed p. 12 (PDF p. 14): "10-year Virtual PPA signed in 2024 400 GWh/year | 28% of 2025 electricity consumption"; the end year 2035 prints on p. 3 (PDF p. 5) | the row now cites printed p. 12 (PDF p. 14) and the card names both pages (`sources/cellnex/cellnex-climate-transition-plan-2026.md`); the old note said the end year was not printed, which was wrong |

The earlier readings are kept here and in the rows above, never deleted: the card
said p. 10, the card said p. 15, the card said the website KPI table, the card said
p. 11, and the card said p. 9.

Two counts moved with the corrections. The `itu-l1037` row was `differ` only
because of its placing, so it became `match`: match 104 to 105 and differ 2 to 1.
The row was never a value disagreement: the heading the page prints is the heading
the card quotes, and only the page number was wrong. The SBA figure was settled the
same day on the source's side: the card's 1.2 was corrected to the printed 0.8,
which took the last `differ` to `match`, 105 to 106. This round moved two rows from
`note` to `match`, the Vantage total and the Cellnex power purchase agreement, and
one Cellnex note stands: match 106 to 108, differ 0, notes 3 to 1. The placings
fall from 5 to 0 (10 figure rows to 0), which is the ten figure rows of the five
corrected cards.

## Cards

One row per card: what was read, whether the figures it names can be checked against
the text layer, and whether the card now rests on a read page.

| Card | Figures | Match | Differ | No card value | Image-only | Checkable | Rests on a read page |
|---|---:|---:|---:|---:|---:|---|---|
| `telefonica-ar-2024` | 7 | 0 | 0 | 7 | 0 | `no figure named` | yes, 7 figures read; the card names no value |
| `sba-sustainability-report-2025` | 19 | 19 | 0 | 0 | 0 | `readable` | yes, 19 of 19 named values matched |
| `adem-arcep` | 3 | 0 | 0 | 3 | 0 | `no figure named` | yes, 3 figures read; the card names no value |
| `itu-l1470-2020` | 3 | 0 | 0 | 3 | 0 | `no figure named` | yes, 3 figures read; the card names no value |
| `vantage-towers-sustainability-report-fy25` | 17 | 17 | 0 | 0 | 0 | `readable` | yes, 17 figures matched; one carries the page's rounding note |
| `att-2025` | 5 | 0 | 0 | 5 | 0 | `readable` | yes, 5 figures read; the card names no value |
| `ghgp-corp-2004` | 1 | 0 | 0 | 0 | 1 | `image-only` | partly: the page was opened, its table is an image |
| `ghgp-scope3-standard-2011` | 2 | 0 | 0 | 2 | 0 | `no figure named` | yes, 2 figures read; the card names no value |
| `itu-l1480` | 2 | 0 | 0 | 2 | 0 | `no figure named` | yes, 2 figures read; the card names no value |
| `ghgp-product-standard-2011` | 2 | 0 | 0 | 2 | 0 | `no figure named` | yes, 2 figures read; the card names no value |
| `ghgp-scope2-guidance-2015` | 2 | 0 | 0 | 2 | 0 | `no figure named` | yes, 2 figures read; the card names no value |
| `gsma-mnz-2024` | 6 | 0 | 0 | 6 | 0 | `no figure named` | yes, 6 figures read; the card names no value |
| `pcaf-2025` | 2 | 0 | 0 | 2 | 0 | `no figure named` | yes, the two tables the card names are on the pages it names; it names no value |
| `itu-l1450` | 4 | 0 | 0 | 4 | 0 | `no figure named` | yes, 4 figures read; the card names no value |
| `itu-l1450-2025` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, 1 figure read from the same file as `itu-l1450`; no value named |
| `telefonica-climate-action-plan-2026` | 8 | 7 | 0 | 1 | 0 | `readable` | yes, 7 of 7 named values matched |
| `itu-l1410` | 3 | 0 | 0 | 3 | 0 | `no figure named` | yes, 3 figures read; the card names no value |
| `gsma-esg-metrics-2024` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, 1 page read; the card names no value |
| `ghgp-ict-sector-guidance-2017` | 2 | 0 | 0 | 2 | 0 | `no figure named` | yes, 2 figures read; the card names no value |
| `lunden-european-telecom-operators-2022` | 8 | 8 | 0 | 0 | 0 | `readable` | yes, 8 of 8 named values matched |
| `unctad-der-2024` | 3 | 0 | 0 | 3 | 0 | `no figure named` | yes, 3 figures read; the card names chapter III and no figure |
| `ghgp-scope3-calculation-guidance-2013` | 2 | 0 | 0 | 2 | 0 | `no figure named` | yes, 2 figures read; the card names no figure |
| `cellnex-climate-transition-plan-2026` | 5 | 4 | 0 | 0 | 0 | `readable` | yes, 4 of 4 named values matched; 1 note, our arithmetic on the site total |
| `ghgp-faq` | 0 | 0 | 0 | 0 | 0 | `no figure named` | yes, pages read; the card names no figure |
| `tim-brasil-cdp-climate-response-2026` | 3 | 3 | 0 | 0 | 0 | `readable` | yes, 3 of 3 named values matched |
| `dt-cr-2025` | 2 | 2 | 0 | 0 | 0 | `readable` | yes, 2 of 2 named values matched; both on the page the card names |
| `tpt-disclosure-framework-2023` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, 1 figure read; the card names no figure |
| `american-tower-sustainability-report-2025` | 11 | 11 | 0 | 0 | 0 | `readable` | yes, 11 of 11 named values matched |
| `gsmai-true-north-2024` | 3 | 0 | 0 | 3 | 0 | `no figure named` | yes, 3 figures read; the card names no figure |
| `itu-l1390` | 4 | 0 | 0 | 4 | 0 | `readable` | yes, 4 rows read; the clause 9 placing now names printed p. 8 |

| `itu-sup64` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, Table 8-3 read; the card names no value |
| `sbti-cnzs-2026` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 18 read; the card names no value |
| `orange-climate-transition-plan-2025` | 8 | 7 | 0 | 1 | 0 | `readable` | yes, 8 figures read; the card's page holds |
| `sbti-cnzs-v2-2026` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 7 read; the card names no page |
| `malmodin-lunden-ict-em-2018` | 9 | 9 | 0 | 0 | 0 | `readable` | yes, 9 figures read; the card names the tables and no page |
| `connect-europe-2026` | 3 | 0 | 0 | 3 | 0 | `no figure named` | yes, p. 5 read; the card names no figure |
| `sbti-ict-2020` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 20 read; the card names no value |
| `esrs-2023-2772` | 2 | 2 | 0 | 0 | 0 | `readable` | yes, 2 figures read after the file opened by route C5 |
| `ghgp-s3-p1-2026` | 1 | 1 | 0 | 0 | 0 | `readable` | yes, 1 figure read; the card names no page |
| `itu-e-2025` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 64 read; the card names no figure |
| `eu-dc-2024` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 10 read; the card names no figure |
| `itu-sup57-2023` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 2 read; the card names no figure |
| `vodafone-climate-transition-plan-2025-2027` | 8 | 8 | 0 | 0 | 0 | `readable` | yes, 8 figures read; the card names no page |
| `ecorating-methodology` | 2 | 2 | 0 | 0 | 0 | `readable` | yes, 2 figures read; the card names no page |
| `world-bank-greentel` | 1 | 1 | 0 | 0 | 0 | `readable` | yes, 1 figure read; the card's page holds |
| `ghgp-cs-p1-2025` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 1 read; the card names no figure |
| `ghgp-iso-2026` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 4 read; the card names no figure |
| `gsma-circ` | 2 | 2 | 0 | 0 | 0 | `readable` | yes, 2 figures read; the card's page holds |
| `ifrs-transition-guidance` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 17 read; the card names no figure |
| `itu-l1037` | 2 | 2 | 0 | 0 | 0 | `readable` | yes, 2 rows read; the card's page holds |
| `itu-l1420-2012` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 5 read; the card names no figure |
| `ngmn-esr` | 1 | 1 | 0 | 0 | 0 | `readable` | yes, 1 figure read; the card's page holds |
| `oecd-networks` | 1 | 0 | 0 | 1 | 0 | `no figure named` | yes, p. 4 read; the card names no figure |
| `sbti-cnzs-criteria-2026` | 1 | 1 | 0 | 0 | 0 | `readable` | yes, 1 figure read; the card's page holds |
| `sbti-near-term-criteria-2026` | 1 | 1 | 0 | 0 | 0 | `readable` | yes, 1 figure read; the card's page holds |
## The one difference, settled

`sba-sustainability-report-2025`, printed p. 113 (PDF p. 115), Table 7, prints
"Electricity intensity per tower (MWh/towers) 1.0 0.9 0.8". The card published
**1.2 MWh per tower**, its own arithmetic on 54.5 thousand MWh over 46,328 towers;
the printed figure is **0.8**. The owner ruled on 2026-12-11 that the source wins,
so the card now names the printed 0.8 and the 1.2 is kept only as history.

Our 1.2 was wrong for this quantity: the 54.5 thousand MWh also covers data centres
(13.2) and offices and warehouses (4.8), and the printed intensity divides the
towers' electricity alone (38.5 thousand MWh) by the tower count. The row is now
`match`, and no figure in the fifty-five cards differs from the page.

## Note rows

Three rows carried a note in the first reading. The owner ruled on 2026-12-11 that
the document is the evidence and our note is not, so each note now says what it is,
in its first words:

- `vantage-towers-sustainability-report-fy25`, p. 10: a normal citation. The page
  prints its own rounding note, "due to rounding to whole numbers, the total shown
  on this page is 2 units higher than calculated value", and the card's calculated
  value is what that note describes. The row is now `match`, and the quoted sentence
  is its note.
- `cellnex-climate-transition-plan-2026`, the site total: our reading - arithmetic.
  The page prints the ten country site counts and no group total, so the card's site
  total is their sum. The note says so in its first words and carries no figure the
  page does not print.
- `cellnex-climate-transition-plan-2026`, the power purchase agreement: neither, so
  it goes. The page prints "PPA 400 GWh/year of renewable electricity until 2035" on
  printed p. 3, and the old note said the end year was not printed, which was wrong;
  the note also named p. 5 for a passage printed on p. 12. The row now cites printed
  p. 12 (PDF p. 14) and carries the p. 3 end year, both quotations and no reading of
  ours.

No note now carries a figure the cited page does not print.

## Image-only

`ghgp-corp-2004`, p. 30 (PDF 30): the worked example is a picture, so no figure is
confirmed from it. No optical character recognition (a machine reading of the picture)
was run. No other page in the fifty-five cards needed that treatment.

None. `esrs-2023-2772` did not open on 2026-12-11 through the address its card
declares; it opened the same day through the Cellar manifestation address recorded
in [source-retry.md](source-retry.md), with the bytes and SHA-256 the card declares,
and both pages the card names were read. The card is unchanged.

## Not read

- The image-only table of `ghgp-corp-2004` (p. 30), until the owner decides on a
  machine reading of the image.
- The Corporate Responsibility KPIs page on the AT&T website, which the `att-2025`
  card names beside the PDF.
- Nothing from the fifty-five cards. The four cards outside the inventory's
  has-figures set, and the one image-only table, are outside this report.

## Decision

The owner decides: whether the `ghgp-corp-2004` image table should be read by
machine, and by which tool; and whether the card-reading round is now complete.
Three matters are settled by the owner's rulings of 2026-12-11: the SBA figure, where
the source wins and the card names the printed 0.8; the three note rows, where the
page is the evidence and our reading says so; and the three remaining placings, where
the cards now name the printed page.
