# Second pass on the seven remaining `not verifiable` rows

Date: 2026-12-10. Same method as the Cordella recovery: official
publisher PDF first, then a dated archived copy, then the official
catalogue page; then the alternate document of the same company already
held. No third-party copy, mirror or aggregator was used, and no account
was created.

| Row | Quantity | Result | Form of the source read |
|---|---|---|---|
| `bib-01` | GSMA 0.13 kWh/GB | **not verifiable** | Official asset HTTP 403 (asset 63350 download and private PDF address); dated archived catalogue copy of 2025-03-23 has no PDF; catalogue page locked behind a free account. Owner must sign in, download, lodge with hash. |
| `c12-05` | GSMA 0.13 kWh/GB | **not verifiable** | Same file and same three closed routes as `bib-01`; alternate GSMA documents held print averages 100 and 80 MWh/PB, never 0.13 kWh/GB or 130 MWh/PB. |
| `vr-23` | GSMA 0.13 kWh/GB | **not verifiable** | Same file and same three closed routes as `bib-01`. |
| `bib-02` | Equinix rounding nearest 100 tCO2e | **not verifiable** | Official 2025 Sustainability Report read in full (70 pages): no rounding precision printed; Data Summary p. 3 prints only "Due to rounding, some of the totals and breakouts may differ." Archived copy of the official report PDF (Wayback 2026-04-28) is byte-identical; official document centre prints no precision. |
| `eq-18` | Equinix rounding 100 tCO2e | **not verifiable** | Same three routes and same result as `bib-02`. |
| `tef-06` | Telefónica Categories 5+12+14, 17,830 tCO2e | **matches** | Alternate document held: Consolidated Annual Report 2025, printed p. 105 (PDF page 105) line 6: "together amounted to 17,830 tCO2e in 2025." `via: page`, evidence `tef-ar2025-105`. |
| `tef-08` | Telefónica total market-based, 2,947,371 tCO2e (D) | **matches** | Derived from printed addends: AENOR Gross Scope 1 + market-based Scope 2 + Gross Scope 3 (`{tef-07} + 129431.93`, round 0). Reconciles with the Annual Report headline 2,929,541 tCO2e (printed p. 103) plus the separately disclosed 17,830 (printed p. 105). |

The `covered` rule is unchanged. No partial document closes in this
pass: bibliography still holds `bib-01`/`bib-02`, chapter 12 still holds
`c12-05`, company cards still hold `eq-18`, verification still holds
`vr-23`. Chapter 10 closed in the previous pass (Cordella). Counts after
this pass: 155 rows, 149 `matches`, 1 `differs` (`vr-09`, historical),
5 `not verifiable`.
