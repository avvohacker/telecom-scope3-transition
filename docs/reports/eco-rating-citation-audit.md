# ECO-RATING citation audit

Date: 2026-12-18.

Base `main` SHA: `32edea21ade28e3c09ef5ce1fd13228b156a7d52`.

Source: the 2 bracketed citations to `ECO-RATING` in `corpus/` at the base SHA; the held file `.verify/sources/eco-rating.pdf` (61 pages, SHA-256 `40d54cc0d80dd2708f3e10078e897c0d7af1fe1c962ab5f3f9be7fb522b946a9`); the extracted text `.verify/text/eco-rating.txt`; the bibliography entry `ECO-RATING` (no source card exists for this key).

## Method

Edition. The held file is Eco Rating consortium (Deutsche Telekom, Orange, Telefónica, Telia, Vodafone), *Guidelines to Drive Environmental Improvements for Mobile Devices Based on Eco Rating Statistics*, V2, 2025, 61 pages, SHA-256 `40d54cc0d80dd2708f3e10078e897c0d7af1fe1c962ab5f3f9be7fb522b946a9`. The bibliography entry describes the same file.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The held copy carries no printed page number in the footer; the printed navigation is the table of contents, which assigns printed page 4 to section 1 (Purpose) and printed page 21 to section 2.2.1 (Global warming potential related statistics). PDF page 4 contains section 1 and PDF page 21 contains section 2.2.1, so the printed page equals the PDF page (printed p. n = PDF p. n) with no offset. Verified on the cited page 21 and on page 4.

Sections. The held copy carries no section numbers beyond the headings in the table of contents: 1 Purpose (p. 4), 2 Environmental statistics (p. 5) with 2.1 Material efficiency statistics (p. 8) and 2.2 Life cycle assessment statistics (p. 16) including 2.2.1 Global warming potential related statistics (p. 21), 3 Guideline for sustainable design of mobile phones (p. 24). The corpus cites page 21 only (no section symbol). The table below records the page the corpus writes and the page where the passage is.

The table has one row for each bracketed citation to `ECO-RATING` in `corpus/`: 2 rows. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/14-circular-economy.md:68` | Eco Rating data show that raw materials and manufacturing account for about 74% of a smartphone's global warming potential, with use and maintenance at about 19%, transport at 6% and end-of-life at 1%. | p. 21 | p. 21 (2.2.1 Global warming potential related statistics) | p. 21: "According to the average life cycle profile for global warming potential evaluated so far by Eco Rating, the raw materials and manufacturing stage represents the primary contributor..." and the figure legend "74% RAW MATERIALS AND MANUFACTURING / 6% TRANSPORT / 19% USE & MAINTENANCE / 1% END-OF LIFE". | ok | The cited page 21 prints the 74/19/6/1 profile both in the prose and in the figure legend. |
| `corpus/10-cat11-use-of-sold-products.md:76` | Eco Rating's 2025 statistics report a lifecycle profile of roughly 74% raw materials and manufacturing, 19% use and maintenance, 6% transport and 1% end-of-life. | p. 21 | p. 21 (2.2.1 Global warming potential related statistics) | p. 21: same figure legend "74% RAW MATERIALS AND MANUFACTURING / 6% TRANSPORT / 19% USE & MAINTENANCE / 1% END-OF LIFE". | ok | The cited page 21 prints the 74/19/6/1 profile. |

## Register locators checked the same way

`corpus/reference/verification.md` names `ECO-RATING` in 1 bracketed locator row: `Eco Rating lifecycle profile | 74% materials/manufacturing, 19% use, 6% transport, 1% end-of-life | ECO-RATING, p. 21 | V`. The cited page 21 prints the profile, so the register locator is correct. The register was checked and left unchanged.

The claim-check queue contains no entries for `ECO-RATING`. The proposal sheet, the signature sheet, the bibliography and the source card (none exists for this key) were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **2** |

References corrected in this turn: **0**. The cited page (printed p. 21 = PDF p. 21) is already correct; no locator was wrong.

## Open proposals

None. Both bracketed citations are supported by the held copy, so no new open proposal is opened. The claim-check queue, the proposal sheet, the signature sheet, the bibliography, the source card (none) and the verification register were checked and left unchanged. The corpus was not edited in this turn and its exports were not regenerated (no locator changed).

Files touched: `docs/reports/eco-rating-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added).
