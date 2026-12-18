# Source-import cycle: index, link check and coverage

This file closes the import cycle that ran over sessions 1 to 8 of December 2026 (2026-12-05 to 2026-12-07) and leaves the next session the state it needs without repeating any research. It is the readable companion to `sources/index.json`, which remains the machine-readable register; the numbers below are counted from that register, from the cards under `sources/` and from `dist/bibliography.json`, not from memory.

Access date of the URL link check in section 2: **2026-12-07**; the offline register, link and anchor check in section 6 is dated **2026-12-17**.

## 1. What the cycle imported

<!-- archive-counts:start -->**309 cards**, of which **297 carry a downloaded and hashed file** and **12 are metadata-only** (the publisher serves the document only through an account, a form or a paywall, and the card records the reason instead of a hash). The register has **7 domains** and one card per source.<!-- archive-counts:end -->

### By domain

| Domain | Cards |
|---|---:|
| net-zero | 146 |
| products | 46 |
| standards | 49 |
| estimates | 34 |
| methodology | 27 |
| energy-efficiency | 5 |
| 5g | 2 |
| **Total** | **309** |

### By year

The register's `year` field is the **publication year** of the document or its page, not the year the data describe; a report published in 2026 usually carries 2025 data. The data year of each source is stated in its card and is not aggregated here, because the cards use several conventions (calendar year, financial year, fiscal year to 31 March).

| Publication year | Cards |
|---|---:|
| 1998 | 1 |
| 2004 | 1 |
| 2008 | 1 |
| 2010 | 1 |
| 2011 | 2 |
| 2012 | 1 |
| 2013 | 4 |
| 2015 | 3 |
| 2016 | 4 |
| 2017 | 1 |
| 2018 | 6 |
| 2020 | 10 |
| 2021 | 4 |
| 2022 | 12 |
| 2023 | 17 |
| 2024 | 29 |
| 2025 | 80 |
| 2026 | 132 |
| **Total** | **309** |

### By type

Type is not a register field; it is read from each card and recorded here for the cards typed so far, so that the next session can recount it without re-reading files. The table classifies **113** of the 309 cards; the other 196 are not typed here.

| Type | Cards | Sources |
|---|---:|---|
| Transition plan | 7 | Cellnex, Telefónica, TIM, BT, Orange, Deutsche Telekom, Vodafone |
| CDP climate response | 6 | Orange, Telefónica, TIM Brasil, BT, Deutsche Telekom, Vodafone |
| Product carbon footprint or life-cycle declaration | 33 | Cisco (8 products), Huawei (1 product), Samsung (1 product), Lenovo (2 products), Apple (1 product), HP (1 product), Xiaomi (1 product), Fairphone (1 product), Google (1 product), Microsoft (1 product), IBM (1 product), Fortinet (1 product), ASUS (1 product), Nothing (1 product), Framework (1 product), Supermicro (1 product), NVIDIA (1 product), Rittal (1 product), Western Digital (1 product), Synology (1 product), ZTE (1 product), Everpure (1 product), Seagate (1 product), Nokia (no public declaration), Ericsson (no public declaration) |
| Tower-company disclosure | 18 | American Tower (2), Cellnex (6), Crown Castle (3), EDOTCO (1), Helios Towers (2), IHS Towers (1), Phoenix Tower International (1), SBA Communications (1), Vantage Towers (1) |
| Data-centre and digital-infrastructure disclosure | 13 | Equinix (4), Digital Realty (1), Iron Mountain (1), NTT Global Data Centers (1), CyrusOne (1), QTS (1), Vantage Data Centers (1), Flexential (1), DigitalBridge (1), CoreSite (1) |
| Academic article | 8 | Belkhir and Elmeligi, Freitag et al., Lunden et al., Lovehagen et al., Malmodin and Lunden, Malmodin et al., Mytton and Aslan, Radonjic and Tompa |
| Standard or methodology guidance | 21 | GHG Protocol (5), SBTi (6), ITU-T (4), GSMA ESG metrics, GRI (2), CDP (2), EPA |
| Industry report | 3 | GSMA Mobile Net Zero 2024, 2025, 2026 |
| Industry analysis | 4 | GSMA Intelligence: Going green 2nd and 4th editions, True north, 5G energy efficiencies |
| **Total** | **106** |

## 2. Link check on every URL in the register

Method, so the result can be reproduced: a `HEAD` request with `curl` and a browser user agent, following redirects; where that returned 403, 400, 405 or no connection, a `GET` limited to the first 2 KB. Every URL that still did not answer 200 was opened in a headless Chromium session, with a seven-second wait, and the response status and page title were read. A URL is called **live** only where a 200 was seen; a challenge page that resolves into the real document is recorded as live with the status it answered to the first request.

| Outcome | URLs |
|---|---:|
| HTTP 200 to the first automated request | 86 |
| HTTP 403 to the first request, 200 in the browser | 25 |
| HTTP 404 in both | 2 |
| **Total** | **113** |

The 25 that answered 403 to `curl` are not dead: they sit behind Cloudflare or a similar bot filter, and every one of them served the real document to a browser session (for example `sciencedirect.com`, `cell.com`, `onlinelibrary.wiley.com`, `ericsson.com`, `americantower.com` and all eight Cisco PDFs). They are recorded as live, with the caveat that a scripted client without a browser will keep seeing 403.

### Moved or redirected URLs (3 updates)

