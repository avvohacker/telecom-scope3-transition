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

## Not available (no held archive text)

- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN` - quote: `Breaking the energy curve in RAN`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN` - quote: `Breaking the energy curve in RAN`
