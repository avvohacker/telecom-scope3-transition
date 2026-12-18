# ITU-L1024 citation audit

Date: 2026-12-18.

Base `main` SHA: `7206ead9bd29fb89ed751747c9b1feedecfb9541`.

Source: the 1 bracketed citation to `ITU-L1024` in `corpus/` at the base SHA; the held file `.verify/sources/itu-l1024.pdf` (32 pages, SHA-256 `de3599df7749c845f63ef25421f3835725457f236e9ef7b56ecfae2fbee8ec54`); the source card `sources/itu/itu-l1024.md`; the bibliography entry `ITU-L1024`.

## Method

Edition. The held file is ITU-T, *Recommendation ITU-T L.1024 (01/2021) — The potential impact of selling services instead of equipment on waste creation and the environment*, 32 pages, SHA-256 `de3599df7749c845f63ef25421f3835725457f236e9ef7b56ecfae2fbee8ec54`. The source card and bibliography entry describe the same file.

Page rule. The held copy carries page labels 1 to 32 (PDF page labels `1` to `32`), but the running footer prints a different page number: PDF page 26 carries the footer "20 Rec. ITU-T L.1024 (01/2021)". Printed page equals the footer number, so printed p. 20 = PDF p. 26. Verified on the cited page 26.

Sections. The held copy carries no section numbers; it uses named tables. Tables 29 and 30 sit on PDF page 26 (printed p. 20). The corpus cites `Tables 29-30, p. 20`. The table below records the locator the corpus writes and the page where the passage is.

The table has one row for the single bracketed citation to `ITU-L1024` in `corpus/`. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited locator prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/14-circular-economy.md:66` | Extending the lifetime of desktops, laptops and Wi-Fi modems by five years could avoid 80-160 MtCO2e globally, and reusing all Wi-Fi modems produced could avoid around 10-20 MtCO2e per year. | Tables 29-30, p. 20 | printed p. 20 (PDF p. 26, Tables 29-30) | printed p. 20: "As shown in Table 29, annually emissions of around 10-20 Mt CO2e can be avoided globally by reusing all modems (Wi-Fi) produced." "In summary, emissions of 80 to 160 Mt CO2e can be avoided by extending the lifetime of desktops, laptops and modems (Wi-Fi) by 5 years." | ok | The cited locator (printed p. 20 = PDF p. 26, Tables 29-30) prints both figures. |

## Register locators checked the same way

`corpus/reference/verification.md` carries two locators naming `ITU-L1024`:

- `corpus/reference/verification.md:176` (register row, "L.1024 lifetime extension"): `ITU-L1024, Tables 29-30` (no page). Tables 29-30 sit on printed p. 20 = PDF p. 26. Outcome: `ok`.
- `corpus/reference/verification.md:177` (register row, "L.1024 modem reuse"): `ITU-L1024, Tables 29-30` (no page). Same page. Outcome: `ok`.

No correction needed.

The claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source card were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 (plus 2 register locators `ok`) |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The cited locator (printed p. 20 = PDF p. 26, Tables 29-30) and both register locators are already correct; no locator was wrong.

## Open proposals

None. The bracketed citation and both register locators are supported by the held copy, so no new open proposal is opened. The claim-check queue, the proposal sheet, the signature sheet, the bibliography, the source card and the verification register were checked and left unchanged. The corpus was not edited in this turn and its exports were not regenerated (no locator changed).

Files touched: `docs/reports/itu-l1024-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added).
