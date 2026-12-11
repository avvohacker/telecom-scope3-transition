# Card reading, 2026-12-11

Date: 2026-12-11. Question: decision 11 left 55 cards whose figures nobody had
read. Twenty of them are read here, in the order [card-figure-inventory.md]
(card-figure-inventory.md) lists them: batches 1 and 2, ten cards each. Each figure
row gives the value as the document prints it, the printed page and the PDF page,
and whether the card's value matches. No card, ledger row or site page changed.

## Result

| Figures | Count |
|---|---:|
| Cards read | 20 |
| Figures registered in total | 98 |
| Card value matches the page | 49 |
| Card value differs from the page | 1 |
| No card value to compare (the card names no figure) | 46 |
| Image-only table (page opened, no text) | 1 |
| Rounding note the page itself explains | 1 |
| Documents that could not be opened | 0 |

**Nineteen of the twenty cards rest on a read page; one rests partly**
(`ghgp-corp-2004`, whose counted tables are images). No card rests on nothing.

## The twenty cards

Batch 1, in the inventory's order: `telefonica-ar-2024`,
`sba-sustainability-report-2025`, `adem-arcep`, `itu-l1470-2020`,
`vantage-towers-sustainability-report-fy25`, `att-2025`, `ghgp-corp-2004`,
`ghgp-scope3-standard-2011`, `itu-l1480`, `ghgp-product-standard-2011`.

Batch 2, next in the same order: `ghgp-scope2-guidance-2015`, `gsma-mnz-2024`,
`pcaf-2025`, `itu-l1450`, `itu-l1450-2025`, `telefonica-climate-action-plan-2026`,
`itu-l1410`, `gsma-esg-metrics-2024`, `ghgp-ict-sector-guidance-2017`,
`lunden-european-telecom-operators-2022`.

## Method

Each card names one file and its SHA-256. Eight of the twenty files were held
under `.verify/`. The other eight downloads, made on 2026-12-11 with a browser user
agent and the publisher's own page as referrer, all answered HTTP 200 (the request
succeeded):

| Card | HTTP | Bytes | SHA-256 against the card |
|---|---:|---:|---|
| `telefonica-ar-2024` | 200 | 41,273,417 | matches `b6c56d0a…3ba02d` |
| `adem-arcep` | 200 | 4,023,320 | matches `b8e8030e…629b4` |
| `itu-l1480` | 200 | 6,110,757 | matches `92e65a41…df83f` |
| `ghgp-product-standard-2011` | 200 | 3,427,182 | matches `fdc21b79…d3c0c` |
| `gsma-mnz-2024` | 200 | 7,737,292 | matches `551f39b0…d55f4` |
| `itu-l1450` | 200 | 4,009,826 | matches `6b616b22…4cf218` |
| `itu-l1410` | 200 | 5,129,958 | matches `34bb02a2…061d2a` |
| `gsma-esg-metrics-2024` | 200 | 3,442,403 | matches `5b80120e…bab74f` |

`itu-l1450` and `itu-l1450-2025` are two cards for one file: the SHA-256 is the same,
so the file was fetched once and read once for both cards. No second fetch was made.
Every read is the text layer of the named page, extracted page by page with PyPDF
(a Python library that reads PDF pages). Where a figure sits in a chart, its label
is text on the page and is read the same way. A table that exists only as a picture
is reported `image-only`; no machine reading of an image was run this turn.

## Figures

One row per figure. `Card says` is the value the card states for that figure, or
`-` when the card states none. `State`: `match`, `differ`, `no card value`,
`image-only`, `note`.

