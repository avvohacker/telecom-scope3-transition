# Source-card figure inventory, 2026-12-11

Date: 2026-12-11. Question: of the 94 register cards with verdict `ok`, the 28
cards that carry a direct value reading are covered. Do the other 66 hold images
or printed-value tables, or are they text? No figure was read for this report and
no value was added.

## Result

| Class | Cards |
|---|---:|
| `has-figures` | 63 |
| `text-only` | 2 |
| `unreadable` | 1 |
| **Total** | **66** |

Of the 63 `has-figures` cards, **8 already have at least one figure cited with a
page in a report or in a ledger row**, and **55 have none**.

## Method

Each card was matched to a file by SHA-256. 35 of the 66 matched a held file in
`.verify/`; 30 were fetched again from the card URL on 2026-12-11 and matched
the declared SHA-256 and byte count; 1 could not be fetched (see `unreadable`). The card for
`esrs-2023-2772` declares a CELEX resource URL that returns a 662,651-byte HTML
page today; the EUR-Lex PDF endpoint served the declared 6,104,209-byte file.

- **Image**: a distinct embedded raster image whose drawn box covers at least 8%
  of the page. Small logos, icons and rules are not counted. Vector charts are
  not images and are counted only when they print a value table.
- **Value table**: a block of at least 3 consecutive text rows, each with at
  least 3 numeric tokens. Tables of contents are excluded because a title line
  has at most one trailing number.
- **Figure**: one image or one value table. A card is `has-figures` when the
  total is at least 1.
- **Cited**: the card has at least one figure cited with a page in a file under
  `docs/reports/`, or it has rows in a number ledger.

`cellnex-2024` and `cellnex-integrated-annual-report-2024` are two cards for one
file, and `itu-l1450` and `itu-l1450-2025` are two cards for one file. They are
counted once per card.

The 66 are the 64 cards with evidence `archive only` in the register plus the 2
cards with evidence `ocr` (`cellnex-2024`, `orange-urd-2025`): the 28 is the
count of direct readings, and the 7 OCR rows are counted apart in the register.

Two measured page counts differ from the card: `itu-e-2025` declares 46 pages and
the file has 84, and `unctad-der-2024` declares 197 and the file has 288. The
SHA-256 matches in both cases, so the file is the declared one and the page
count in the card is wrong.

## The 66 cards

