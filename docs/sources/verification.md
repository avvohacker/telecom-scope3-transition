# Register of source card verification

*Generato automaticamente da `tools/build_verification.py` il 2026-12-07*

["Legenda colonna 'card' (stato da front-matter):", '  complete         — card completa: ha sha256, bytes e pagine', '  incomplete       — card incompleta: manca almeno uno di sha256/bytes/pages', '  metadata-only    — stato: metadata-only', '  no-url           — card manca campo URL']

["Legenda colonna 'verdict' (dalla stato verifica):", '  ok               — hash + byte size match re-download PDF; pages N/A non degrado', '  mismatch         — hash differisce da PDF scaricato', '  unreachable      — Cloudflare 403 downloader automatizzato; retry con UA browser', '  wrong-endpoint   — landing page HTML; PDF link non scaricabile direttamente', '  blocked-by-cdn   — Cloudflare CDN blocca accesso anche con User-Agent browser', '  never-verified   — card mai verificata (nessun verdetto dallo script, ma hash registrato)']

## Sintesi (2026-12-07)

| Colonna | Conto |  
|-----------|--------|---
| card state | complete | 1 |
| card state | incomplete | 100 |
| card state | metadata-only | 32 |
| card state | no-url | 0 |
| verdict     | ok | 26 |
| verdict     | mismatch | 1 |
| verdict     | unreachable | 17 |
| verdict     | wrong-endpoint | 6 |
| verdict     | blocked-by-cdn | 0 |
| verdict     | never-verified | 83 |
| **Total** | **133** |
## Tabella delle sorgenti verificate

