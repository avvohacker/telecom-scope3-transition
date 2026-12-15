# Quote fidelity report

Method: for every citation whose locator contains a quoted phrase, the quoted phrase is searched in the held archive text of its source (`.verify/text/<key>.txt`), with normalisation (lower case, apostrophes and hyphens unified, whitespace collapsed). Each citation is classified into one of four groups.

## Counts

| Group | Count | Meaning |
|---|---|---|
| G1 | 24 | identical to the archive text after normalisation |
| G2 | 0 | identical except punctuation or spacing |
| G3 | 3 | differs in one or more words |
| G4 | 4 | not found in the archive text |
| (not available) | 23 | source has no held archive text |

Checkable citations: 31; not available: 23; total quoted citations: 54.

## G3 - differs in some words (both versions)

- `corpus/04-emission-factors.md:41` - source `DESNZ-2026`
  - quote:   `WTT- UK electricity`
  - archive: `sheets uk electricity`
- `corpus/20-calculation-recipes.md:49` - source `DESNZ-2026`
  - quote:   `WTT- UK electricity`
  - archive: `sheets uk electricity`
- `corpus/24-data-centres-ai-demand.md:24` - source `IEA-ENERGY-AI`
  - quote:   `AI and energy security`
  - archive: `ai on energy security`

## G4 - not found in the archive text

- `corpus/04-emission-factors.md:77` - source `DESNZ-2026` - quote: `WTT- fuels`
- `corpus/07-cat3-fuel-energy-related.md:40` - source `DESNZ-2026` - quote: `WTT- fuels`
- `corpus/07-cat3-fuel-energy-related.md:42` - source `DESNZ-2026` - quote: `WTT- fuels`
- `corpus/20-calculation-recipes.md:39` - source `DESNZ-2026` - quote: `Fuels`

## Not available (no held archive text)

- `corpus/00-telecom-value-chain.md:65` - source `GSMA-MNZ-2024` - quote: `Annex: Methodology`
- `corpus/01-scopes-boundaries-consolidation.md:90` - source `GHGP-ISO-2026` - quote: `Standard Development Plan`
- `corpus/01-scopes-boundaries-consolidation.md:90` - source `GHGP-ISO-2026` - quote: `Standard Development Plan`
- `corpus/03-data-quality-uncertainty.md:36` - source `GHGP-S3-GUIDE` - quote: `Data quality`
- `corpus/04-emission-factors.md:23` - source `GHGP-S3-GUIDE` - quote: `Selecting calculation methods`
- `corpus/05-cat1-purchased-goods-services.md:65` - source `GHGP-S3-GUIDE` - quote: `Spend-based method`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN` - quote: `Breaking the energy curve in RAN`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN` - quote: `Breaking the energy curve in RAN`
- `corpus/13-renewables-self-generation.md:71` - source `SBTI-CNZ-V2-CLAR-2026` - quote: `What happens next`
- `corpus/13-renewables-self-generation.md:73` - source `SBTI-CNZ-V2-CLAR-2026` - quote: `What happens next`
- `corpus/14-circular-economy.md:32` - source `GSMA-CIRC` - quote: `Targets`
- `corpus/14-circular-economy.md:36` - source `DT-CR-2025` - quote: `Circular economy`
- `corpus/16-target-setting-sbti.md:51` - source `SBTI-CNZ-V2-CLAR-2026` - quote: `What is being proposed`
- `corpus/16-target-setting-sbti.md:53` - source `SBTI-CNZ-V2-CLAR-2026` - quote: `What happens next`
- `corpus/16-target-setting-sbti.md:59` - source `SBTI-CNZ-V2-CLAR-2026` - quote: `What happens next`
- `corpus/16-target-setting-sbti.md:63` - source `SBTI-ICT` - quote: `Scope 3`
- `corpus/16-target-setting-sbti.md:99` - source `SBTI-CNZ-V2-CLAR-2026` - quote: `What happens next`
- `corpus/16-target-setting-sbti.md:104` - source `SBTI-CNZ-V2-CLAR-2026` - quote: `What happens next`
- `corpus/17-transition-plan-frameworks.md:75` - source `GHGP-ISO-2026` - quote: `Standard Development Plan`
- `corpus/17-transition-plan-frameworks.md:75` - source `GHGP-ISO-2026` - quote: `Standard Development Plan`
- `corpus/19-measurement-workflow.md:160` - source `GHGP-ISO-2026` - quote: `Standard Development Plan`
- `corpus/19-measurement-workflow.md:160` - source `GHGP-ISO-2026` - quote: `Standard Development Plan`
- `corpus/24-data-centres-ai-demand.md:44` - source `GHGP-S3-GUIDE` - quote: `Data quality`
