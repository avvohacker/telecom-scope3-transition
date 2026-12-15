# Locator plausibility report

Method: for every citation whose locator declares a page or a section, the locator is compared with the held archive text of its source (`.verify/text/<key>.txt`). The page count is the number of distinct page markers in the archive text; a page is "covered" when a marker exists for that page number. A cited section or quoted name is checked against the archive text.

## Counts

| Group | Count | Meaning |
|---|---|---|
| plausible | 51 | page within the document and covered by extracted text; cited section present |
| out of range | 0 | cited page higher than the number of pages in the document |
| implausible | 1 | page exists but has no extracted text, or cited section not found |
| (not available) | 2 | source has no held archive text |

Checkable citations: 52; not available: 2.

## Out of range (cited page higher than real pages)

None.

## Implausible (number to watch)

- `corpus/24-data-centres-ai-demand.md:24` - source `IEA-ENERGY-AI` - section not found in text (cited page None, 304 real pages, quoted `AI and energy security`)

  Note: the IEA report has no section 6 (its chapters run 1-5). The closest real headings are `5.2 Energy security in the age of AI` and `5.7 The AI and energy policy landscape`. The phrase `AI and energy security` appears in the body text (`the impact of AI on energy security`) but not as a heading. Whether the citation should point to `5.2` is a content decision, not a comparison fix; left unchanged.

## Normalisation note

The five GSMA cases that were implausible in the first run (`Emissions from mobile operators`) are plausible after normalisation: the heading is split across two lines in the source (`Emissions from` / `mobile operators`) and carries a leading section number. The comparison now collapses whitespace (including newlines), ignores case, turns hyphens into spaces, and strips leading title numbers before matching. The IEA case is not a comparison issue: the quoted name does not occur as a heading in any normalised form.

## Not available (no held archive text)

- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN`
- `corpus/12-network-energy-efficiency.md:18` - source `ERICSSON-RAN`