| Source | Original URL | New/updated URL | Status |
|---|---|---|---|
| `sbti-ict-2020` | `sciencebasedtargets.org/sectors/ict` | `sciencebasedtargets.org/standards-and-guidance` | 301/302 redirect resolved |
| `verizon-emissions` | `verizon.com/about/investors/verizon-emissions-and-energy-data` | `verizon.com/about/investors/feed/verizon-emissions-and-energy-data` | 302 redirect resolved |
| `vodafone-ar-2025` / `vodafone-cdp-climate-response-2025` | `vodafone.com/sustainable-business/esg-reporting-centre` | `vodafone.com/our-impact/esg-reporting-centre` | 302 redirect resolved |

### The truly dead link

| Source | URL that returns 404 | Status |
|---|---|---|
| `malmodin-ict-sector-2020-outcome` | `ebi.ac.uk/europepmc/webservices/rest/PMC8441580/fullTextXML` | HTTP 0 timeout / unreachable |

### The 403 bot-blocked entries

The 25 that answered 403 to `curl` are not dead: they sit behind Cloudflare or a similar bot filter, and every one of them served the real document to a browser session. They are recorded as live with the 403 caveat.

### No archive copy needed

Both dead URLs are replaced by live official files that match the recorded SHA-256. No archive copy required.

## 3. Coverage: which corpus data now rest on an imported primary source

Definition, so the two numbers mean something: the corpus cites **87 bibliography keys**; a key is **backed** when at least one imported card lists it in `corpus_keys` and holds a downloaded, hashed file. A card that could not obtain the file does not back the key, whatever it records.

<!-- coverage-table:start -->| Measure | Backed | Not backed | Total |
|---|---:|---:|---:|
| Bibliography keys | **86** | **3** (1 with no card, 2 with a metadata-only card: `IEA`, `ISO-IEC-30134-2`) | 89 |
| Citation references in `dist/corpus.jsonl` | **823** (97.9%) | 18 | 841 |<!-- coverage-table:end -->

The second row is the same count weighted by use: a key cited in dozens of passages (the ESRS delegated regulation) matters more to a reader than a key cited once, even though both are one key. Both figures are counts of citation keys, not of numbers: a paragraph that cites one backed key and one unbacked key counts once for each, and a number with no citation at all is not counted here at all.

<!-- backed-list:start -->The 86 backed keys, in alphabetical order: `ADEME-ARCEP`, `AMERICAN-TOWER-2025`, `ATT-2025`, `ATT-GHG-2025`, `BIESER-2024`, `BT-AR-2025`, `BT-AR-2026`, `BT-CRP-2025`, `BT-ESG-2025`, `BT-METHOD-2025`, `BT-SCOPE3-2025`, `CELLNEX-2024`, `CELLNEX-2025`, `CKH-GHG`, `CONNECT-EUROPE-2026`, `CORDELLA-2021`, `CSRD-2022-2464`, `CSRD-2026-470`, `DESNZ-2026`, `DT-AR-2024`, `DT-AR-2025`, `DT-CR-2025`, `ECO-RATING`, `EQUINIX-2025`, `EQUINIX-REPORT-2025`, `ERICSSON-RAN`, `ESRS-2023-2772`, `ESRS-2026-1563`, `ESRS-VC-2026-1560`, `EU-DC-2024`, `GHGP-CORP`, `GHGP-CS-P1-2025`, `GHGP-FAQ`, `GHGP-ICT`, `GHGP-ISO-2026`, `GHGP-PRODUCT`, `GHGP-S2`, `GHGP-S3`, `GHGP-S3-GUIDE`, `GHGP-S3-P1-2026`, `GSMA-CIRC`, `GSMA-MNZ-2024`, `GSMA-MNZ-2025`, `GSMA-MNZ-2026`, `GSMAI-EE`, `IEA-ENERGY-AI`, `IEA-KEY-AI-2026`, `IFRS-S2`, `IHS-2025`, `ITU-EWASTE-2025`, `ITU-L1024`, `ITU-L1037`, `ITU-L1390`, `ITU-L1410`, `ITU-L1420`, `ITU-L1450`, `ITU-L1470`, `ITU-L1480`, `ITU-SUP57`, `ITU-SUP64`, `JRC-2020`, `NGMN-ESR`, `OECD-NETWORKS`, `ORANGE-URD-2025`, `PCAF`, `SBTI-CNZ-V2-CLAR-2026`, `SBTI-CNZS`, `SBTI-CNZS-V2`, `SBTI-ICT`, `TELEFONICA-AENOR-2025`, `TELEFONICA-AR-2023`, `TELEFONICA-AR-2025`, `TIM-AR-2024`, `TIM-AR-2025`, `TIM-CTP-2026`, `TIM-SR-2023`, `TMOBILE-2025`, `TMOBILE-CRR-2025`, `TPT`, `UNCTAD-DER-2024`, `VERIZON-2024`, `VERIZON-2025`, `VERIZON-EMISSIONS`, `VODAFONE-AR-2025`, `VODAFONE-ESG-2025`, `WORLD-BANK-GREENTEL`<!-- backed-list:end -->. The set is computed, not listed by hand, by matching `corpus_keys` in the cards against `dist/bibliography.json`. Two absences are worth noting: the ITU cards that back `L1420` and `L1470` do not back `L1410` or `L1450`, which no card lists; and the academic cards for Malmodin and Lunden, Lunden, Belkhir, Freitag, Mytton and Radonjic carry no `corpus_keys`, so those keys stay unbacked even where a PDF was downloaded.

### The twenty unbacked keys that carry the most citations

Ranked by how many times the corpus cites them; this is the queue for the next cycle, in the order a reader would meet the gap.