| Card | Figure as the document prints it | Page (printed / PDF) | Card says | State | Note |
|---|---|---|---|---|---|
| `telefonica-ar-2024` | Scope 1: 122,874 tCO2e (2024) | p. 206 / 433 | - | `no card value` | Table 3, GHG emissions breakdown |
| `telefonica-ar-2024` | Scope 2 (location-based method): 939,452 tCO2e | p. 206 / 433 | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Scope 2 (market-based method): 152,327 tCO2e | p. 206 / 433 | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Scope 1+2 (market-based method): 275,201 tCO2e | p. 206 / 433 | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Scope 3, significant categories: 1,962,411 tCO2e | p. 206 / 433 | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Total GHG emissions (Scope 1+2+3; market-based): 2,237,611 tCO2e | p. 206 / 433 | - | `no card value` | Table 3 |
| `telefonica-ar-2024` | Total energy consumption: 6,059,374 MWh (2024) | p. 206 / 433 | - | `no card value` | Table 2, energy consumption evolution |
| `sba-sustainability-report-2025` | we owned 46,328 towers (as of December 31, 2025) | p. 5 / 5 | 46,328 towers | `match` | also printed on p. 130 as IF-RE-000.A |
| `sba-sustainability-report-2025` | 17,394 wireless towers in the United States and its territories | p. 6 / 6 | 17,394 | `match` |  |
| `sba-sustainability-report-2025` | 28,934 towers in [nine countries, South Africa and Tanzania] | p. 6 / 6 | 28,934 | `match` |  |
| `sba-sustainability-report-2025` | each of our towers had an average of 1.8 tenants | p. 5 / 5 | 1.8 tenants per tower | `match` | also p. 130 |
| `sba-sustainability-report-2025` | Scope 1 9.3 (thousands of mtCO2e, 2025) | p. 112 / 114 | 9.3 | `match` | Table 6, Emissions |
| `sba-sustainability-report-2025` | Scope 2 (location-based) 22.6 | p. 112 / 114 | 22.6 location-based | `match` | Table 6 |
| `sba-sustainability-report-2025` | Scope 2 (market-based) 14.6 | p. 112 / 114 | 14.6 market-based | `match` | Table 6; the statement on p. 117 prints 14,643 t |
| `sba-sustainability-report-2025` | Total scope 1 and scope 2 (market-based) 23.9 | p. 112 / 114 | 23.9 | `match` | Table 6 |
| `sba-sustainability-report-2025` | Category 1: Purchased goods and services 45.3 | p. 112 / 114 | 45.3 | `match` | Table 6 |
| `sba-sustainability-report-2025` | Category 13: Downstream leased assets 127.5 | p. 112 / 114 | 127.5 | `match` | Table 6 |
| `sba-sustainability-report-2025` | Total scope 3 216.4 | p. 112 / 114 | 216.4 | `match` | Table 6 |
| `sba-sustainability-report-2025` | GHG intensity per tower 0.5 (mtCO2e) | p. 112 / 114 | 0.5 tCO2e per tower | `match` | Table 6 |
| `sba-sustainability-report-2025` | Total electricity consumption 54.5 (thousands of MWh) | p. 113 / 115 | 54.5 thousand MWh | `match` | Table 7, Energy |
| `sba-sustainability-report-2025` | Electricity from renewable sources 22.3 | p. 113 / 115 | 22.3 | `match` | Table 7 |
| `sba-sustainability-report-2025` | Electricity from non-renewable sources 32.1 | p. 113 / 115 | 32.1 | `match` | Table 7 |
| `sba-sustainability-report-2025` | Total fuel consumption 35.5 | p. 113 / 115 | 35.5 | `match` | Table 7 |
| `sba-sustainability-report-2025` | savings per U.S. tower are approximately 1.5-2.0 MWh annually, equivalent to nearly 1 metric tonne of CO2e | p. 89 / 91 | 1.5 to 2.0 MWh per U.S. tower per year | `match` |  |
| `sba-sustainability-report-2025` | More than 5,200 of our U.S. towers have LED lighting systems | p. 89 / 91 | more than 5,200 towers converted | `match` |  |
| `sba-sustainability-report-2025` | Electricity intensity per tower (MWh/towers) 0.8 | p. 113 / 115 | 1.2 MWh per tower, by the card's own arithmetic | `differ` | The card says its 1.2 is arithmetic on 54.5 GWh over 46,328 towers and not a figure SBA publishes; the report prints its own intensity, 0.8 MWh per tower. The two differ by the data-centre and office load the 54.5 contains. Left unchanged for the owner. |
| `adem-arcep` | Téléphones 116 578 847 (2020) | p. 51 / 51 | - | `no card value` | Tableau récapitulatif, nombre d'unités |
| `adem-arcep` | Smartphones 69 600 000 (2020) | p. 51 / 51 | - | `no card value` | same table |
| `adem-arcep` | Objets connectés IoT 244 520 241 (2020) | p. 51 / 51 | - | `no card value` | same table; 776 083 961 for 2030 and 3 552 333 067 for 2050 |
| `itu-l1470-2020` | Emission factors including supply chain and grid losses, 2025: 0.351 kg CO2e/kWh (perspective A) | p. 6 / 14 | - | `no card value` | Table 1, electricity emission factors |
| `itu-l1470-2020` | Emission factors used for the SBT initiative, 2025: 0.281 kg CO2e/kWh (perspective B) | p. 6 / 14 | - | `no card value` | Table 1; the card names the two perspectives and no value |
| `itu-l1470-2020` | Mobile network electricity consumption 90 TWh, 48 Mt CO2e in both perspectives (2015) | p. 7 / 15 | - | `no card value` | Table 2, ICT sector baseline for 2015 |
| `vantage-towers-sustainability-report-fy25` | Towers 48 167 (count) | p. 10 / 10 | 48,167 towers | `match` | Our Global Footprint |
| `vantage-towers-sustainability-report-fy25` | 16 979 GBT sites | p. 8 / 8 | 16,979 ground-based towers | `match` |  |
| `vantage-towers-sustainability-report-fy25` | 29 424 RTT sites | p. 8 / 8 | 29,424 rooftop towers | `match` |  |
| `vantage-towers-sustainability-report-fy25` | 1 764 DAS and Small Cell sites | p. 8 / 8 | 1,764 DAS and small-cell sites | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Total Energy consumption 164 315 MWh | p. 46 / 46 | 164,315 MWh | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Renewable energy consumption 159 686 MWh | p. 46 / 46 | 159,686 MWh | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Non-renewable energy consumption 4 629 MWh | p. 46 / 46 | 4,629 MWh | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Total energy production 3 427 MWh | p. 46 / 46 | 3,427 MWh | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Scope 1 3 273 tCO2e | p. 46 / 46 | 3,273 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Scope 2 (Market-based) 165 tCO2e | p. 46 / 46 | 165 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Scope 3 338 575 tCO2e | p. 46 / 46 | 338,575 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Category 1 Goods & Services 26 383 | p. 46 / 46 | 26,383 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Category 2 Capital Goods 141 161 | p. 46 / 46 | 141,161 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Category 13 Downstream leased assets 120 022 | p. 46 / 46 | 120,022 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Category 15 Investments 35 543 | p. 46 / 46 | 35,543 | `match` |  |
| `vantage-towers-sustainability-report-fy25` | Total 342 014 tCO2e | p. 46 / 46 | 342,014 | `match` | p. 10 prints a footprint total of 342 016 and states that rounding makes the page total 2 units higher than the calculated value |
| `vantage-towers-sustainability-report-fy25` | GHG Footprint (2) 342 016 tCO2e | p. 10 / 10 | 342,014 | `note` | The page itself explains the difference as rounding; not a card error. |
| `att-2025` | Scope 1 0.53M (million MT CO2e, 2025 bar) | p. 13 / 13 | - | `no card value` | AT&T GHG inventory chart, labels read from the page |
| `att-2025` | Scope 2 (market-based) 3.31M | p. 13 / 13 | - | `no card value` | same chart |
| `att-2025` | Scope 3 7.83M | p. 13 / 13 | - | `no card value` | same chart; 0.53 + 3.31 + 7.83 = 11.67 |
| `att-2025` | Total reported emissions 11.67M (2025) | p. 13 / 13 | - | `no card value` | same chart |
| `att-2025` | 459,700 MT CO2e and 4,386,172 MT CO2e | p. 13 / 13 | - | `no card value` | the two callout figures on the page |
| `ghgp-corp-2004` | Table 1, Table 2, Figure 4 and the other counted tables are images: the text layer of the page holds no value | p. 30 / 30 | - | `image-only` | The page was opened and its text extracted; the table is a picture, so no figure is confirmed from it. |
| `ghgp-scope3-standard-2011` | Figure 5.4: coal mining 5 t CO2e; generator 100 t CO2e for 100 MWh; T&D losses 10 t CO2e; end user 90 t CO2e | p. 42 / 44 | - | `no card value` | the standard says all numbers are illustrative only; emission factor 1 t CO2e/MWh |
| `ghgp-scope3-standard-2011` | Emission factor of the electricity sold by Company B: 1 t CO2e/MWh | p. 42 / 44 | - | `no card value` | same figure |
| `itu-l1480` | avoided carbon emissions of 31.0 T over this lifetime (offshore wind turbine) | p. 115 / 125 | - | `no card value` | Table VII.6, quantification of effect 2.a.1.a) |
| `itu-l1480` | Emission factor 0.826 kgCO2e/km (light commercial vehicle, diesel, 7% biodiesel) | p. 115 / 125 | - | `no card value` | consequence 2.a.1.b, maintenance travel |
| `ghgp-product-standard-2011` | Coconuts 327,812 ha in 1988, 174,000 ha in 2008, difference -153,812 ha | p. 124 / 126 | - | `no card value` | Table B.2, worked example on land-use change |
| `ghgp-product-standard-2011` | % growth that can be covered by crop to crop conversion 27.4 | p. 124 / 126 | - | `no card value` | Table B.2 |
| `ghgp-scope2-guidance-2015` | U.S. operations 5,000 MWh: 1,000 MWh PPA with REC retention, 2,000 MWh REC bundled with energy, 1,000 MWh REC not bundled, 1,000 MWh remaining energy without contractual instruments, each at 0 mt CO2e | p. 51 / 53 | - | `no card value` | worked example in chapter 6, Calculating Emissions |
| `ghgp-scope2-guidance-2015` | total energy consumption 10,000 mwh; total scope 2 emissions for market-based method 2,250 mt co2e | p. 51 / 53 | - | `no card value` | same example; the card names the eight quality criteria and no value |
| `gsma-mnz-2024` | Operational emissions fell in most regions between 2019 and 2022, led by a 50% reduction in Europe | p. 6 / 6 | - | `no card value` |  |
| `gsma-mnz-2024` | operators reduced their emissions by 20-30% [North America, Latin America, Middle East and North Africa] | p. 6 / 6 | - | `no card value` |  |
| `gsma-mnz-2024` | the industry's overall emissions, including Scope 3, [must] fall by around 7% per year to 2030 | p. 6 / 6 | - | `no card value` |  |
| `gsma-mnz-2024` | combined Scope 1 and 2 (market-based) emissions fell 6% [2019-2022] | p. 6 / 6 | - | `no card value` |  |
| `gsma-mnz-2024` | the average connection consumed around 30 kWh in 2022 | p. 6 / 6 | - | `no card value` |  |
| `gsma-mnz-2024` | Operators disclosing to CDP purchased 50 TWh of renewable electricity in 2022 - one-third of their purchased electricity, up from 14% in 2019 | p. 6 / 6 | - | `no card value` |  |
| `pcaf-2025` | Table 5.1-1: for reports published in 2025 onwards, every NACE Level 2 sector [scope 3 required] | p. 41 / 41 | - | `no card value` | the table the card names is on the page it names |
| `pcaf-2025` | Table 5.1-2: score 1 = highest data quality, score 5 = lowest data quality | p. 46 / 46 | - | `no card value` | the table the card names is on the page it names |
| `itu-l1450` | Table X.3, company data: 229 TWh electricity; 30 TWh renewables; 111 Mt CO2e scope 2; 8.4 Mt CO2e scope 1; 3.3 Mt CO2e selected scope 3 | p. 83 / 91 | - | `no card value` | networks, 2020 baseline |
| `itu-l1450` | Table X.3, total: 270 TWh; 24 TWh renewables; 122 Mt CO2e scope 2; 18 Mt CO2e scope 1; 30 Mt CO2e scope 3 | p. 83 / 91 | - | `no card value` |  |
| `itu-l1450` | Table X.3, original study total: 244 TWh; 24 TWh; 106 Mt CO2e; 18 Mt CO2e; 30 Mt CO2e | p. 83 / 91 | - | `no card value` |  |
| `itu-l1450` | Table X.3, data centres: -23 TWh; -6 TWh renewables; -8.7 Mt CO2e scope 2; -0.8 Mt CO2e scope 1 | p. 83 / 91 | - | `no card value` | the study allocates data-centre load away from networks |
| `itu-l1450-2025` | Table X.3, total: 270 TWh and 122 Mt CO2e scope 2 for the sector baseline | p. 83 / 91 | - | `no card value` | same file and SHA-256 as itu-l1450; one fetch served both cards |
| `telefonica-climate-action-plan-2026` | Scope 1 61,860 tCO2e | p. 11 / 11 | 61,860 | `match` | 2025 inventory |
| `telefonica-climate-action-plan-2026` | Scope 2 (market) 17,864 tCO2e | p. 11 / 11 | 17,864 | `match` | 2025 inventory |
| `telefonica-climate-action-plan-2026` | Scope 3 2,373,258 tCO2e | p. 11 / 11 | 2,373,258 | `match` | 2025 inventory |
| `telefonica-climate-action-plan-2026` | Total GHG emissions 2,452,982 tCO2e | p. 11 / 11 | 2,452,982 | `match` | 2025 inventory |
| `telefonica-climate-action-plan-2026` | Category 1 1,555,706 tCO2e | p. 11 / 11 | - | `no card value` | the card says category 1 is the largest single line and names no value |
| `telefonica-climate-action-plan-2026` | 96.7% of total emissions are currently indirect emissions from Telefonica's value chain | p. 10 / 10 | 96.7% | `match` |  |
| `telefonica-climate-action-plan-2026` | Using the location-based method ... would have amounted to 575,478 tCO2e | p. 10 / 10 | 575,478 | `match` | the card places this figure on p. 11; the page that prints it is p. 10 |
| `telefonica-climate-action-plan-2026` | Reduce total emissions by 90% (-90%) and -56% [scope 3] | p. 8 / 8 | -90% for scopes 1 and 2 and -56% for scope 3 by 2030 | `match` | interim targets on the 2015 and 2016 bases |
| `itu-l1410` | 80 = (1-40%)x80+40%x((0x10+(1-0)x80x1/1)) | p. 112 / 124 | - | `no card value` | worked example of the 100/0 and 0/100 methods, Figure VI.1 |
| `itu-l1410` | 66 = (1-40%)x80+40%x((0.5x10+(1-0.5)x80x1/1)) | p. 112 / 124 | - | `no card value` | worked example of the 50/50 method, Figure VI.2 |
| `itu-l1410` | -35.55 = (1-0.5)x90%x(1-80x1/1) | p. 112 / 124 | - | `no card value` | same example |
| `gsma-esg-metrics-2024` | Environment KPI table: GSMA-ENV-01, 1.1a and 1.1b, science-based targets and net zero target [Yes/No] | p. 22 / 22 | - | `no card value` | the framework prints definitions and no measured value |
| `ghgp-ict-sector-guidance-2017` | ECD = 5,600 MWh/day >> EVoD = 17 MWh/day, 0.3 percent of the customer-domain energy use | p. 2-14 / 52 | - | `no card value` | screening test 1, telecommunications network services |
| `ghgp-ict-sector-guidance-2017` | EVoD = 1,000 Gbps x 4 kWh/day-Gbps = 4,000 kWh/day or 4 MWh/day, 0.07 percent | p. 2-14 / 52 | - | `no card value` | screening test 2 |
| `lunden-european-telecom-operators-2022` | Table 12, electricity consumption (TWh): 14.5 [ETNO Europe], 38.4 [EU-28], 39.5 [Europe-30], 2018 | p. 18 / 18 | 14.5 TWh, 38.4 TWh, 39.5 TWh | `match` |  |
| `lunden-european-telecom-operators-2022` | Table 12, total CO2 emissions (Mt): 3.36 [ETNO Europe], 13.5 [EU-28], 14 [Europe-30] | p. 18 / 18 | 3.36 Mt, 13.5 Mt, 14 Mt | `match` |  |
| `lunden-european-telecom-operators-2022` | Table 12, additional fuel and energy supply CO2e (scope 3) based on LCA (Mt CO2e): 0.67 [ETNO], 2.5 [Europe-30] | p. 18 / 18 | 0.67 Mt for ETNO Europe and 2.5 Mt for Europe-30 | `match` |  |
| `lunden-european-telecom-operators-2022` | EU-27 total electricity consumption estimated at about 29 TWh for 2020, covering about 865 million subscriptions | p. 19 / 19 | EU-27 estimated at 29 TWh for 2020 | `match` |  |
| `lunden-european-telecom-operators-2022` | Electricity consumption decreased 1% (from 14.5 TWh in 2018 to 14.3 TWh in 2020); renewable electricity rose from 10.3 to 12.2 TWh | p. 16 / 16 | ETNO operators' consumption fell from 14.5 to 14.3 TWh while renewable electricity rose from 10.3 to 12.2 TWh | `match` | also Table 13, 14,257 GWh and 12,200 GWh for 2020, p. 18 |
| `lunden-european-telecom-operators-2022` | operational carbon intensity of the operators equaled 6.6-kg CO2 eq per subscription (excluding embodied emissions) | p. 24 / 24 | 6.6 kgCO2e per subscription in 2018 | `match` |  |
| `lunden-european-telecom-operators-2022` | a total average of 26 kWh/subscription | p. 24 / 24 | 26 kWh per subscription | `match` |  |
| `lunden-european-telecom-operators-2022` | an average EU electricity emission factor of 0.3-kg CO2e/kWh | p. 17 / 17 | average EU factor of 0.3 kgCO2e/kWh | `match` |  |

