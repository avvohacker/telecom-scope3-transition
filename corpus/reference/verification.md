---
id: S3-TEL-REF-03
title: "Verification register: figures, locators and residual estimates"
level: reference
scope3_categories: []
telecom_segments: [all]
methods: []
key_sources: []
last_reviewed: 2026-12-05
status: v0.6
part: reference
order: 3
summary: "Records the verification status of figures, locators, corrections and residual estimates."
questions: ["Which figures are verified?", "What remains estimated?", "What corrections have been applied?"]
---

# Verification register

This register records the check of the quantitative claims in the methodological documents against a primary source. The eleven [company data cards](company-data-cards.md) have their own source table and comparability notes. The register has four parts:

1. the method and the status codes;
2. the corrections applied to the corpus;
3. the verified figures, with the locator used in the text;
4. the numbers that remain estimated, modelled or illustrative, and why.

The register is a working audit trail, not a third-party assurance opinion. A figure marked verified is consistent with the cited source at the stated locator; it is not a statement that the source itself is correct.

## 1. Method and status codes

Each number was traced to the publisher's document, not to a search snippet. Where the publisher provides printed page numbers, the locator uses them. Where pagination is unstable or absent, the locator uses a section, table, box or criterion number. For the GHG Protocol Scope 3 Standard, printed pages run two behind the PDF page (PDF page 33 is printed page 31); the text therefore uses section and table locators for that source.

| Code | Meaning |
|---|---|
| V | Verified against the primary document at the stated locator |
| D | Derived by arithmetic from verified values; the derivation is shown |
| M | The source's own model or sector estimate, not a measurement |
| I | Illustrative input invented to show arithmetic; not a benchmark |
| R | A rule, threshold or definition, not an estimate of emissions |
| X | Removed or corrected because the source did not support the claim |

The corpus review date is 2026-12-05. Sources published after that date are outside the scope of this check.

## 2. Corrections applied

| Item | Original text | Correction | Source and locator |
|---|---|---|---|
| GSMA materiality | "The 2024 report found over 90% of Scope 3 in five categories, adding Category 15 to the four above." | Replaced with the 2026 finding: six categories (1, 2, 3, 8, 11, 15) account for about 92% of Scope 3; about 60% of operators disclose at least ten categories. | GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33 |
| GSMA operational share | 27% operational / 73% value chain, cited to the whole report | Locator added: p. 14. The executive summary gives the same split as "around a quarter" and "three-quarters". | GSMA-MNZ-2026, "Emissions from mobile operators", p. 14; Executive summary, p. 3 |
| GSMA network share | "For most operators, networks account for more than three-quarters of electricity use." | Corrected to: networks are the majority; on average, around three-quarters of operators' electricity use is consumed in fixed and mobile access networks. | GSMA-MNZ-2026, "Emissions from mobile operators", p. 22 |
| ITU Sup57 priorities | "prioritises Categories 1, 2, 11 and 3, and also addresses 8 and 13" | Corrected to six most significant categories: 1, 2, 3, 8, 11 and 13. | ITU-SUP57, §6, p. 8 |
| SBTi Scope 3 ambition | V1 table gave only the 4.2%/yr Scope 1+2 rate | Added the Scope 3 near-term minimum: well-below 2°C, at least 2.5% linear reduction per year; long-term 1.5°C and at least 90% by 2050. | SBTI-CNZS, p. 18 |
| DESNZ average car | 0.16591 kgCO2e per vehicle-kilometre | Corrected to the 2026 workbook value, 0.17265 kgCO2e per vehicle-kilometre for an average diesel car. | DESNZ-2026, "Passenger vehicles" worksheet, "Average car" row |
| Scope 2 criteria | Six criteria described as "the most important" | Replaced with the complete set of eight criteria in §7.5, with the correct scope of each. | GHGP-S2, §7.5, pp. 63-65 |
| NGMN cooling | "Cooling can account for up to 40% of RAN energy depending on climate and site design." | Removed. The cited NGMN report contains no cooling share; its only 40% figure concerns supplier concentration. | NGMN-ESR, checked in full text; no supporting passage |
| Scope 2 revision | Bibliography said a market-based method update was published in October 2026 | Removed. The 2015 edition remains the current text; the public consultation ran from 20 October 2025 to 31 January 2026. | GHG Protocol, Scope 2 Guidance page, accessed 2026-12-03 |
| Connect Europe | European 80% Scope 3 figure implied to be GSMA | Reattributed to Connect Europe, p. 69. | CONNECT-EUROPE-2026, p. 69 |
| Deutsche Telekom | Refurbishment volumes cited to GSMA circularity material | Reattributed to the Deutsche Telekom CR Report 2025. | DT-CR-2025, "Circular economy" |
| E-waste policy | 81 countries / 67 EPR / 25% collection cited to ITU-T L.1037 | Reattributed to the ITU-D policy report, second edition 2025. | ITU-EWASTE-2025, p. 2 |
| JRC smartphone footprint | 77.2 kgCO2e, 76% materials and manufacturing, 11% use, cited to the JRC report | The JRC PDF returned HTTP 403. The figures are confirmed in the open-access article by the same authors; the citation now points to the article. | CORDELLA-2021, §3.1.1, Figure 2 |

