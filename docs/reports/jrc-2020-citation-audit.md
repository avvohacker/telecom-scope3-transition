# JRC-2020 citation audit

Date: 2026-12-18.

Base `main` SHA: `ce91d16dbd661cb2c0451c046e43f773f9dd0873`.

Source: the 1 bracketed citation to `JRC-2020` in `corpus/` at the base SHA (`corpus/10-cat11-use-of-sold-products.md:76`); the held file `.verify/sources/jrc-2020.pdf` (183 pages, 4,335,155 bytes, SHA-256 `d1c26c6d5d2862a123e3a65f1c9f578a9c7d408472d6c8bde035a1fea4966f56`); the extracted text `.verify/text/jrc-2020.txt`; the source card `sources/jrc/jrc-2020.md` (*Guidance for the Assessment of Material Efficiency: Application to Smartphones*, JRC116106, 2020); the bibliography entry `JRC-2020` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains no register row naming `JRC-2020` (only a note that the key was integrated with a locator).

## Method

Edition. The held PDF is *Guidance for the Assessment of Material Efficiency: Application to Smartphones*, JRC116106, Joint Research Centre (JRC), European Commission, 2020, 183 pages, SHA-256 `d1c26c6d…4966f56`. The card declares 197 pages; the held copy has 183. The hash matches the card's declared SHA-256, so the held copy is the document the card names.

Retrieval. The publisher (JRC, publications.jrc.ec.europa.eu) rejects automated clients: the registered URL returns HTTP 403 / "Request Rejected" (support ID 2662527068805751589), and the three pre-existing files under `.verify/sources/` named `jrc.pdf`, `jrc-smartphones.pdf` and `jrc-116106.pdf` are all 244-byte rejection pages. The held copy was recovered from the Internet Archive (Wayback Machine) snapshot of the registered URL, dated 2024: `https://web.archive.org/web/2024/https://publications.jrc.ec.europa.eu/repository/bitstream/JRC116106/jrc116106_jrc_e4c_task2_smartphones_final_publ_id.pdf`. The snapshot is 4,335,155 bytes and its SHA-256 is `d1c26c6d5d2862a123e3a65f1c9f578a9c7d408472d6c8bde035a1fea4966f56`, identical to the card. The file starts with `%PDF-`, confirming a valid PDF. The recovery mode (alternate storage, because the primary site blocks scripted clients) is recorded here, as for IEA-KEY-AI-2026.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head. For the cited section, **printed page N = PDF page N − 13** (front matter of 13 pages, numbered i–xiii then 1): PDF p. 14 prints `1`, PDF p. 122 prints `109`.

Sections. Clause 5.4.1.1, "Baseline scenarios", printed p. 109 (PDF p. 122), states that in the baseline scenario smartphones are replaced every 2 years over a reference period of 4.5 years, that the life cycle impact has been quantified to be 77.2 kg CO2,eq, and that Table 30 shows the GWP calculated for each life cycle stage and its contribution. Table 30 (same page) lists BOM 48 (62%), device assembly 12 (16%), distribution 8.7 (11%), use 8.5 (11%), EOL -, total 77.2 (100%), and the text notes that 76% of the life cycle impact comes from materials and manufacturing processes.

Claim-check record. The claim-check queue contains no record keyed `JRC-2020`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The verification register contains no row naming `JRC-2020`. The bibliography entry names the file and was checked and left unchanged. The pre-existing note in `corpus/reference/verification.md` (line 95) and `docs/verification.html` (line 84) records that the JRC repository PDF returned HTTP 403 and that the figures remain cited to the open-access article by the same authors (CORD-ELLA-2021); that note is consistent with the recovery recorded here.

The table has one row per bracketed citation to `JRC-2020` in `corpus/` (1 row). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section the corpus writes at the base SHA. "Reference where the passage is" is the section, printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/10-cat11-use-of-sold-products.md:76` | The underlying JRC assessment reports the same baseline (77.2 kgCO2e per device over 4.5 years) and gives the stage contributions in Table 30. | §5.4.1.1, Table 30 | §5.4.1.1 "Baseline scenarios", printed p. 109 (PDF p. 122), Table 30 on the same page | printed p. 109 (PDF p. 122), §5.4.1.1: "In the baseline scenario smartphones are replaced every 2 years in a reference period of 4.5 years. The old device is kept unused at home; impact related to data consumption and related communication infrastructures is not considered. The life cycle impact has been quantified to be 77.2 kg CO2,eq. Table 30 shows the GWP calculated for each life cycle stages and their contributions to the overall life cycle impact." Table 30: "GWP (kg CO2,eq): BOM 48 (62%); device assembly 12 (16%); distribution 8.7 (11%); use 8.5 (11%); EOL -; total 77.2 (100%)." | ok | The cited section and table print the fragment: §5.4.1.1 quantifies the 77.2 kg CO2,eq baseline over 4.5 years and Table 30 gives the stage contributions (materials and manufacturing 76%). The citation carries no page number, so no page correction applies. No locator corrected. |

## Register locators checked the same way

No register row names `JRC-2020`, so none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The bracketed citation at `corpus/10-cat11-use-of-sold-products.md:76` keeps its locator `[JRC-2020, §5.4.1.1, Table 30]`. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the baseline (77.2 kg CO2,eq over 4.5 years) and the stage contributions (Table 30) are printed in §5.4.1.1 on printed p. 109 (PDF p. 122). The pre-existing note that the JRC repository PDF returns HTTP 403 remains accurate for scripted clients; the held copy was recovered from the Internet Archive and its SHA-256 matches the card.

Files touched: `docs/reports/jrc-2020-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `.verify/sources/jrc-2020.pdf` (retrieved from the Internet Archive, SHA `d1c26c6d…4966f56`), `.verify/text/jrc-2020.txt` (extracted).
