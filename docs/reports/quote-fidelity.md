# Quote fidelity report

Method: for every citation whose locator contains a quoted phrase, the quoted phrase is searched in the held archive text of its source (`.verify/text/<key>.txt`), with normalisation (lower case, apostrophes and hyphens unified, whitespace collapsed). Each citation is classified into one of four groups.

## Counts

| Group | Count | Meaning |
|---|---|---|
| G1 | 51 | identical to the archive text after normalisation |
| G2 | 0 | identical except punctuation or spacing |
| G3 | 1 | differs in one or more words |
| G4 | 0 | not found in the archive text |
| (not available) | 2 | source has no held archive text |

Checkable citations: 52; not available: 2; total quoted citations: 54.

## G3 - differs in some words (both versions)

- `corpus/24-data-centres-ai-demand.md:24` - source `IEA-ENERGY-AI`
  - quote:   `AI and energy security`
  - archive: `ai on energy security`

## Sources changed (fingerprint mismatch)

A source is listed here when its archive text records both a declared fingerprint and a freshly fetched fingerprint that differ: the source page changed since the citation was written. Citations that rest on that source are listed so the change can be reviewed; they are not failed on this ground alone.

- source `SBTI-CNZ-V2-CLAR-2026`: declared `512b8e62e1917d697d14a20c2e14142e10d6e87550574e0c403dd834c24fb5ad` != fetched `4ff53a29838c0bc8126c60619f60ae0ba43e018d0dca92b9967e64af7fd59002`
  - `corpus/13-renewables-self-generation.md:71` - quote: `What happens next` (group G1)
  - `corpus/13-renewables-self-generation.md:73` - quote: `What happens next` (group G1)
  - `corpus/16-target-setting-sbti.md:51` - quote: `What is being proposed` (group G1)
  - `corpus/16-target-setting-sbti.md:53` - quote: `What happens next` (group G1)
  - `corpus/16-target-setting-sbti.md:59` - quote: `What happens next` (group G1)
  - `corpus/16-target-setting-sbti.md:99` - quote: `What happens next` (group G1)
  - `corpus/16-target-setting-sbti.md:104` - quote: `What happens next` (group G1)

## Not available (no held archive text)

- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN` - quote: `Breaking the energy curve in RAN`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN` - quote: `Breaking the energy curve in RAN`
