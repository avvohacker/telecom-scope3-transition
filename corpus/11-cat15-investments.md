---
id: S3-TEL-11
title: "Scope 3 Category 15: investments"
level: applied
scope3_categories: [15]
telecom_segments: [mobile network operator, fixed network operator, tower company, investor]
methods: [PCAF attribution, equity share, project finance]
key_sources: [GHGP-S3, GHGP-S3-P1-2026, PCAF, GSMA-MNZ-2026, ITU-SUP57]
last_reviewed: 2026-12-05
status: v0.6
part: categories
order: 7
summary: "Covers Category 15 investments, including subsidiaries, joint ventures, associates and project finance, with the PCAF attribution method."
questions: ["Which investments belong in Category 15?", "How does PCAF attribution work?", "How should a telecom avoid double counting an investee's emissions?"]
---

# Scope 3 Category 15: investments

## Definition

Category 15 covers emissions associated with the reporting company's investments in the reporting year, not already included in Scope 1 or Scope 2. It is designed primarily for financial institutions but applies to any company with equity or debt investments that are not consolidated. `[GHGP-S3, §5.5, Category 15]`

For telecom, Category 15 can be material: the GSMA 2026 analysis found that Category 15 accounted for around 10% of Scope 3 where it applied. `[GSMA-MNZ-2026, p. 33]` Typical sources are joint ventures, associates, infrastructure funds, fibre and data-centre special purpose vehicles, and tower company stakes.

The March 2026 draft would narrow the category to investments, which the draft calls financed emissions. All investment types listed in the revised category table would be required by default; insurance, underwriting and other financial services would move to the proposed optional Category 16. The boundary would include the investee's Scope 1, Scope 2 and required Scope 3 emissions. `[GHGP-S3-P1-2026, §4.3-§4.7; Revisions C2-C6]` The 5% exclusion threshold would apply to Category 15 like any other required category, but a separate justified-exclusion clause would let companies exclude specified instruments outside that threshold, subject to justification and disclosure. `[GHGP-S3-P1-2026, §4.8-§4.9; Revisions C7-C8]` These are draft revisions, not requirements in force.

## What belongs in Category 15

| Investment | In Category 15? | Note |
|---|---|---|
| Consolidated subsidiary | No | Its emissions are in the group's Scope 1-2 and Scope 3 |
| Joint venture accounted for by equity method | Usually yes, unless consolidated | Apply the chosen consolidation approach consistently |
| Associate with a minority stake | Yes | Proportional attribution |
| Infrastructure or venture fund | Yes | Use the fund's underlying portfolio emissions where available |
| Project finance for a fibre or data-centre SPV | Yes | Attribute by project debt or equity share |
| Listed shares held for trading | Yes | Financed emissions |
| Sovereign bonds | Depends on the standard | Often excluded from corporate inventories; disclose |

The key test is control and consolidation. If the entity is inside the organizational boundary, its emissions are already counted. If it is outside, it belongs in Category 15.

## The attribution factor

The Partnership for Carbon Accounting Financials (PCAF) standard provides the most widely used method:

```text
attribution factor = outstanding amount invested / enterprise value including cash (EVIC)
financed emissions = attribution factor x investee Scope 1+2 emissions
```

For project finance:

```text
attribution factor = outstanding project debt or equity / total project cost
```

For listed equity, the outstanding amount is the market value of the shares held; for corporate bonds, the book value of the debt. `[PCAF, Part A, "Attribution of emissions", p. 41]`

## Worked example (illustrative)

An operator holds a 30% equity stake in a fibre joint venture. The joint venture emits 40,000 tCO2e in Scope 1 and 2. The operator's share of the enterprise value is 30%.

```text
financed emissions = 0.30 x 40,000 tCO2e = 12,000 tCO2e
```

If the investment is debt rather than equity, replace the ownership share with the ratio of outstanding debt to total project cost. The numbers are invented to show the arithmetic.

## Data quality

PCAF uses a five-point data quality score:

| Score | Data used |
|---|---|
| 1 | Audited, reported emissions from the investee |
| 2 | Unaudited but reported emissions |
| 3 | Physical activity data with emission factors |
| 4 | Economic activity data with sector factors |
| 5 | Estimated or proxy data |

Report the score and the share of the portfolio covered. Category 15 is often the weakest part of a telecom inventory because investees do not report in a consistent format.

## Reduction levers

Influence is indirect:

1. **Engagement**: ask investees to measure, set targets and disclose.
2. **Financing conditions**: sustainability-linked loans, green bonds, covenants.
3. **Due diligence**: screen new investments for carbon intensity and transition plans.
4. **Capital allocation**: shift toward lower-carbon infrastructure.
5. **Exit**: divest, with the caveat that divestment transfers rather than reduces real-world emissions.

## Pitfalls

- **Double counting with Category 1 or 2.** If the company buys services from an investee, those purchases belong in Category 1, and the investee's emissions may also be in Category 15. They are different relationships; disclose the overlap.
- **Using ownership share for debt investments.** Debt attribution follows the outstanding amount, not equity.
- **Negative or zero EVIC.** Handle with a documented policy; do not create negative emissions.
- **Mixing consolidation approaches.** A joint venture cannot be both consolidated and in Category 15.
- **Ignoring Scope 3 of investees.** PCAF initially requires Scope 1 and 2; Scope 3 is optional but increasingly expected for material portfolios. The March 2026 draft would bring the investee's required Scope 3 into the Category 15 boundary. `[GHGP-S3-P1-2026, Revision C6]`
- **Stale data.** Investee emissions are often two years old; state the vintage.

## Related documents

- [Scopes and boundaries](01-scopes-boundaries-consolidation.md)
- [Scope 3 categories](02-scope3-categories.md)
- [Calculation recipes](20-calculation-recipes.md)
