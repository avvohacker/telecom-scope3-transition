# Card download list

Date: 2026-12-14.

31 cards in [card-check-queue.md](card-check-queue.md) are `blocked`: no file
with the card's SHA-256 is in the repository, so nobody can read the page.
This list says where each document can be got.

**30 public · 0 institutional · 1 not found.**

**How the column was filled.** A HEAD request went to the card's file URL,
and the `Content-Length` was compared with the byte count the card records.
An equal count means the same file, because the card's count comes from the
download that produced its SHA-256. Where the publisher answers a scripted
client with 403 or 202, the row says so and rests on the browser download the
card records. No document was downloaded or saved. The one exception is a
400-byte range read on the JRC URL, which answers HEAD with an HTML stub, to
read the PDF header.

`pubblico` means the file is served without registration. `istituzionale`
means a subscription or an access we do not have. `non trovato` means no copy
of the card's file was found.

**Result.** 25 of the 30 public documents came down, and each one's SHA-256
equals the card's, so all 25 are the card's file byte for byte: no row needed
the different-bytes note. They sit in `.verify/sources/<card>.pdf` as
`<card>.pdf` and are not committed. Five were refused again with a browser
user agent: the three EUR-Lex acts answer 202, and Ericsson and T-Mobile
answer 403. Those five rows keep `pubblico`, because the block is the edge and
not the price, and they stay `blocked` in the queue. The JRC row is untouched.

## Public (30)