### 2.1 Later corrections

The table above records the v0.2 verification pass. The table below records the twelve corrections made in v0.4 and v0.5, when the 2026 CSRD/ESRS package, the TPT framework wording and the SBTi V2 boundary were checked again. The four corrections from the independent E1-1 and IFRS S2 check and the four from the company-card cross-check are recorded under v0.6.

| Item | Original text | Correction | Source and locator |
|---|---|---|---|
| CSRD scope | Earlier company-size thresholds and start dates were presented as the current test | Omnibus I applies a cumulative test of more than EUR 450 million net turnover and more than 1,000 employees, for financial years beginning on or after 1 January 2027; Member States transpose by 19 March 2027 | CSRD-2026-470, Art. 2(4)(a), Art. 5(1)-(2), Art. 19a(1) |
| ESRS numbering | E1-6 treated as the gross Scope 1, 2 and 3 inventory | In the 2026 ESRS, E1-6 is climate targets and E1-8 is the gross inventory; old templates need a crosswalk, not a find-and-replace | ESRS-2026-1563, ESRS E1-6, para. 23; ESRS E1-8, para. 29 |
| E1-6 intensity targets | Absolute targets described as the only permitted form | Absolute gross targets are required; an intensity target must disclose the associated absolute values, except for qualifying financial-institution Category 15 targets | ESRS-2026-1563, ESRS E1-6, para. 24(a); AR 13 |
| E1-6 target coverage | Target boundary assumed to equal the inventory boundary | Where the target boundary differs, the undertaking discloses the percentage of Scopes 1, 2 and 3 covered and the GHGs covered | ESRS-2026-1563, ESRS E1-6, para. 24(b); AR 16 |
| E1-8 Scope 3 screening | The 15 GHG Protocol categories described as the only permitted screen | The screen may use the 15 GHG Protocol categories or the categories in EN ISO 14064-1; the criteria and data sources are documented | ESRS-2026-1563, ESRS E1-8, para. 30(a)(iii); AR 24(b)-(d) |
| E1-8 global warming potentials | Only the latest IPCC factors described as permitted | The most recent IPCC 100-year values are the default; older factors may be used where more suitable, with the basis explained | ESRS-2026-1563, ESRS E1-8, AR 20 |
| E1-8 disaggregation | Consolidated and excluded emissions not separated | Scope 1 and Scope 2 are disaggregated between the consolidated accounting group and emissions excluded from it | ESRS-2026-1563, ESRS E1-8, para. 30(c) |
| Value-chain cap | A reporter could send the full ESRS questionnaire to any supplier | A protected undertaking may be asked only for the Annex II datapoints; the full voluntary standard is broader than the cap | ESRS-VC-2026-1560, Art. 1(1), Art. 3(2), Annex II |
| Assurance | A path to reasonable assurance was still described as available | The statutory level is limited assurance only; the Commission's standards are due by 1 July 2027 | CSRD-2026-470, Art. 2(12)(a), Art. 34(1)(aa); recitals 4-5 |
| FY2026 routes | The 2026 ESRS described as available for all earlier reports | A FY2026 reporter within the 2023 ESRS scope chooses one of three Article 2 routes and states which one; the 2026 set is mandatory from FY2027 | ESRS-2026-1563, Art. 1, Art. 2(1)-(2) |
| TPT principles | Five principles and 19 sub-elements | Three guiding principles (ambition, action, accountability), five elements and 19 sub-elements | TPT, pp. 15-16, 21 |
| SBTi V2 exclusions | The 5% test presented as the only boundary rule | V2 also permits optional exclusions in specified categories, including 3, 7, 8, 9, 10 and 14, with disclosure and justification; an exclusion is not automatic | SBTI-CNZS-V2, §3.4, p. 10 |
**v0.6 corrections.** The independent E1-1 and IFRS S2 check and the company-card cross-check in v0.6 corrected eight statements.

