---
id: epa-egrid2023-technical-guide
title: "Technical Guide for eGRID2023"
publisher: "U.S. Environmental Protection Agency (EPA)"
domain: methodology
year: 2025
version: "January 2025; eGRID2023, 18th edition, data year 2023"
url: "https://epa.gov/system/files/documents/2025-01/egrid2023_technical_guide.pdf"
file_url: "https://epa.gov/system/files/documents/2025-01/egrid2023_technical_guide.pdf"
accessed: 2026-12-18
status: downloaded
sha256: 12164c665217f1b4d00ac6a8115a3806710dab79993d02959cdf7f7f66abd841
bytes: 2768135
pages: 178
licence: "All rights reserved"
corpus_keys: []
---

# EPA — Technical Guide for eGRID2023

**Publisher.** U.S. Environmental Protection Agency (EPA).

**Year and version.** 2025. Technical Guide for eGRID2023, January 2025; eGRID2023 is the eighteenth edition of eGRID and reports data year 2023 (p. 1).

**Official URL.** <https://epa.gov/system/files/documents/2025-01/egrid2023_technical_guide.pdf>

**Accessed.** 2026-12-18.

**File.** `egrid2023_technical_guide.pdf`, 2,768,135 bytes, 178 pages, SHA-256 `12164c665217f1b4d00ac6a8115a3806710dab79993d02959cdf7f7f66abd841`. Downloaded from epa.gov without registration; the hash, byte count and page count were computed locally. The file starts with `%PDF-`.

**Rights.** No copyright statement is printed in the document text checked. eGRID2023 is published by the U.S. Environmental Protection Agency; the card uses the archive's `All rights reserved` licence marker and reproduces one short quotation only.

## What it contains that the corpus needs

- What eGRID is: a comprehensive source of data on the environmental characteristics of almost all electric power generated in the United States, based on available plant-specific data for U.S. electricity generating plants that provide power to the electric grid and report data to the U.S. government (p. 1).
- Reported quantities: net electric generation, resource mix, mass emissions of CO2, NOx, SO2, CH4, N2O and mercury, emission rates for CO2, NOx, SO2, CH4 and N2O, heat input and nameplate capacity, reported annually and for the ozone season for NOx (p. 1).
- Structure: eGRID2023 has two Excel workbooks, one imperial and one metric, with data at plant, state, balancing authority, eGRID subregion, NERC region and United States level, plus a spreadsheet for grid gross loss (p. 1).
- Records: the workbooks contain 26,190 unit records, 26,601 generator records, 12,614 plant records, 52 state records, 70 balancing authority records, 27 eGRID subregion records, 9 NERC region records and 1 United States record (p. 2).
- Boundary: aggregated eGRID data account only for U.S. generation within the aggregated area and exclude electricity imported from or exported to other areas, while the grid gross loss calculation does account for U.S. regional interchanges and interchanges with Canada and Mexico (p. 3).
- CO2 equivalent: CO2e emissions are the sum of CO2, CH4 and N2O emissions, each multiplied by its global warming potential; eGRID2023 uses AR5 100-year GWPs without climate-carbon feedbacks, with CO2 = 1, CH4 = 28 and N2O = 265 (p. 12; p. 13). The GWPs were updated to AR4 in eGRID2018 and to AR5 in eGRID2023, and earlier versions used the second IPCC assessment (SAR) (p. 12).
- Scope 2 use: eGRID subregion-level total output emission rates are recommended for estimating emissions associated with electricity use (scope 2 emissions) (p. 21); non-baseload emission rates are sometimes used as an estimate of marginal emissions, and generation from renewable fuels is not included in the non-baseload calculations (pp. 20-21).
- Aggregation levels: the 27 eGRID subregions and 9 NERC regions are separate aggregation levels, and state and balancing-authority files sit alongside them (p. 2; p. 1).

## Quotation

> "Rather, eGRID subregion-level total output emission rates are recommended for estimating emissions associated with electricity use (scope 2 emissions)."

p. 21, eGRID Methodology, emission rates and scope 2 use.

## Links

- PDF: <https://epa.gov/system/files/documents/2025-01/egrid2023_technical_guide.pdf>
- eGRID programme page: <https://www.epa.gov/egrid>
- Corpus context: the guide is cited in `corpus/04-emission-factors.md`; no bibliography key cites it, so `corpus_keys: []`.
