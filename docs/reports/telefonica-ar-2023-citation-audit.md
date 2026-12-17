# TELEFONICA-AR-2023 citation audit

Date: 2026-12-17.

Base `main` SHA: `5df3eeec3c2b2763868be9078f3fe5992a69b699`.

Source: the 5 bracketed citations to `TELEFONICA-AR-2023` in `corpus/` at the base SHA; the held PDF `.verify/ten/telefonica-ar-2023.pdf` (42,553,866 bytes, 620 pages, SHA-256 `b5f8cc583e41898211de2a23d712d0ec1b266be271573095f9fc39b81df15837`), described by the card `sources/telefonica/telefonica-ar-2023.md`; and the extracted PDF text. The key `TELEFONICA-AR-2023` resolves to one card: the 620-page *Telefónica Consolidated Annual Report 2023: Management and Sustainability Report*. The rights notice is unchanged: the card records `© Telefónica, 2024. All rights reserved.`; this audit copies only short quotations.

`TELEFONICA-AR-2023` is the source with the most bracketed citations in `corpus/` that has no citation audit in `docs/reports/INDEX.md` and a held PDF, tied at 5 with `TIM-SR-2023`; it is taken first in alphabetical order. The earlier count that included YAML `key_sources` lines is not a citation count; this audit counts only bracketed citations in the body text. The five sit in `corpus/reference/company-data-cards.md` lines 138, 142, 146 (two) and 150. Line 142 is a combined bracket that also cites `TELEFONICA-AR-2025` pp. 100-104.

## Method

Edition. The held PDF is the 620-page *Telefónica Consolidated Annual Report 2023*, SHA-256 `b5f8cc583e41898211de2a23d712d0ec1b266be271573095f9fc39b81df15837`; the card records the same bytes, pages and hash.

Page rule. The PDF has 620 pages. Every numbered page prints its own number in the footer as `Consolidated Annual Report 2023 Telefónica, S. A.` followed by the number; printed page = PDF page. There is no offset. All five citations cite pp. 112-114, which are in the numbered run, so the rule is constant and unambiguous.

Sections. Printed p. 112 is `2.2.7.3. GHG emissions`: it states that in 2023 the Telefónica Group emitted 2.3 million tCO2e and that Scope 3 emissions account for 85.4% of the carbon footprint. Printed p. 113 is the `GHG emissions` table: it prints Scope 1 122,460 tCO2e; Scope 2 market-based 214,659 tCO2e; Scope 2 location-based 1,036,537 tCO2e; Scope 1+2 market-based 337,119 tCO2e; Scope 3 1,970,583 tCO2e for 2023 (from footnote 4: Category 1 1,026,696; Category 2 225,403; Category 3 105,225; Category 6 34,284; Category 11 578,975), with the 2015-2023 series. Printed p. 114 is `Scope 3 emissions`: it states that 64% come from Category 1 and 2, 29% from Category 11, the remaining 7% from Categories 3 and 6, and that Category 15 (Investments) amounted to 35,060 tCO2e in 2023.

Claim-check record. No claim-check queue record names `TELEFONICA-AR-2023`; the queue was not edited. No register row in `corpus/reference/verification.md` names `TELEFONICA-AR-2023`.

Signature sheet and proposals. No row of `docs/reports/signature-sheet.md` names `TELEFONICA-AR-2023` or lines 138, 142, 146 or 150; no signature-sheet row was changed. No row of `docs/reports/proposal-sheet.md` or section of `docs/reports/claim-replacements.md` names `TELEFONICA-AR-2023` or these lines; no proposal text was changed. No row prose needs a rewrite in this turn. Open proposals: none new.

