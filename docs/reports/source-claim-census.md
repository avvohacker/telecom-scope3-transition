# Source claim census — 2026-12-15

This report is a census, not a review. It lists every claim published in the
corpus that rests on one of the eight sources that are not verifiable by a
reader from the public web: the four that are not verifiable without access and
the four that are verifiable only through an archive copy. It changes no claim,
adds no source and weakens no statement. Its purpose is to show, source by
source, how much published weight each of those eight sources carries, so that
a reader can see at a glance which published numbers depend on a source they
cannot open.

## Summary

| Source card | Access category | Citation key(s) | Published claims | Single-source claims |
|---|---|---|---:|---:|
| `cordella-2021` | verified via archive copy | `CORDELLA-2021` | 1 | 1 |
| `bieser-2024` | verified via archive copy | `BIESER-2024` | 1 | 1 |
| `iea-2025` | not verifiable without access | `IEA` | 2 | 1 |
| `mytton-network-energy-power-model-2024` | verified via archive copy | (none cited) | 0 | 0 |
| `belkhir-elmeligi-ict-footprint-2018` | verified via archive copy | (none cited) | 0 | 0 |
| `radonjic-tompa-telecom-scope3-2018` | not verifiable without access | (none cited) | 0 | 0 |
| `malmodin-ict-sector-2020-outcome` | not verifiable without access | (none cited) | 0 | 0 |
| `lovehagen-user-devices-embodied-2023` | not verifiable without access | (none cited) | 0 | 0 |

Total published claims resting on the eight sources: 4, of which 3 rest on a
single source and 1 has a second source in the same sentence.

## Ranking

A claim that depends on a single source that a reader cannot open from the
public web is the hardest to check on its own: the reader must either trust
the citation or obtain the source. Such claims come first. They are followed by
single-source claims on sources that are controllable only through an archive
copy, then by claims that also have a second source in the same sentence.

1. `iea-2025` — single source, not verifiable without access:
   "IEA emissions factors `[IEA, Emissions Factors 2025]` | International | Country
   electricity factors where no national source exists | Annual |"
   (`corpus/04-emission-factors.md`, table of main sources).
2. `cordella-2021` — single source, verified via archive copy:
   "The Joint Research Centre's baseline found 77.2 kgCO2e per device over
   4.5 years, with materials and manufacturing at about 76% and use at about
   11%. `[CORDELLA-2021, §3.1.1, Figure 2]`"
   (`corpus/10-cat11-use-of-sold-products.md`, section "Why device use is often
   smaller than manufacturing").
3. `bieser-2024` — single source, verified via archive copy:
   "Some operators excluded Scope 3 from the footprint used to calculate the
   enablement factor, which mechanically raises the ratio. `[BIESER-2024, abstract]`"
   (`corpus/21-enablement-avoided-emissions.md`, section "Critique").
4. `iea-2025` — multiple sources in the same sentence (DESNZ-2026 also cited):
   "Use the current DESNZ, IEA or national set for the reporting year.
   `[DESNZ-2026, "WTT- fuels", "WTT- UK electricity" and "Transmission and
   distribution" worksheets]` `[IEA, Emissions Factors 2025]`"
   (`corpus/07-cat3-fuel-energy-related.md`, section "Applying the factors").

No claim is modified, removed or weakened by this report. Where a second source
is cited in the same sentence, both are named above.

## Sources with published claims

### `cordella-2021` (verified via archive copy; citation key `CORDELLA-2021`)

1 claim, 1 of which rests on this source alone.

- Document: `corpus/10-cat11-use-of-sold-products.md`
- Section: "Why device use is often smaller than manufacturing"
- Exact sentence: "The Joint Research Centre's baseline found 77.2 kgCO2e per
  device over 4.5 years, with materials and manufacturing at about 76% and use
  at about 11%. `[CORDELLA-2021, §3.1.1, Figure 2]`"
- Other support in the same sentence: none.
- Archive copy available at:
  https://web.archive.org/web/20210717214941id_/https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/jiec.13119
  (captured 2021-07-17, SHA-256
  a6cb960104c974a0043e39008e27753ff5bf832fb17e3ea542e26d76a29d21ca).

### `bieser-2024` (verified via archive copy; citation key `BIESER-2024`)

1 claim, 1 of which rests on this source alone.

- Document: `corpus/21-enablement-avoided-emissions.md`
- Section: "Critique"
- Exact sentence: "Some operators excluded Scope 3 from the footprint used to
  calculate the enablement factor, which mechanically raises the ratio.
  `[BIESER-2024, abstract]`"
- Other support in the same sentence: none.
- Archive copy available at:
  https://web.archive.org/web/20240713200054id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524
  (captured 2024-07-13, SHA-256
  5c193ea37b183ca6d1cb9049bf6dada26e7ad8157f6af3a02ca3771a45e91b00).

### `iea-2025` (not verifiable without access; citation key `IEA`)

2 claims, 1 of which rests on this source alone.

Claim A (single source):

- Document: `corpus/04-emission-factors.md`
- Section: "Main sources" (table row)
- Exact text: "| IEA emissions factors `[IEA, Emissions Factors 2025]` | International |
  Country electricity factors where no national source exists | Annual |"
- Other support in the same sentence: none.

Claim B (multiple sources in the same sentence):

- Document: `corpus/07-cat3-fuel-energy-related.md`
- Section: "Applying the factors"
- Exact sentence: "Use the current DESNZ, IEA or national set for the reporting
  year. `[DESNZ-2026, "WTT- fuels", "WTT- UK electricity" and "Transmission
  and distribution" worksheets]` `[IEA, Emissions Factors 2025]`"
- Other support in the same sentence: `DESNZ-2026`.

What is needed to read this source: the IEA Emissions Factors 2025 workbook
(paid, licence-restricted; see `docs/reports/source-access-status.md`).

## Sources with no published claim

The following five sources are among the eight but are not cited by any claim in
the corpus. They carry no published weight and are listed here so that the
census is complete.

- `mytton-network-energy-power-model-2024` (verified via archive copy) — 0 claims.
- `belkhir-elmeligi-ict-footprint-2018` (verified via archive copy) — 0 claims.
- `radonjic-tompa-telecom-scope3-2018` (not verifiable without access) — 0 claims.
- `malmodin-ict-sector-2020-outcome` (not verifiable without access) — 0 claims.
- `lovehagen-user-devices-embodied-2023` (not verifiable without access) — 0 claims.

## What this census does not do

- It does not change, weaken, remove or add any claim.
- It does not add a source to any claim.
- It does not judge whether a claim is correct, only which source it rests on.
- It does not replace a citation with an archive copy.

Control: `tools/check_source_claim_census.py --check` fails if a source cited in
a published claim is missing from the census above, or if a source appears in
the census of claims without being cited by any published claim.
PY