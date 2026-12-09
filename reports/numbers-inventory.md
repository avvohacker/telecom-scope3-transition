# Numeric value inventory

A census of every numeric value printed in the corpus and in the exported tables. It records where each value sits, how it is printed and what it represents. It corrects nothing, normalises nothing and rounds nothing.

Corpus release: `0.6`. Schema version: `1`.

## Headline

- **5341 values** in 30 files.
- **2342 in tables**, **2768 in prose**, **231 in fenced code blocks**.
- 28 indexed corpus documents, the bibliography register (29 Markdown files under `corpus/`) and the export `dist/tables.csv`.
- 315 values carry a note: an approximation, a range, a separator that can be read two ways or a derived marker.

## Ten files with the most values

| Rank | File | Values | Table | Prose | Code |
|---:|---|---:|---:|---:|---:|
| 1 | `corpus/reference/company-data-cards.md` | 1578 | 579 | 999 | 0 |
| 2 | `corpus/reference/verification.md` | 622 | 574 | 48 | 0 |
| 3 | `dist/tables.csv` | 614 | 614 | 0 | 0 |
| 4 | `corpus/reference/bibliography.md` | 447 | 0 | 447 | 0 |
| 5 | `corpus/23-esrs-e1-1-transition-plan.md` | 392 | 215 | 177 | 0 |
| 6 | `corpus/22-csrd-esrs-2026.md` | 218 | 59 | 159 | 0 |
| 7 | `corpus/20-calculation-recipes.md` | 206 | 8 | 100 | 98 |
| 8 | `corpus/24-data-centres-ai-demand.md` | 120 | 0 | 120 | 0 |
| 9 | `corpus/00-telecom-value-chain.md` | 113 | 29 | 84 | 0 |
| 10 | `corpus/16-target-setting-sbti.md` | 110 | 47 | 53 | 10 |

## Values by meaning

| Meaning | Values | What it covers |
|---|---:|---|
| emission | 810 | A mass of greenhouse gas, in a CO2e unit (tCO2e, ktCO2e, MtCO2e, kgCO2e). |
| share | 250 | A proportion of a stated whole (a share of a total, in per cent). |
| percentage | 475 | A percentage that is not a share of a stated whole: a rate, a change or a target. |
| year | 1070 | A calendar year, a fiscal year, a date or a target year. |
| count | 766 | A number of things: operators, sites, categories, countries, units of equipment. |
| intensity | 104 | A quantity per unit: energy per data volume, emissions per connection or per kilometre. |
| temperature | 16 | A temperature, in practice a climate threshold such as 1.5 C or 2 C. |
| energy | 73 | An amount of energy or power (kWh, MWh, GWh, TWh, kW, MW). |
| data | 9 | A data volume (GB, TB, PB). |
| factor | 50 | A factor used to convert one quantity into another, including emission factors and currency amounts. |
| reference | 1718 | An ordinal or identifier: a category number, a scope number, a standard edition, a version. |
| other | 0 | A value the rules could not place; read the printed text. |

## Per document

| File | Values | Table | Prose | Code |
|---|---:|---:|---:|---:|
| `corpus/00-telecom-value-chain.md` | 113 | 29 | 84 | 0 |
| `corpus/01-scopes-boundaries-consolidation.md` | 67 | 6 | 61 | 0 |
| `corpus/02-scope3-categories.md` | 104 | 36 | 58 | 10 |
| `corpus/03-data-quality-uncertainty.md` | 34 | 19 | 15 | 0 |
| `corpus/04-emission-factors.md` | 52 | 7 | 31 | 14 |
| `corpus/05-cat1-purchased-goods-services.md` | 51 | 5 | 29 | 17 |
| `corpus/06-cat2-capital-goods.md` | 37 | 3 | 22 | 12 |
| `corpus/07-cat3-fuel-energy-related.md` | 55 | 9 | 33 | 13 |
| `corpus/08-other-upstream.md` | 37 | 10 | 27 | 0 |
| `corpus/09-downstream-non-use.md` | 51 | 14 | 28 | 9 |
| `corpus/10-cat11-use-of-sold-products.md` | 54 | 14 | 27 | 13 |
| `corpus/11-cat15-investments.md` | 51 | 8 | 38 | 5 |
| `corpus/12-network-energy-efficiency.md` | 33 | 3 | 22 | 8 |
| `corpus/13-renewables-self-generation.md` | 54 | 5 | 39 | 10 |
| `corpus/14-circular-economy.md` | 49 | 22 | 27 | 0 |
| `corpus/15-supplier-engagement.md` | 39 | 10 | 29 | 0 |
| `corpus/16-target-setting-sbti.md` | 110 | 47 | 53 | 10 |
| `corpus/17-transition-plan-frameworks.md` | 25 | 3 | 22 | 0 |
| `corpus/18-transition-plan-components.md` | 35 | 31 | 4 | 0 |
| `corpus/19-measurement-workflow.md` | 43 | 12 | 31 | 0 |
| `corpus/20-calculation-recipes.md` | 206 | 8 | 100 | 98 |
| `corpus/21-enablement-avoided-emissions.md` | 23 | 0 | 11 | 12 |
| `corpus/22-csrd-esrs-2026.md` | 218 | 59 | 159 | 0 |
| `corpus/23-esrs-e1-1-transition-plan.md` | 392 | 215 | 177 | 0 |
| `corpus/24-data-centres-ai-demand.md` | 120 | 0 | 120 | 0 |
| `corpus/reference/bibliography.md` | 447 | 0 | 447 | 0 |
| `corpus/reference/company-data-cards.md` | 1578 | 579 | 999 | 0 |
| `corpus/reference/glossary.md` | 27 | 0 | 27 | 0 |
| `corpus/reference/verification.md` | 622 | 574 | 48 | 0 |
| `dist/tables.csv` | 614 | 614 | 0 | 0 |
| **Total** | **5341** | **2342** | **2768** | **231** |