| Item | Original text | Correction | Source and locator |
|---|---|---|---|
| E1-1 absence of a plan | An undertaking without a plan “states that it has no plan and explains when it expects to adopt one” | Paragraph 13 requires the undertaking to disclose the fact and indicate whether, and if so when, it expects to adopt a plan; it does not require a date when no adoption is expected | ESRS-2026-1563, ESRS E1-1, para. 13 |
| E1-1 fossil-fuel capex | Capital expenditure in coal, oil and gas activities, including through investments and joint ventures where material | Paragraph 12(b) requires the CapEx amounts invested during the reporting period in coal, oil and gas economic activities, if the undertaking has them; footnote 23 defines the activity scope by NACE codes | ESRS-2026-1563, ESRS E1-1, para. 12(b), fn. 23 |
| E1-1 without a target | A company with a target but no plan described as having an incomplete E1-1 disclosure | A company without a qualifying plan can comply with E1-1 through the paragraph 13 statement; a transition plan is not mandatory | ESRS-2026-1563, ESRS E1-1, paras. 12(a), 13 |
| IFRS S2 transition plan | IFRS S2 14(a)(iv) described as requiring targets and actions, or a statement that no plan exists | Paragraph 14(a)(iv) requires disclosure of any plan the entity has, including key assumptions and dependencies; it does not require a statement of absence, and the adjacent subparagraphs cover targets and actions | IFRS-S2, para. 14(a)(ii)-(v), p. 11 |
| Equinix derived total | The Equinix card gave the printed 2024 total but not the printed Scope 1+2 subtotals or the arithmetic of the rounding difference | The card keeps the sum of the rounded components and records the Data Summary subtotals 273,970 tCO2e (2023), 273,263 tCO2e (2024) and 264,179 tCO2e (2025); the 2024 derived total is 100 tCO2e below the printed total because each component is rounded to the nearest 100 tCO2e before addition | EQUINIX-2025, p. 3 |
| BT category shares | Category 1 65.3%, Category 2 7.9% and Category 1+2 73.2% presented as verified shares | Replaced with the absolute values (1,862,225, 225,138 and 2,087,363 tCO2e) and marked category not verifiable: the publisher serves the 2026 edition of the Carbon Reduction Plan, so the 2025 category table could not be retrieved at the review date | BT-CRP-2025, pp. 7-8 (not verified in this pass) |
| Vodafone category coverage | All 15 categories assessed, stated without a page locator | Verified in the ESG Addendum and located at the Scope 3 methodology page: all 15 categories are assessed for inclusion in reporting | VODAFONE-ESG-2025, Scope 3 methodology, p. 12 |
| T-Mobile US target boundary | The reported 50% reduction in total Scopes 1–3 presented without its use-phase boundary | Qualified: the company figure excludes Category 11 indirect use-phase emissions, as the data-table footnote states | TMOBILE-2025, p. 3, data-table footnote |

### 2.2 Bibliographic corrections

- `ITU-L1420` was dated 2021 in the bibliography. The current edition is ITU-T L.1420 (02/2012), approved on 6 February 2012; the entry and the citation in Document 19 now use that edition.
- Seven entries that were listed but not cited in the body were integrated with a locator: `GHGP-ICT` (Document 05), `GSMA-MNZ-2024` (Document 00), `ITU-L1420` (Document 19), `ITU-L1037` (Document 14), `JRC-2020` (Document 10), `ADEME-ARCEP` (Document 00) and `OECD-NETWORKS` (Document 00). The bibliography now has 85 entries, all cited.

## 3. Verified figures

### 3.1 GSMA Mobile Net Zero 2026

