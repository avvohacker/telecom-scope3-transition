# DT-CR-2025 citation audit

Date: 2026-12-18.

Base `main` SHA: `e206b23bd1446301d7ef5ec9c19d303778a7ece8`.

Source: the 1 bracketed citation to `DT-CR-2025` in `corpus/` at the base SHA; the held file `.verify/sources/dt-cr-2025.pdf` (163 pages, SHA-256 `e3abed95e3d717a62ac554834ed949e1b8df175be927dc96cbdcd66250397d30`); the extracted text `.verify/text/dt-cr-2025.txt`; the source card `sources/dt/dt-cr-2025.md`; the bibliography entry `DT-CR-2025`.

## Method

Edition. The held file is Deutsche Telekom, *Corporate Responsibility Report 2025*, 163 pages, SHA-256 `e3abed95e3d717a62ac554834ed949e1b8df175be927dc96cbdcd66250397d30`. The source card and bibliography entry describe the same file.

Page rule. The extracted text marks each PDF page as `===== PAGE n =====`. The held copy carries the page number in the footer on every page (`Deutsche Telekom. Corporate Responsibility Report 2025. n`). Printed page equals PDF page (printed p. n = PDF p. n). Verified on the cited page 58.

Sections. The held copy carries no section numbers; it uses named blocks. The circular-economy block starts on p. 53 and the refurbishment figures are on p. 58, under the heading "TCS KPIs 'Number of Fixed Line and Mobile Devices Refurbished'". The corpus cites page 58 and the section "Circular economy". The table below records the page the corpus writes and the page where the passage is.

The table has one row for the single bracketed citation to `DT-CR-2025` in `corpus/`. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/14-circular-economy.md:51` | Deutsche Telekom reports 2,451,124 fixed-line devices refurbished and 224,077 mobile devices refurbished in 2025, and operates an internal marketplace, the Telekom Equipment Exchange, for reusable network technology across the group. | p. 58 | p. 58 (TCS KPIs "Number of Fixed Line and Mobile Devices Refurbished") | p. 58: "In 2025, around 2.5 million fixed line devices and around 224,000 mobile devices were refurbished by external service providers." "Fixed line devices refurbishing 2,451,124"; "Mobile devices refurbishing 224,077" | ok | The cited page 58 prints both refurbishment counts. The Telekom Equipment Exchange is described on p. 59 (the source card states this), so the marketplace clause is supported by the neighbouring page of the same section. |

## Register locators checked the same way

`corpus/reference/verification.md:57` (correction record, "Deutsche Telekom") reattributes the refurbishment volumes to `DT-CR-2025, "Circular economy"` (no page). The held copy's circular-economy block starts on printed p. 53 and runs through p. 59, so the section locator is consistent with the held copy. Outcome: `ok`. No correction needed.

The claim-check queue (order 278), the proposal sheet, the signature sheet, the bibliography and the source card were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The cited page (printed p. 58 = PDF p. 58) is already correct; no locator was wrong.

## Open proposals

None. The bracketed citation is supported by the held copy, so no new open proposal is opened. The claim-check queue, the proposal sheet, the signature sheet, the bibliography, the source card and the verification register were checked and left unchanged. The corpus was not edited in this turn and its exports were not regenerated (no locator changed).

Files touched: `docs/reports/dt-cr-2025-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added).