## Cards

One row per card: what was read, and whether the card now rests on a read page.

| Card | Class | Figures | Match | Differ | No card value | Image-only | Rests on a read page |
|---|---|---:|---:|---:|---:|---:|---|
| `telefonica-ar-2024` | `has-figures` | 7 | 0 | 0 | 7 | 0 | yes, 7 figures read; the card names no value |
| `sba-sustainability-report-2025` | `has-figures` | 19 | 18 | 1 | 0 | 0 | yes, 18 of 19 named values matched; 1 differs |
| `adem-arcep` | `has-figures` | 3 | 0 | 0 | 3 | 0 | yes, 3 figures read; the card names no value |
| `itu-l1470-2020` | `has-figures` | 3 | 0 | 0 | 3 | 0 | yes, 3 figures read; the card names no value |
| `vantage-towers-sustainability-report-fy25` | `has-figures` | 17 | 16 | 0 | 0 | 0 | yes, 16 figures matched |
| `att-2025` | `has-figures` | 5 | 0 | 0 | 5 | 0 | yes, 5 figures read; the card names no value |
| `ghgp-corp-2004` | `has-figures` | 1 | 0 | 0 | 0 | 1 | partly: the page was opened, its table is an image |
| `ghgp-scope3-standard-2011` | `has-figures` | 2 | 0 | 0 | 2 | 0 | yes, 2 figures read; the card names no value |
| `itu-l1480` | `has-figures` | 2 | 0 | 0 | 2 | 0 | yes, 2 figures read; the card names no value |
| `ghgp-product-standard-2011` | `has-figures` | 2 | 0 | 0 | 2 | 0 | yes, 2 figures read; the card names no value |
| `ghgp-scope2-guidance-2015` | `has-figures` | 2 | 0 | 0 | 2 | 0 | yes, 2 figures read; the card names no value |
| `gsma-mnz-2024` | `has-figures` | 6 | 0 | 0 | 6 | 0 | yes, 6 figures read; the card names no value |
| `pcaf-2025` | `has-figures` | 2 | 0 | 0 | 2 | 0 | yes, the two tables the card names are on the pages it names; it names no value |
| `itu-l1450` | `has-figures` | 4 | 0 | 0 | 4 | 0 | yes, 4 figures read; the card names no value |
| `itu-l1450-2025` | `has-figures` | 1 | 0 | 0 | 1 | 0 | yes, 1 figure read from the same file as `itu-l1450`; no value named |
| `telefonica-climate-action-plan-2026` | `has-figures` | 8 | 7 | 0 | 1 | 0 | yes, 7 of 7 named values matched |
| `itu-l1410` | `has-figures` | 3 | 0 | 0 | 3 | 0 | yes, 3 figures read; the card names no value |
| `gsma-esg-metrics-2024` | `has-figures` | 1 | 0 | 0 | 1 | 0 | yes, 1 page read; the card names no value |
| `ghgp-ict-sector-guidance-2017` | `has-figures` | 2 | 0 | 0 | 2 | 0 | yes, 2 figures read; the card names no value |
| `lunden-european-telecom-operators-2022` | `has-figures` | 8 | 8 | 0 | 0 | 0 | yes, 8 of 8 named values matched |