| Figure | Value | Locator | Status |
|---|---|---|---|
| Operators in the disclosure dataset | 116 operators, 85% of mobile connections | Executive summary, p. 3 | V |
| Operational emissions, 2024 | 115 MtCO2e; 0.2% of global GHG emissions | Executive summary, p. 3 | V |
| Operational vs value-chain share | 27% operational, 73% Scope 3 | "Emissions from mobile operators", p. 14 | V |
| Scope 3 total | 310 MtCO2e | "Emissions from mobile operators", p. 14 | V |
| Category 1 share | about 37% of Scope 3 | "Emissions from supply chains and customers", p. 33 | V |
| Category 2 share | about 15% of Scope 3 | "Emissions from supply chains and customers", p. 33 | V |
| Four-category concentration | Categories 1, 2, 3 and 11: more than 70% of Scope 3 | "Emissions from supply chains and customers", p. 33 | V |
| Categories 8 and 15 | about 10% each where they apply | "Emissions from supply chains and customers", p. 33 | V |
| Six-category concentration | Categories 1, 2, 3, 8, 11 and 15: about 92% of Scope 3 | "Emissions from supply chains and customers", p. 33 | V |
| Disclosure depth | about 60% of operators disclose at least ten categories | "Emissions from supply chains and customers", p. 33 | V |
| Electricity use, 2024 | about 300 TWh, about 1% of global electricity use | "Emissions from mobile operators", p. 22 | V |
| Access-network share | on average, around three-quarters of operators' electricity use | "Emissions from mobile operators", p. 22 | V |
| Decoupling, 2019-2024 | connections +10%, data traffic more than 4x, operational emissions -13% | Executive summary, p. 3 | V |
| 2025 preliminary change | about -3% | Executive summary, p. 3 | V |
| 2030 trajectory | -33% if trends continue, against -45% under the SBT pathway | Executive summary, p. 3 | V |
| Required annual reduction | around 7% per year | Executive summary, p. 3 | V |
| Near-term SBTs | 81 operators; 77 validated | Executive summary, p. 3 | V |
| Net-zero targets | 50 submitted; 46 validated | Executive summary, p. 3 | V |
| Energy intensity improvement | -15% per year, 2019-2025, 18 operators | "Emissions from mobile operators", p. 25 | V |

### 3.2 GSMA Mobile Net Zero 2025

| Figure | Value | Locator | Status |
|---|---|---|---|
| Renewable electricity share, 2023 | 37% (54 TWh), up from 14% in 2019 | Executive summary | V |
| Emissions avoided by renewables | 16 MtCO2e, about 32% of operational emissions | Executive summary | V |
| Operators with 100% renewable matching | 12 | Executive summary | V |
| Electricity use, 2023 | about 290 TWh, about 1% of global electricity use | Executive summary | V |
| Network share of electricity | more than three-quarters for most operators | Executive summary | V |

### 3.3 GHG Protocol

| Figure or rule | Value | Locator | Status |
|---|---|---|---|
| Scope 3 categories | 15, mutually exclusive for one reporting company | GHGP-S3, §5.4, Table 5.4 | R |
| Relevance criteria | Size, influence, risk, stakeholder concern, outsourcing, sector guidance | GHGP-S3, Table 6.1 | R |
| Category 2 accounting | Total cradle-to-gate emissions in the year of acquisition; no depreciation | GHGP-S3, §5.5, Category 2, Box 5.4 | R |
| Category 11 boundary | Direct use-phase emissions of sold products over their expected lifetime | GHGP-S3, §5.5, Category 11 | R |
| Data quality indicators | Five dimensions: technological, temporal, geographical representativeness, completeness, reliability | GHGP-S3, §7.3 | R |
| Data quality rubric | Box 7.2 example scoring | GHGP-S3, Box 7.2 | R |
| Dual Scope 2 reporting | Location-based and market-based results both reported | GHGP-S2, §7.4 | R |
| Scope 2 quality criteria | Eight criteria, not six | GHGP-S2, §7.5, pp. 63-65 | R |
| Consolidation disclosure | Approach disclosed with the inventory | GHGP-S3, ch. 11 | R |
| Corporate boundaries | Operational control, financial control or equity share | GHGP-CORP, ch. 3 | R |

### 3.4 SBTi Corporate Net-Zero Standard

| Figure or rule | Value | Locator | Status |
|---|---|---|---|
| Scope 3 target trigger, V1 | 40% or more of total Scope 1+2+3 | SBTI-CNZS, C4, p. 24 | R |
| Near-term Scope 3 coverage, V1 | at least 67% | SBTI-CNZS, C17, p. 25 | R |
| Long-term Scope 3 coverage, V1 | at least 90% | SBTI-CNZS, C20, p. 24 | R |
| Scope 1+2 minimum rate, V1 | 4.2% per year linear | SBTI-CNZS, p. 18 | R |
| Scope 3 minimum rate, V1 | 2.5% per year linear, well-below 2°C | SBTI-CNZS, p. 18 | R |
| Base year, V1 | no earlier than 2015 | SBTI-CNZS, C16, p. 21 | R |
| Near-term timeframe, V1 | 5-10 years from submission | SBTI-CNZS, p. 28 | R |
| V2 approval and effect | Technical Council 8 May 2026; Board of Trustees 21 May 2026; effective 1 February 2027 | SBTI-CNZS-V2, version history p. 4; Main Changes Document, p. 4 | R |
| V2 company categories | Category A and Category B | SBTI-CNZS-V2, p. 8 | R |
| V2 Scope 3 boundary | every category at least 5% of Categories 1-14 | SBTI-CNZS-V2, §3.4, p. 10 | R |
| V2 Scope 2 basis | location-based inventory only for target accounting | SBTI-CNZS-V2, §3.3, p. 10 | R |
| V2 long-term Scope 3 | optional for all companies | SBTI-CNZS-V2, §3.4, p. 10 | R |
| V2 base year | most recent comprehensive data; earlier reference years if equivalence is validated | SBTI-CNZS-V2, §2.2, p. 9 | R |
| V2 assurance | mandatory limited assurance for Category A, inventories and target-setting metrics | SBTI-CNZS-V2, §2.5, p. 9 | R |
| V2 target cycle | all targets on a five-year basis; mandatory five-year review retired | SBTI-CNZS-V2, §3.5, p. 10 | R |

