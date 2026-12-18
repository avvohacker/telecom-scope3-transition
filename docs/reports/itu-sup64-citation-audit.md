# ITU-SUP64 citation audit

Date: 2026-12-18.

Base `main` SHA: `66bc7ac643949cc8d73f3844bd814dc8e7a1462b`.

Source: the 3 bracketed citations to `ITU-SUP64` in `corpus/` at the base SHA (all `[ITU-SUP64, §10]`); the held file `.verify/sources/itu-sup64.pdf` (24 pages, 1,168,410 bytes, SHA-256 `431e6ca18251c9a4c27e824dc9b14a23bdcad8585292e856c22308fbd452a4c8`); the extracted text `.verify/text/itu-sup64.txt`; the source card `sources/itu/itu-sup64.md` (ITU-T Supplement L.1420, Suppl. 64 (06/2026), *Carbon emission accounting and allocation methods for shared infrastructure base station sites*); the bibliography entry `ITU-SUP64` (`corpus/reference/bibliography.md`).

## Method

Edition. The held PDF is ITU-T Supplement L.1420, Suppl. 64 (06/2026), *Carbon emission accounting and allocation methods for shared infrastructure base station sites*, 24 pages, SHA-256 `431e6ca1…a4c8`, the file the source card names (downloaded from the ITU recommendation database as `T-REC-L.Sup64-202606-I`). The source card records the same hash, byte count and page count. The bibliography entry names the same supplement.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head: PDF p. 19 prints `13` (“L series – Supplement 64 (06/2026) 13”). Thus **printed page 13 = PDF page 19** for section 10. The supplement has no section-level printed page other than the running head, and the citation gives only a section (`§10`), so no printed page is cited.

Sections. The supplement is organized in numbered clauses (1 Scope, 2 References, 3 Definitions, 4 Abbreviations, 5 Conventions, 6 Sharing modes, 7 Setting organizational boundaries, 8 Setting operational boundaries, 9 GHG emissions accounting method, 10 GHG emission allocation method, then Bibliography). Section 10 (“GHG emission allocation method for shared base station sites”) is on printed p. 13 (PDF p. 19) and contains Table 10-1 (recommended allocation factors: power consumption/current/power or number of systems for passive sharing; mobile traffic or number of carriers for active sharing) and Figure 10-1/10-2.

Claim-check record. The claim-check queue contains no record keyed `ITU-SUP64`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The bibliography entry names the file and was checked and left unchanged. `corpus/reference/verification.md` contains 1 register row naming `ITU-SUP64` (line 175, “Sup64 allocation | operational boundaries and allocation methods for shared sites | ITU-SUP64, §8 and §10 | R”), which was checked the same way.

The table has one row per bracketed citation to `ITU-SUP64` in `corpus/` (3 rows, all identical locators), plus one row for the register locator. “Fragment” is the phrase or claim the citation supports. “Reference cited” is the section the corpus writes at the base SHA. “Reference where the passage is” is the section, printed page and PDF page in the held copy. “Source text” is copied from the printed page, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/01-scopes-boundaries-consolidation.md:63` | ITU-T Supplement 64 (June 2026) sets out allocation methods for shared base station sites: passive/active sharing (MORAN, MOCN, GWCN, INS), roles (MOP, POP); under equity or financial control, owners bear passive-infrastructure emissions; under operational control, emissions are allocated proportionally, often by equipment electricity use; in active sharing, POPs lease radio capacity from the MOP and report proportional Category 8 emissions; allocation can use traffic or carrier counts. | §10 | §10, printed p. 13 (PDF p. 19) for the allocation factors (Table 10-1: passive sharing — power consumption/current/power or number of systems; active sharing — mobile traffic or number of carriers); §§6-8, printed pp. 3-12 (PDF pp. 9-18) for the sharing modes (§6), roles (§3.2) and consolidation/operational boundaries (§§7-8, including the lease/Category 8 note in Table 8-4) | printed p. 13 (PDF p. 19), §10: “In active sharing mode mobile traffic or carriers are recommended as physical allocation factors (Table 10-1).” and Table 10-1 (Mobile traffic / Number of carriers for active sharing). The lease/Category 8 clause prints on printed p. 12 (PDF p. 18), Table 8-4 note: “The POPs adopt active sharing mode and lease the RAN from MOP. So, they shall bear a proportional share of emissions generated during base station operation which are classified as Scope 3, Category 8. … Allocation factors such as traffic or carrier could be used; please check clause 10 for details.” | ok | The cited section prints the allocation factors (the citation's core). The sharing-mode, role, consolidation and lease/Category 8 details print in §§6-8 (notably §8.3, Table 8-4 note), which points back to clause 10 for the allocation factors. No locator corrected. |
| `corpus/06-cat2-capital-goods.md:84` | Shared sites: allocate embodied emissions of shared infrastructure according to the sharing agreement; ITU-T Supplement 64 describes allocation by ownership and control (equity/financial control: owners bear passive-infrastructure emissions; operational control: shared proportionally). | §10 | §10, printed p. 13 (PDF p. 19) for the allocation factors; §§7-8, printed pp. 7-12 (PDF pp. 13-18) for the consolidation and operational boundaries | printed p. 13 (PDF p. 19), §10, Table 10-1 (allocation factors). The consolidation/operational-boundary detail prints on printed pp. 7-12 (PDF pp. 13-18), §§7-8. | ok | Same as above: allocation factors in §10; consolidation/ownership detail in §§7-8. No locator corrected. |
| `corpus/08-other-upstream.md:110` | ITU-T Supplement 64 sets out allocation by sharing mode and consolidation approach (equity/financial control: owners bear passive-infrastructure emissions; operational control: shared proportionally, often by equipment electricity use). | §10 | §10, printed p. 13 (PDF p. 19) for the allocation factors; §§7-8, printed pp. 7-12 (PDF pp. 13-18) for the consolidation and operational boundaries | printed p. 13 (PDF p. 19), §10, Table 10-1. The consolidation/operational-boundary detail prints on printed pp. 7-12 (PDF pp. 13-18), §§7-8. | ok | Same as above. No locator corrected. |
| `corpus/reference/verification.md:175` (register locator) | Sup64 allocation: operational boundaries and allocation methods for shared sites. | §8 and §10 | §8 (printed pp. 7-12, PDF pp. 13-18) and §10 (printed p. 13, PDF p. 19) | §8 prints the operational boundaries (Tables 8-1 to 8-4); §10 prints the allocation factors (Table 10-1). | ok | Register locator checked; no edit made to the register. |

## Register locators checked the same way

`corpus/reference/verification.md` line 175 names `ITU-SUP64, §8 and §10`; §8 prints the operational boundaries (printed pp. 7-12 = PDF pp. 13-18) and §10 prints the allocation factors (printed p. 13 = PDF p. 19), so the register locator is `ok` and was left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 4 (3 bracketed citations + 1 register locator) |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **4** |

References corrected in this turn: **0**. The bracketed citations keep their locator. The corpus was not edited and its exports were not regenerated. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged.

## Open proposals

None opened. The citations are supported by the cited section (§10 prints the allocation factors; the related details print in §§6-8). No new proposal is needed.

Files touched: `docs/reports/itu-sup64-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `.verify/sources/itu-sup64.pdf` (retrieved), `.verify/text/itu-sup64.txt` (extracted).
