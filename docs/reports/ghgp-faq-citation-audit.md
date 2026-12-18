# GHGP-FAQ citation audit

Date: 2026-12-18.

Base `main` SHA: `8e76b6dc258b45bee7e37dd40a21cc09734260a0`.

Source: the 3 bracketed citations to `GHGP-FAQ` in `corpus/` at the base SHA; the held PDF `.verify/sources/ghgp-faq.pdf` (1,401,235 bytes, 22 pages, SHA-256 `474031895097f7d374fc0e28c95c09455035b395fb84b6bb89219c2408d49cd0`), described by the card `sources/ghgp/ghgp-faq.md`; and the extracted PDF text `.verify/text/ghgp-faq.txt` (37,505 bytes, SHA-256 `9892b0745d6d8ac74941707d6593de0834f9e49eeca430b3093dda87afed5e07`). The held PDF is *GHG Protocol Scope 3 Frequently Asked Questions*, World Resources Institute (WRI) and World Business Council for Sustainable Development (WBCSD), June 2022, 22 pages. The rights notice is unchanged: `© World Resources Institute and World Business Council for Sustainable Development, 2022. All rights reserved.`; this audit copies only short quotations.

`GHGP-FAQ` has 3 first-key bracketed citations in the body text. Lines 23 of `corpus/02-scope3-categories.md`, 33 of `corpus/21-enablement-avoided-emissions.md` and 53 of `corpus/00-telecom-value-chain.md` carry one citation each.

## Method

Edition. The held PDF is the June 2022 edition, 22 pages, SHA-256 `47403189…d49cd0`; the card records the same bytes, pages and hash.

Page rule. The PDF has 22 pages. PDF p. 1 is the title page and carries no printed page number. PDF pp. 2-22 each print their own number in the running footer (`2` on PDF p. 2 through `22` on PDF p. 22); all 21 numbered pages were checked and carry the expected number. Thus for every numbered page **printed page = PDF page**. The title page is never cited. The table of contents on PDF p. 1 lists the question starts in printed pages: Q1 p. 2, Q2 p. 2, Q3 p. 5, Q4 p. 6, Q5 p. 9, Q6 p. 9, Q7 p. 11, Q8 p. 14, Q9 p. 17, Q10 p. 18, Q11 p. 18, Q12 p. 19, Q13 p. 20, Q14 p. 21, Q15 p. 22.

Sections. Q2, `What are business goals for measuring and reporting scope 3 emissions?`, starts on printed p. 2 (PDF p. 2) and continues on printed p. 3 (PDF p. 3). Q4, `How are scope 3 emissions organized?`, starts on printed p. 6 (PDF p. 6): printed p. 7 (PDF p. 7) states that the categories are mutually exclusive and that the distinction between upstream and downstream is based on the financial transactions of the reporting company. Q12, `What about accounting for reductions outside of scope 3?`, starts on printed p. 19 (PDF p. 19) and continues on printed p. 20 (PDF p. 20): it states that avoided emissions outside the inventory require a project accounting methodology and must be reported separately rather than included or deducted. Q13, `Is there double counting in the scopes?`, starts on printed p. 20 (PDF p. 20): it states that scope 1, scope 2 and scope 3 are mutually exclusive for the reporting company, and that in certain cases two or more companies may account for the same emission within scope 3. No cited fragment relies on a figure; all three passages are running text.

Claim-check record. No queue record in `docs/reports/claim-check-queue.json` names `GHGP-FAQ`; none was edited in this turn. No signature-sheet row names `GHGP-FAQ`.

The table has one row for each of the 3 bracketed citations to `GHGP-FAQ` in `corpus/`. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes at the base SHA. "Reference where the passage is" is the question and printed page in the held copy. "Source text" is copied from the printed page, up to 20 words, in double quotes. Outcome: `ok` = the cited question prints the fragment; `page wrong` = the cited question is right for part and another page of the source prints the missing passage; `section wrong` = another question prints the passage and the cited question does not; `figure not printed` = a figure or value of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/02-scope3-categories.md:23` | The boundary between categories follows the financial transaction: a purchased service is upstream, a sold product is downstream. | Q2, p. 7 | Q4, printed p. 7 (PDF p. 7) | "The distinction is based on the financial transactions of the reporting company: Upstream emissions are indirect GHG emissions related to purchased or acquired goods and services. Downstream emissions are indirect GHG emissions related to sold goods and services." | section wrong | Page correct (printed p. 7). Q2 is the business-goals question and prints on pp. 2-3; the boundary passage is Q4 on printed p. 7. The locator was corrected to `[GHGP-FAQ, Q4, p. 7]`. |
| `corpus/21-enablement-avoided-emissions.md:33` | Avoided emissions are not deducted from Scope 1, 2 or 3; they are reported separately. | Q12, pp. 19-20 | Q12, printed pp. 19-20 (PDF pp. 19-20) | "Accounting for avoided emissions that occur outside of a company's scope 1, scope 2, and scope 3 inventories requires a project accounting methodology. Any estimates of avoided emissions must be reported separately" | ok | Q12 starts on printed p. 19 and continues on printed p. 20; both pages are inside it. |
| `corpus/00-telecom-value-chain.md:53` | The same tonne of CO2e can appear in several companies' inventories; double counting across companies is inherent and is not an error. | Q13, p. 20 | Q13, printed p. 20 (PDF p. 20) | "Scope 1, scope 2, and scope 3 are mutually exclusive for the reporting company... In certain cases, two or more companies may account for the same emission within scope 3." | ok | Q13 starts on printed p. 20. The printed principle is the general one; the telecom mapping in the sentence is an application of it. |

## Register locators checked the same way

No register row in `corpus/reference/verification.md` names `GHGP-FAQ`; none was checked or changed.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 |
| `section wrong` | 1 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **3** |

Locators corrected in this turn: **1** (the bracketed citation at `corpus/02-scope3-categories.md:23`).

- `corpus/02-scope3-categories.md:23`: `[GHGP-FAQ, Q2, p. 7]` becomes `[GHGP-FAQ, Q4, p. 7]` (the boundary passage is printed in Q4 on printed p. 7; Q2 is the business-goals question on pp. 2-3).

No proposal text was changed and no new proposal was opened: Q13 on printed p. 20 prints the double-counting principle the citation supports, and the telecom mapping in the sentence is an application of that principle rather than a quoted passage. The 2 `ok` rows keep their locators. The bibliography entry `GHGP-FAQ` (lines 94-98) matches the card and the held edition; no bibliography edit was made. The source card was checked and left unchanged.

Files touched: `docs/reports/ghgp-faq-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), and `corpus/02-scope3-categories.md` (line 23, locator only). The claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged.