## The one difference

`sba-sustainability-report-2025` says the portfolio electricity of 54.5 thousand MWh
over 46,328 towers is about **1.2 MWh per tower**, and says in the same sentence that
the quotient is the card's arithmetic and not a value SBA publishes. The report prints
its own electricity intensity per tower on p. 113 (PDF 115): **0.8 MWh/tower**, because
the 54.5 thousand MWh also covers data centres (13.2) and offices and warehouses (4.8).
Both statements are true of the figures they use; the two intensities answer different
questions. The card is left unchanged, and the owner decides whether the card should
name 0.8 beside its own 1.2.

No other card's figure differs from its page. Two page placings in cards are off by
one page and are registered, not corrected: Telefonica's 575,478 tCO2e prints on p. 10
and the card puts it on p. 11, and `att-2025` points at a table on the publisher's
website while the PDF prints the same 2025 bars in the chart on p. 13.

## Image-only

`ghgp-corp-2004`, p. 30 (PDF 30): the page carries the standard's worked example as a
picture, so its figures are not in the text layer. The row is `image-only` and the page
is named. No optical character recognition (a machine reading of the picture) was run.

## Documents not opened

None. Every download answered HTTP 200 and matched the SHA-256 the card declares, so
every figure above comes from a page of the declared file.

## Not read

- The image-only table of `ghgp-corp-2004` (p. 30), until the owner decides on a
  machine reading of the image.
- The Corporate Responsibility KPIs page on the AT&T website, which the `att-2025` card
  names beside the PDF.
- The remaining 35 cards of the 55.

## Decision

The owner decides: whether to keep the SBA card's 1.2 MWh per tower or to cite the
published 0.8 beside it; whether the `ghgp-corp-2004` image table should be read by
machine, and by which tool; and whether the next batch is the 35 cards that remain.
