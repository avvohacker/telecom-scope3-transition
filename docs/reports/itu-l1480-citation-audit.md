# ITU-L1480 citation audit

Date: 2026-12-18.

Base `main` SHA: `31a139b93a6364695fbe74f430aa4ff62535c29a`.

Source: the 5 bracketed citations to `ITU-L1480` in `corpus/` at the base SHA; the held text `.verify/text/itu-l1480.txt` (70 pages, extracted from `.verify/sources/itu-l1480.pdf`, SHA-256 `09c16419eeed5f91383ccee4367cc8f834b8c335dceb5354023964841501850e`); the source card `sources/itu/itu-l1480.md`.

## Method

Edition. The held text is the ITU-T Recommendation L.1480, edition 12/2022, "Enabling the Net Zero transition: Assessing how the use of information and communication technology solutions impact greenhouse gas emissions of other sectors", 70 pages, SHA-256 `09c16419eeed5f91383ccee4367cc8f834b8c335dceb5354023964841501850e`. The source card describes a different edition, 07/2025, 144 pages, SHA-256 `92e65a410460ca080607cfaa3f26d9963ef91c0ce05e607e6e05364fdbedf83f`, which is not present in `.verify/`. This audit uses the held file (the 12/2022 edition).

Page rule. The held copy prints the page number in the running header or footer. The front matter (PDF pages 3-8) uses roman numerals i-vi. The numbered body starts at PDF page 9, which prints `1`. In this copy the printed page equals the PDF page minus 8 for the numbered body (printed p. n = PDF p. n + 8; PDF p. 9 prints `1`). The front matter prints no arabic page number.

Sections. The held copy names its sections in the headings (for example `3.2 Terms defined in this Recommendation`, `3.2.3 avoided emissions`, `3.2.10 enablement`, `3.2.12 higher order effect`). The corpus cites `§3.2`. The table below records the section name the corpus writes and the section and printed page where the passage is.

The table has one row for each bracketed citation to `ITU-L1480` in `corpus/`: 5 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section name the corpus writes. "Reference where the passage is" is the section, figure or page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/glossary.md:27` | Avoided emissions. Emission reductions that occur outside a product's life cycle or value chain as a consequence of using it, compared with a baseline. They are reported separately from Scope 1, 2 and 3 and are not deducted from the inventory. | `§3.2` | `§3.2.3, printed p. 5` (PDF p. 13) | "avoided emissions: Emission reductions resulting from the use of a solution but occurring outside that solution's lifecycle or value chain." / NOTE: "Parallel concepts are enablement, positive second order effects and abatement." | ok | The cited section prints the core definition. "compared with a baseline", "reported separately from Scope 1, 2 and 3" and "not deducted from the inventory" are editorial (not printed; the note mentions scope 3 overlap but not reporting or deduction). |
| `corpus/reference/glossary.md:51` | Enablement (enabling effect). The reduction in emissions in another sector or system caused by using an information and communication technology (ICT) solution, assessed against a baseline. | `§3.2` | `§3.2.10, printed p. 5` (PDF p. 13) | "enablement: Enablement (also described as the enabling effect) is the reduction of emissions that occurs outside a solution's lifecycle or value chain but resulting from the use of that solution." | ok | The cited section prints the core definition. "in another sector or system" and "assessed against a baseline" are editorial (not printed). |
| `corpus/21-enablement-avoided-emissions.md:27` | Higher-order effect: longer-term system changes, including rebound, structural shifts and economies of scale. | `§3.2` | `§3.2.12, printed pp. 5-6` (PDF pp. 13-14) | "higher order effect: The indirect effect (including but not limited to rebound effects) other than first and second order effects occurring through changes in consumption patterns, lifestyles and value systems." | ok | The cited section prints the term and mentions rebound effects. "longer-term system changes", "structural shifts" and "economies of scale" are editorial (not printed). |
| `corpus/21-enablement-avoided-emissions.md:29` | Avoided emissions and enablement both describe reductions outside the solution's life cycle or value chain. ITU-T L.1480 defines avoided emissions as reductions resulting from the use of a solution but occurring outside that solution's life cycle or value chain, and treats enablement as a parallel concept. | `§3.2` | `§3.2.3 and §3.2.10, printed p. 5` (PDF p. 13) | "avoided emissions: Emission reductions resulting from the use of a solution but occurring outside that solution's lifecycle or value chain." / NOTE: "Parallel concepts are enablement, positive second order effects and abatement." | ok | Both clauses are printed verbatim in the cited section. |
| `corpus/21-enablement-avoided-emissions.md:51` | The 9-step assessment method (define the solution and its functional unit; define the baseline; set the system boundary; calculate first-order emissions; calculate the second-order effect; assess rebound and higher-order effects; calculate the net effect; attribute and aggregate; verify and disclose). | `§3.2` | not printed anywhere in the report | "3.2 Terms defined in this Recommendation" (printed pp. 5-6) | passage not found | Section 3.2 contains definitions only. None of the 9 step phrases ("Define the solution", "Define the baseline", "Set the system boundary", "Calculate the first-order emissions", "Calculate the second-order effect", "Assess rebound", "Calculate the net effect", "Attribute and aggregate", "Verify and disclose") is printed anywhere in the held copy. The held copy's assessment method is in clause 10 (scoping, modelling, interpretation), not section 3.2. New open proposal 1. |

## Register locators checked the same way

`corpus/reference/verification.md` names `ITU-L1480` in 0 rows. No register rows to check.

The claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 4 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 1 |
| **Total** | **5** |

References corrected in this turn: **0** (the 4 `ok` rows keep their locators; the 1 `passage not found` row keeps its locator because the report prints no passage for it).

## Open proposals (text before and after; no existing proposal text was changed in this turn)

1. `corpus/21-enablement-avoided-emissions.md:51`, new open proposal (the held copy prints none of the 9 step phrases):
   Before: `` `[ITU-L1480, §3.2]` ``
   After: `` `` `` (drop the `ITU-L1480` citation)

Files touched: `docs/reports/itu-l1480-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). The corpus, the verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged. The corpus exports were not regenerated (no value changed).
