# Register of source card verification

*Generated automatically by `tools/build_verification.py` on 2026-12-19*

Column `card` legend (state from the front matter):

  complete         — complete card: it has sha256, bytes and pages

  incomplete       — incomplete card: at least one of sha256/bytes/pages is missing

  metadata-only    — state: metadata-only

  no-url           — the card has no URL field

Column `verdict` legend (from the verification state):

  ok               — hash and byte size match a re-downloaded PDF; pages N/A is not a downgrade

  ok-external      — hash + byte size match a download recorded in external-observations.json (a browser session, or a fetch the host later answers with 403)

  ok-page          — the card declares source_type: web-page: the source is the page, the tool reads it and records its bytes; no hash

  mismatch         — the hash differs from the downloaded PDF

  unreachable      — Cloudflare answered 403 to the automated downloader; retry with a browser user agent

  wrong-endpoint   — HTML landing page; the PDF link cannot be downloaded directly

  no-file          — the card declares file_status: no-public-document: no public file, no download attempted

  blocked-by-cdn   — the Cloudflare CDN blocks access even with a browser user agent

  no-url           — card without a URL: no download attempted

  never-verified   — card never verified (no verdict from the script, but a hash is recorded)

Column `evidence` legend (what the verdict rests on):

  hash+bytes       — the declared SHA-256 and bytes match a downloaded file (or a download recorded for ok-external)

  value            — the number appears near the card's anchor in the extracted text (tools/verify_values.py)

  ocr              — the number was read by OCR from an image page; it can confuse one digit

  archive only     — the file is intact (hash and bytes), but the card feeds no published number: it is not a verified number

  page             — the source is a web page that answered; no value was read

  none             — no evidence of a file or of a value

## Summary (2026-12-19)

| Colonna | Valore | Conto |
|-----------|--------|---|
| card state | complete | 347 |
| card state | incomplete | 6 |
| card state | metadata-only | 12 |
| card state | no-url | 0 |
| verdict     | ok | 96 |
| verdict     | ok-external | 26 |
| verdict     | ok-page | 4 |
| verdict     | mismatch | 1 |
| verdict     | unreachable | 9 |
| verdict     | wrong-endpoint | 0 |
| verdict     | blocked-by-cdn | 0 |
| verdict     | no-file | 3 |
| verdict     | no-url | 0 |
| verdict     | never-verified | 226 |
| evidence    | hash+bytes | 26 |
| evidence    | value | 28 |
| evidence    | ocr | 2 |
| evidence    | archive only | 66 |
| evidence    | page | 4 |
| evidence    | none | 239 |
| **Total** | **365** |

## Downloads recorded outside the automated fetcher (26)

The publishers below answer a scripted client with HTTP 403 and serve the file to a real browser session. The file was downloaded that way, and the hash, byte count and page count were measured on it. The card is `ok-external` when it declares the same hash and byte count: the tools in this repository can check that match, but cannot repeat the download.

| Chiave | Data | Metodo | Byte | Pagine | SHA-256 |
|---|---|---|---:|---:|---|
| bt-ar-2025 | 2026-12-09 | automated-fetch | 21588863 | 234 | `e1e998ed07023eb6e148ef9a39eb0e45365d7b84b8ccbdbc19066cef7bc4b1cc` |
| bt-ar-2026 | 2026-12-12 | browser-session | 21576240 | 222 | `42f0f92b9d245108422ef4946954871559823958b8449f4e0f18d92b0b9d565c` |
| bt-cdp-climate-response-2025 | 2026-12-12 | browser-session | 2279862 | 601 | `cc17ab3c05a5764a3b62becbe6b2c0b2cc9118ef07063422431f793ff7cf0b0a` |
| bt-climate-transition-plan-2025 | 2026-12-12 | browser-session | 3211777 | 31 | `bbdf1bd131e83a0064f9d2b67e42276e88018e428031c3670233e00569da76f3` |
| bt-crp-2025 | 2026-12-12 | browser-session | 136719 | 12 | `e3d744e7aea0e8dd37368d13b24ec496e28d60b8bba16bac1ee344e23e50ae58` |
| bt-esg-2025 | 2026-12-12 | browser-session | 421424 | 23 | `7e0f1bf756c8aba8769d5a2b2243e075f933a30eb1d79b3d350344288f0fec01` |
| bt-method-2025 | 2026-12-12 | browser-session | 119665 | 3 | `1c8d4ad1f6eabfc08bd1066a8ae46d0cceb4e050edf1ae0c1f36678a67295bd4` |
| bt-scope3-2025 | 2026-12-12 | browser-session | 180174 | 7 | `f8921e9ac02632c5c80e637271eeb323430bfe6700b39b0b211c0f3f07ab79fc` |
| cisco-8011-lca-2023 | 2026-12-09 | browser-session | 644178 | 41 | `658408cf5eb86c5215b145fef2df4036d26801bdc2c21274daf20adb49176d20` |
| cisco-8201-sys-lca-2024 | 2026-12-09 | browser-session | 618280 | 38 | `447cbb80803f2b1a6661ef54a5f64ceb3dc36daf9b25f4841dd1899dc2db42cd` |
| cisco-c8300-1n1s-6t-lca-2024 | 2026-12-09 | browser-session | 586124 | 37 | `4047e830b8e64e1101ff0001a117b24563b6ba054d29e77a9237817313ad2ada` |
| cisco-c9300-48p-lca-2024 | 2026-12-09 | browser-session | 623418 | 42 | `249590b71851bacebbb2986d2d504bb96e001b75ee6032ebd1dc21220bf4ba27` |
| cisco-c9500-48y4c-lca-2024 | 2026-12-09 | browser-session | 535456 | 38 | `3b250483d468cde596868409f50ff86989b5bb05258cdf5dc5a91f279a22143f` |
| cisco-ir1101-k9-lca-2024 | 2026-12-09 | browser-session | 666192 | 40 | `03b1ee1f08d5d2055a1ac4707e2329be296c58909dd7f01cfc7ed5d938fc64bc` |
| cisco-mds-9148v-pcf-2025 | 2026-12-09 | browser-session | 154108 | 3 | `d5d1ee29f1d6c7c694679180f8503aa18a09ab1ea41a4a850baf2cfeea48b3b6` |
| cisco-n9324c-se1u-lca-2025 | 2026-12-09 | browser-session | 638062 | 42 | `2f101fdd55fbddfcd1a11e58fd4b2b32bc0d1bc689aa2928b4c76422608c38ac` |
| csrd-2022-2464 | 2026-12-09 | manual-browser | 1172354 | 66 | `75e720eb787db9fb125ae527e1590591e45e4672805848022c5d7bd69e6a349e` |
| csrd-2026-470 | 2026-12-09 | manual-browser | 1271410 | 35 | `be724496b7f1d8775578689026636e2c4e4d643b67caafa62cacba3df31c575f` |
| ericsson-ran | 2026-12-09 | manual-browser | 268831 | 8 | `151e0d77d985c1b846e503444559437e7b9c9386f54592b78d9e52d0520922d9` |
| esrs-2026-1563 | 2026-12-09 | manual-browser | 3905870 | 163 | `cff2ff88c4afc0e9120bfcacc078ddee1b16a99521ab964869d0e62dd31cd3d5` |
| esrs-vc-2026-1560 | 2026-12-09 | manual-browser | 1097087 | 34 | `3d1d8d1ae8bcbc906a6d1bf22bb01c9b83a0162c2608de1473e52c5291696246` |
| iea-key-ai-2026 | 2026-12-09 | browser-session | 6135548 | 138 | `a3a47f07b35420e74b243878f631192b04788110db3c75275feb0fbdee7f4858` |
| ihs-towers-sustainability-report-2025 | 2026-12-09 | browser-session | 8925517 | 67 | `82609c9af573fa658a93f58a58e28f3318d73f5df188707690d560f21dbfca75` |
| telefonica-aenor-2025 | 2026-12-09 | manual-browser | 1979105 | 17 | `3771e46c0ce4332d6e044653a543448151f0ef635ccaa5e71446d6f2a870dd39` |
| tmobile-2025 | 2026-12-09 | browser-session | 219398 | 5 | `9dc3380bcf904ad9973ef8bd586c212f906712a0a94126fc3e840ef52d6144a5` |
| tmobile-crr-2025 | 2026-12-09 | browser-session | 7082955 | 48 | `0e4b2553171449078831c47c2f13a55f34843ea80200ba8a9f4da1904f194fb1` |

## Table of verified sources