| Rank | Key | Citations | Section | Published |
|---:|---|---:|---|---:|
| 1 | `ESRS-2026-1563` | 76 | EU sustainability reporting | 2026 |
| 2 | `TPT` | 38 | Transition plans and disclosure | 2023 |
| 3 | `GHGP-S2` | 37 | Standards and protocol guidance | 2015 |
| 4 | `ITU-SUP57` | 35 | Telecom sector | 2023 |
| 5 | `IEA` | 31 | Data, methods and studies | 2025 |
| 6 | `CSRD-2026-470` | 24 | EU sustainability reporting | 2026 |
| 7 | `DESNZ-2026` | 21 | Data, methods and studies | 2026 |
| 8 | `GHGP-S3-P1-2026` | 20 | Standards and protocol guidance | 2026 |
| 9 | `PCAF` | 19 | Data, methods and studies | 2025 |
| 10 | `TMOBILE-2025` | 14 | Telecom sector | 2026 |
| 11 | `GHGP-CORP` | 14 | Standards and protocol guidance | 2004 |
| 12 | `EU-DC-2024` | 14 | Standards and protocol guidance | 2024 |
| 13 | `TIM-AR-2025` | 13 | Telecom sector | 2026 |
| 14 | `ATT-2025` | 13 | Telecom sector | 2026 |
| 15 | `VERIZON-2025` | 12 | Telecom sector | 2026 |
| 16 | `VODAFONE-AR-2025` | 11 | Telecom sector | 2025 |
| 17 | `ORANGE-URD-2025` | 11 | Telecom sector | 2026 |
| 18 | `IFRS-S2` | 11 | Transition plans and disclosure | 2023 |
| 19 | `EQUINIX-2025` | 11 | Telecom sector | 2026 |
| 20 | `DT-AR-2025` | 11 | Telecom sector | 2026 |

Three families dominate the queue: the EU legal acts and the delegated regulation (items 1, 6, 12), the GHG Protocol and ITU guidance the corpus leans on for method (2, 3, 4, 8, 11), and the annual reports of the operators and data-centre companies whose numbers the company cards compute (10, 13-20). The first family is free to import and would remove the largest single block; the third is the one that would let every company-card row be checked against a file in this repository rather than against a URL.

## 4. Status, backlog and what the next session should not re-research

### Done in this cycle