### 3.5 ITU and other telecom sources

| Figure | Value | Locator | Status |
|---|---|---|---|
| Sup57 priority categories | 1, 2, 3, 8, 11 and 13 | ITU-SUP57, §6, p. 8 | R |
| Sup57 Category 11 | starts p. 58 | ITU-SUP57, Category 11, p. 58 | R |
| Sup57 Category 12 | starts p. 64; method table on p. 66 | ITU-SUP57, Category 12, pp. 64-66 | R |
| Sup64 allocation | operational boundaries and allocation methods for shared sites | ITU-SUP64, §8 and §10 | R |
| L.1024 lifetime extension | 80-160 MtCO2e globally | ITU-L1024, Tables 29-30 | M |
| L.1024 modem reuse | about 10-20 MtCO2e per year | ITU-L1024, Tables 29-30 | M |
| E-waste legislation | 81 countries; 67 with EPR | ITU-EWASTE-2025, p. 2 | V |
| E-waste collection | up to 25% where rules are enforced; negligible without legislation | ITU-EWASTE-2025, p. 2 | V |
| TPT framework | three guiding principles, five elements and 19 sub-elements | TPT, pp. 15-16, 21 | R |
| IFRS S2 transition plan | paragraph 14(a)(iv) | IFRS-S2, para. 14(a)(iv), p. 11 | R |
| OECD network footprint | 57% devices, 26% networks, 16% data centres; France 79/16/5 | OECD-NETWORKS, p. 17 | M |
| France digital footprint, 2022 | 29.5 MtCO2e, 4.4% of the national carbon footprint; 50% devices, 46% data centres, 4% networks | ADEME-ARCEP, p. 4 | M |
| Connect Europe Scope 3 share | around 80%; 80-90% of it upstream | CONNECT-EUROPE-2026, p. 69 | V |
| World Bank refurbished equipment | basebands, radio modules, batteries, rectifiers, power equipment | WORLD-BANK-GREENTEL, p. 13 | V |
| CK Hutchison tower treatment | operational control; TowerCo passive assets in Scope 1-2 where controlled | CKH-GHG, pp. 1-2 | V |
| Eco Rating lifecycle profile | 74% materials/manufacturing, 19% use, 6% transport, 1% end-of-life | ECO-RATING, p. 21 | V |
| JRC/Cordella smartphone footprint | 77.2 kgCO2e over 4.5 years; 76% materials and manufacturing; 11% use | CORDELLA-2021, §3.1.1, Figure 2 | V |
| UNCTAD smartphone manufacturing share | around 80% | UNCTAD-DER-2024, ch. III, p. 72 | V |
| UNCTAD ICT electricity share | about 4% of global electricity in the use stage, 2020 | UNCTAD-DER-2024, ch. III, p. 72 | V |
| UNCTAD ICT GHG share | about 1.4% of global GHG emissions, 2020 | UNCTAD-DER-2024, ch. III, p. 72 | V |

### 3.6 Emission factors and finance

| Figure | Value | Locator | Status |
|---|---|---|---|
| UK grid electricity, generated | 0.13096 kgCO2e/kWh | DESNZ-2026, "UK electricity" worksheet | V |
| UK grid electricity, consumed | 0.14396 kgCO2e/kWh (generated + T&D; derived) | DESNZ-2026, "UK electricity" and "Transmission and distribution" worksheets (sum) | V |
| UK transmission and distribution losses | 0.01299 kgCO2e/kWh | DESNZ-2026, "Transmission and distribution" worksheet | V |
| Natural gas | 0.18231 kgCO2e/kWh (gross CV) | DESNZ-2026, "Fuels" worksheet | V |
| Diesel (average biofuel blend) | 2.58354 kgCO2e/litre | DESNZ-2026, "Fuels" worksheet | V |
| Petrol (average biofuel blend) | 2.075 kgCO2e/litre | DESNZ-2026, "Fuels" worksheet | V |
| Average diesel car | 0.17265 kgCO2e/km | DESNZ-2026, "Passenger vehicles" worksheet | V |
| PCAF attribution factor | outstanding amount / company value; EVIC for listed companies | PCAF, Part A, "Attribution of emissions", p. 41 | R |
| PCAF data quality score | five-point scale, 1 highest and 5 lowest | PCAF, Part A, Table 5.1-2, p. 46 | R |

