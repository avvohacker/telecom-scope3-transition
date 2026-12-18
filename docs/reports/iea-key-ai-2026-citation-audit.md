# IEA-KEY-AI-2026 citation audit

Date: 2026-12-18.

Base `main` SHA: `51044b6ef5b6f5bc898f1509321e5969c8cf0cb0`.

Source: the 2 bracketed citations to `IEA-KEY-AI-2026` in `corpus/` at the base SHA (both in `corpus/24-data-centres-ai-demand.md:33`); the held file `.verify/sources/iea-key-ai-2026.pdf` (138 pages, 6,135,548 bytes, SHA-256 `a3a47f07b35420e74b243878f631192b04788110db3c75275feb0fbdee7f4858`); the extracted text `.verify/text/iea-key-ai-2026.txt`; the source card `sources/iea/iea-key-ai-2026.md` (*Energy and AI: Key Questions — 2026 update*, IEA, 2026); the bibliography entry `IEA-KEY-AI-2026` (`corpus/reference/bibliography.md`); the register rows at `corpus/reference/verification.md:219` and `:220`.

## Method

Edition. The held PDF is *Key Questions on Energy and AI* (IEA, 2026), 138 pages, SHA-256 `a3a47f07…dee7f4858`, the file the source card and the bibliography entry name. The source card records the same hash, byte count and page count. The PDF was fetched from the IEA Azure blob storage host (`iea.blob.core.windows.net`), which carries the same identifier as the `iea.org/files` address and serves the identical file (HTTP 200, same hash).

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head. For the cited pages, **printed page N = PDF page N** (no front-matter offset; the Executive Summary starts on printed p. 9 = PDF p. 9).

Sections. The Executive Summary occupies printed pp. 9-11 (PDF pp. 9-11). The relevant passages print as follows:

- printed p. 9 (PDF p. 9): "The global electricity demand of data centres … grew by 17% in 2025, in line with IEA projections. Electricity consumption from AI-focused data centres grew even faster, surging 50% in 2025." and "roughly doubling from 485 TWh in 2025 to 950 TWh in 2030" is on p. 10.
- printed p. 10 (PDF p. 10): "Our updated projections see electricity consumption from data centres roughly doubling from 485 TWh in 2025 to 950 TWh in 2030, accounting for around 3% of global electricity demand by that date. Electricity consumption from AI-focused data centres grows much faster than overall data centre electricity consumption, tripling in this period."

Claim-check record. The claim-check queue contains no record keyed `IEA-KEY-AI-2026`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The bibliography entry names the file and was checked and left unchanged.

The table has one row per bracketed citation to `IEA-KEY-AI-2026` in `corpus/` (2 rows). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the clause and page the corpus writes at the base SHA. "Reference where the passage is" is the clause, printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited clause and page print the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/24-data-centres-ai-demand.md:33` | The IEA's 2026 update put data-centre consumption at 485 TWh in 2025, up 17% year on year. | Executive summary (no page) | Executive Summary, printed p. 9 (PDF p. 9) | printed p. 9 (PDF p. 9): "The global electricity demand of data centres – the critical infrastructure for training and running AI models – grew by 17% in 2025, in line with IEA projections." (the 485 TWh figure prints on p. 10 as "roughly doubling from 485 TWh in 2025 to 950 TWh in 2030") | ok | No page cited, so no page to be wrong; the Executive Summary prints both the 17% growth (p. 9) and the 485 TWh level (p. 10). No locator corrected. |
| `corpus/24-data-centres-ai-demand.md:33` | Consumption by AI-focused data centres rose 50%, and the central projection is that data-centre consumption roughly doubles by 2030 while AI-focused consumption triples. | Executive summary, p. 10 | Executive Summary, printed p. 10 (PDF p. 10) for the projection; printed p. 9 (PDF p. 9) for the 50% rise | printed p. 10 (PDF p. 10): "Our updated projections see electricity consumption from data centres roughly doubling from 485 TWh in 2025 to 950 TWh in 2030 … Electricity consumption from AI-focused data centres grows much faster than overall data centre electricity consumption, tripling in this period." printed p. 9 (PDF p. 9): "Electricity consumption from AI-focused data centres grew even faster, surging 50% in 2025." | ok | The cited page 10 prints the projection clause (doubles/triples); the 50% rise clause prints on p. 9. The cited page covers the headline projection of the sentence, so the locator is accepted; the 50% rise is on the preceding page. No locator corrected in the corpus. |

## Register locators checked the same way

Two register rows name `IEA-KEY-AI-2026`:

- `corpus/reference/verification.md:219` — "Data-centre electricity consumption, 2025 | 485 TWh, up 17% year on year | IEA-KEY-AI-2026, Executive summary" — checked against the held copy: the Executive Summary prints the 17% growth on p. 9 and the 485 TWh level on p. 10. The locator carries no page, so it is `ok`. Left unchanged.
- `corpus/reference/verification.md:220` — "AI-focused data-centre electricity, 2025 | up 50% year on year | IEA-KEY-AI-2026, Executive summary, p. 10" — checked against the held copy: the 50% rise prints on printed p. 9 (PDF p. 9), not p. 10. The locator is therefore `page wrong`. **This register locator was not edited**, because the task forbids touching the verification register; the discrepancy is recorded here so the owner can correct it (the correct page is p. 9). The bracketed citation on the same figure keeps its locator, as noted above.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 (bracketed citations) |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **2** |

References corrected in this turn: **0**. The bracketed citations keep their locators. The corpus was not edited and its exports were not regenerated. The bibliography entry, the claim-check queue, the proposal sheet and the signature sheet were checked and left unchanged. The verification register was checked and left unchanged (per the task's "do not touch" instruction); one register locator (`verification.md:220`) is flagged above as `page wrong` (p. 10 should be p. 9) for the owner to correct. No new proposal was opened.

Files touched: `docs/reports/iea-key-ai-2026-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `.verify/sources/iea-key-ai-2026.pdf` (retrieved), `.verify/text/iea-key-ai-2026.txt` (extracted).
