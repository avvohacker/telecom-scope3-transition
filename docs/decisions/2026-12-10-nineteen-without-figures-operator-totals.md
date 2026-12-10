# The 19 documents with no figures: do they print an operator total?

Date: 2026-12-10. Question: in each of the 19 chapters the coverage page
shows as `no figures` (29 documents, 6 `covered`, 4 `partial`, 19 with no
unit-bearing quantity), does the chapter print an operator total — a number
attributed to a named company for 2025 — or is it a method, scenario or
context document that contains no such total by nature?

Method: each chapter was read in full. For every line the question was
whether it attributes an emissions, energy or data-volume total to a named
operator for 2025. The check read the whole text, not only the lines the
scanner flags: the scanner counts only a number followed by one of
`kgCO2e | tCO2e | kWh | MWh | GWh | TWh | litres | vehicle-kilometres |
tonne-kilometres` (`tools/check_numbers.py`, `TOKEN_RE`). A final sweep of
the 19 chapters for any number followed by `MtCO2e`, `ktCO2e`, `tCO2e`,
`kgCO2e`, `thousand tonnes` or `million tonnes` found exactly two lines,
both recorded below. Percentages, device counts, country counts and
thresholds are not operator totals and are not unit-bearing quantities for
the ledger.

Result: **0 of the 19 print an operator total for 2025, and 19 do not.**
No number is added to any ledger, and coverage is unchanged: 6 covered,
4 partial, 19 with no figures (117 quantities, 112 checked, 5 with no
source).

| Document | Type | Prints an operator total for 2025? | Evidence in the text (what was found instead, and where) |
|---|---|---|---|
| `corpus/00-telecom-value-chain.md` | Sector context | No | Industry and national shares only: operator Scope 1+2 about 27% and Scope 3 about 73% of the mobile footprint in 2024 (line 21), and the ADEME–Arcep 29.5 MtCO2e for France (line 68). No company's 2025 emissions total. |
| `corpus/01-scopes-boundaries-consolidation.md` | Method (boundaries) | No | Definitions of Scopes 1–3 and consolidation approaches; no company figure of any kind. |
| `corpus/02-scope3-categories.md` | Method (categories) | No | The 15 categories and their telecom relevance; no company figure of any kind. |
| `corpus/03-data-quality-uncertainty.md` | Method (data quality) | No | Data-quality indicators and screening thresholds (for example "Category above 5% of total Scope 3", line 101); no company total. |
| `corpus/05-cat1-purchased-goods-services.md` | Method (Category 1) | No | Category shares only: about 37% of Scope 3 in the GSMA 2026 analysis (line 23); no operator total. |
| `corpus/06-cat2-capital-goods.md` | Method (Category 2) | No | Category shares only: about 15% of operator Scope 3 in the GSMA 2026 analysis (line 25); no operator total. |
| `corpus/08-other-upstream.md` | Method (Categories 4–8) | No | Definitions and boundary rules for transport, waste, travel, commuting and leased assets; no company figure. |
| `corpus/09-downstream-non-use.md` | Method (Categories 9, 10, 12–14) | No | Definitions and boundary rules for downstream categories other than use; no company figure. |
| `corpus/11-cat15-investments.md` | Method (Category 15) | No | Category 15 accounted for around 10% of Scope 3 where it applied in the GSMA 2026 analysis (line 23); no operator total. |
| `corpus/14-circular-economy.md` | Method and practice (circular economy) | No | One attributed 2025 count, in devices, not emissions: Deutsche Telekom reports 2,451,124 fixed-line devices and 224,077 mobile devices refurbished in 2025 (line 51, card `DT-CR-2025` p. 58). The only emission quantities are global estimates, not stated to be operator-specific: extending device lifetimes by five years could avoid 80–160 MtCO2e globally, and reusing all Wi-Fi modems around 10–20 MtCO2e per year (line 66, ITU-T L.1024 Tables 29–30, p. 26). |
| `corpus/15-supplier-engagement.md` | Method (supplier engagement) | No | Category 1 and 2 shares only: about 37% and 15%, 52% together, in the GSMA 2026 analysis (line 21); no operator total. |
| `corpus/16-target-setting-sbti.md` | Method and rule set (SBTi) | No | Target-setting rules and thresholds (Scope 3 target trigger at 40% of total emissions, line 38; near-term coverage at least 67%, line 39); no company's emissions total. |
| `corpus/17-transition-plan-frameworks.md` | Method (plan frameworks) | No | Disclosure frameworks (TPT, IFRS S2, GHG Protocol, ISO 14064-1); no company figure. |
| `corpus/18-transition-plan-components.md` | Method (plan components) | No | Levers, capex and governance; the lever table states quantities in words ("Fewer kWh per unit of traffic", line 38), with no operator total. |
| `corpus/19-measurement-workflow.md` | Method (workflow) | No | The annual measurement cycle and its controls; draft exclusion thresholds of 1%, 1% and 5% (line 36); no company total. |
| `corpus/21-enablement-avoided-emissions.md` | Method (avoided emissions, outside the inventory) | No | By definition outside Scope 1–3 (line 33: avoided emissions are not deducted from Scopes 1, 2 or 3); no operator total. |
| `corpus/22-csrd-esrs-2026.md` | Regulation (CSRD/ESRS 2026) | No | Disclosure rules: the E1-6/E1-8 renumbering (line 23), the Article 19a thresholds of EUR 450 million turnover and 1,000 employees (line 34); no company emissions total. |
| `corpus/23-esrs-e1-1-transition-plan.md` | Regulation (ESRS E1-1) | No | Transition-plan disclosure requirements (E1-8 inventory, E1-6 targets, lines 73–74); no company figure. |
| `corpus/reference/glossary.md` | Reference (glossary) | No | Definitions of terms (avoided emissions, Scope 2 methods, minimum boundary); no company figure. |

## What this means for the coverage number

The 19 are not a backlog. They are method, scenario/context or reference
documents: none of them contains, by its own text, a company total for
2025 that a ledger could check. The only company-attributed 2025 quantity
among them is a device count in `corpus/14-circular-economy.md` (line 51),
which carries no emission, energy or data unit and therefore is not a
quantity the scanner or a ledger row can hold; adding it would break the
`covered` rule, which is unchanged: a document is `covered` only when
every quantity the scanner finds in it is checked and its ledger holds no
unsourced row (`tools/check_numbers.py`, `coverage_table`).

The two global emission quantities in the 19 (France 29.5 MtCO2e in
chapter 00, line 68; ITU-T L.1024 avoided-emissions ranges in chapter 14,
line 66) are not operator totals and are not in a form the scanner counts
(`MtCO2e` is not one of its units). They are recorded here so a reader can
see they were read and classified, not missed.

## Guard

`tests/test_number_checks.py` (`CoverageTest`) holds one test per fact this
page states: the committed coverage page matches the register (6 covered,
4 partial, 19 with no figures), and each of the 19 chapters still carries
no emissions or energy quantity with a scanner unit. A new figure added to
one of these chapters without a ledger row fails the suite.