## Exported table values by source column

| Export column | Values |
|---|---:|
| `value` | 306 |
| `year` | 93 |
| `reported_scope3` | 33 |
| `scope1_2_tco2e` | 33 |
| `scope3_share_pct` | 33 |
| `scope3_tco2e` | 33 |
| `total_tco2e` | 33 |
| `scope2_location_reported` | 25 |
| `scope2_location_tco2e` | 25 |

`dist/tables.json` carries the same observations as `dist/tables.csv` in a nested form, so it is not scanned a second time: counting both would count every exported value twice.

## Ambiguous or qualified values

A value is never adjusted here. Where the printed form can be read in more than one way, the value is reproduced as printed and the row carries a note. The table counts the note types.

| Note | Values |
|---|---:|
| printed as a range | 151 |
| stated approximately | 141 |
| marked derived | 14 |
| dot and three decimals: could be a thousands separator, read as printed | 11 |
| percentage points, not per cent | 1 |

Examples, one per note type:

| File:line | Value | Unit | Note | Context |
|---|---|---|---|---|
| `corpus/00-telecom-value-chain.md:21` | `27` | % | stated approximately (about) | ...that operational emissions (Scope 1 and Scope 2) were about 27% of the mobile industry's carbon footprint i |
| `corpus/00-telecom-value-chain.md:21` | `80–90` | % | printed as a range | ...an operators, Scope 3 is around 80% of total emissions, and 80–90% of that Scope 3 sits upstream in the sup |
| `corpus/reference/bibliography.md:607` | `35` | pp | percentage points, not per cent | ...tal du numérique en France*, 2025 update of the 2022 study, 35 pp. The 2025 update is the edition cited in  |
| `corpus/reference/company-data-cards.md:120` | `9.13` | - | marked (D) derived | / FY23 / 8.21 / 0.92 / n.d. / 9.13 (D) / 89.9% / [VODAFONE-AR-2025, p. 7] / |
| `corpus/reference/company-data-cards.md:307` | `8.507` | - | dot and three decimals: could be a thousands separator, read as printed | / Deutsche Telekom / 2025 / 8.507 / 97.3% / 36.0% / 21.6% / 57.6% / 1.3% / |

## Method

`tools/inventory_numbers.py` reads every Markdown file under `corpus/` and `dist/tables.csv`, and writes this report and `reports/numbers-inventory.json`. A value is a run of digits, optionally signed, with `,` or `.` separators; a range such as `80–90` is one value because it is printed as one. Every value keeps the printed unit and an excerpt of its line. The one-word meaning is assigned by rule, in this order: the printed unit; the column header; the shape of a four-digit year; the words `Category`, `Scope` or `ESRS` near the number; otherwise `count`. A per-cent value is a `share` when its column header says so or when `of` follows it, and a `percentage` otherwise. `meaning_source` records which rule fired, so a reader can tell a unit-based label from a guess. A quantity written in words (`three-quarters`, `double`, `half`) has no digits and is therefore not in the inventory; neither is a number in the YAML frontmatter.

Numbers that are references rather than quantities are blanked before extraction, and are therefore not counted: citation keys and locators (`[DT-AR-2025, p. 135]`, `§5.4`, `pp. 63-65`, `Table 5.4`, `Figure 2`, `E1-6`, `ISO 14064-1`, `footnote 23`, `2022/2464`), citation keys written in a table cell (`CSRD-2026-470`), link targets and URLs, inline code (a citation is usually written in backticks in a corpus document), HTML tags, YAML frontmatter (metadata, not a claim) and ordered-list markers. In the export, only the observation fields are read: `value`, `reported_scope3`, `scope2_location_reported`, the five `*_tco2e` and `scope3_share_pct` columns, and `year`. The metadata columns - `table_id`, `section`, `row_type`, `row_number`, `item`, `perimeter`, `method`, `source`, `page`, `status`, `source_year`, `source_title`, `source_url`, `locator`, `note`, `cells_json` - are labels, locators or bibliographic data, not observations. Because of these exclusions the inventory counts values, not every digit: a page number is not a quantitative claim.

Reproduce with:

```bash
python3 tools/inventory_numbers.py
python3 tools/inventory_numbers.py --check
```

`--check` compares both reports with what a build would write and exits non-zero if they are stale.