| Chiave | card | verdict | file |
|--------|------|---------|------|
| README | incomplete | never-verified |
| adem-arcep | incomplete | wrong-endpoint |
| american-tower-energy-ghg-data-supplement-2025 | incomplete | wrong-endpoint |
| american-tower-sustainability-report-2025 | incomplete | wrong-endpoint |
| att-2025 | incomplete | wrong-endpoint |
| att-ghg-2025 | incomplete | wrong-endpoint |
| belkhir-elmeligi-ict-footprint-2018 | metadata-only | wrong-endpoint |
| bieser-2024 | metadata-only | unreachable |
| bt-ar-2025 | incomplete | unreachable |
| bt-ar-2026 | incomplete | unreachable |
| bt-cdp-climate-response-2025 | incomplete | unreachable |
| bt-climate-transition-plan-2025 | incomplete | unreachable |
| bt-crp-2025 | incomplete | unreachable |
| bt-esg-2025 | incomplete | unreachable |
| bt-method-2025 | incomplete | unreachable |
| bt-scope3-2025 | incomplete | unreachable |
| cellnex-2024 | incomplete | unreachable |
| cellnex-2025 | incomplete | unreachable |
| cellnex-climate-transition-plan-2026 | incomplete | unreachable |
| cellnex-integrated-annual-report-2024 | incomplete | unreachable |
| cellnex-integrated-annual-report-2025 | incomplete | unreachable |
| cisco-8011-lca-2023 | incomplete | unreachable |
| cisco-8201-sys-lca-2024 | incomplete | unreachable |
| cisco-c8300-1n1s-6t-lca-2024 | incomplete | unreachable |
| cisco-c9300-48p-lca-2024 | incomplete | ok |
| cisco-c9500-48y4c-lca-2024 | incomplete | ok |
| cisco-ir1101-k9-lca-2024 | incomplete | ok |
| cisco-mds-9148v-pcf-2025 | incomplete | ok |
| cisco-n9324c-se1u-lca-2025 | incomplete | ok |
| ckh-ghg | incomplete | ok |
| connect-europe-2026 | incomplete | ok |
| cordella-2021 | metadata-only | ok |
| csrd-2022-2464 | metadata-only | ok |
| csrd-2026-470 | incomplete | ok |
| cycle-index | incomplete | never-verified |
| desnz-2026 | incomplete | ok |
| dt-ar-2024 | incomplete | ok |
| dt-ar-2025 | incomplete | ok |
| dt-cr-2025 | metadata-only | ok |
| ecorating-methodology | incomplete | ok |
| equinix-2025 | incomplete | ok |
| equinix-report-2025 | incomplete | ok |
| ericsson-no-public-product-pcf | metadata-only | ok |
| ericsson-ran | metadata-only | ok |
| esrs-2023-2772 | incomplete | ok |
| esrs-2026-1563 | incomplete | ok |
| esrs-vc-2026-1560 | metadata-only | ok |
| eu-dc-2024 | incomplete | ok |
| freitag-ict-climate-critique-2021 | incomplete | ok |
| ghgp-corp-2004 | incomplete | ok |
| ghgp-cs-p1-2025 | metadata-only | ok |
| ghgp-faq | incomplete | never-verified |
| ghgp-ict-sector-guidance-2017 | incomplete | never-verified |
| ghgp-iso-2026 | incomplete | never-verified |
| ghgp-product-standard-2011 | incomplete | never-verified |
| ghgp-s3-p1-2026 | incomplete | never-verified |
| ghgp-scope2-guidance-2015 | incomplete | never-verified |
| ghgp-scope3-calculation-guidance-2013 | incomplete | never-verified |
| ghgp-scope3-standard-2011 | incomplete | never-verified |
| gsma-circ | metadata-only | never-verified |
| gsma-esg-metrics-2024 | incomplete | never-verified |
| gsma-mnz-2024 | incomplete | never-verified |
| gsma-mnz-2025 | incomplete | never-verified |
| gsma-mnz-2026 | incomplete | never-verified |
| gsmai-5g-energy-2020 | metadata-only | never-verified |
| gsmai-going-green-2e-2023 | metadata-only | never-verified |
| gsmai-going-green-4e-2025 | metadata-only | never-verified |
| gsmai-true-north-2024 | incomplete | never-verified |
| iea-2025 | metadata-only | never-verified |
| iea-energy-ai | metadata-only | never-verified |
| iea-key-ai-2026 | metadata-only | never-verified |
| ifrs-s2 | incomplete | never-verified |
| ifrs-transition-guidance | incomplete | never-verified |
| ihs-towers-sustainability-report-2025 | incomplete | never-verified |
| iso-30134-2 | metadata-only | never-verified |
| itu-e-2025 | incomplete | never-verified |
| itu-l1024 | metadata-only | never-verified |
| itu-l1037 | metadata-only | never-verified |
| itu-l1390 | metadata-only | never-verified |
| itu-l1410 | metadata-only | never-verified |
| itu-l1410-2024 | incomplete | never-verified |
| itu-l1420-2012 | incomplete | never-verified |
| itu-l1450 | incomplete | never-verified |
| itu-l1450-2025 | incomplete | never-verified |
| itu-l1470-2020 | incomplete | never-verified |
| itu-l1480 | incomplete | never-verified |
| itu-sup57-2023 | incomplete | never-verified |
| itu-sup64 | metadata-only | never-verified |
| jrc-2020 | incomplete | never-verified |
| lovehagen-user-devices-embodied-2023 | metadata-only | never-verified |
| lunden-european-telecom-operators-2022 | incomplete | never-verified |
| malmodin-ict-sector-2020-outcome | metadata-only | never-verified |
| malmodin-lunden-ict-em-2018 | incomplete | never-verified |
| mytton-network-energy-power-model-2024 | metadata-only | never-verified |
| ngmn-esr | incomplete | never-verified |
| nokia-epd-no-public-declaration | metadata-only | never-verified |
| oecd-networks | incomplete | never-verified |
| orange-cdp-climate-response-2026 | metadata-only | never-verified |
| orange-climate-transition-plan-2025 | incomplete | never-verified |
| orange-urd-2025 | incomplete | never-verified |
| pcaf-2025 | incomplete | never-verified |
| radonjic-tompa-telecom-scope3-2018 | metadata-only | never-verified |
| sba-sustainability-report-2025 | incomplete | never-verified |
| sbti-cnzs-2026 | incomplete | never-verified |
| sbti-cnzs-criteria-2026 | incomplete | never-verified |
| sbti-cnzs-v2-2026 | incomplete | never-verified |
| sbti-ict-2020 | incomplete | never-verified |
| sbti-near-term-criteria-2026 | incomplete | never-verified |
| telefonica-aenor-2025 | metadata-only | never-verified |
| telefonica-ar-2023 | incomplete | never-verified |
| telefonica-ar-2025 | incomplete | never-verified |
| telefonica-cdp-climate-response-2026 | incomplete | never-verified |
| telefonica-climate-action-plan-2026 | incomplete | never-verified |
| telekom-cdp-climate-response-2025 | incomplete | never-verified |
| telekom-climate-transition-plan-2025 | incomplete | never-verified |
| tim-ar-2024 | incomplete | never-verified |
| tim-ar-2025 | incomplete | never-verified |
| tim-brasil-cdp-climate-response-2026 | incomplete | never-verified |
| tim-climate-transition-plan-2026 | incomplete | never-verified |
| tim-sr-2023 | incomplete | never-verified |
| tmobile-2025 | metadata-only | never-verified |
| tmobile-crr-2025 | metadata-only | never-verified |
| tpt-disclosure-framework-2023 | incomplete | never-verified |
| unctad-der-2024 | incomplete | never-verified |
| vantage-towers-sustainability-report-fy25 | incomplete | never-verified |
| verizon-2024 | incomplete | never-verified |
| verizon-2025 | incomplete | never-verified |
| verizon-emissions | metadata-only | never-verified |
| vodafone-ar-2025 | incomplete | never-verified |
| vodafone-cdp-climate-response-2025 | incomplete | never-verified |
| vodafone-climate-transition-plan-2025-2027 | incomplete | never-verified |
| vodafone-esg-2025 | complete | mismatch |
| world-bank-greentel | incomplete | never-verified |