| Key | card | verdict | evidence | file |
|--------|------|---------|----------|------|
| adem-arcep | complete | ok | archive only | adem/adem-arcep.md |
| adem-arcep-2025-update | complete | never-verified | none | adem/adem-arcep-2025-update.md |
| aib-european-residual-mixes-2025 | complete | never-verified | none | aib/aib-european-residual-mixes-2025.md |
| airtel-brsr-fy2025-26 | complete | never-verified | none | airtel/airtel-brsr-fy2025-26.md |
| alphabet-environmental-report-2026 | complete | never-verified | none | alphabet/alphabet-environmental-report-2026.md |
| amazon-sustainability-report-2025 | complete | never-verified | none | amazon/amazon-sustainability-report-2025.md |
| american-tower-energy-ghg-data-supplement-2025 | complete | ok | value | americantower/american-tower-energy-ghg-data-supplement-2025.md |
| american-tower-sustainability-report-2025 | complete | ok | archive only | americantower/american-tower-sustainability-report-2025.md |
| apple-environmental-progress-report-2026 | complete | never-verified | none | apple/apple-environmental-progress-report-2026.md |
| apple-iphone-17-per-2025 | complete | never-verified | none | apple/apple-iphone-17-per-2025.md |
| asus-zenbook-s16-ux5606s-pcf-2025 | complete | never-verified | none | asus/asus-zenbook-s16-ux5606s-pcf-2025.md |
| att-2025 | complete | ok | archive only | att/att-2025.md |
| att-crkpi-2025 | incomplete | mismatch | none | att/att-crkpi-2025.md |
| att-ghg-2025 | complete | ok | value | att/att-ghg-2025.md |
| att-tcfd-2026 | incomplete | never-verified | none | att/att-tcfd-2026.md |
| belkhir-elmeligi-ict-footprint-2018 | metadata-only | unreachable | none | belkhir/belkhir-elmeligi-ict-footprint-2018.md |
| bergmark-ict-effects-methodology-part2-2020 | complete | never-verified | none | bergmark/bergmark-ict-effects-methodology-part2-2020.md |
| bieser-2024 | complete | unreachable | none | bieser/bieser-2024.md |
| bt-ar-2025 | complete | ok-external | hash+bytes | bt/bt-ar-2025.md |
| bt-ar-2026 | complete | ok-external | hash+bytes | bt/bt-ar-2026.md |
| bt-cdp-climate-response-2025 | complete | ok-external | hash+bytes | bt/bt-cdp-climate-response-2025.md |
| bt-climate-transition-plan-2025 | complete | ok-external | hash+bytes | bt/bt-climate-transition-plan-2025.md |
| bt-crp-2025 | complete | ok-external | hash+bytes | bt/bt-crp-2025.md |
| bt-esg-2025 | complete | ok-external | hash+bytes | bt/bt-esg-2025.md |
| bt-method-2025 | complete | ok-external | hash+bytes | bt/bt-method-2025.md |
| bt-scope3-2025 | complete | ok-external | hash+bytes | bt/bt-scope3-2025.md |
| cdp-accounting-scope-2-emissions-2026 | complete | never-verified | none | cdp/cdp-accounting-scope-2-emissions-2026.md |
| cdp-conversion-fuel-data-mwh-2026 | complete | never-verified | none | cdp/cdp-conversion-fuel-data-mwh-2026.md |
| cdp-full-corporate-questionnaire-2026 | complete | never-verified | none | cdp/cdp-full-corporate-questionnaire-2026.md |
| cdp-full-corporate-scoring-methodology-2025 | complete | never-verified | none | cdp/cdp-full-corporate-scoring-methodology-2025.md |
| cdp-instruments-retirement-cancellation-2026 | complete | never-verified | none | cdp/cdp-instruments-retirement-cancellation-2026.md |
| cdp-renewable-electricity-procurement-insight-2023 | complete | never-verified | none | cdp/cdp-renewable-electricity-procurement-insight-2023.md |
| cdp-restatements-2026 | complete | never-verified | none | cdp/cdp-restatements-2026.md |
| cdp-science-based-targets-2026 | complete | never-verified | none | cdp/cdp-science-based-targets-2026.md |
| cdp-scope3-categories-by-sector-2026 | complete | never-verified | none | cdp/cdp-scope3-categories-by-sector-2026.md |
| cdp-special-conditions-scope-1-emissions-2026 | complete | never-verified | none | cdp/cdp-special-conditions-scope-1-emissions-2026.md |
| cdp-supplier-engagement-assessment-methodology-2026 | complete | never-verified | none | cdp/cdp-supplier-engagement-assessment-methodology-2026.md |
| cdp-supply-chain-scope3-guidance-2023 | complete | never-verified | none | cdp/cdp-supply-chain-scope3-guidance-2023.md |
| cdp-transition-plans-2026 | complete | never-verified | none | cdp/cdp-transition-plans-2026.md |
| cdp-verification-faq-2026 | complete | never-verified | none | cdp/cdp-verification-faq-2026.md |
| cdp-water-accounting-2026 | complete | never-verified | none | cdp/cdp-water-accounting-2026.md |
| cdp-water-security-essential-criteria-2026 | complete | never-verified | none | cdp/cdp-water-security-essential-criteria-2026.md |
| cellnex-2024 | complete | ok | ocr | cellnex/cellnex-2024.md |
| cellnex-2025 | complete | ok | value | cellnex/cellnex-2025.md |
| cellnex-cdp-2025 | complete | never-verified | none | cellnex/cellnex-cdp-2025.md |
| cellnex-climate-transition-plan-2026 | complete | ok | archive only | cellnex/cellnex-climate-transition-plan-2026.md |
| cellnex-integrated-annual-report-2024 | complete | ok | archive only | cellnex/cellnex-integrated-annual-report-2024.md |
| cellnex-integrated-annual-report-2025 | complete | ok | archive only | cellnex/cellnex-integrated-annual-report-2025.md |
| chunghwa-2025 | complete | ok | value | chunghwa/chunghwa-2025.md |
| chunghwa-tcfd-2026 | complete | never-verified | none | chunghwa/chunghwa-tcfd-2026.md |
| cisco-8011-lca-2023 | complete | ok-external | hash+bytes | cisco/cisco-8011-lca-2023.md |
| cisco-8201-sys-lca-2024 | complete | ok-external | hash+bytes | cisco/cisco-8201-sys-lca-2024.md |
| cisco-c8300-1n1s-6t-lca-2024 | complete | ok-external | hash+bytes | cisco/cisco-c8300-1n1s-6t-lca-2024.md |
| cisco-c9300-48p-lca-2024 | complete | ok-external | hash+bytes | cisco/cisco-c9300-48p-lca-2024.md |
| cisco-c9500-48y4c-lca-2024 | complete | ok-external | hash+bytes | cisco/cisco-c9500-48y4c-lca-2024.md |
| cisco-cw9166i-lca-2025 | complete | never-verified | none | cisco/cisco-cw9166i-lca-2025.md |
| cisco-cw9171i-lca-2026 | complete | never-verified | none | cisco/cisco-cw9171i-lca-2026.md |
| cisco-cw9178i-lca-2026 | complete | never-verified | none | cisco/cisco-cw9178i-lca-2026.md |
| cisco-fy25-purpose-report | complete | never-verified | none | cisco/cisco-fy25-purpose-report.md |
| cisco-ie-3105-8t2c-e-lca-2026 | complete | never-verified | none | cisco/cisco-ie-3105-8t2c-e-lca-2026.md |
| cisco-ie-3505-8p3s-e-lca-2026 | complete | never-verified | none | cisco/cisco-ie-3505-8p3s-e-lca-2026.md |
| cisco-ie-9310-16p8s4xe-lca-2026 | complete | never-verified | none | cisco/cisco-ie-9310-16p8s4xe-lca-2026.md |
| cisco-ir1101-k9-lca-2024 | complete | ok-external | hash+bytes | cisco/cisco-ir1101-k9-lca-2024.md |
| cisco-iw9167e-lca-2026 | complete | never-verified | none | cisco/cisco-iw9167e-lca-2026.md |
| cisco-mds-9148v-pcf-2025 | complete | ok-external | hash+bytes | cisco/cisco-mds-9148v-pcf-2025.md |
| cisco-mx67-lca-2025 | complete | never-verified | none | cisco/cisco-mx67-lca-2025.md |
| cisco-n9324c-se1u-lca-2025 | complete | ok-external | hash+bytes | cisco/cisco-n9324c-se1u-lca-2025.md |
| ckh-cdp-2022 | complete | never-verified | none | ckh/ckh-cdp-2022.md |
| ckh-ghg | complete | ok | archive only | ckh/ckh-ghg.md |
| ckh-sr-2025 | complete | never-verified | none | ckh/ckh-sr-2025.md |
| ckh-tcfd-2022 | complete | never-verified | none | ckh/ckh-tcfd-2022.md |
| commscope-equipment-racks-epd-2026 | complete | never-verified | none | commscope/commscope-equipment-racks-epd-2026.md |
| commscope-hca-emea-epd-2026 | complete | never-verified | none | commscope/commscope-hca-emea-epd-2026.md |
| commscope-propel-modules-epd-2026 | complete | never-verified | none | commscope/commscope-propel-modules-epd-2026.md |
| commscope-tenio-closure-epd-2026 | complete | never-verified | none | commscope/commscope-tenio-closure-epd-2026.md |
| connect-europe-2026 | complete | ok | archive only | connect/connect-europe-2026.md |
| cordella-2021 | complete | unreachable | none | cordella-2021.md |
| coresite-sustainability-report-2021 | complete | never-verified | none | coresite/coresite-sustainability-report-2021.md |
| coroama-ict-effects-methodology-part1-2020 | complete | never-verified | none | coroama/coroama-ict-effects-methodology-part1-2020.md |
| crown-castle-environmental-data-tables-2025 | complete | never-verified | none | crowncastle/crown-castle-environmental-data-tables-2025.md |
| crown-castle-sustainability-report-2025 | complete | never-verified | none | crowncastle/crown-castle-sustainability-report-2025.md |
| crown-castle-tcfd-index-2025 | complete | never-verified | none | crowncastle/crown-castle-tcfd-index-2025.md |
| csrd-2022-2464 | complete | ok-external | hash+bytes | eu/csrd-2022-2464.md |
| csrd-2026-470 | complete | ok-external | hash+bytes | eu/csrd-2026-470.md |
| cyrusone-sustainability-report-2026 | complete | never-verified | none | cyrusone/cyrusone-sustainability-report-2026.md |
| dell-fy26-impact-by-the-numbers | complete | never-verified | none | dell/dell-fy26-impact-by-the-numbers.md |
| desnz-2026 | complete | ok | value | desnz/desnz-2026.md |
| desnz-2026-methodology | complete | ok | value | desnz/desnz-2026-methodology.md |
| digital-realty-impact-report-2025 | complete | never-verified | none | digitalrealty/digital-realty-impact-report-2025.md |
| digitalbridge-esg-report-2023 | complete | never-verified | none | digitalbridge/digitalbridge-esg-report-2023.md |
| docomo-sustainability-report-2025 | complete | never-verified | none | docomo/docomo-sustainability-report-2025.md |
| dt-ar-2024 | complete | ok | value | telekom/dt-ar-2024.md |
| dt-ar-2025 | complete | ok | value | dt/dt-ar-2025.md |
| dt-cr-2025 | complete | ok | archive only | dt/dt-cr-2025.md |
| ecoinvent-3-data-quality-guideline-2013 | complete | never-verified | none | ecoinvent/ecoinvent-3-data-quality-guideline-2013.md |
| ecorating-methodology | complete | ok | archive only | ecorating/ecorating-methodology.md |
| ecorating-statistics-2025 | complete | never-verified | none | ecorating/ecorating-statistics-2025.md |
| edotco-sustainability-report-2025 | complete | never-verified | none | edotco/edotco-sustainability-report-2025.md |
| edquist-mobile-broadband-co2-2024 | complete | never-verified | none | edquist/edquist-mobile-broadband-co2-2024.md |
| epa-direct-emissions-fugitive-2023 | complete | never-verified | none | epa/epa-direct-emissions-fugitive-2023.md |
| epa-direct-emissions-mobile-combustion-2023 | complete | never-verified | none | epa/epa-direct-emissions-mobile-combustion-2023.md |
| epa-direct-emissions-stationary-combustion-2023 | complete | never-verified | none | epa/epa-direct-emissions-stationary-combustion-2023.md |
| epa-egrid2023-summary-tables | complete | never-verified | none | epa/epa-egrid2023-summary-tables.md |
| epa-egrid2023-technical-guide | complete | never-verified | none | epa/epa-egrid2023-technical-guide.md |
| epa-ghg-emission-factors-hub-2025 | complete | never-verified | none | epa/epa-ghg-emission-factors-hub-2025.md |
| epa-indirect-emissions-purchased-electricity-2023 | complete | never-verified | none | epa/epa-indirect-emissions-purchased-electricity-2023.md |
| equinix-2025 | complete | ok | value | equinix/equinix-2025.md |
| equinix-cdp-2026 | complete | never-verified | none | equinix/equinix-cdp-2026.md |
| equinix-climate-risk-2025 | complete | never-verified | none | equinix/equinix-climate-risk-2025.md |
| equinix-report-2025 | complete | ok | value | equinix/equinix-report-2025.md |
| ercan-smartphone-lca-2016 | complete | never-verified | none | ercan/ercan-smartphone-lca-2016.md |
| ericsson-no-public-product-pcf | metadata-only | unreachable | none | ericsson/ericsson-no-public-product-pcf.md |
| ericsson-ran | complete | ok-external | hash+bytes | ericsson/ericsson-ran.md |
| esrs-2023-2772 | complete | ok | archive only | eu/esrs-2023-2772.md |
| esrs-2026-1563 | complete | ok-external | hash+bytes | eu/esrs-2026-1563.md |
| esrs-vc-2026-1560 | complete | ok-external | hash+bytes | esrs/esrs-vc-2026-1560.md |
| eu-accounting-directive-2013-34 | complete | never-verified | none | eu/eu-accounting-directive-2013-34.md |
| eu-audit-directive-2006-43 | complete | never-verified | none | eu/eu-audit-directive-2006-43.md |
| eu-dc-2024 | complete | ok | archive only | eu/eu-dc-2024.md |
| eu-ets-directive-2003-87-consolidated-2024 | complete | never-verified | none | eu/eu-ets-directive-2003-87-consolidated-2024.md |
| eu-taxonomy-regulation-2020-852 | complete | never-verified | none | eu/eu-taxonomy-regulation-2020-852.md |
| eu-transparency-directive-2004-109 | complete | never-verified | none | eu/eu-transparency-directive-2004-109.md |
| eurostat-nace-rev2-2008 | complete | never-verified | none | eurostat/eurostat-nace-rev2-2008.md |
| everpure-flashblade-family-pcf-2026 | complete | never-verified | none | everpure/everpure-flashblade-family-pcf-2026.md |
| exiobase-3-2018 | complete | never-verified | none | exiobase/exiobase-3-2018.md |
| fairphone-gen6-lca-2026 | complete | never-verified | none | fairphone/fairphone-gen6-lca-2026.md |
| fibercop-sustainability-statement-2025 | complete | never-verified | none | fibercop/fibercop-sustainability-statement-2025.md |
| flexential-esg-report-fy2025 | complete | never-verified | none | flexential/flexential-esg-report-fy2025.md |
| fortinet-fortigate-50g-40f-epd-2025 | complete | never-verified | none | fortinet/fortinet-fortigate-50g-40f-epd-2025.md |
| framework-laptop-2022-lca-2023 | complete | never-verified | none | framework/framework-laptop-2022-lca-2023.md |
| freitag-ict-climate-critique-2021 | incomplete | ok | archive only | freitag/freitag-ict-climate-critique-2021.md |
| frontier-sustainability-report-2023 | complete | never-verified | none | frontier/frontier-sustainability-report-2023.md |
| furberg-ict-guidelines-2026 | complete | never-verified | none | furberg/furberg-ict-guidelines-2026.md |
| gesi-digital-infrastructure-ai-2024 | complete | never-verified | none | gesi/gesi-digital-infrastructure-ai-2024.md |
| ghgp-corp-2004 | complete | ok | archive only | ghgp/ghgp-corp-2004.md |
| ghgp-cs-p1-2025 | complete | ok | archive only | ghgp/ghgp-cs-p1-2025.md |
| ghgp-faq | complete | ok | archive only | ghgp/ghgp-faq.md |
| ghgp-ict-sector-guidance-2017 | complete | ok | archive only | ghgp/ghgp-ict-sector-guidance-2017.md |
| ghgp-iso-2026 | complete | ok | archive only | ghgp/ghgp-iso-2026.md |
| ghgp-mitigation-goal-2014 | complete | never-verified | none | ghgp/ghgp-mitigation-goal-2014.md |
| ghgp-policy-action-2014 | complete | never-verified | none | ghgp/ghgp-policy-action-2014.md |
| ghgp-product-standard-2011 | complete | ok | archive only | ghgp/ghgp-product-standard-2011.md |
| ghgp-project-accounting-2005 | complete | never-verified | none | ghgp/ghgp-project-accounting-2005.md |
| ghgp-s3-p1-2026 | complete | ok | archive only | ghgp/ghgp-s3-p1-2026.md |
| ghgp-s3-twg-2026-10-08 | complete | never-verified | none | ghgp/ghgp-s3-twg-2026-10-08.md |
| ghgp-scope2-guidance-2015 | complete | ok | archive only | ghgp/ghgp-scope2-guidance-2015.md |
| ghgp-scope2-twg-workshop-summary-2026 | complete | never-verified | none | ghgp/ghgp-scope2-twg-workshop-summary-2026.md |
| ghgp-scope2-workshop-outcomes-2026 | complete | never-verified | none | ghgp/ghgp-scope2-workshop-outcomes-2026.md |
| ghgp-scope3-calculation-guidance-2013 | complete | ok | archive only | ghgp/ghgp-scope3-calculation-guidance-2013.md |
| ghgp-scope3-standard-2011 | complete | ok | archive only | ghgp/ghgp-scope3-standard-2011.md |
| google-pixel-11-per-2026 | complete | never-verified | none | google/google-pixel-11-per-2026.md |
| gri-1-foundation-2021 | complete | never-verified | none | gri/gri-1-foundation-2021.md |
| gri-103-energy-2025 | complete | never-verified | none | gri/gri-103-energy-2025.md |
| gri-2-general-disclosures-2021 | complete | never-verified | none | gri/gri-2-general-disclosures-2021.md |
| gri-3-material-topics-2021 | complete | never-verified | none | gri/gri-3-material-topics-2021.md |
| gri-302-energy-2016 | complete | never-verified | none | gri/gri-302-energy-2016.md |
| gri-303-water-effluents-2018 | complete | never-verified | none | gri/gri-303-water-effluents-2018.md |
| gri-305-emissions-2016 | complete | never-verified | none | gri/gri-305-emissions-2016.md |
| gri-306-waste-2020 | complete | never-verified | none | gri/gri-306-waste-2020.md |
| gri-308-supplier-environmental-assessment-2016 | complete | never-verified | none | gri/gri-308-supplier-environmental-assessment-2016.md |
| gri-climate-change-2025 | complete | never-verified | none | gri/gri-climate-change-2025.md |
| gsma-achieving-climate-targets-2023 | complete | never-verified | none | gsma/gsma-achieving-climate-targets-2023.md |
| gsma-circ | complete | ok | archive only | gsma/gsma-circ.md |
| gsma-climate-transition-planning-guidance-2025 | complete | never-verified | none | gsma/gsma-climate-transition-planning-guidance-2025.md |
| gsma-esg-metrics-2024 | complete | ok | archive only | gsma/gsma-esg-metrics-2024.md |
| gsma-mnz-2024 | complete | ok | archive only | gsma/gsma-mnz-2024.md |
| gsma-mnz-2025 | complete | ok | value | gsma/gsma-mnz-2025.md |
| gsma-mnz-2026 | complete | ok | value | gsma/gsma-mnz-2026.md |
| gsma-mobile-economy-2026 | complete | never-verified | none | gsma/gsma-mobile-economy-2026.md |
| gsma-mobile-economy-europe-2026 | complete | never-verified | none | gsma/gsma-mobile-economy-europe-2026.md |
| gsma-scope3-guidance-2023 | complete | never-verified | none | gsma/gsma-scope3-guidance-2023.md |
| gsma-setting-climate-targets-2023 | complete | never-verified | none | gsma/gsma-setting-climate-targets-2023.md |
| gsma-water-impacts-telecom-2026 | complete | never-verified | none | gsma/gsma-water-impacts-telecom-2026.md |
| gsmai-5g-energy-2020 | metadata-only | ok-page | page | gsma/gsmai-5g-energy-2020.md |
| gsmai-going-green-2e-2023 | complete | ok-page | page | gsma/gsmai-going-green-2e-2023.md |
| gsmai-going-green-4e-2025 | metadata-only | ok-page | page | gsma/gsmai-going-green-4e-2025.md |
| gsmai-true-north-2024 | complete | ok | archive only | gsma/gsmai-true-north-2024.md |
| helios-towers-annual-report-2025 | complete | never-verified | none | helios/helios-towers-annual-report-2025.md |
| helios-towers-sustainable-business-addendum-2025 | complete | never-verified | none | helios/helios-towers-sustainable-business-addendum-2025.md |
| hp-probook-4-g1i-16-pcf-2026 | complete | never-verified | none | hp/hp-probook-4-g1i-16-pcf-2026.md |
| hp-sustainability-progress-report-2025 | complete | never-verified | none | hp/hp-sustainability-progress-report-2025.md |
| hpe-aruba-networking-pcf-2026 | complete | never-verified | none | hpe/hpe-aruba-networking-pcf-2026.md |
| huawei-p40-pro-plus-environmental-information-2020 | complete | never-verified | none | huawei/huawei-p40-pro-plus-environmental-information-2020.md |
| huawei-sustainability-addendum-2025 | complete | never-verified | none | huawei/huawei-sustainability-addendum-2025.md |
| ibm-impact-data-summary-2024 | complete | never-verified | none | ibm/ibm-impact-data-summary-2024.md |
| ibm-z16-multiframe-pcf-2023 | complete | never-verified | none | ibm/ibm-z16-multiframe-pcf-2023.md |
| iea-2025 | metadata-only | unreachable | none | iea/iea-2025.md |
| iea-critical-minerals-outlook-2026 | complete | never-verified | none | iea/iea-critical-minerals-outlook-2026.md |
| iea-electricity-2026 | complete | never-verified | none | iea/iea-electricity-2026.md |
| iea-energy-ai | complete | ok | value | iea/iea-energy-ai.md |
| iea-energy-efficiency-2025 | complete | never-verified | none | iea/iea-energy-efficiency-2025.md |
| iea-energy-efficiency-2026 | complete | never-verified | none | iea/iea-energy-efficiency-2026.md |
| iea-key-ai-2026 | complete | ok-external | hash+bytes | iea/iea-key-ai-2026.md |
| iea-weo-2025 | complete | never-verified | none | iea/iea-weo-2025.md |
| iea-weo-2026 | complete | never-verified | none | iea/iea-weo-2026.md |
| iea-world-energy-investment-2026 | complete | never-verified | none | iea/iea-world-energy-investment-2026.md |
| ifrs-s1-general-requirements-2023 | complete | never-verified | none | eu/ifrs-s1-general-requirements-2023.md |
| ifrs-s2 | complete | ok | archive only | eu/ifrs-s2.md |
| ifrs-s2-ibg-telecom-2023 | complete | never-verified | none | eu/ifrs-s2-ibg-telecom-2023.md |
| ifrs-transition-guidance | complete | ok | archive only | eu/ifrs-transition-guidance.md |
| ihs-towers-sustainability-report-2025 | complete | ok-external | hash+bytes | ihs/ihs-towers-sustainability-report-2025.md |
| intel-corporate-responsibility-report-2025-26 | complete | never-verified | none | intel/intel-corporate-responsibility-report-2025-26.md |
| ipcc-ar5-wg1-ch8-2013 | complete | never-verified | none | ipcc/ipcc-ar5-wg1-ch8-2013.md |
| ipcc-ar6-synthesis-report-2023 | complete | never-verified | none | ipcc/ipcc-ar6-synthesis-report-2023.md |
| ipcc-ar6-wg1-ch7-2021 | complete | never-verified | none | ipcc/ipcc-ar6-wg1-ch7-2021.md |
| ipcc-ar6-wg3-spm-2022 | complete | never-verified | none | ipcc/ipcc-ar6-wg3-spm-2022.md |
| ipcc-ar6-wg3-technical-summary-2022 | complete | never-verified | none | ipcc/ipcc-ar6-wg3-technical-summary-2022.md |
| ipcc-sr15-spm-2018 | complete | never-verified | none | ipcc/ipcc-sr15-spm-2018.md |
| iron-mountain-sustainability-report-2025 | complete | never-verified | none | ironmountain/iron-mountain-sustainability-report-2025.md |
| iso-30134-2 | metadata-only | no-file | none | iso/iso-30134-2.md |
| iso-iwa-42-net-zero-guidelines-2022 | complete | never-verified | none | iso/iso-iwa-42-net-zero-guidelines-2022.md |
| itu-e-2025 | complete | ok | archive only | itu/itu-e-2025.md |
| itu-facts-and-figures-2025 | complete | never-verified | none | itu/itu-facts-and-figures-2025.md |
| itu-facts-and-figures-2026 | complete | never-verified | none | itu/itu-facts-and-figures-2026.md |
| itu-global-e-waste-monitor-2024 | complete | never-verified | none | itu/itu-global-e-waste-monitor-2024.md |
| itu-l1024 | complete | ok | archive only | itu/itu-l1024.md |
| itu-l1037 | complete | ok | archive only | itu/itu-l1037.md |
| itu-l1390 | complete | ok | archive only | itu/itu-l1390.md |
| itu-l1400-2023 | complete | never-verified | none | itu/itu-l1400-2023.md |
| itu-l1410 | complete | ok | archive only | itu/itu-l1410.md |
| itu-l1420-2012 | complete | ok | archive only | itu/itu-l1420-2012.md |
| itu-l1450 | complete | ok | archive only | itu/itu-l1450.md |
| itu-l1450-2025 | complete | ok | archive only | itu/itu-l1450-2025.md |
| itu-l1470-2020 | complete | ok | archive only | itu/itu-l1470-2020.md |
| itu-l1471-2023 | complete | never-verified | none | itu/itu-l1471-2023.md |
| itu-l1480 | complete | ok | archive only | itu/itu-l1480.md |
| itu-sup57-2023 | complete | ok | archive only | itu/itu-sup57-2023.md |
| itu-sup64 | complete | ok | archive only | itu/itu-sup64.md |
| itu-wba-greening-digital-companies-2026 | complete | never-verified | none | itu/itu-wba-greening-digital-companies-2026.md |
| jrc-2020 | complete | ok | archive only | jrc/jrc-2020.md |
| kddi-2025 | complete | ok | value | kddi/kddi-2025.md |
| kddi-tcfd-2026 | incomplete | never-verified | none | kddi/kddi-tcfd-2026.md |
| kpn-climate-transition-plan-2025 | complete | never-verified | none | kpn/kpn-climate-transition-plan-2025.md |
| kpn-integrated-annual-report-2025 | complete | never-verified | none | kpn/kpn-integrated-annual-report-2025.md |
| lenovo-esg-report-2025-26 | complete | never-verified | none | lenovo/lenovo-esg-report-2025-26.md |
| lenovo-thinkpad-e14-gen4-pcf-2022 | complete | never-verified | none | lenovo/lenovo-thinkpad-e14-gen4-pcf-2022.md |
| lenovo-thinksystem-sr665-v3-pcf-2022 | complete | never-verified | none | lenovo/lenovo-thinksystem-sr665-v3-pcf-2022.md |
| lg-electronics-sustainability-report-2025-2026 | complete | never-verified | none | lg/lg-electronics-sustainability-report-2025-2026.md |
| lovehagen-user-devices-embodied-2023 | metadata-only | unreachable | none | lovehagen/lovehagen-user-devices-embodied-2023.md |
| lunden-european-telecom-operators-2022 | complete | ok | archive only | lunden/lunden-european-telecom-operators-2022.md |
| malmodin-future-carbon-footprint-2013 | complete | never-verified | none | malmodin/malmodin-future-carbon-footprint-2013.md |
| malmodin-ict-em-2010 | complete | never-verified | none | malmodin/malmodin-ict-em-2010.md |
| malmodin-ict-network-operators-2018 | complete | never-verified | none | malmodin/malmodin-ict-network-operators-2018.md |
| malmodin-ict-sector-2020-outcome | metadata-only | unreachable | none | malmodin/malmodin-ict-sector-2020-outcome.md |
| malmodin-ict-solutions-2030-2015 | complete | never-verified | none | malmodin/malmodin-ict-solutions-2030-2015.md |
| malmodin-just-measure-it-2023 | complete | never-verified | none | malmodin/malmodin-just-measure-it-2023.md |
| malmodin-lunden-ict-em-2018 | complete | ok | archive only | malmodin/malmodin-lunden-ict-em-2018.md |
| malmodin-sweden-ict-em-2016 | complete | never-verified | none | malmodin/malmodin-sweden-ict-em-2016.md |
| meta-sustainability-report-2026 | complete | never-verified | none | meta/meta-sustainability-report-2026.md |
| microsoft-environmental-sustainability-report-2026 | complete | never-verified | none | microsoft/microsoft-environmental-sustainability-report-2026.md |
| microsoft-surface-laptop-business-15-8th-ecoprofile-2026 | complete | never-verified | none | microsoft/microsoft-surface-laptop-business-15-8th-ecoprofile-2026.md |
| mtn-fy25-climate-report | complete | never-verified | none | mtn/mtn-fy25-climate-report.md |
| mtn-fy25-sustainability-report | complete | never-verified | none | mtn/mtn-fy25-sustainability-report.md |
| mytton-network-energy-power-model-2024 | complete | unreachable | none | mytton/mytton-network-energy-power-model-2024.md |
| ngmn-energy-management-flexibility-2025 | complete | never-verified | none | ngmn/ngmn-energy-management-flexibility-2025.md |
| ngmn-esr | complete | ok | archive only | ngmn/ngmn-esr.md |
| ngmn-metering-ran-transport-2025 | complete | never-verified | none | ngmn/ngmn-metering-ran-transport-2025.md |
| nokia-2025-sustainability-statement | complete | never-verified | none | nokia/nokia-2025-sustainability-statement.md |
| nokia-epd-no-public-declaration | metadata-only | no-file | none | nokia/nokia-epd-no-public-declaration.md |
| nothing-phone-3-sustainability-report-2025 | complete | never-verified | none | nothing/nothing-phone-3-sustainability-report-2025.md |
| ntt-global-data-centers-sustainability-report-2026 | complete | never-verified | none | nttdata/ntt-global-data-centers-sustainability-report-2026.md |
| nvidia-hgx-b200-pcf-2025 | complete | never-verified | none | nvidia/nvidia-hgx-b200-pcf-2025.md |
| oecd-digital-economy-society-outlook-2026 | complete | never-verified | none | oecd/oecd-digital-economy-society-outlook-2026.md |
| oecd-networks | complete | ok | archive only | oecd/oecd-networks.md |
| oracle-environmental-social-impact-datasheet-fy26 | complete | never-verified | none | oracle/oracle-environmental-social-impact-datasheet-fy26.md |
| orange-cdp-climate-response-2026 | metadata-only | no-file | none | orange/orange-cdp-climate-response-2026.md |
| orange-climate-transition-plan-2025 | complete | ok | archive only | orange/orange-climate-transition-plan-2025.md |
| orange-urd-2025 | complete | ok | ocr | orange/orange-urd-2025.md |
| pasek-world-wide-web-carbon-2023 | complete | never-verified | none | pasek/pasek-world-wide-web-carbon-2023.md |
| pcaf-2025 | complete | ok | archive only | pcaf/pcaf-2025.md |
| pcaf-part-b-facilitated-emissions-2023 | complete | never-verified | none | pcaf/pcaf-part-b-facilitated-emissions-2023.md |
| phoenix-tower-sustainability-report-2025 | complete | never-verified | none | phoenix/phoenix-tower-sustainability-report-2025.md |
| proximus-integrated-annual-report-2025 | complete | never-verified | none | proximus/proximus-integrated-annual-report-2025.md |
| proximus-societal-impact-report-2025 | complete | never-verified | none | proximus/proximus-societal-impact-report-2025.md |
| qts-sustainability-report-2025 | complete | never-verified | none | qts/qts-sustainability-report-2025.md |
| qualcomm-corporate-responsibility-report-2025 | complete | never-verified | none | qualcomm/qualcomm-corporate-responsibility-report-2025.md |
| radonjic-tompa-telecom-scope3-2018 | metadata-only | unreachable | none | radonjic/radonjic-tompa-telecom-scope3-2018.md |
| re100-technical-criteria-2025 | complete | never-verified | none | re100/re100-technical-criteria-2025.md |
| rittal-vx25-basic-enclosure-pcf-2025 | complete | never-verified | none | rittal/rittal-vx25-basic-enclosure-pcf-2025.md |
| samsung-electronics-sustainability-report-2026 | complete | never-verified | none | samsung/samsung-electronics-sustainability-report-2026.md |
| samsung-galaxy-s26-environmental-report-2026 | complete | never-verified | none | samsung/samsung-galaxy-s26-environmental-report-2026.md |
| sba-sustainability-report-2025 | complete | ok | archive only | sba/sba-sustainability-report-2025.md |
| sbti-actions-market-instruments-v2-2026 | complete | never-verified | none | sbti/sbti-actions-market-instruments-v2-2026.md |
| sbti-cnz-v2-clar-2026 | incomplete | ok | archive only | sbti/sbti-cnz-v2-clar-2026.md |
| sbti-cnzs-2026 | complete | ok | archive only | sbti/sbti-cnzs-2026.md |
| sbti-cnzs-criteria-2026 | complete | ok | archive only | sbti/sbti-cnzs-criteria-2026.md |
| sbti-cnzs-v2-2026 | complete | ok | archive only | sbti/sbti-cnzs-v2-2026.md |
| sbti-cnzs-v2-main-changes-2026 | complete | never-verified | none | sbti/sbti-cnzs-v2-main-changes-2026.md |
| sbti-cnzs-v2-transition-guide-2026 | complete | never-verified | none | sbti/sbti-cnzs-v2-transition-guide-2026.md |
| sbti-corporate-submission-manual-2025 | complete | never-verified | none | sbti/sbti-corporate-submission-manual-2025.md |
| sbti-financial-institutions-net-zero-standard-2025 | complete | never-verified | none | sbti/sbti-financial-institutions-net-zero-standard-2025.md |
| sbti-ict-2020 | complete | ok | archive only | sbti/sbti-ict-2020.md |
| sbti-near-term-criteria-2026 | complete | ok | archive only | sbti/sbti-near-term-criteria-2026.md |
| sbti-sop-target-validation-2026 | complete | never-verified | none | sbti/sbti-sop-target-validation-2026.md |
| sbti-supplier-engagement-guidance-2025 | complete | never-verified | none | sbti/sbti-supplier-engagement-guidance-2025.md |
| sbti-understanding-scope-2-v2-2026 | complete | never-verified | none | sbti/sbti-understanding-scope-2-v2-2026.md |
| schneider-electric-sustainability-report-2025 | complete | never-verified | none | schneider/schneider-electric-sustainability-report-2025.md |
| seagate-exos-24tb-sustainability-report-2026 | complete | never-verified | none | seagate/seagate-exos-24tb-sustainability-report-2026.md |
| siemens-sustainability-statement-2026 | complete | never-verified | none | siemens/siemens-sustainability-statement-2026.md |
| skt-climate-report-2025-2026 | complete | never-verified | none | skt/skt-climate-report-2025-2026.md |
| skt-sustainability-report-2025 | complete | never-verified | none | skt/skt-sustainability-report-2025.md |
| supermicro-bigtwin-sys-621bt-dnc8r-pcf-2026 | complete | never-verified | none | supermicro/supermicro-bigtwin-sys-621bt-dnc8r-pcf-2026.md |
| swisscom-annual-report-2025 | complete | never-verified | none | swisscom/swisscom-annual-report-2025.md |
| synology-rackstation-rs3626xs-cfr-2026 | complete | never-verified | none | synology/synology-rackstation-rs3626xs-cfr-2026.md |
| tds-esg-report-2023 | complete | never-verified | none | tds/tds-esg-report-2023.md |
| tele2-2025 | complete | ok | value | tele2/tele2-2025.md |
| tele2-tcfd-2023 | complete | never-verified | none | tele2/tele2-tcfd-2023.md |
| telefonica-aenor-2025 | complete | ok-external | hash+bytes | telefonica/telefonica-aenor-2025.md |
| telefonica-ar-2023 | complete | ok | value | telefonica/telefonica-ar-2023.md |
| telefonica-ar-2024 | complete | ok | archive only | telefonica/telefonica-ar-2024.md |
| telefonica-ar-2025 | complete | ok | value | telefonica/telefonica-ar-2025.md |
| telefonica-cdp-climate-response-2026 | complete | ok | value | telefonica/telefonica-cdp-climate-response-2026.md |
| telefonica-climate-action-plan-2026 | complete | ok | archive only | telefonica/telefonica-climate-action-plan-2026.md |
| telekom-cdp-climate-response-2025 | complete | ok | value | telekom/telekom-cdp-climate-response-2025.md |
| telekom-climate-transition-plan-2025 | complete | ok | value | telekom/telekom-climate-transition-plan-2025.md |
| telenor-2025 | complete | ok | value | telenor/telenor-2025.md |
| telenor-cdp-2020 | complete | never-verified | none | telenor/telenor-cdp-2020.md |
| telenor-climate-transition-plan-2026 | complete | never-verified | none | telenor/telenor-climate-transition-plan-2026.md |
| telia-ar-2025 | complete | ok | value | telia/telia-ar-2025.md |
| telia-climate-transition-plan-2026 | complete | never-verified | none | telia/telia-climate-transition-plan-2026.md |
| telstra-bigger-picture-report-2026 | complete | never-verified | none | telstra/telstra-bigger-picture-report-2026.md |
| telstra-cdp-response-2025 | complete | never-verified | none | telstra/telstra-cdp-response-2025.md |
| tim-ar-2024 | complete | ok | value | tim/tim-ar-2024.md |
| tim-ar-2025 | complete | ok | value | tim/tim-ar-2025.md |
| tim-brasil-cdp-climate-response-2026 | complete | ok | archive only | tim/tim-brasil-cdp-climate-response-2026.md |
| tim-climate-transition-plan-2026 | complete | ok | archive only | tim/tim-climate-transition-plan-2026.md |
| tim-sr-2023 | complete | ok | value | tim/tim-sr-2023.md |
| tmobile-2025 | complete | ok-external | hash+bytes | tmobile/tmobile-2025.md |
| tmobile-cdp-2025 | complete | never-verified | none | tmobile/tmobile-cdp-2025.md |
| tmobile-crr-2025 | complete | ok-external | hash+bytes | tmobile/tmobile-crr-2025.md |
| tpt-asset-managers-2024 | complete | never-verified | none | tpt/tpt-asset-managers-2024.md |
| tpt-asset-owners-2024 | complete | never-verified | none | tpt/tpt-asset-owners-2024.md |
| tpt-banks-2024 | complete | never-verified | none | tpt/tpt-banks-2024.md |
| tpt-disclosure-framework-2023 | complete | ok | archive only | tpt/tpt-disclosure-framework-2023.md |
| tpt-esrs-comparison-2023 | complete | never-verified | none | tpt/tpt-esrs-comparison-2023.md |
| tpt-eupg-2024 | complete | never-verified | none | tpt/tpt-eupg-2024.md |
| tpt-explore-disclosure-recommendations-2024 | complete | never-verified | none | tpt/tpt-explore-disclosure-recommendations-2024.md |
| tpt-ifrs-s2-technical-mapping-2023 | complete | never-verified | none | tpt/tpt-ifrs-s2-technical-mapping-2023.md |
| tpt-metals-mining-2024 | complete | never-verified | none | tpt/tpt-metals-mining-2024.md |
| tpt-oil-gas-2024 | complete | never-verified | none | tpt/tpt-oil-gas-2024.md |
| tpt-sector-summary-2024 | complete | never-verified | none | tpt/tpt-sector-summary-2024.md |
| tpt-transition-planning-cycle-2024 | complete | never-verified | none | tpt/tpt-transition-planning-cycle-2024.md |
| tsmc-form-20-f-2025 | incomplete | never-verified | none | tsmc/tsmc-form-20-f-2025.md |
| tuv-rheinland-cellnex-2025 | complete | never-verified | none | tuvrheinland/tuv-rheinland-cellnex-2025.md |
| unctad-der-2024 | complete | ok | archive only | unctad/unctad-der-2024.md |
| unfccc-kyoto-protocol-1998 | complete | never-verified | none | unfccc/unfccc-kyoto-protocol-1998.md |
| unfccc-paris-agreement-2015 | complete | never-verified | none | unfccc/unfccc-paris-agreement-2015.md |
| vantage-data-centers-sustainability-report-2024-2025 | complete | never-verified | none | vantage/vantage-data-centers-sustainability-report-2024-2025.md |
| vantage-towers-sustainability-report-fy25 | complete | ok | archive only | vantage/vantage-towers-sustainability-report-fy25.md |
| verizon-2024 | complete | ok | value | verizon/verizon-2024.md |
| verizon-2025 | complete | ok | value | verizon/verizon-2025.md |
| verizon-emissions | metadata-only | ok-page | page | verizon/verizon-emissions.md |
| verizon-tcfd-2025 | complete | never-verified | none | verizon/verizon-tcfd-2025.md |
| vertiv-responsible-business-report-2025 | complete | never-verified | none | vertiv/vertiv-responsible-business-report-2025.md |
| vodafone-ar-2025 | complete | ok | archive only | vodafone/vodafone-ar-2025.md |
| vodafone-cdp-climate-response-2025 | complete | ok | value | vodafone/vodafone-cdp-climate-response-2025.md |
| vodafone-climate-transition-plan-2025-2027 | complete | ok | archive only | vodafone/vodafone-climate-transition-plan-2025-2027.md |
| vodafone-esg-2025 | complete | ok | archive only | vodafone/vodafone-esg-2025.md |
| western-digital-ultrastar-dc-hc555-pcf-2026 | complete | never-verified | none | westerndigital/western-digital-ultrastar-dc-hc555-pcf-2026.md |
| world-bank-carbon-pricing-2026 | complete | never-verified | none | worldbank/world-bank-carbon-pricing-2026.md |
| world-bank-greentel | complete | ok | archive only | worldbank/world-bank-greentel.md |
| xiaomi-15-series-per-2025 | complete | never-verified | none | xiaomi/xiaomi-15-series-per-2025.md |
| xiaomi-annual-report-2025 | complete | never-verified | none | xiaomi/xiaomi-annual-report-2025.md |
| zte-sustainability-report-2025 | complete | never-verified | none | zte/zte-sustainability-report-2025.md |
| zte-tim-hub-zxhn-h2740-epd-2025 | complete | never-verified | none | zte/zte-tim-hub-zxhn-h2740-epd-2025.md |