The table has one row for each of the 5 bracketed citations to `TELEFONICA-AR-2023` in `corpus/`: line 138 (one), line 142 (one), line 146 (two) and line 150 (one). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes at the base SHA. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 20 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the cited section is right for part and another page of the source prints the missing passage; `section wrong` = another section, table or box replaces the cited wrong section; `figure not printed` = a figure of the fragment is printed on no page of this source, including sums and shares; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:138` | 2023 row: Scope 3 1,970,583 tCO2e; Scope 1+2 market 337,119 tCO2e; Scope 2 location 1,036,537 tCO2e; Total market 2,307,702 tCO2e (derived); Scope 3 share 85.4% | p. 113 | p. 113 prints Scope 3 1,970,583, Scope 2 location 1,036,537, Scope 1 122,460 and market-based Scope 2 214,659; p. 112 prints the 85.4% share | "Scope 3 4 ... 1,970,583"; "Scope 2 (location-based method) ... 1,036,537"; "In 2023, the Telefónica Group emitted 2.3 million tCO2e, ... Scope 3 ... 85.4% of our carbon footprint" | page wrong | Page 113 prints the four input values; the 85.4% share is printed on p. 112, not p. 113. Total market 2,307,702 is the sum of 1,970,583 and 337,119, arithmetic not printed. Locator corrected to `[TELEFONICA-AR-2023, pp. 112-113]`. |
| `corpus/reference/company-data-cards.md:142` | Perimeter: 2023 inventory uses operational control and five material categories 1, 2, 3, 6 and 11; Category 15 calculated separately and outside the 2023 headline; 2024 restated in the 2025 report | pp. 100-104 (plus `TELEFONICA-AR-2023` p. 113) | `TELEFONICA-AR-2023` p. 113 prints the category footnote (Categories 1, 2, 3, 6, 11) and p. 114 prints Category 15 = 35,060 tCO2e | "Scope 3 emissions include the emissions from material categories: Cat.1 (1,026,696 tCO2e), Cat.2 (225,403 tCO2e), Cat.3 (105,225 tCO2e), Cat.6 (34,284 tCO2e) and Cat.11 (578,975 tCO2e)"; "Category 15. Investments, which in 2023 amounted to 35,060 tCO2e" | ok | For `TELEFONICA-AR-2023`, p. 113 prints the category coverage (Categories 1, 2, 3, 6 and 11) and p. 114 prints Category 15. The operational-control basis and the 2024 restatement are printed by `TELEFONICA-AR-2025` pp. 100-104. The combined bracket cites both sources. No locator change to the `TELEFONICA-AR-2023` part. |
| `corpus/reference/company-data-cards.md:146` (first citation) | Source and page: 2023 values come from `TELEFONICA-AR-2023` p. 113 | p. 113 | p. 113 prints the 2023 Scope 1, Scope 2 and Scope 3 values | "Scope 1 2 ... 122,460"; "Scope 2 (market-based method) ... 214,659"; "Scope 3 4 ... 1,970,583" | ok | The cited page prints the 2023 values. No locator change. |
| `corpus/reference/company-data-cards.md:146` (second citation) | Location-based Scope 2 is 1,036,537 tCO2e for 2023 | p. 113 | p. 113 prints 1,036,537 for 2023 | "Scope 2 (location-based method) ... 1,036,537" | ok | The cited page prints the value. No locator change. |
| `corpus/reference/company-data-cards.md:150` | Caveat: the 2023 headline excludes Category 15 (35,060 tCO2e); including it gives 2,005,643 tCO2e (derived) | pp. 113-114 | pp. 113-114 print 1,970,583 and 35,060; the sum 2,005,643 is arithmetic | "Scope 3 4 ... 1,970,583"; "Category 15. Investments, which in 2023 amounted to 35,060 tCO2e" | figure not printed | Pages 113 and 114 print the two input values. The total 2,005,643 is their sum, arithmetic not printed. The locator pp. 113-114 is correct. No locator change. |

## Register locators checked the same way

`corpus/reference/verification.md` names no row for `TELEFONICA-AR-2023`. The bibliography entry `TELEFONICA-AR-2023` (lines 381-386) cites the PDF URL `https://www.telefonica.com/en/wp-content/uploads/sites/5/2024/03/management-sustainability-report-2023.pdf` and records 620 pages, matching the held PDF; no bibliography edit was made.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 3 |
| `page wrong` | 1 |
| `section wrong` | 0 |
| `figure not printed` | 1 |
| `passage not found` | 0 |
| **Total** | **5** |

References corrected in this turn: **1**.

- `corpus/reference/company-data-cards.md:138`: `[TELEFONICA-AR-2023, p. 113]` becomes `[TELEFONICA-AR-2023, pp. 112-113]` (outcome `page wrong`; printed p. 112 carries "In 2023, the Telefónica Group emitted 2.3 million tCO2e, ... Scope 3 ... 85.4% of our carbon footprint", while printed p. 113 carries the GHG emissions table with Scope 3 1,970,583, Scope 2 location 1,036,537, Scope 1 122,460 and market-based Scope 2 214,659).

The 3 `ok` rows keep their locators; the 1 `figure not printed` row keeps its locator because the cited pages print the input values and the unprinted figure is a derived sum. No row has `section wrong` or `passage not found`. Open proposals: none new; `docs/reports/proposal-sheet.md`, `docs/reports/claim-replacements.md`, `docs/reports/signature-sheet.md` and `docs/reports/claim-check-queue.json` were not edited.

Files touched: `docs/reports/telefonica-ar-2023-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `corpus/reference/company-data-cards.md` (line 138, locator only). The claim-check queue, proposal files, signature sheet, source cards and bibliography were checked and left unchanged.