| # | Card | Title | Publisher | Year | Pages | Where | Check |
|---:|---|---|---|---|---:|---|---|
| 29 | `csrd-2022-2464` | Directive (EU) 2022/2464 amending Regulation (EU) No 537/2014, Directive 2004/109/EC, Directive 2006/43/EC and Directive 2013/34/EU as regards corporate sustainability reporting (Corporate Sustainability Reporting Directive – CSRD) | European Parliament and Council of the European Union | 2022 | 66 | `pubblico` <https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32022L2464> | EUR-Lex answers 202 to a scripted client and to a browser user agent; the card records 1,172,354 bytes and 66 pages from a browser |
| 31 | `ecorating-methodology` | Eco Rating — Methodology overview (Release 05, 2024) | Eco Rating Consortium (Deutsche Telekom, Orange, Telefónica, Telia Company, Vodafone) | 2024 | 23 | `pubblico` <https://www.ecoratingdevices.com/Eco-Rating-2024-Methodology-R05.pdf> | 907,587 bytes today = card; 23 pages |
| 32 | `ericsson-ran` | Ericsson. Breaking the Energy Curve in RAN | Ericsson | 2026 | 8 | `pubblico` <https://www.ericsson.com/49cbbd/assets/local/reports-papers/ericsson-technology-review/docs/2026/breaking-the-energy-curve-in-ran.pdf> | 403 to a scripted client and to a browser user agent; the card records 268,831 bytes and 8 pages from a browser |
| 33 | `esrs-2023-2772` | Commission Delegated Regulation (EU) 2023/2772 supplementing Directive 2013/34/EU as regards sustainability reporting standards | European Commission | 2023 | 284 | `pubblico` <https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32023R2772> | EUR-Lex answers 202 to a scripted client and to a browser user agent; the card records 6,104,209 bytes and 284 pages from a browser |
| 34 | `esrs-vc-2026-1560` | Commission Delegated Regulation (EU) 2026/1560 — Voluntary sustainability reporting standard for undertakings protected by the value chain cap | European Commission | 2026 | 34 | `pubblico` <https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32026R1560> | EUR-Lex answers 202 to a scripted client and to a browser user agent; the card records 1,097,087 bytes and 34 pages from a browser |
| 35 | `ghgp-cs-p1-2025` | GHG Protocol Corporate Standard Revisions: Phase 1 Progress Update | World Resources Institute (WRI) and World Business Council for Sustainable Development (WBCSD) | 2025 | 55 | `pubblico` <https://ghgprotocol.org/sites/default/files/2025-12/CS-Phase1-ProgressUpdate.pdf> | 569,089 bytes today = card; 55 pages |
| 36 | `ghgp-iso-2026` | GHG Protocol Announces Key Standard Development Updates | World Resources Institute (WRI) and World Business Council for Sustainable Development (WBCSD) | 2026 | 30 | `pubblico` <https://ghgprotocol.org/sites/default/files/2026-07/Consolidated-StandardDevelopmentPlan%28SDP%29-2026.07.29.pdf> | 678,721 bytes today = card; 30 pages |
| 37 | `ghgp-product-standard-2011` | Product Life Cycle Accounting and Reporting Standard | World Resources Institute (WRI) and World Business Council for Sustainable Development (WBCSD) | 2011 | 148 | `pubblico` <https://ghgprotocol.org/sites/default/files/standards/Product-Life-Cycle-Accounting-Reporting-Standard_041613.pdf> | 3,427,182 bytes today = card; 148 pages |
| 38 | `ghgp-s3-p1-2026` | Scope 3 Standard Revisions: Phase 1 Progress Update | World Resources Institute (WRI) and World Business Council for Sustainable Development (WBCSD) | 2026 | 126 | `pubblico` <https://ghgprotocol.org/sites/default/files/2026-03/S3-Phase1ProgressUpdate-20260331.pdf> | 1,386,169 bytes today = card; 126 pages |
| 39 | `ghgp-scope3-calculation-guidance-2013` | Technical Guidance for Calculating Scope 3 Emissions | World Resources Institute (WRI) and World Business Council for Sustainable Development (WBCSD), with the Carbon Trust | 2013 | 182 | `pubblico` <https://ghgprotocol.org/sites/default/files/standards/Scope3_Calculation_Guidance_0.pdf> | 2,134,603 bytes today = card; 182 pages |
| 40 | `gsma-circ` | Mobile Device Circularity Targets: Background and Definitions | GSMA | 2025 | 4 | `pubblico` <https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2025/03/GSMA-Circularity-Targets-Definitions.pdf> | 221,965 bytes today = card; 4 pages |
| 41 | `gsma-mnz-2024` | Mobile Net Zero 2024: State of the Industry on Climate Action | GSMA | 2024 | 51 | `pubblico` <https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2024/02/Mobile-Net-Zero-2024-State-of-the-Industry-on-Climate-Action.pdf> | 7,737,292 bytes today = card; 51 pages |
| 42 | `itu-l1390` | Recommendation ITU-T L.1390 (08/2022) — Energy saving technologies and best practices for 5G radio access network (RAN) equipment | ITU-T | 2022 | 30 | `pubblico` <https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1390-202208-I!!PDF-E&type=items> | 1,487,891 bytes today = card; 30 pages |
| 43 | `itu-l1410` | Recommendation ITU-T L.1410 (11/2024) — Methodology for environmental life cycle assessments of information and communication technology goods, networks and services | ITU-T | 2024 | 164 | `pubblico` <https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1410-202411-I!!PDF-E&type=items> | 5,129,958 bytes today = card; 164 pages |
| 44 | `itu-l1450` | Recommendation ITU-T L.1450 — Methodologies for the assessment of the environmental impact of the ICT sector | ITU-T | 2025 | 104 | `pubblico` <https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1450-202512-I!!PDF-E&lang=e&type=items> | 4,009,826 bytes today = card; 104 pages |
| 47 | `itu-sup64` | ITU-T Supplement L.1420, Suppl. 64 (06/2026) — Carbon emission accounting and allocation methods for shared infrastructure base station sites | International Telecommunication Union (ITU-T) | 2026 | 24 | `pubblico` <https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.Sup64-202606-I!!PDF-E&type=items> | 1,168,410 bytes today = card; 24 pages |
| 51 | `sbti-cnzs-v2-2026` | SBTi Corporate Net-Zero Standard, version 2.0 | Science Based Targets initiative (SBTi) | 2026 | 105 | `pubblico` <https://files.sciencebasedtargets.org/production/files/Corporate-Net-Zero-Standard-version-2.pdf> | 2,492,489 bytes today = card; 105 pages |
| 52 | `sbti-ict-2020` | Guidance for ICT companies setting science based targets | ITU, GeSI, GSMA and SBTi | 2020 | 25 | `pubblico` <https://files.sciencebasedtargets.org/production/legacy/2020/04/GSMA_IP_SBT-report_WEB-SINGLE.pdf> | 2,808,840 bytes today = card; 25 pages |
| 53 | `unctad-der-2024` | Digital Economy Report 2024 | United Nations Conference on Trade and Development (UNCTAD) | 2024 | 197 | `pubblico` <https://unctad.org/system/files/official-document/der2024_en.pdf> | 403 to a scripted client; the card records 12,405,084 bytes and 197 pages |
| 84 | `bt-esg-2025` | BT Group plc ESG Report 2025 | BT Group plc | 2025 | 23 | `pubblico` <https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-bt-group-plc-esg-addendum.pdf> | 421,424 bytes today = card; 23 pages |
| 85 | `bt-method-2025` | Our Social and Environmental Reporting Methodology 2025 | BT Group plc | 2025 | 3 | `pubblico` <https://www.bt.com/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-our-social-and-environmental-reporting-methodology.pdf> | 119,665 bytes today = card; 3 pages |
| 86 | `bt-scope3-2025` | Value Chain Scope 3: Greenhouse Gas Protocol Accounting and Reporting | BT Group plc | 2025 | 7 | `pubblico` <https://www.bt.com/content/dam/bt-plc/assets/documents/digital-impact-and-sustainability/our-report/report-archive/2025/2025-bt-group-value-chain-scope3.pdf> | 180,174 bytes today = card; 7 pages |
| 87 | `gsma-esg-metrics-2024` | ESG Metrics for Mobile: Realising value for society through common industry KPIs | GSMA | 2024 | 45 | `pubblico` <https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2024/06/ESG-Metrics-for-Mobile-June-2024.pdf> | 3,442,403 bytes today = card; 45 pages |
| 88 | `gsmai-true-north-2024` | True north: a guide to green network evolution | GSMA Intelligence | 2024 | 22 | `pubblico` <https://www.gsma.com/get-involved/gsma-foundry/wp-content/uploads/2024/12/131224-True-North-Green-Network.pdf> | 1,353,039 bytes today = card; 22 pages |
| 89 | `itu-l1450-2025` | Recommendation ITU-T L.1450: Methodologies for the assessment of the environmental impact of the information and communication technology sector | International Telecommunication Union (ITU), Telecommunication Standardization Sector (ITU-T) | 2025 | 104 | `pubblico` <https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1450-202512-I!!PDF-E&lang=e&type=items> | 4,009,826 bytes today = card; 104 pages |
| 91 | `sbti-cnzs-criteria-2026` | SBTi Corporate Net-Zero Standard Criteria, version 1.3.1 | Science Based Targets initiative (SBTi) | 2026 | 25 | `pubblico` <https://files.sciencebasedtargets.org/production/files/Net-Zero-Standard-Criteria.pdf> | 395,701 bytes today = card; 25 pages |
| 92 | `sbti-near-term-criteria-2026` | SBTi Corporate Near-Term Criteria, version 5.3.1 | Science Based Targets initiative (SBTi) | 2026 | 24 | `pubblico` <https://files.sciencebasedtargets.org/production/files/SBTi-criteria.pdf> | 413,515 bytes today = card; 24 pages |
| 94 | `tmobile-crr-2025` | 2025 Corporate Responsibility Report | T-Mobile US, Inc. | 2026 | 48 | `pubblico` <https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/T-Mobile_2025_Corporate_Responsibility_Report.pdf> | 403 to a scripted client and to a browser user agent; the card records 7,082,955 bytes and 48 pages from a browser |
| 95 | `vodafone-ar-2025` | Vodafone Group Plc Annual Report 2025 (Form 20-F) | Vodafone Group Plc | 2025 | 497 | `pubblico` <https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/performance/financial-results/2025/form-20-f-2025.pdf> | 5,710,423 bytes today = card; 497 pages |
| 96 | `vodafone-esg-2025` | Vodafone Group ESG Report 2025 | Vodafone Group Plc | 2025 | 42 | `pubblico` <https://www.vodafone.com/~/media/Files/V/vodafone/corp/documents/esg/esg-addendum-methodology-fy26.pdf> | 869,920 bytes today = card; 42 pages |

## Institutional (0)

None. Every blocked card names a document that its publisher serves free.
The block was the missing file, not the access.

## Not found (1)

| # | Card | Title | Publisher | Year | Pages | Where | Check |
|---:|---|---|---|---|---:|---|---|
| 48 | `jrc-2020` | Guidance for the Assessment of Material Efficiency: Application to Smartphones | Joint Research Centre (JRC), European Commission | 2020 | 197 | `non trovato` — the public copy is a different file | The JRC URL serves a 183-page, 4,204,626-byte PDF; the card records 197 pages and 4,335,155 bytes, so the file with the card's SHA-256 is not there |

The rows are the 31 `blocked` rows of the queue, in queue order inside each
group. The `#` is the queue row.