*Note: a duplicate key appears as one row in the table; the full paths are listed here.*

*Verdicts from the report `docs/reports/verify-sources.md` of 2026-12-12, where the key appears; otherwise from `verification-state.json` (2026-12-12). The `evidence` column says what each verdict rests on: `hash+bytes` is a file comparison, `value` is the reading of the number near the anchor (`tools/verify_values.py`), `ocr` is an OCR reading, `archive only` marks 66 of the 96 `ok` cards that hold an intact file but feed no published number, `page` is a web page that answered, `none` is no evidence at all.*

## Cards the corpus never names (258, computed on 2026-12-19)

A card is a retirement candidate when nothing in the corpus rests on it: no `key_sources` list names its key, no citation quotes it, the bibliography has no entry for it, and no numbers ledger row uses it as its card.

Removal is the owner's decision; this tool only computes the list.

- **aib/aib-european-residual-mixes-2025.md** — file held
- **airtel/airtel-brsr-fy2025-26.md** — file held
- **alphabet/alphabet-environmental-report-2026.md** — file held
- **amazon/amazon-sustainability-report-2025.md** — file held
- **apple/apple-environmental-progress-report-2026.md** — file held
- **apple/apple-iphone-17-per-2025.md** — file held
- **asus/asus-zenbook-s16-ux5606s-pcf-2025.md** — file held
- **att/att-tcfd-2026.md** — file held
- **belkhir/belkhir-elmeligi-ict-footprint-2018.md** — no file
- **bergmark/bergmark-ict-effects-methodology-part2-2020.md** — file held
- **bt/bt-climate-transition-plan-2025.md** — file held
- **cdp/cdp-accounting-scope-2-emissions-2026.md** — file held
- **cdp/cdp-conversion-fuel-data-mwh-2026.md** — file held
- **cdp/cdp-full-corporate-questionnaire-2026.md** — file held
- **cdp/cdp-full-corporate-scoring-methodology-2025.md** — file held
- **cdp/cdp-instruments-retirement-cancellation-2026.md** — file held
- **cdp/cdp-renewable-electricity-procurement-insight-2023.md** — file held
- **cdp/cdp-restatements-2026.md** — file held
- **cdp/cdp-science-based-targets-2026.md** — file held
- **cdp/cdp-scope3-categories-by-sector-2026.md** — file held
- **cdp/cdp-special-conditions-scope-1-emissions-2026.md** — file held
- **cdp/cdp-supplier-engagement-assessment-methodology-2026.md** — file held
- **cdp/cdp-supply-chain-scope3-guidance-2023.md** — file held
- **cdp/cdp-transition-plans-2026.md** — file held
- **cdp/cdp-verification-faq-2026.md** — file held
- **cdp/cdp-water-accounting-2026.md** — file held
- **cdp/cdp-water-security-essential-criteria-2026.md** — file held
- **cellnex/cellnex-cdp-2025.md** — file held
- **cellnex/cellnex-climate-transition-plan-2026.md** — file held
- **chunghwa/chunghwa-tcfd-2026.md** — file held
- **cisco/cisco-8011-lca-2023.md** — file held
- **cisco/cisco-8201-sys-lca-2024.md** — file held
- **cisco/cisco-c8300-1n1s-6t-lca-2024.md** — file held
- **cisco/cisco-c9300-48p-lca-2024.md** — file held
- **cisco/cisco-c9500-48y4c-lca-2024.md** — file held
- **cisco/cisco-cw9166i-lca-2025.md** — file held
- **cisco/cisco-cw9171i-lca-2026.md** — file held
- **cisco/cisco-cw9178i-lca-2026.md** — file held
- **cisco/cisco-fy25-purpose-report.md** — file held
- **cisco/cisco-ie-3105-8t2c-e-lca-2026.md** — file held
- **cisco/cisco-ie-3505-8p3s-e-lca-2026.md** — file held
- **cisco/cisco-ie-9310-16p8s4xe-lca-2026.md** — file held
- **cisco/cisco-ir1101-k9-lca-2024.md** — file held
- **cisco/cisco-iw9167e-lca-2026.md** — file held
- **cisco/cisco-mds-9148v-pcf-2025.md** — file held
- **cisco/cisco-mx67-lca-2025.md** — file held
- **cisco/cisco-n9324c-se1u-lca-2025.md** — file held
- **ckh/ckh-cdp-2022.md** — file held
- **ckh/ckh-sr-2025.md** — file held
- **ckh/ckh-tcfd-2022.md** — file held
- **commscope/commscope-equipment-racks-epd-2026.md** — file held
- **commscope/commscope-hca-emea-epd-2026.md** — file held
- **commscope/commscope-propel-modules-epd-2026.md** — file held
- **commscope/commscope-tenio-closure-epd-2026.md** — file held
- **coresite/coresite-sustainability-report-2021.md** — file held
- **coroama/coroama-ict-effects-methodology-part1-2020.md** — file held
- **crowncastle/crown-castle-environmental-data-tables-2025.md** — file held
- **crowncastle/crown-castle-sustainability-report-2025.md** — file held
- **crowncastle/crown-castle-tcfd-index-2025.md** — file held
- **cyrusone/cyrusone-sustainability-report-2026.md** — file held
- **dell/dell-fy26-impact-by-the-numbers.md** — file held
- **digitalrealty/digital-realty-impact-report-2025.md** — file held
- **digitalbridge/digitalbridge-esg-report-2023.md** — file held
- **docomo/docomo-sustainability-report-2025.md** — file held
- **ecoinvent/ecoinvent-3-data-quality-guideline-2013.md** — file held
- **edotco/edotco-sustainability-report-2025.md** — file held
- **edquist/edquist-mobile-broadband-co2-2024.md** — file held
- **epa/epa-direct-emissions-fugitive-2023.md** — file held
- **epa/epa-direct-emissions-mobile-combustion-2023.md** — file held
- **epa/epa-direct-emissions-stationary-combustion-2023.md** — file held
- **epa/epa-egrid2023-summary-tables.md** — file held
- **epa/epa-egrid2023-technical-guide.md** — file held
- **epa/epa-ghg-emission-factors-hub-2025.md** — file held
- **epa/epa-indirect-emissions-purchased-electricity-2023.md** — file held
- **equinix/equinix-cdp-2026.md** — file held
- **equinix/equinix-climate-risk-2025.md** — file held
- **ercan/ercan-smartphone-lca-2016.md** — file held
- **ericsson/ericsson-no-public-product-pcf.md** — no file
- **eu/eu-accounting-directive-2013-34.md** — file held
- **eu/eu-audit-directive-2006-43.md** — file held
- **eu/eu-ets-directive-2003-87-consolidated-2024.md** — file held
- **eu/eu-taxonomy-regulation-2020-852.md** — file held
- **eu/eu-transparency-directive-2004-109.md** — file held
- **eurostat/eurostat-nace-rev2-2008.md** — file held
- **everpure/everpure-flashblade-family-pcf-2026.md** — file held
- **exiobase/exiobase-3-2018.md** — file held
- **fairphone/fairphone-gen6-lca-2026.md** — file held
- **fibercop/fibercop-sustainability-statement-2025.md** — file held
- **flexential/flexential-esg-report-fy2025.md** — file held
- **fortinet/fortinet-fortigate-50g-40f-epd-2025.md** — file held
- **framework/framework-laptop-2022-lca-2023.md** — file held
- **freitag/freitag-ict-climate-critique-2021.md** — file held
- **frontier/frontier-sustainability-report-2023.md** — file held
- **furberg/furberg-ict-guidelines-2026.md** — file held
- **gesi/gesi-digital-infrastructure-ai-2024.md** — file held
- **ghgp/ghgp-mitigation-goal-2014.md** — file held
- **ghgp/ghgp-policy-action-2014.md** — file held
- **ghgp/ghgp-project-accounting-2005.md** — file held
- **ghgp/ghgp-s3-twg-2026-10-08.md** — file held
- **ghgp/ghgp-scope2-twg-workshop-summary-2026.md** — file held
- **ghgp/ghgp-scope2-workshop-outcomes-2026.md** — file held
- **google/google-pixel-11-per-2026.md** — file held
- **gri/gri-1-foundation-2021.md** — file held
- **gri/gri-103-energy-2025.md** — file held
- **gri/gri-2-general-disclosures-2021.md** — file held
- **gri/gri-3-material-topics-2021.md** — file held
- **gri/gri-302-energy-2016.md** — file held
- **gri/gri-303-water-effluents-2018.md** — file held
- **gri/gri-305-emissions-2016.md** — file held
- **gri/gri-306-waste-2020.md** — file held
- **gri/gri-308-supplier-environmental-assessment-2016.md** — file held
- **gri/gri-climate-change-2025.md** — file held
- **gsma/gsma-achieving-climate-targets-2023.md** — file held
- **gsma/gsma-climate-transition-planning-guidance-2025.md** — file held
- **gsma/gsma-esg-metrics-2024.md** — file held
- **gsma/gsma-mobile-economy-2026.md** — file held
- **gsma/gsma-mobile-economy-europe-2026.md** — file held
- **gsma/gsma-scope3-guidance-2023.md** — file held
- **gsma/gsma-setting-climate-targets-2023.md** — file held
- **gsma/gsma-water-impacts-telecom-2026.md** — file held
- **gsma/gsmai-5g-energy-2020.md** — no file
- **gsma/gsmai-true-north-2024.md** — file held
- **helios/helios-towers-annual-report-2025.md** — file held
- **helios/helios-towers-sustainable-business-addendum-2025.md** — file held
- **hp/hp-probook-4-g1i-16-pcf-2026.md** — file held
- **hp/hp-sustainability-progress-report-2025.md** — file held
- **hpe/hpe-aruba-networking-pcf-2026.md** — file held
- **huawei/huawei-p40-pro-plus-environmental-information-2020.md** — file held
- **huawei/huawei-sustainability-addendum-2025.md** — file held
- **ibm/ibm-impact-data-summary-2024.md** — file held
- **ibm/ibm-z16-multiframe-pcf-2023.md** — file held
- **iea/iea-critical-minerals-outlook-2026.md** — file held
- **iea/iea-electricity-2026.md** — file held
- **iea/iea-energy-efficiency-2025.md** — file held
- **iea/iea-energy-efficiency-2026.md** — file held
- **iea/iea-weo-2025.md** — file held
- **iea/iea-weo-2026.md** — file held
- **iea/iea-world-energy-investment-2026.md** — file held
- **eu/ifrs-s1-general-requirements-2023.md** — file held
- **eu/ifrs-s2-ibg-telecom-2023.md** — file held
- **eu/ifrs-transition-guidance.md** — file held
- **intel/intel-corporate-responsibility-report-2025-26.md** — file held
- **ipcc/ipcc-ar5-wg1-ch8-2013.md** — file held
- **ipcc/ipcc-ar6-synthesis-report-2023.md** — file held
- **ipcc/ipcc-ar6-wg1-ch7-2021.md** — file held
- **ipcc/ipcc-ar6-wg3-spm-2022.md** — file held
- **ipcc/ipcc-ar6-wg3-technical-summary-2022.md** — file held
- **ipcc/ipcc-sr15-spm-2018.md** — file held
- **ironmountain/iron-mountain-sustainability-report-2025.md** — file held
- **iso/iso-iwa-42-net-zero-guidelines-2022.md** — file held
- **itu/itu-facts-and-figures-2025.md** — file held
- **itu/itu-facts-and-figures-2026.md** — file held
- **itu/itu-global-e-waste-monitor-2024.md** — file held
- **itu/itu-l1400-2023.md** — file held
- **itu/itu-l1450-2025.md** — file held
- **itu/itu-l1471-2023.md** — file held
- **itu/itu-wba-greening-digital-companies-2026.md** — file held
- **kddi/kddi-tcfd-2026.md** — file held
- **kpn/kpn-climate-transition-plan-2025.md** — file held
- **kpn/kpn-integrated-annual-report-2025.md** — file held
- **lenovo/lenovo-esg-report-2025-26.md** — file held
- **lenovo/lenovo-thinkpad-e14-gen4-pcf-2022.md** — file held
- **lenovo/lenovo-thinksystem-sr665-v3-pcf-2022.md** — file held
- **lg/lg-electronics-sustainability-report-2025-2026.md** — file held
- **lovehagen/lovehagen-user-devices-embodied-2023.md** — no file
- **lunden/lunden-european-telecom-operators-2022.md** — file held
- **malmodin/malmodin-future-carbon-footprint-2013.md** — file held
- **malmodin/malmodin-ict-em-2010.md** — file held
- **malmodin/malmodin-ict-network-operators-2018.md** — file held
- **malmodin/malmodin-ict-sector-2020-outcome.md** — no file
- **malmodin/malmodin-ict-solutions-2030-2015.md** — file held
- **malmodin/malmodin-just-measure-it-2023.md** — file held
- **malmodin/malmodin-lunden-ict-em-2018.md** — file held
- **malmodin/malmodin-sweden-ict-em-2016.md** — file held
- **meta/meta-sustainability-report-2026.md** — file held
- **microsoft/microsoft-environmental-sustainability-report-2026.md** — file held
- **microsoft/microsoft-surface-laptop-business-15-8th-ecoprofile-2026.md** — file held
- **mtn/mtn-fy25-climate-report.md** — file held
- **mtn/mtn-fy25-sustainability-report.md** — file held
- **mytton/mytton-network-energy-power-model-2024.md** — file held
- **ngmn/ngmn-energy-management-flexibility-2025.md** — file held
- **ngmn/ngmn-metering-ran-transport-2025.md** — file held
- **nokia/nokia-2025-sustainability-statement.md** — file held
- **nokia/nokia-epd-no-public-declaration.md** — no file
- **nothing/nothing-phone-3-sustainability-report-2025.md** — file held
- **nttdata/ntt-global-data-centers-sustainability-report-2026.md** — file held
- **nvidia/nvidia-hgx-b200-pcf-2025.md** — file held
- **oecd/oecd-digital-economy-society-outlook-2026.md** — file held
- **oracle/oracle-environmental-social-impact-datasheet-fy26.md** — file held
- **orange/orange-cdp-climate-response-2026.md** — no file
- **orange/orange-climate-transition-plan-2025.md** — file held
- **pasek/pasek-world-wide-web-carbon-2023.md** — file held
- **pcaf/pcaf-part-b-facilitated-emissions-2023.md** — file held
- **phoenix/phoenix-tower-sustainability-report-2025.md** — file held
- **proximus/proximus-integrated-annual-report-2025.md** — file held
- **proximus/proximus-societal-impact-report-2025.md** — file held
- **qts/qts-sustainability-report-2025.md** — file held
- **qualcomm/qualcomm-corporate-responsibility-report-2025.md** — file held
- **radonjic/radonjic-tompa-telecom-scope3-2018.md** — no file
- **re100/re100-technical-criteria-2025.md** — file held
- **rittal/rittal-vx25-basic-enclosure-pcf-2025.md** — file held
- **samsung/samsung-electronics-sustainability-report-2026.md** — file held
- **samsung/samsung-galaxy-s26-environmental-report-2026.md** — file held
- **sba/sba-sustainability-report-2025.md** — file held
- **sbti/sbti-actions-market-instruments-v2-2026.md** — file held
- **sbti/sbti-cnzs-criteria-2026.md** — file held
- **sbti/sbti-cnzs-v2-transition-guide-2026.md** — file held
- **sbti/sbti-corporate-submission-manual-2025.md** — file held
- **sbti/sbti-financial-institutions-net-zero-standard-2025.md** — file held
- **sbti/sbti-near-term-criteria-2026.md** — file held
- **sbti/sbti-sop-target-validation-2026.md** — file held
- **sbti/sbti-supplier-engagement-guidance-2025.md** — file held
- **sbti/sbti-understanding-scope-2-v2-2026.md** — file held
- **schneider/schneider-electric-sustainability-report-2025.md** — file held
- **seagate/seagate-exos-24tb-sustainability-report-2026.md** — file held
- **siemens/siemens-sustainability-statement-2026.md** — file held
- **skt/skt-climate-report-2025-2026.md** — file held
- **skt/skt-sustainability-report-2025.md** — file held
- **supermicro/supermicro-bigtwin-sys-621bt-dnc8r-pcf-2026.md** — file held
- **swisscom/swisscom-annual-report-2025.md** — file held
- **synology/synology-rackstation-rs3626xs-cfr-2026.md** — file held
- **tds/tds-esg-report-2023.md** — file held
- **tele2/tele2-tcfd-2023.md** — file held
- **telefonica/telefonica-ar-2024.md** — file held
- **telefonica/telefonica-climate-action-plan-2026.md** — file held
- **telenor/telenor-cdp-2020.md** — file held
- **telenor/telenor-climate-transition-plan-2026.md** — file held
- **telia/telia-climate-transition-plan-2026.md** — file held
- **telstra/telstra-bigger-picture-report-2026.md** — file held
- **telstra/telstra-cdp-response-2025.md** — file held
- **tim/tim-brasil-cdp-climate-response-2026.md** — file held
- **tmobile/tmobile-cdp-2025.md** — file held
- **tpt/tpt-asset-managers-2024.md** — file held
- **tpt/tpt-asset-owners-2024.md** — file held
- **tpt/tpt-banks-2024.md** — file held
- **tpt/tpt-esrs-comparison-2023.md** — file held
- **tpt/tpt-eupg-2024.md** — file held
- **tpt/tpt-explore-disclosure-recommendations-2024.md** — file held
- **tpt/tpt-ifrs-s2-technical-mapping-2023.md** — file held
- **tpt/tpt-metals-mining-2024.md** — file held
- **tpt/tpt-oil-gas-2024.md** — file held
- **tpt/tpt-sector-summary-2024.md** — file held
- **tpt/tpt-transition-planning-cycle-2024.md** — file held
- **tsmc/tsmc-form-20-f-2025.md** — file held
- **tuvrheinland/tuv-rheinland-cellnex-2025.md** — file held
- **unfccc/unfccc-kyoto-protocol-1998.md** — file held
- **unfccc/unfccc-paris-agreement-2015.md** — file held
- **vantage/vantage-data-centers-sustainability-report-2024-2025.md** — file held
- **vantage/vantage-towers-sustainability-report-fy25.md** — file held
- **verizon/verizon-tcfd-2025.md** — file held
- **vertiv/vertiv-responsible-business-report-2025.md** — file held
- **vodafone/vodafone-climate-transition-plan-2025-2027.md** — file held
- **westerndigital/western-digital-ultrastar-dc-hc555-pcf-2026.md** — file held
- **worldbank/world-bank-carbon-pricing-2026.md** — file held
- **xiaomi/xiaomi-15-series-per-2025.md** — file held
- **xiaomi/xiaomi-annual-report-2025.md** — file held
- **zte/zte-sustainability-report-2025.md** — file held
- **zte/zte-tim-hub-zxhn-h2740-epd-2025.md** — file held

*Recorded judgement: none. `docs/sources/retirement-decisions.json` was read against these verdicts on 2026-12-12 and holds no entry. The file is kept by the repository owner; an entry there is a judgement, not a computation.*

