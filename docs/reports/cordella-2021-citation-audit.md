# CORDELLA-2021 citation audit

Date: 2026-12-18.

Base `main` SHA: `1614da7da42befc83f55079e56ca5fa1abae1dc7`.

Source: the 1 bracketed citation to `CORDELLA-2021` in `corpus/` at the base SHA (`corpus/10-cat11-use-of-sold-products.md:76`); the held file `.verify/sources/cordella-2021.pdf` (17 pages, 801,100 bytes, SHA-256 `a6cb960104c974a0043e39008e27753ff5bf832fb17e3ea542e26d76a29d21ca`); the extracted text `.verify/text/cordella-2021.txt`; the source card `sources/cordella-2021.md` (*Cordella, Alfieri and Sanfelix, "Reducing the carbon footprint of ICT products through material efficiency strategies", Journal of Industrial Ecology, 25(2), 2021, pp. 448-464*); the bibliography entry `CORDELLA-2021` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains a register row naming `CORDELLA-2021` (line 59 and line 188).

## Method

Edition. The held PDF is the *Journal of Industrial Ecology* article "Reducing the carbon footprint of ICT products through material efficiency strategies: A life cycle analysis of smartphones", Cordella, M., Alfieri, F. and Sanfelix, J., 25(2), 2021, pp. 448-464, DOI 10.1111/jiec.13119, 17 pages, 801,100 bytes, SHA-256 `a6cb9601…29d21ca`. The card's 17 pages, byte count and hash match the held copy.

Retrieval. The publisher (Wiley, onlinelibrary.wiley.com) blocks scripted clients (HTTP 403, Cloudflare "Just a moment…" challenge) on both the DOI and the PDF-direct address; the JRC repository (JRC124077) serves only a 244-byte stub. The held copy was recovered from the Internet Archive (Wayback Machine) snapshot of 2021-07-17 21:49:41 UTC: `https://web.archive.org/web/20210717214941id_/https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119`. The snapshot is 801,100 bytes and its SHA-256 is `a6cb960104c974a0043e39008e27753ff5bf832fb17e3ea542e26d76a29d21ca`, identical to the card. The file starts with `%PDF-`, confirming a valid PDF. The recovery mode (alternate storage, because the primary site blocks scripted clients) is recorded here, as for JRC-2020 and IEA-KEY-AI-2026. The Wayback snapshot was rate-limited on the first attempt (HTTP 429); a second attempt after a short wait succeeded.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head. For the cited section, **printed page N = PDF page N + 447** (the article starts on printed p. 448): PDF p. 8 prints `455`, PDF p. 9 prints `456`. Front matter of the journal issue is not part of this article.

Sections. §3.1.1, "Baseline scenario (system aspects excluded)", printed p. 455 (PDF p. 8), states that in scenario BL smartphones are replaced every 2 years over a reference time of 4.5 years, that a carbon footprint of 77.2 kg CO2,eq over 4.5 years was quantified, and that Figure 2 shows the breakdown by life cycle stage: BoM 62%, device assembly 16%, distribution 11%, use 11%. It adds that materials and manufacturing processes contribute 78% for BL. Figure 2 itself is printed on p. 456 (PDF p. 9).

Claim-check record. The claim-check queue contains no record keyed `CORDELLA-2021`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The verification register contains a row naming `CORDELLA-2021` (line 59 and line 188): "JRC smartphone footprint | 77.2 kgCO2e, 76% materials and manufacturing, 11% use, cited to the JRC report | The JRC PDF returned HTTP 403. The figures are confirmed in the open-access article by the same authors; the citation now points to the article. | CORDELLA-2021, §3.1.1, Figure 2". That register row was checked the same way and left unchanged.

The table has one row per bracketed citation to `CORDELLA-2021` in `corpus/` (1 row). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section the corpus writes at the base SHA. "Reference where the passage is" is the section, printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/10-cat11-use-of-sold-products.md:76` | The Joint Research Centre's baseline found 77.2 kgCO2e per device over 4.5 years, with materials and manufacturing at about 76% and use at about 11%. | §3.1.1, Figure 2 | §3.1.1 "Baseline scenario (system aspects excluded)", printed p. 455 (PDF p. 8); Figure 2 printed p. 456 (PDF p. 9) | printed p. 455 (PDF p. 8), §3.1.1: "A CF of 77.2 kg CO2,eq over 4.5 years (equivalent to 17.2 kg CO2,eq/year) was quantified. Figure 2 shows the breakdown of the CF by life cycle stage: the main contribution comes from the BoM (62%), followed by device assembly (16%), distribution (11%), and use (11%)." (p. 456 (PDF p. 9) adds: "Results are also in line with the literature in highlighting the important contribution of materials and manufacturing processes to the CF of smartphones (78% for BL).") | ok | The cited section prints the core of the fragment: 77.2 kg CO2,eq over 4.5 years and use at 11%, with Figure 2 on the following page. Cordella prints 78% for materials and manufacturing (BoM 62% + assembly 16%), whereas the corpus states "about 76%"; the 76% figure is the one printed by the JRC report (JRC-2020, §5.4.1.1, printed p. 109, PDF p. 122). The citation carries no page number, so no page correction applies. No locator corrected. No new proposal opened: the passage (77.2 kg CO2,eq, 11% use, stage breakdown) is printed in §3.1.1 and Figure 2. |

## Register locators checked the same way

The register row at `corpus/reference/verification.md:59` and `:188` names `CORDELLA-2021, §3.1.1, Figure 2`. The held copy prints §3.1.1 on printed p. 455 (PDF p. 8) and Figure 2 on printed p. 456 (PDF p. 9), so the register locator is `ok`. The register was left unchanged per instructions.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The bracketed citation at `corpus/10-cat11-use-of-sold-products.md:76` keeps its locator `[CORDELLA-2021, §3.1.1, Figure 2]`. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the baseline (77.2 kg CO2,eq over 4.5 years), the stage breakdown (Figure 2) and the use share (11%) are printed in §3.1.1 on printed p. 455 (PDF p. 8) and Figure 2 on printed p. 456 (PDF p. 9). The pre-existing note that the JRC/Wiley PDF is not reachable by a scripted client remains accurate for the live publisher site; the held copy was recovered from the Internet Archive and its SHA-256 matches the card.

Files touched: `docs/reports/cordella-2021-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `.verify/sources/cordella-2021.pdf` (retrieved from the Internet Archive, SHA `a6cb9601…29d21ca`), `.verify/text/cordella-2021.txt` (extracted).