DESNZ 2026 also gives WTT factors of 0.03682 kgCO2e/kWh for UK electricity generation and 0.61101 kgCO2e/litre for diesel (average biofuel blend); Docs 07 and 20 use these values.

### 3.7 Data centres and AI

| Figure | Value | Locator | Status |
|---|---|---|---|
| Data-centre electricity consumption, 2024 | 415 TWh, about 1.5% of global electricity | IEA-ENERGY-AI, Ch. 2, "Energy for AI" | M |
| Data-centre electricity consumption, 2030 | 945 TWh in the Base Case, just under 3% of global electricity | IEA-ENERGY-AI, Ch. 2, "Energy for AI" | M |
| Data-centre electricity consumption, 2025 | 485 TWh, up 17% year on year | IEA-KEY-AI-2026, Executive summary | M |
| AI-focused data-centre electricity, 2025 | up 50% year on year | IEA-KEY-AI-2026, Executive summary, p. 10 | M |
| Indirect CO2 from data-centre electricity, 2024 | 180 MtCO2, about 0.5% of fuel-combustion CO2; excludes backup generation and embodied emissions | IEA-ENERGY-AI, §5.8.1, Figure 5.28, p. 246 | M |
| EU data-centre reporting threshold | installed IT power demand of at least 500 kW | EU-DC-2024, Art. 1 | R |
| PUE definition | total data-centre energy divided by IT equipment energy over 12 months | ISO-IEC-30134-2, §3.1.2 | R |

### 3.8 CSRD and ESRS (2026)

| Figure or rule | Value | Locator | Status |
|---|---|---|---|
| CSRD scope threshold | more than EUR 450 million net turnover and more than 1,000 average employees; both must be exceeded | CSRD-2026-470, Art. 2(4)(a); Art. 19a(1) | R |
| CSRD scope start | financial years beginning on or after 1 January 2027 | CSRD-2026-470, recital 31; Art. 5(2) | R |
| ESRS (2026) application | mandatory from FY2027; for FY2026, undertakings within the 2023 ESRS scope may choose the 2023 set with Quick Fix, the 2026 set, or 2023 with Quick Fix plus eight listed reliefs; route stated | ESRS-2026-1563, Art. 2 | R |
| E1-6 subject | climate-related targets | ESRS-2026-1563, ESRS E1-6, para. 23 | R |
| E1-8 subject | gross Scope 1, 2 and 3 GHG emissions | ESRS-2026-1563, ESRS E1-8, para. 29 | R |
| Value-chain cap | protected undertaking at or below 1,000 employees; only Annex II datapoints of Regulation (EU) 2026/1560 | CSRD-2026-470, Art. 2(4)(b); Art. 19a(3); ESRS-VC-2026-1560, Art. 3(2) | R |
| Value-chain transition | first three financial years; explain missing information, then direct data or estimates | CSRD-2026-470, Art. 2(4)(b); Art. 19a(3); ESRS-2026-1563, ESRS 1, para. 123 | R |
| Limited assurance | the only statutory level; reasonable assurance removed; standards due 1 July 2027 | CSRD-2026-470, recitals 4-5; Art. 2(12)(a) | R |

## 4. Numbers that remain estimated, modelled or illustrative

The corpus distinguishes four kinds of non-measured number. None of them should be read as a company-specific result.

### 4.1 Sector and industry estimates

These are the source's own estimates, usually built from voluntary disclosures and modelling. They are the best available orientation for the sector, but they are not measurements of any one operator.