*Nota: le chiavi non citate in `coverage.md` sono state identificate e categorizzate di seguito.*

## Chiavi non citate in `coverage.md`

Le seguenti chiavi sorgente sono presenti in `sources/` ma non compare nell'indice delle chiavi citate in `coverage.md`. Sono state suddivise in due categorie:

**Chiavi di supporto legittimo** (contengono parole chiave note di vendor/organizzazione, usate per dati ma non citate esplicitamente):

- **bt-ar-2025**
- **bt-ar-2026**
- **bt-cdp-climate-response-2025**
- **bt-climate-transition-plan-2025**
- **bt-crp-2025**
- **bt-esg-2025**
- **bt-method-2025**
- **bt-scope3-2025**
- **cellnex-2024**
- **cellnex-2025**
- **cellnex-climate-transition-plan-2026**
- **cellnex-integrated-annual-report-2024**
- **cellnex-integrated-annual-report-2025**
- **ghgp-corp-2004**
- **ghgp-cs-p1-2025**
- **ghgp-faq**
- **ghgp-ict-sector-guidance-2017**
- **ghgp-iso-2026**
- **ghgp-product-standard-2011**
- **ghgp-s3-p1-2026**
- **ghgp-scope2-guidance-2015**
- **ghgp-scope3-calculation-guidance-2013**
- **ghgp-scope3-standard-2011**
- **orange-cdp-climate-response-2026**
- **orange-climate-transition-plan-2025**
- **orange-urd-2025**
- **pcaf-2025**
- **sbti-cnzs-2026**
- **sbti-cnzs-criteria-2026**
- **sbti-cnzs-v2-2026**
- **sbti-ict-2020**
- **sbti-near-term-criteria-2026**
- **telefonica-aenor-2025**
- **telefonica-ar-2023**
- **telefonica-ar-2025**
- **telefonica-cdp-climate-response-2026**
- **telefonica-climate-action-plan-2026**
- **tim-ar-2024**
- **tim-ar-2025**
- **tim-brasil-cdp-climate-response-2026**
- **tim-climate-transition-plan-2026**
- **tim-sr-2023**
- **vodafone-ar-2025**
- **vodafone-cdp-climate-response-2025**
- **vodafone-climate-transition-plan-2025-2027**
- **vodafone-esg-2025**