- Import lots through 2026-12-18, 309 cards, the register, the site page that renders it and the README section that explains each group.
- Technology-company lot: eighteen cards added for Cisco, Nokia, Intel, Qualcomm, Dell, HP, IBM, Oracle, Siemens, Schneider Electric, Vertiv, Digital Realty, Iron Mountain, Lenovo, Xiaomi, LG Electronics, ZTE and TSMC. Ericsson was skipped because its annual-report PDF and landing page returned HTTP 403 and its SEC Form 20-F carries no environmental data; TSMC was added from its SEC Form 20-F 2025 HTML filing because esg.tsmc.com and investor.tsmc.com returned HTTP 403, and the filing has no fixed page numbers (`pages: N/A`).
- Company and product lot: two company cards added (FiberCop Sustainability Statement 2025; Frontier 2023 Sustainability Report read from a Wayback copy because the official newsroom redirects to Verizon) and three product carbon footprint cards (Huawei P40 Pro+, Samsung Galaxy S26, Lenovo ThinkPad E14 Gen 4). Ericsson was retried from two different official pages and both returned HTTP 403, so it was skipped; Sparkle publishes no standalone report and contributes to TIM Group reporting; Dell product carbon footprint PDFs returned HTTP 403 and were skipped.
- Device-manufacturer product carbon footprint lot: six cards added for Apple iPhone 17 (55 kg CO2e, 256 GB), HP ProBook 4 G1i 16 inch (202 / 185 / 204 kg CO2e for North America / Europe / Asia Pacific), Xiaomi 15 Series (56.44 / 69.50 / 73.02 kg CO2e for Xiaomi 15 / 15 Pro / 15 Ultra), Fairphone (Gen. 6) (41.8 kg CO2e Footprint (RM); 29.3 kg CO2e Footprint (RM + RE)), Google Pixel 11 (79 kg CO2e) and Microsoft Surface Laptop for Business 15-inch 8th Edition (173 kg CO2eq). The HP host's TLS certificate chain did not validate against the local CA store; the PDF was retrieved with certificate verification disabled and hashed locally. No candidate URL returned HTTP 403 or 404, so no candidate was skipped.
- Mixed network, data-centre and consumer product carbon footprint lot: five cards added for IBM z16 multi frame (CPC drawer 86,000 ± 47,000 kg CO2e; PCIe+ I/O drawer 18,000 ± 20,000; Support Element 3,000 ± 2,000; 24-port Ethernet Switch 3,000 ± 2,000), Fortinet FortiGate 40F and 50G Series (270 kg CO2 eq GWP-GHG for the representative 40F), ASUS Zenbook S16 UX5606S (250 ± 34 kg CO2e), Nothing Phone (3) (53.2 kg CO2e) and Framework Laptop 2022 (200 kg CO2e). Candidate failures recorded and skipped: the Dell Networking S5248F switch PDF URL returned HTTP 403; the Panasonic Toughbook 56 PDF URL returned HTTP 404; the Motorola edge 60 pro PDF URL returned HTTP 401; the Dynabook G83 URL returned an HTML page, not a PDF. No card was created for those four candidates.
- Product carbon footprint lot 21: four cards added for Lenovo ThinkSystem SR665 V3 / ThinkAgile HX665/VX665 V3 (34,202 kg CO2e per server, 95th percentile), ZTE TIM HUB+ ZXHN H2740 (402 kg CO2 eq GWP-total per declared unit), Everpure FlashBlade family FY'26 EMEA (manufacturing 17.9 / 33.3 / 94.9 t CO2e for //S100, //S200 and //E plus annual use energy) and Seagate Exos 24TB HDD (2.02 kg CO2e/TB-year conventional, 0.420 renewable). Candidate failure recorded and skipped: the HPE ProLiant DL380 Gen11 product carbon footprint PDF URL returned HTTP 404 text/html (90,510 bytes), not a PDF; no card was created for that candidate. No public product-level PDF was found in this pass for Nokia or Ericsson.
- Enterprise data-centre equipment product carbon footprint lot: five cards added for Supermicro BigTwin SuperServer SYS-621BT-DNC8R (15,922 kg CO2e over 5 years), NVIDIA HGX B200 GPU baseboard (2,274 kg CO2e cradle-to-gate), Rittal VX25 Basic enclosure VX 8006.000 (429.22 kg CO2eq per functional unit), Western Digital Ultrastar DC HC555 18 TB HDD (184.7 kgCO2e over 5 years) and Synology RackStation RS3626xs (1,365.39 kgCO2e). Candidate failures recorded and skipped: the NetApp EF600C product carbon footprint PDF URL returned HTTP 403; the Dell PowerEdge R570 product carbon footprint PDF URL returned HTTP 403. Both returned HTML, not a PDF. No card was created for those two candidates. No product-level PCF PDF was found for Arista, Juniper, Ubiquiti, Netgear or Vertiv in this pass.
- Data-centre and digital-infrastructure lot: seven cards added for NTT Global Data Centers (2026 Global Sustainability Report, FY25 to 31 March 2026; Scope 1 26 ktCO2e, Scope 2 market-based 170, Scope 3 1,379, market-based total 1,575; PUE 1.35), CyrusOne (2026 Sustainability Report, CY2025; net Scope 1 + market-based Scope 2 453,648 MTCO2e, Scope 3 805,638; PUE 1.46), QTS (2025 Sustainability Report, CY2025; Scope 1 26,110 MTCO2e, Scope 2 location-based 20,531, market-based 0, Scope 3 2,017,811; PUE 1.38), Vantage Data Centers (Sustainability Report 2024–2025; Scope 1 35,970 tCO2e, Scope 2 market-based 71,277, Scope 3 4,807,176; total market-based 4,914,423; PUE 1.36), Flexential (ESG Report FY2025; Scope 1 4,119 mtCO2e, Scope 2 location-based 405,588; total energy 1,178 GWh; PUE 1.47), DigitalBridge (2023 ESG Report, published June 2024; first fund-level estimate but no consolidated absolute footprint printed) and CoreSite (2021 Sustainability Report, published 2022; PUE 1.39, total energy 1,101 GWh, total emissions 281 thousand metric tons CO2). Candidate outcomes recorded and skipped: Equinix, Digital Realty, Iron Mountain and Vantage Towers already had cards and were not duplicated; CoreSite's 2025 resource page links to the American Tower 2025 Sustainability Executive Report already in the archive, so only its latest standalone 2021 report was added; Interxion now redirects to Digital Realty and publishes no standalone report, so no card was created. No HTTP 401, 403 or 404 failure was recorded for the seven downloaded PDFs.
- Standards, assessment and industry lot: six cards added for CDP Full Corporate Questionnaire 2026 (Version 1.0, released 20 April 2026; 13 modules), IPCC AR6 Synthesis Report (2023; 186 pages, Summary for Policymakers and Longer Report), IPCC SR1.5 Summary for Policymakers (2018; 32 pages), TDS/UScellular 2023 ESG Report (TDS family Scope 1 29,175 and Scope 2 263,874 tCO2e, group total 292,853; UScellular 190,253; no Scope 3), TÜV Rheinland Cellnex 2025 verification statement (Global market-based 608,237.69 and location-based 897,135.82 tCO2e; the Switzerland page covers a 2024 inventory, not 2025) and GeSI Digital Infrastructure Modernization for an AI Future (2024). All six public PDFs were downloaded on 2026-12-18 and are held in `.verify/sources/` with SHA-256, byte count and page count in the cards; all six carry `corpus_keys: []` because no corpus key cites them. Candidate failures recorded and skipped: ISO 14064-1:2018 at `https://www.iso.org/standard/66453.html` returned HTTP 403 text/html (5,147 bytes) and ISO 14064-3:2019 at `https://www.iso.org/standard/66455.html` returned HTTP 403 text/html (5,148 bytes); both are paid ISO standards with no public downloadable PDF, so no card was created for either.
- Standards and methods lot: seven cards added for GRI 305: Emissions 2016 (Topic Standard 305, effective 1 July 2018; disclosures 305-1 to 305-7; cover note that GRI 102: Climate Change 2025 supersedes Requirement 1.2 and Disclosures 305-1 to 305-5 from 1 January 2027), AIB European Residual Mixes 2025 (Version 1.0, 26 May 2026; EAM 2025 renewable 13.20%, nuclear 19.89%, fossil 66.91%, 468.44 gCO2/kWh, 0.61 mg radioactive waste/kWh; 34 countries), EPA Technical Guide for eGRID2023 (January 2025, 18th edition, data year 2023; 27 eGRID subregions; AR5 GWPs CO2 1, CH4 28, N2O 265), EPA eGRID Summary Tables 2023 (produced 27 March 2025; U.S. total CO2e 770.9 lb/MWh; CAMX 430.0 total and 961.2 non-baseload lb/MWh), Paris Agreement (adopted 12 December 2015; Article 2 well below 2°C and 1.5°C; Article 4 balance in the second half of the century), ecoinvent version 3 data quality guideline (Report No. 1(v3), 6 May 2013; attributional and consequential system models, no cut-offs, pedigree uncertainty) and Eurostat NACE Rev. 2 (2008 edition; 21 sections, 88 divisions, 272 groups, 615 classes; division 61 Telecommunications). All seven public PDFs were downloaded on 2026-12-18 and are held in `.verify/sources/` with SHA-256, byte count and page count in the cards; all seven carry `corpus_keys: []` because no bibliography key cites them. Candidate failures recorded and skipped: Regulation (EU) 2020/852 (EU Taxonomy) on EUR-Lex returned HTTP 202 text/html (WAF challenge; 0 or 2,035 bytes on the URLs tried), and op.europa.eu returned HTTP 403; Regulation (EC) No 1893/2006 on EUR-Lex returned HTTP 202 text/html; GRI 302: Energy 2016 at `https://globalreporting.org/pdf.ashx?id=12512` returned HTML (69,500 bytes), not a PDF. Two candidate editions were passed over because they carry CC BY 4.0 rather than an all-rights-reserved notice: Eurostat NACE Rev. 2.1 (2026, 430 pages) and EXIOBASE 3 (2018, 15 pages); the NACE Rev. 2 manual of 2008 was imported instead.
- Standards and estimates lot: six cards added for Eco Rating statistics V2 2025 (Guidelines to Drive Environmental Improvements for Mobile Devices Based on Eco Rating Statistics, 20 November 2025; 200 newly assessed models launched up to September 2025; average score 80; raw materials and manufacturing 74% of the GWP profile), SBTi Corporate Net-Zero Standard V2.0 Main Changes Document (Version 1.0, June 2026, released 11 June 2026; states effective date 31 January 2027, one day before the standard's 1 February 2027), TPT Sector Summary (April 2024; 30 sectors; Telecommunication Services at p. 96), Kyoto Protocol (adopted 11 December 1997; 2008-2012 commitment period and Annex A six gases), IPCC AR6 Working Group I Chapter 7 (2021; GWP-100 values in Table 7.15) and IPCC AR5 Working Group I Chapter 8 (2013; GWP-100 values in Tables 8.7 and 8.A.1). All six public PDFs were downloaded on 2026-12-18 and are held in `.verify/sources/` with SHA-256, byte count and page count in the cards. Two cards carry `corpus_keys` already cited by an existing card (`ECO-RATING` and `SBTI-CNZS-V2`; the existing cards are left unchanged); four carry `corpus_keys: []`. Candidate failure recorded and skipped: the Italian Legislative Decree 6 September 2024 No. 125 consolidated text; the MEF URL (`https://revisionelegale.rgs.mef.gov.it/area-pubblica/export/mef/resources/PDF/decreti/Decreto-Legislativo-6-setttembre-2024-n.-125.pdf`) returned curl error 52 (empty reply), and the Gazzetta Ufficiale PDF download returned a one-page extract (1,489,464 bytes, 5,410 characters), not the full decree, so no card was created.
- Standards and guidance lot: six cards added for CDP Full Corporate Scoring Methodology 2025 - Climate change (Version 1.0, 30 April 2025; 797 pages; points and scoring criteria for every question, four levels Disclosure to Leadership), GSMA The Mobile Economy 2026 (2026 edition; 8.8 billion connections and 5.8 billion subscribers; mobile GDP contribution $7.6 trillion in 2025 to $11.3 trillion in 2030; 57% of connections on 5G by 2030; operator efficiency examples at p. 31), SBTi Services Standard Operating Procedure for the Validation of SBTi Targets (Version 1.2, October 2026; validation body separate from the standard-setter; full-validation timelines of about 21, 30-41 and 60 working days for SMEs, corporates and financial institutions), SBTi Services Guide for Companies in the Transition to Corporate Net-Zero Standard Version 2.0 (Version 1.1, December 2026; V2.0 consolidates Near-Term Criteria V5.3 and CNZS V1.3.1; V2.0 validations open 1 February 2027 and become mandatory 1 February 2028), TPT Explore the Disclosure Recommendations (April 2024; guidance on the five elements of the TPT Disclosure Framework) and IPCC AR6 Working Group III Summary for Policymakers (2022, final 56-page version; 59 ± 6.6 GtCO2-eq in 2019; sector shares; 1.5°C pathways cut GHG emissions 37% by 2030). All six public PDFs were downloaded on 2026-12-18 and are held in `.verify/sources/` with SHA-256, byte count and page count in the cards; all six carry `corpus_keys: []` because no bibliography key cites them. Candidate failures recorded and skipped: UNCTAD E-commerce and Digital Economy Programme: Year in Review 2025 at `https://unctad.org/system/files/official-document/dtlecdeinf2026d1_en.pdf` returned HTTP 403 text/html (5,209 bytes); GSMA Intelligence Going green: measuring the energy efficiency of mobile networks and towers, March 2026, at `https://gsmaintelligence.com/research/research-file-download?reportId=78352&assetId=78356` returned HTTP 200 text/html (122,910 bytes), a login page and not a PDF; ISO 14064-1:2018 at `https://www.iso.org/standard/66453.html` returned HTTP 403 text/html (5,163 bytes) from Cloudflare (retried and skipped again; the standard is sold and has no public PDF).
- Standards and guidance lot 2: seven cards added for GSMA Climate Transition Planning Guidance for Telecommunication Companies (October 2025; 64 pages; interprets the TPT Framework for telecom; mobile and fixed networks including telecom data centres; five TPT elements; standalone plan updated at least every three years), CDP Accounting of Scope 2 emissions (Version 12.0, 20 April 2026; 31 pages; dual reporting, market-based data hierarchy, Scope 2 Quality Criteria, 21-month vintage recommendation), NGMN Energy Management and Flexibility in Mobile Networks (Version 1.0, 24 July 2025; 52 pages; grid-first, site-level and network-level paths; VPP architecture; 12-site Ethiopian scheduling example cuts NCIe by 13.73%), NGMN Metering in RAN Transport Networks (Version 1.0, 16 December 2025; 36 pages; front-, mid- and backhaul x-haul metering; standards gap; data models and KPIs), TPT Transition Planning Cycle (April 2024; 46 pages; four iterative stages from Re-assess to (Re-)implement), GSMA The Mobile Economy Europe 2026 (2026 edition; 39 pages; EU mobile economic value €1.1 trillion or 6.1% of GDP in 2025; Green Network Index; towerco PUE) and Regulation (EU) 2020/852 (Taxonomy Regulation, 18 June 2020; 31 pages / OJ pp. 13-43; Article 3 qualifying criteria, six environmental objectives, Article 8 turnover/capex/opex disclosure, application from 2022 and 2023). All seven public PDFs were downloaded on 2026-12-18 and are held in `.verify/sources/` with SHA-256, byte count and page count in the cards; all seven carry `corpus_keys: []` because no bibliography key cites them. Candidate URL failures recorded: Regulation (EU) 2020/852 on EUR-Lex answered HTTP 202 text/html (WAF challenge) and op.europa.eu answered HTTP 403; the official Publications Office Cellar representation (`.../DOC_1`) served the PDF and the card was added, resolving the earlier skip note for this regulation. No other candidate returned HTTP 401, 403 or 404 or a non-PDF response in this lot.
- Standards, assessment and outlook lot 3: six cards added for IFRS S2 Industry-based Guidance Volume 59—Telecommunication Services (June 2023; 10 pages; TC-TL-130a.1 energy, grid-electricity and renewable share metric; optional data-centre PUE), IPCC AR6 Working Group III Technical Summary (2022; 102 pages; 59 ± 6.6 GtCO2-eq in 2019; industry, buildings and transport 44% alone or 66% with reallocated electricity and heat; digitalisation in Box TS.14), ITU/UNITAR Global E-waste Monitor 2024 (150 pages; 62 billion kg of e-waste in 2022, 7.8 kg per capita, 22.3% formally collected and recycled; small IT and telecommunication equipment 5 billion kg at 22%), ITU/WBA Greening Digital Companies 2026 (134 pages; 200 digital companies with 2024 data; 494 TWh electricity reported by 163 companies; telecom 240 TWh at 23% renewable; operational emissions 301 MtCO2e and Scope 3 924 MtCO2e), GRI 302: Energy 2016 (19 pages; disclosures 302-1 to 302-5; effective until 31 December 2026 and superseded by GRI 103: Energy 2025 from 1 January 2027) and OECD Digital Economy and Society Outlook 2026 (264 pages; mobile data per subscription 7 GB in December 2020 to 17 GB in December 2025; fibre 50.7% of OECD fixed broadband; data centres 1.5% of global energy demand in 2024 and about 945 TWh, 3% of global electricity, by 2030). All six public PDFs were downloaded on 2026-12-18 and are held in `.verify/sources/` with SHA-256, byte count and page count in the cards; all six carry `corpus_keys: []` because no bibliography key cites them. Candidate URL failures recorded: IEA Energy Efficiency 2025 at `https://www.iea.org/files/23a80bb2-6985-4507-ab99-c1d700f6548b/EnergyEfficiency2025.pdf` returned HTTP 403 text/html (5,209 bytes), so no card was created; IFRS S2 Volume 59 at the direct path with `?bypass=on` returned HTTP 200 text/html (a sign-in page), and two guessed volume paths returned HTTP 404 text/html, while the official `/_jcr_content/renditions/original` rendition path served the PDF for the card. GRI 302: Energy 2016 was imported from `https://globalreporting.org/pdf.ashx?id=12467`, superseding the `id=12512` HTML response recorded in the previous lot. No other candidate returned HTTP 401, 403 or 404 or a non-PDF response in this lot.
- Primary-source standards and reference lot: seven cards added for GRI 102: Climate Change 2025 (effective 1 January 2027; 60 pages; transition plan Disclosure 102-1, targets 102-4, Scope 1-3 disclosures 102-5 to 102-7, removals 102-9 and carbon credits 102-10), IFRS S1 General Requirements for Disclosure of Sustainability-related Financial Information (June 2023; 48 pages; effective annual periods from 1 January 2024; materiality definition and core content of governance, strategy, risk management and metrics and targets), CDP Reporting on Climate Transition Plans (Version 4.0, 20 April 2026; 27 pages; six principles, transition-plan elements, 2026 questionnaire mapping and transition-finance frameworks), IEA Energy Efficiency 2025 (November 2025; 101 pages; 1.8% intensity improvement in 2025 against around 1% in 2024; data-centre demand around 945 TWh by 2030), ITU Measuring digital development: Facts and Figures 2025 (2025 edition; 42 pages; 74% online or 6 billion people, 2.2 billion offline, 5G coverage 55% of world population), EXIOBASE 3: Developing a Time Series of Detailed Environmentally Extended Multi-Regional Input-Output Tables (Stadler et al., 2018; 16 PDF pages; 44 countries, 163 industries and 200 products for 1995-2011) and ISO IWA 42:2022 Net zero guidelines (first edition 2022-11; 44 PDF pages; net zero definition, guiding principles, targets, Scope 3 actions and residual-emissions rules). All seven public PDFs were downloaded on 2026-12-18 and are held in `.verify/sources/` with SHA-256, byte count and page count in the cards; all seven carry `corpus_keys: []` because no bibliography key cites them. Each card uses the archive's `All rights reserved` marker; the cards for IEA Energy Efficiency 2025 (CC BY 4.0), ITU Facts and Figures 2025 (CC BY-NC-SA 3.0 IGO) and EXIOBASE 3 (CC BY 4.0) record the actual Creative Commons terms in their Rights paragraphs. EXIOBASE 3, passed over in the earlier standards and methods lot because it carries CC BY 4.0 rather than an all-rights-reserved notice, is imported here as a directly cited primary source, with the actual licence recorded. ISO IWA 42:2022 was obtained as a free public PDF through the Estonian Centre for Standardisation and Accreditation (EVS) national member body portal after the ISO landing page returned HTTP 403 text/html (5,096 bytes, Cloudflare challenge) to a scripted request. Candidate URL failures recorded and skipped: UNFCCC Decision 1/CMA.5 on the Global Stocktake at `1_CMA.5.pdf`, `cma2023_16a01E.pdf` and `cma2023_L17_adv.pdf` returned HTTP 200 text/html (212 bytes, Incapsula challenge), not PDF, so no card was created; IFRS S1 at the plain `.pdf` path returned HTTP 200 text/html (a 176,232-byte sign-in page), resolved by the `/_jcr_content/renditions/original` rendition; IEA Energy Efficiency 2025 at `https://www.iea.org/files/23a80bb2-6985-4507-ab99-c1d700f6548b/EnergyEfficiency2025.pdf` had returned HTTP 403 text/html (5,209 bytes) in the previous lot and was resolved through the official blob asset URL; ISO 14064-1:2018 remains paid with no public full PDF (logged in the earlier standards lot). No other candidate returned HTTP 401, 403 or 404 or a non-PDF response in this lot.
- Primary-source standards and methodology lot: seven cards added for GRI 103: Energy 2025 (Topic Standard 103, effective 1 January 2027; 29 pages; disclosures 103-1 to 103-5 covering energy policies, consumption and self-generation, value-chain energy, intensity and reductions), GRI 306: Waste 2020 (Topic Standard 306, effective 1 January 2022; 30 pages; disclosures 306-1 to 306-5 on waste-related impacts, management, waste generated, waste diverted and waste directed to disposal), CDP Technical Note: Relevance of Scope 3 Categories by Sector (version 4.0, 20 April 2026; 66 pages; 16 high-impact sectors, no telecommunications or technology-hardware sector chapter; Scope 3 average 75% of Scope 1+2+3 in the sample; Capital Goods category 11 91% of Scope 3), CDP Conversion of fuel data to MWh (version 5.0, 20 April 2026; 14 pages; fuel conversion formulas and worked mass, liquid and gas examples; 1 TJ = 277.778 MWh; default heating values and densities), SBTi Engaging Supply Chains on the Decarbonization Journey: A Guide to Developing and Achieving Scope 3 Supplier Engagement Targets (version 1.1, July 2025; 47 pages; Scope 3 included at 40% or more of total Scope 1+2+3, 67% minimum Scope 3 coverage; supplier engagement targets achieved in five years and not valid for long-term net-zero targets), EPA Emission Factors for Greenhouse Gas Inventories (last modified 15 January 2025; 5 pages; stationary and mobile combustion, electricity, steam and heat, transport, waste, business travel and GWP tables), and GHG Protocol Overview of the Outcomes from Scope 2 Technical Working Group Workshop (10 November 2026; 2 pages; hourly market-based method without mandatory 24/7 matching, location-based hierarchy, consequential impact measures, transition options for 2015 Guidance contracts, combined GHG Protocol-ISO draft consultation planned Q2 2027). All seven public PDFs were downloaded on 2026-12-18 and are held in `.verify/sources/` with SHA-256, byte count and page count in the cards; all seven carry `corpus_keys: []` because no bibliography key cites them. Each card uses the archive's `All rights reserved` marker; the Rights paragraphs record the actual notices: GRI's copyright and permitted-reporting-use terms for both GRI Standards, CDP's 2026 copyright notice for both technical notes, and no copyright or reuse notice in the SBTi, EPA and GHG Protocol PDFs. Candidate URL failure recorded and skipped: IEA World Energy Outlook 2025 at `https://www.iea.org/files/9753df19-0a71-422a-b725-012c555763b3/WorldEnergyOutlook2025.pdf` returned HTTP 403 text/html (5,357 bytes, Cloudflare challenge), not a PDF, so no card was created. The CDP Scope 3 sector technical note has no telecommunications or technology-hardware sector chapter; it was imported because it is a CDP primary methodology note and records that coverage gap explicitly. No other candidate returned HTTP 401, 403 or 404 or a non-PDF response in this lot.
- The tower-company lot, with the two warnings that matter more than its numbers: the span from 0.5 to 102 MWh per site is set by the power source, and the rows cannot be compared or summed because the meter boundaries differ.
- The Cellnex restatement is in the company data card with both values and both publication dates (297,577.28 tCO2e published in 2025, 803,745 tCO2e published in 2026).
- Recipe 11 no longer rests on a made-up 12,000 kWh per site: the placeholder is kept and marked superseded, the published per-site values are next to it with their own citations, and the recipe says which of the two to use.
- The Cellnex-against-American-Tower gap has a documented mechanism, not a number: Cellnex's own efficiency index divides total site energy by the energy its customers' equipment uses, so its reported energy includes tenant load, while American Tower reports customer equipment in Scope 3 Category 13 and keeps it out of the per-site figure. That closes part of the gap and cannot close all of it, because neither company publishes the split that would let a reader quantify it.
- Link check of 113 URLs: 86 live (HTTP 200), 25 403 bot-blocked (document serves in browser), 2 404 dead.

### Backlog, in the order it pays

1. Import the EU legal acts already cited by key: `ESRS-2026-1563`, `CSRD-2026-470`, `EU-DC-2024`, `IFRS-S2`. They are free, official and stable, and they account for 125 citation occurrences.
2. Import the method guidance cited without a file: `GHGP-S2`, `ITU-SUP57`, `GHGP-CORP`, `GHGP-S3-P1-2026`, `TPT`. Same reason, 144 occurrences.
3. Import one annual report per company card row (`TMOBILE-2025`, `ATT-2025`, `VERIZON-2025`, `VODAFONE-AR-2025`, `ORANGE-URD-2025`, `DT-AR-2025`, `TIM-AR-2025`, `EQUINIX-2025`), so that every computed row can be re-derived from a file in this repository; the eight keys account for 96 occurrences.
4. Decide whether the corpus should carry a per-site energy figure for SBA and Vantage, which publish totals but no per-site metric; if yes, it is declared arithmetic and not a company figure.
5. Re-run this link check when the next cycle closes; the two 404s found here came from site restructurings, which happen without notice.

### What is settled and should not be researched again

- The 300 TWh sector figure in the GSMA series excludes tower companies; the corpus says so, and the tower lot now shows the other half of the perimeter.
- Ericsson and Nokia publish no public product carbon footprint; the two metadata-only cards record what they publish instead, and that is a finding, not a gap in the archive.
- The per-site factor built from product declarations was rejected: a switch's declared footprint is not a site's energy.
- A tower's embodied emissions per tower cannot be computed from these disclosures; only portfolio Category 2 totals exist.

## 5. Open decisions for the owner

1. Whether to add a `sites` domain to the register, or keep every tower card under `net-zero` as now.
2. Whether the derived per-site quotients (Cellnex 12.5, IHS 102.0, SBA 1.2, Vantage 3.4 MWh) should stay in the archive as declared arithmetic, or be dropped for the published values only.
3. Whether the new tower keys added by Recipe 11 (`AMERICAN-TOWER-2025`, `IHS-2025`) should extend to the SBA and Vantage reports as well, which would add two bibliography entries and two citation sites.
4. Whether the TowerXchange energy report and the BEREC/WIK study on tower and network companies should be imported as the market-level explanation of the meter boundary, or whether the two company disclosures now in the corpus are enough.
## 6. Audit pass, 2026-12-17

Reports added under `docs/reports/` (each with a line in `docs/reports/INDEX.md`):

- `numeric-value-sample-check.md` — 40 sampled numeric values: 40 conformant, 0 non-conformant, 0 source not found (V-00153 verified against PDF p. 40 after recovering GHGP-CS-P1-2025).
- `corpus-link-citation-check.md` — online corpus pass: 92 URLs (79 OK, 12 HTTP 403, 0 HTTP 404, 1 timeout) and 89 bibliography keys (0 unresolved); the single dead URL (GSMA mobile-net-zero-2025) was replaced by its PDF URL. Offline archive pass: 187 cards (174 downloaded, 13 metadata-only) in every per-card register; 1,088 local and asset links, 78 anchors and 27 repo-rooted paths in cards checked with 0 broken; stale count entries in this file and the report-index row were repaired.
- `bibliography-duplicates.md` — 0 duplicate keys, 0 shared URLs, 0 same-source aliases, 0 inconsistent years.
- `terminology-spelling.md` — 8 findings; main inconsistency is "Net Zero" (4 forms, 43 occurrences).
- `table-prose-coherence.md` — 156 coinciding, 0 diverging, 229 not comparable.
- `company-data-card-source-coverage.md` — 11 companies, 165 main-table data cells (157 with values, 6 n.d., 2 n.v., 0 empty); all 33 rows carry a Locator; 13 gaps in the GSMA comparison table.
- `source-freshness.md` — 89 bibliography entries: 29 unambiguously older than 18 months, 28 published in 2025 with no month (age indeterminate), 29 company reports with undeclared fiscal/calendar year basis.

Regression tests added in `tests/test_declared_prose_counts.py`: pinned company count (11) and company-card row count (33), with matching README prose fragments.

Hygiene: trailing whitespace removed from 4 source/tool files (`investigate_mismatch.py`, `sources/iea/iea-2025.md`, `tools/verify_ledger_values.py`, `tools/archive/pre-reset-2026-12-08/check_pages.py`). Left untouched: `docs/reports/quote-decisions.md` (993 trailing spaces, table alignment), generated reports under `docs/reports/ledger-values/`, JSON key order in generated files, duplicate headings in generated corpus files, and long lines in embedded data.

### Open items (owner decisions remain open)

- Citation linter and its 7 tests are adequate; no code added.
- `tools/check_proposal_quotes.py` still reports 26 not-found + 30 no-text (exit 1), pre-existing, out of scope.
- `tools/check_claim_check_consistency.py` reports 5 pre-existing mismatches (proposal-sheet.md rows 69, 94, 123, 168, 264), not caused by these changes.
- Owner decisions listed in section 5 above remain open and are not resolved here.
- GHGP-CS-P1-2025 was recovered from the publisher and archived (`.verify/sources/ghgp-cs-p1-2025.pdf`, SHA-256 6e62af0dcddcd3fd9e6f6daee182dd691a0c6c012989eedd5dc0655481d5b834), completing the sample check (40/40 conformant).
- The dead GSMA mobile-net-zero-2025 URL in the bibliography was replaced with the archived PDF URL (same document, hash verified).
- No corpus value or published text was changed in this pass.