| Number | Where it appears | Why it remains an estimate |
|---|---|---|
| 115 MtCO2e operational emissions; 310 MtCO2e Scope 3; 27%/73% split | Doc 00, 12 | GSMA models the sector from disclosures by 116 operators covering 85% of connections. The remaining 15% is not observed directly. |
| 37% Category 1; 15% Category 2; 92% across six categories; 60% disclosure depth | Doc 00, 02, 05, 06, 11, 15 | Category shares depend on each operator's business model, boundary and disclosure completeness. The 92% is a modelled aggregate, not a sum of independently audited shares. |
| 300 TWh; 1% of global electricity; 15%/yr intensity improvement; 0.13 kWh/GB; 87% RAN share | Doc 12 | GSMA and GSMA Intelligence estimates from operator disclosures and selected benchmarks. The 300 TWh covers mobile network operators, not tower companies or fixed-only operators. The 0.13 kWh/GB and 87% come from a benchmark of participating operators, not a census. |
| 37% renewable electricity; 54 TWh; 16 MtCO2e avoided; 12 operators at 100% | Doc 13 | GSMA 2025 estimate from CDP disclosures. The 16 MtCO2e is a counterfactual: it is what emissions would have been without the purchases, not an observed reduction. |
| 57% devices / 26% networks / 16% data centres; France 79/16/5 | Doc 00 | OECD literature synthesis. The split depends on the system boundary and the country; the France case is not a global default. |
| France 29.5 MtCO2e; 50% devices / 46% data centres / 4% networks | Doc 00 | ADEME–Arcep 2025 update. It includes French use hosted in data centres abroad, so it is not comparable with the 2022 French 79/16/5 split. |
| 80% of smartphone impact from manufacturing; 4% of electricity and 1.4% of GHG for ICT | Doc 10 | UNCTAD synthesis of external studies. The underlying studies use different boundaries and years; the figures are indicative. |
| 74/19/6/1 lifecycle profile | Doc 14 | Eco Rating statistics aggregate manufacturer declarations under a common method. They are model results, not measurements of a specific device. |
| 77.2 kgCO2e per smartphone; 76% materials and manufacturing; 11% use | Doc 10 | Life-cycle model for a representative smartphone over 4.5 years. The result depends on the device configuration, grid mix and use assumptions. |
| 80-160 MtCO2e and 10-20 MtCO2e from lifetime extension | Doc 14 | ITU global scenario estimates. They assume reuse at scale and a particular baseline; they are not operator-specific potentials. |
| Up to 25% e-waste collection | Doc 14 | Reported rate for countries with well-enforced rules, not a global average. The global formal collection rate is much lower (22% in 2022, ITU e-waste monitor). |
| -33% by 2030 vs -45% SBT pathway; around 7%/yr | Doc 12, 16 | Projection from current trends, not a forecast of any company. The 45% and 7% are pathway requirements, not observed outcomes. |

### 4.2 Derived arithmetic

These numbers are exact arithmetic on verified inputs. They are not independent estimates, but they inherit the uncertainty of the inputs.

| Derivation | Result | Where |
|---|---|---|
| Category 1 + Category 2 | 37% + 15% = 52% of Scope 3 | Doc 15 |
| Scope 2 location-based + T&D | 157.2 + 15.6 = 172.8 tCO2e, equal to 1,200,000 x 0.14396 | Doc 04 |
| Set-top box lifetime energy | 0.008 kW x 8,760 h x 5 years x 0.25 kgCO2e/kWh = 87.6 kgCO2e/unit | Doc 10 |
| Network intensity example | 260,000,000 kWh / 2,000,000,000 GB = 0.13 kWh/GB | Doc 12 |
| Market-based example | 6,000,000 x 0 + 4,000,000 x 0.55 = 2,200 tCO2e | Doc 13 |
| Category 1 example | 100,000 x 45 kg + 20,000,000 x 0.18 kg/EUR = 8,100 tCO2e | Doc 05 |
| Category 2 example | 500 x 12 + 2,000 x 1.5 + 8,000 x 0.28 = 11,240 tCO2e | Doc 06 |

### 4.3 Illustrative inputs

These numbers are invented to show the arithmetic. They are labelled "illustrative" in the text and must not be used as benchmarks or default factors.

| Illustrative input | Where |
|---|---|
| 45 kgCO2e per router; 0.18 kgCO2e per euro of services; 100,000 routers; EUR 20 million services | Doc 05 |
| 12 tCO2e per macro site; 1.5 tCO2e per km of fibre; 0.28 tCO2e per m3 of concrete; 500 sites; 2,000 km; 8,000 m3 | Doc 06 |
| 1,000,000 kWh and 20,000 litres in the Category 3 example; the WTT and T&D factors are DESNZ 2026 | Doc 07 |
| 8 W set-top box; 24 hours/day; 5-year life; 0.25 kgCO2e/kWh; 100,000 units | Doc 10 |
| 2,000 PB; 260 GWh | Doc 12 |
| 10,000 MWh; 0.40 kgCO2e/kWh grid; 6,000 MWh PPA; 0.55 kgCO2e/kWh residual mix | Doc 13 |
| 0.17 kgCO2e/km average car in the worked example; 0.15 tCO2e/t waste; 0.5 tCO2e/t e-waste; 1.5% refrigerant leakage | Doc 20 |
| All other invented factors and round inputs in the calculation recipes | Doc 20 |

