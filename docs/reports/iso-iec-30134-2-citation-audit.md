# ISO-IEC-30134-2 citation audit

Date: 2026-12-18.

Base `main` SHA: `184ccf6f4deb43fdd8e1f238e60142d14e5a1ca9`.

Source: the 3 bracketed citations to `ISO-IEC-30134-2` in `corpus/` at the base SHA (`corpus/24-data-centres-ai-demand.md:43`, `:89`, `:99`); the source card `sources/iso/iso-30134-2.md` (*ISO/IEC 30134-2:2026 Information technology — Data centres — Key performance indicators — Part 2: Power usage effectiveness (PUE)*); the bibliography entry `ISO-IEC-30134-2` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains a register row naming `ISO-IEC-30134-2` (line 223): "PUE definition | total data-centre energy divided by IT equipment energy over 12 months | ISO-IEC-30134-2, §3.1.2 | R".

## Method

Edition. No held file exists and none could be obtained. The source card records status `metadata-only`, 0 pages, 0 bytes, no SHA-256, and `file_status: no-public-document`. The bibliography entry records "Access: sold — the ISO catalogue records ISO/IEC 30134-2:2026, edition 2, at CHF 159 with a sample; the full text needs a purchase, and no copy is public." The ISO catalogue record (https://www.iso.org/standard/30134-2) answers HTTP 200 in a browser with the title "ISO/IEC 30134-2:2026 - Information technology - Data centres key performance indicators - Part 2: Power usage effectiveness (PUE)", edition 2, 2026-01, reference 85172, with a "Read sample" link and no public full text. The catalogue record is the answer, not the standard.

Retrieval. No retrieval was attempted beyond confirming the catalogue record, because the standard is sold and no public full text exists. The Wayback Machine and the ISO Online Browsing Platform were checked during the card's access recheck (2026-12-09 and 2026-12-12) and returned no downloadable copy (HTTP 403 to a scripted client, JavaScript-only OBP). No file was placed in `.verify/sources/` and no text was extracted to `.verify/text/`. Recovery mode: not recoverable (purchased standard, no public full text); recorded as `not verified` for every citation.

Page rule. Not applicable: no held copy, no printed-page-to-PDF-page mapping. The citations carry no page number (`[ISO-IEC-30134-2, §3.1.2]`).

Claim-check record. The claim-check queue contains no record keyed `ISO-IEC-30134-2`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The verification register contains a row naming `ISO-IEC-30134-2` (line 223): "PUE definition | total data-centre energy divided by IT equipment energy over 12 months | ISO-IEC-30134-2, §3.1.2 | R". That register row was checked the same way and left unchanged (the register is not edited).

The table has one row per bracketed citation to `ISO-IEC-30134-2` in `corpus/` (3 rows, all identical locator). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section the corpus writes at the base SHA. "Reference where the passage is" is the section, printed page and PDF page in the held copy (none available). "Source text" is copied from the printed page, in double quotes (none available). Outcome: `ok` = the cited section prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it; `not verified` = the source could not be obtained.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/24-data-centres-ai-demand.md:43` | Power usage effectiveness (PUE) is the ratio of total data-centre energy to information-technology (IT) equipment energy over a 12-month period. | §3.1.2 | not available (no held copy) | not available (no held copy) | not verified | ISO/IEC 30134-2:2026 is a purchased standard (CHF 159, edition 2, 2026-01); no public full text and no retained file. The PUE definition cited is the standard industry definition and matches the ISO/IEC 30134-2 normative description recorded on the card, but it could not be verified against the printed text. No locator correction applied (no held copy to compare against). No new proposal opened: the passage cannot be confirmed printed or not printed without the document. |
| `corpus/24-data-centres-ai-demand.md:89` | The operational levers are cooling efficiency, power-distribution efficiency, free cooling, heat reuse and the choice of location. PUE captures some of this, but not the carbon intensity of the grid or the embodied emissions of the equipment. | §3.1.2 | not available (no held copy) | not available (no held copy) | not verified | Same source unavailable; the claim that PUE measures infrastructure overhead and not IT work efficiency is consistent with the standard's scope as recorded on the card, but unverified against the printed text. No locator correction. No new proposal. |
| `corpus/24-data-centres-ai-demand.md:99` | Total facility energy is IT energy multiplied by power usage effectiveness. Location-based Scope 2 emissions are total energy multiplied by the grid factor. ... A lower PUE reduces total energy in proportion; a longer asset life reduces the annual embodied charge in proportion. | §3.1.2 | not available (no held copy) | not available (no held copy) | not verified | Same source unavailable; the arithmetic relationship (facility energy = IT energy × PUE) is a definitional consequence of the PUE ratio and is consistent with the standard's scope as recorded on the card, but unverified against the printed text. No locator correction. No new proposal. |

## Register locators checked the same way

The register row at `corpus/reference/verification.md:223` names `ISO-IEC-30134-2, §3.1.2`. With no held copy, the locator could not be verified; the register was left unchanged per instructions.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 0 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| `not verified` | 3 |
| **Total** | **3** |

References corrected in this turn: **0**. No bracketed citation was changed; all three keep their locator `[ISO-IEC-30134-2, §3.1.2]`. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the document is not available, so printing could not be confirmed or denied. No `.verify/sources/` or `.verify/text/` file was created.

Files touched: `docs/reports/iso-iec-30134-2-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added).