**Residuali** (nessuna parola chiave vendor riconosciuta; decisione di rimozione affidata al titolare):

- **README**
- **adem-arcep**
- **american-tower-energy-ghg-data-supplement-2025**
- **american-tower-sustainability-report-2025**
- **att-2025**
- **att-ghg-2025**
- **belkhir-elmeligi-ict-footprint-2018**
- **bieser-2024**
- **cisco-8011-lca-2023**
- **cisco-8201-sys-lca-2024**
- **cisco-c8300-1n1s-6t-lca-2024**
- **cisco-c9300-48p-lca-2024**
- **cisco-c9500-48y4c-lca-2024**
- **cisco-ir1101-k9-lca-2024**
- **cisco-mds-9148v-pcf-2025**
- **cisco-n9324c-se1u-lca-2025**
- **ckh-ghg**
- **connect-europe-2026**
- **cordella-2021**
- **csrd-2022-2464**
- **csrd-2026-470**
- **cycle-index**
- **desnz-2026**
- **dt-ar-2024**
- **dt-ar-2025**
- **dt-cr-2025**
- **ecorating-methodology**
- **equinix-2025**
- **equinix-report-2025**
- **ericsson-no-public-product-pcf**
- **ericsson-ran**
- **esrs-2023-2772**
- **esrs-2026-1563**
- **esrs-vc-2026-1560**
- **eu-dc-2024**
- **freitag-ict-climate-critique-2021**
- **gsma-circ**
- **gsma-esg-metrics-2024**
- **gsma-mnz-2024**
- **gsma-mnz-2025**
- **gsma-mnz-2026**
- **gsmai-5g-energy-2020**
- **gsmai-going-green-2e-2023**
- **gsmai-going-green-4e-2025**
- **gsmai-true-north-2024**
- **iea-2025**
- **iea-energy-ai**
- **iea-key-ai-2026**
- **ifrs-s2**
- **ifrs-transition-guidance**
- **ihs-towers-sustainability-report-2025**
- **iso-30134-2**
- **itu-e-2025**
- **itu-l1024**
- **itu-l1037**
- **itu-l1390**
- **itu-l1410**
- **itu-l1410-2024**
- **itu-l1420-2012**
- **itu-l1450**
- **itu-l1450-2025**
- **itu-l1470-2020**
- **itu-l1480**
- **itu-sup57-2023**
- **itu-sup64**
- **jrc-2020**
- **lovehagen-user-devices-embodied-2023**
- **lunden-european-telecom-operators-2022**
- **malmodin-ict-sector-2020-outcome**
- **malmodin-lunden-ict-em-2018**
- **mytton-network-energy-power-model-2024**
- **ngmn-esr**
- **nokia-epd-no-public-declaration**
- **oecd-networks**
- **radonjic-tompa-telecom-scope3-2018**
- **sba-sustainability-report-2025**
- **telekom-cdp-climate-response-2025**
- **telekom-climate-transition-plan-2025**
- **tmobile-2025**
- **tmobile-crr-2025**
- **tpt-disclosure-framework-2023**
- **unctad-der-2024**
- **vantage-towers-sustainability-report-fy25**
- **verizon-2024**
- **verizon-2025**
- **verizon-emissions**
- **world-bank-greentel**

Totale chiavi non citate: 46
Legittimo supporto: 24
Residuali: 22

*Nota: chiavi duplicate appaiono una sola riga nella tabella; i percorsi completi sono elencati in fondo.*

*Tabella basata su verification-state.json dove presente, altrimenti stato da front-matter e never-verified per card con hash registrato ma senza stato di verifica.*