The DESNZ 2026 factors in Doc 20 Recipes 1-3 are sourced, not illustrative; the table lists the remaining invented inputs.

### 4.4 Rules and thresholds (not estimates)

These are criteria, not measurements. They are included here because readers often mistake them for empirical findings.

| Rule | Value | Source |
|---|---|---|
| SBTi Scope 3 trigger | 40% of total emissions | SBTI-CNZS, C4 |
| SBTi near-term Scope 3 coverage, V1 | 67% | SBTI-CNZS, C17 |
| SBTi long-term Scope 3 coverage, V1 | 90% | SBTI-CNZS, C20 |
| SBTi minimum annual reduction, V1 | 4.2% Scope 1+2; 2.5% Scope 3 | SBTI-CNZS, p. 18 |
| SBTi base year, V1 | no earlier than 2015 | SBTI-CNZS, C16 |
| SBTi V2 materiality threshold | 5% of Categories 1-14 | SBTI-CNZS-V2, §3.4 |
| GHG Protocol categories | 15 | GHGP-S3, Table 5.4 |
| Scope 2 quality criteria | 8 | GHGP-S2, §7.5 |
| Paris-aligned global reduction | at least 90% by 2050 | SBTI-CNZS, p. 18 |

### 4.5 Figures with a known evidence limitation

| Figure | Limitation | Treatment |
|---|---|---|
| GSMA Intelligence 87% RAN share and 0.13 kWh/GB | The full GSMA Intelligence report was not downloaded; the figures come from a public excerpt of p. 11. | Retained as a benchmark with the page locator, but flagged as a secondary excerpt in this register. |
| GSMA 2025 printed pagination | The PDF used for verification has no reliable printed page numbers. | Citations use the "Executive summary" section rather than a page. |
| ITU L.1390, L.1470 and L.1480 page numbers | The recommendations were checked by section structure; page numbers vary by edition and language. | Citations use section names or numbers. |
| JRC report Table 30 | The JRC repository PDF returned HTTP 403. | The smartphone figures remain cited to the open-access Cordella et al. article; Document 10 also cites the JRC baseline and Table 30, located in the publisher's indexed PDF text. |
| AT&T exact GHG values | The 2025 Sustainability Update prints the 2023-2025 series at million precision, not exact tonnes. | Exact values are taken from the official Corporate Responsibility KPIs table linked from ATT-2025; the card and locator state that the PDF page carries the rounded series. |
| T-Mobile US data tables | The publisher's PDF returns HTTP 403 to automated clients. | The table was read from the publisher's PDF text; the values and page are cited to the official PDF. |
| Equinix GHG values | The Data Summary rounds each figure independently to the nearest 100 tCO2e; the printed 2024 total is 100 tCO2e above the component sum. | The card uses the printed components and a derived total for 2024, marks it (D), and gives the more precise 2025 figures from the Sustainability Report p. 14. |
| Cellnex 2023 comparability | 2023 is the 2024-report value and was not restated by the 2025 report, which restates 2024. | The card shows 2023 from the 2024 report, 2024 from the 2025 report and states that the series is not like-for-like. |
| UNCTAD 1.4% and 4% | Verified through the official chapter PDF text; the PDF is image-heavy in places. | Retained with chapter and page locator. |

## 5. What was not verified

- Company-specific inventories: the eleven data cards in [`company-data-cards.md`](company-data-cards.md) verify reported totals, category shares, target statements and their locators against company reports, but do not audit the underlying models or assurance or independently assess target progress.
- Supplier product carbon footprints: no supplier PCF was audited for this register.
- Country-level grid factors other than the United Kingdom: the corpus cites the IEA database and national sources but does not reproduce every factor.
- The future effect of SBTi V2.0: the standard is in transition; the register records the text as published, not later interpretations.
- Any figure whose only source is a search snippet and not a retrieved primary document is marked as a limitation in §4.5 rather than presented as verified.

## 6. Reproduction

The source PDFs, extracted text and checking scripts used for this register are working files and are not part of the repository. To reproduce a check, retrieve the document from the bibliography link and go to the locator in the table. Page numbers are printed pages unless the locator says "PDF".
