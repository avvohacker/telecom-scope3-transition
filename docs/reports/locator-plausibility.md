# Locator plausibility report

Method: for every citation whose locator declares a page or a section, the locator is compared with the held archive text of its source (`.verify/text/<key>.txt`). The page count is the number of distinct page markers in the archive text; a page is "covered" when a marker exists for that page number. A cited section or quoted name is checked against the archive text.

## Counts

| Group | Count | Meaning |
|---|---|---|
| plausible | 52 | page within the document and covered by extracted text; cited section present |
| out of range | 0 | cited page higher than the number of pages in the document |
| implausible | 0 | page exists but has no extracted text, or cited section not found |
| (not available) | 2 | source has no held archive text |

Checkable citations: 52; not available: 2.

## Out of range (cited page higher than real pages)

None.

## Not available (no held archive text)

- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN`

## Locator correction applied

- `corpus/24-data-centres-ai-demand.md:39`: the old locator `[IEA-ENERGY-AI, §6, "AI and energy security"]` was wrong: the IEA report has no section 6, and `AI and energy security` is not a heading. The IEA report does support the sentence (critical-mineral concentration flagged as a supply-chain/security issue in section 5.2.2, subsection `Critical mineral supply chains for AI`). Locator corrected to `[IEA-ENERGY-AI, §5.2.2, "Critical mineral supply chains for AI"]`. No published number changed.