| Card | Pages | Images | Tables | Figures | Class | Figure cited |
|---|---:|---:|---:|---:|---|---|
| `jrc-2020` | - | - | - | - | `unreadable` | No |
| `ckh-ghg` | 11 | 0 | 0 | 0 | `text-only` | No |
| `ifrs-s2` | 46 | 0 | 0 | 0 | `text-only` | No |
| `cellnex-2024` | 569 | 99 | 150 | 249 | `has-figures` | Yes |
| `cellnex-integrated-annual-report-2024` | 569 | 99 | 150 | 249 | `has-figures` | Yes |
| `telefonica-ar-2024` | 638 | 48 | 138 | 186 | `has-figures` | No |
| `orange-urd-2025` | 576 | 1 | 173 | 174 | `has-figures` | Yes |
| `cellnex-integrated-annual-report-2025` | 424 | 35 | 129 | 164 | `has-figures` | Yes |
| `sba-sustainability-report-2025` | 137 | 62 | 29 | 91 | `has-figures` | No |
| `adem-arcep` | 131 | 36 | 51 | 87 | `has-figures` | No |
| `itu-l1470-2020` | 98 | 36 | 27 | 63 | `has-figures` | No |
| `vantage-towers-sustainability-report-fy25` | 85 | 52 | 7 | 59 | `has-figures` | No |
| `att-2025` | 26 | 52 | 0 | 52 | `has-figures` | No |
| `ghgp-corp-2004` | 116 | 51 | 0 | 51 | `has-figures` | No |
| `ghgp-scope3-standard-2011` | 152 | 49 | 0 | 49 | `has-figures` | No |
| `itu-l1480` | 144 | 33 | 16 | 49 | `has-figures` | No |
| `ghgp-product-standard-2011` | 148 | 46 | 1 | 47 | `has-figures` | No |
| `ghgp-scope2-guidance-2015` | 120 | 45 | 0 | 45 | `has-figures` | No |
| `gsma-mnz-2024` | 51 | 40 | 0 | 40 | `has-figures` | No |
| `pcaf-2025` | 209 | 30 | 8 | 38 | `has-figures` | No |
| `itu-l1450` | 104 | 24 | 11 | 35 | `has-figures` | No |
| `itu-l1450-2025` | 104 | 24 | 11 | 35 | `has-figures` | No |
| `telefonica-climate-action-plan-2026` | 64 | 34 | 1 | 35 | `has-figures` | No |
| `itu-l1410` | 164 | 32 | 1 | 33 | `has-figures` | No |
| `tim-climate-transition-plan-2026` | 30 | 29 | 0 | 29 | `has-figures` | Yes |
| `vodafone-ar-2025` | 497 | 18 | 9 | 27 | `has-figures` | Yes |
| `gsma-esg-metrics-2024` | 45 | 26 | 0 | 26 | `has-figures` | No |
| `ghgp-ict-sector-guidance-2017` | 233 | 17 | 7 | 24 | `has-figures` | No |
| `lunden-european-telecom-operators-2022` | 27 | 12 | 11 | 23 | `has-figures` | No |
| `itu-l1024` | 32 | 5 | 15 | 20 | `has-figures` | Yes |
| `unctad-der-2024` | 288 | 18 | 0 | 18 | `has-figures` | No |
| `ghgp-scope3-calculation-guidance-2013` | 182 | 6 | 11 | 17 | `has-figures` | No |
| `cellnex-climate-transition-plan-2026` | 30 | 16 | 0 | 16 | `has-figures` | No |
| `ghgp-faq` | 22 | 16 | 0 | 16 | `has-figures` | No |
| `tim-brasil-cdp-climate-response-2026` | 284 | 0 | 15 | 15 | `has-figures` | No |
| `dt-cr-2025` | 163 | 6 | 8 | 14 | `has-figures` | No |
| `tpt-disclosure-framework-2023` | 45 | 14 | 0 | 14 | `has-figures` | No |
| `american-tower-sustainability-report-2025` | 14 | 13 | 0 | 13 | `has-figures` | No |
| `gsmai-true-north-2024` | 22 | 13 | 0 | 13 | `has-figures` | No |
| `itu-l1390` | 30 | 12 | 0 | 12 | `has-figures` | No |
| `itu-sup64` | 24 | 8 | 4 | 12 | `has-figures` | No |
| `sbti-cnzs-2026` | 87 | 9 | 2 | 11 | `has-figures` | No |
| `orange-climate-transition-plan-2025` | 20 | 9 | 0 | 9 | `has-figures` | No |
| `sbti-cnzs-v2-2026` | 105 | 8 | 1 | 9 | `has-figures` | No |
| `malmodin-lunden-ict-em-2018` | 31 | 1 | 7 | 8 | `has-figures` | No |
| `connect-europe-2026` | 48 | 0 | 6 | 6 | `has-figures` | No |
| `sbti-ict-2020` | 25 | 2 | 3 | 5 | `has-figures` | No |
| `esrs-2023-2772` | 284 | 4 | 0 | 4 | `has-figures` | No |
| `ghgp-s3-p1-2026` | 126 | 2 | 2 | 4 | `has-figures` | No |
| `itu-e-2025` | 84 | 4 | 0 | 4 | `has-figures` | No |
| `eu-dc-2024` | 17 | 3 | 0 | 3 | `has-figures` | No |
| `itu-sup57-2023` | 60 | 2 | 1 | 3 | `has-figures` | No |
| `vodafone-climate-transition-plan-2025-2027` | 33 | 3 | 0 | 3 | `has-figures` | No |
| `ecorating-methodology` | 23 | 2 | 0 | 2 | `has-figures` | No |
| `world-bank-greentel` | 45 | 2 | 0 | 2 | `has-figures` | No |
| `ghgp-cs-p1-2025` | 55 | 0 | 1 | 1 | `has-figures` | No |
| `ghgp-iso-2026` | 30 | 1 | 0 | 1 | `has-figures` | No |
| `gsma-circ` | 4 | 1 | 0 | 1 | `has-figures` | No |
| `ifrs-transition-guidance` | 66 | 1 | 0 | 1 | `has-figures` | No |
| `itu-l1037` | 30 | 1 | 0 | 1 | `has-figures` | No |
| `itu-l1420-2012` | 34 | 1 | 0 | 1 | `has-figures` | No |
| `ngmn-esr` | 29 | 1 | 0 | 1 | `has-figures` | No |
| `oecd-networks` | 36 | 1 | 0 | 1 | `has-figures` | No |
| `sbti-cnzs-criteria-2026` | 25 | 1 | 0 | 1 | `has-figures` | No |
| `sbti-near-term-criteria-2026` | 24 | 1 | 0 | 1 | `has-figures` | No |
| `vodafone-esg-2025` | 42 | 1 | 0 | 1 | `has-figures` | Yes |

## `text-only` (2)

- **`ckh-ghg`**, 11 pages, 4,659 words: the CKHGT greenhouse-gas reporting
  criteria, written as prose and bullet lists. No image at the 8% threshold and
  no value table; the only numbers are refrigerant names (R407A, R410A).
- **`ifrs-s2`**, 46 pages, 14,151 words: the IFRS S2 standard. No image and no
  value table; `find_tables` finds only the table of contents and the glossary,
  and neither prints a value.

## `unreadable` (1)

- **`jrc-2020`**: no held file; the card URL answers a 244-byte "Request Rejected" page (support ID) and the repository handle does the same.

## Cards with a figure already cited

| Card | Figure cited |
|---|---|
| `cellnex-2024` | ledger rows `cx-01`..`cx-04` (OCR) and CELLNEX-2024 p. 101 in reports |
| `cellnex-integrated-annual-report-2024` | same file as cellnex-2024; CELLNEX-2024 p. 101 in reports |
| `orange-urd-2025` | ledger rows `ora-01`..`ora-03` (OCR) and ORANGE-URD-2025 p. 381 |
| `cellnex-integrated-annual-report-2025` | CELLNEX-2025 p. 101 (603,073 tCO2e) |
| `tim-climate-transition-plan-2026` | TIM-CTP-2026 p. 16 (2.223,5 / 2.302,8 ktCO2e) |
| `vodafone-ar-2025` | VODAFONE-AR-2025 pp. 41, 58 (0.27 / 1.95 / 2.07 / 2.17) |
| `itu-l1024` | ITU-L1024 Tables 29-30, p. 26 (10-20 MtCO2e) |
| `vodafone-esg-2025` | VODAFONE-ESG-2025 p. 12 (Scope 3 methodology) |

## Decision

No ledger, card or value was changed. The owner decides whether the 55
`has-figures` cards with no cited figure are the next reading queue, and
whether the 2 `text-only` cards are closed without a read. The 8 `has-figures`
cards that already have a cited figure need a read only for the figures not yet
cited, and `jrc-2020` stays `unreadable` until a copy is obtained.
