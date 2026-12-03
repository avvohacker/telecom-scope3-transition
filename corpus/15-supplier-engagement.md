---
id: S3-TEL-15
title: "Supplier engagement and procurement"
level: applied
scope3_categories: [1, 2]
telecom_segments: [mobile network operator, fixed network operator, equipment vendor]
methods: [supplier-specific, product carbon footprint, engagement targets]
key_sources: [GHGP-S3, GHGP-S3-GUIDE, SBTI-CNZS, ITU-SUP57, GSMA-MNZ-2026]
last_reviewed: 2026-12-03
status: v0.1
---

# Supplier engagement and procurement

## Why engagement is the main lever

Categories 1 and 2 are usually more than half of a telecom operator's Scope 3. `[GSMA-MNZ-2026]` The company does not own the factories or the mines, so it reduces these emissions by changing what it buys and by working with suppliers that decarbonise. Engagement is therefore both a measurement strategy and a reduction strategy.

## Segmentation

Do not engage every supplier in the same way. Segment on four dimensions:

| Dimension | Question | Action |
|---|---|---|
| Spend | How much do we buy? | Top 20 suppliers usually cover most of Category 1 |
| Emissions intensity | How carbon-intensive is the product or service? | Prioritise high-intensity categories even at lower spend |
| Influence | Can we change the specification or volume? | Focus where procurement has leverage |
| Readiness | Does the supplier measure and target? | Leaders can provide data now; laggards need a roadmap |

A simple matrix: high spend and high emissions = strategic partnership; high spend and low emissions = data request; low spend and high emissions = specification change; low spend and low emissions = estimate and monitor.

## The data request ladder

1. **Product carbon footprint (PCF)** per model, cradle-to-gate, verified or internally reviewed.
2. **Supplier-level emissions** with an allocation to the contract.
3. **CDP disclosure** or equivalent public report.
4. **Industry average** for the equipment class.
5. **Spend-based estimate** as a fallback.

Ask for the highest rung the supplier can deliver, and record which rung was used. See [Data quality](03-data-quality-uncertainty.md).

## What to ask for

A PCF request should specify:

- Functional unit (one unit of the model as sold).
- Life-cycle stages included (cradle-to-gate minimum).
- Manufacturing locations and grid factors.
- Allocation method for shared lines and overheads.
- GWP set and version.
- Data year and model year.
- Verification status.
- Share of primary data.

A supplier-level request should specify:

- Organizational boundary and consolidation approach.
- Scope 1, Scope 2 location-based and market-based, and Scope 3 categories.
- Revenue or production volume for allocation.
- Reporting year and assurance status.

## Contract clauses

Procurement contracts are the enforcement mechanism. Useful clauses:

1. **Data provision**: annual PCF or emissions data in a specified format, within a stated deadline.
2. **Improvement obligation**: a science-based target or a reduction roadmap, with milestones.
3. **Design requirements**: efficiency, repairability, recycled content, design for disassembly.
4. **Take-back**: supplier responsibility for end-of-life collection and recycling.
5. **Audit rights**: access to data and verification evidence.
6. **Remediation**: consequences for missing data or targets.

Keep clauses proportionate. A small supplier may need a simplified request.

## Engagement models

- **Bilateral**: quarterly reviews with strategic suppliers, joint roadmap, executive sponsorship.
- **Multi-party**: CDP supply chain, industry initiatives, GSMA working groups, joint audits.
- **Sector programmes**: align requests with other operators to reduce questionnaire fatigue.
- **Capacity building**: help suppliers measure for the first time, especially in emerging markets.

## Supplier transition plans

A credible supplier plan answers:

- What targets has the supplier set, and are they validated?
- Which levers will deliver the reduction (energy, materials, process, renewable electricity)?
- What capital is committed, and over what period?
- How does the plan handle its own Scope 3?
- What dependencies exist (grid, policy, technology)?
- How is progress reported and assured?

Use the answers to rank suppliers, not to replace the emissions data.

## Targets

The SBTi allows supplier engagement targets as a way to cover Scope 3 emissions, alongside absolute reduction targets. The applicable coverage threshold and timeframe depend on the criteria version in force; check the current SBTi criteria and the transition arrangements between V1.3.1 and V2.0. `[SBTI-CNZS]` `[SBTI-CNZS-V2]`

Under V2.0, Scope 3 target boundaries are based on relevance: categories representing at least 5% of Categories 1-14 must be covered. `[SBTI-CNZS-V2]` For a telecom operator, this usually means Categories 1, 2, 3 and 11.

Engagement targets should specify:

- Which suppliers or categories are covered.
- The metric: emissions reduction, percentage of suppliers with targets, or percentage of spend covered.
- The baseline and target year.
- How progress is verified.

## A 12-month engagement cycle

| Month | Activity |
|---|---|
| 1-2 | Refresh spend cube and supplier segmentation |
| 3 | Issue data requests to top suppliers |
| 4-5 | Follow up, check quality, fill gaps with estimates |
| 6 | Consolidate into the inventory; identify outliers |
| 7-8 | Bilateral reviews and improvement plans |
| 9-10 | Contract negotiations and specification changes |
| 11 | Verify data and prepare assurance evidence |
| 12 | Report progress and set next year's priorities |

## Common failures

- **Questionnaire without a decision.** Data is collected but not used in procurement.
- **Asking everyone.** Low-value suppliers get the same request as strategic ones, and response rates collapse.
- **No feedback loop.** Suppliers never learn how their data was used.
- **Inconsistent boundaries.** One supplier reports cradle-to-gate, another gate-to-gate.
- **Ignoring data quality.** A number is accepted because it arrived, not because it is credible.
- **No executive sponsorship.** Procurement incentives remain volume- and price-based.

## Related documents

- [Category 1](05-cat1-purchased-goods-services.md)
- [Category 2](06-cat2-capital-goods.md)
- [Data quality](03-data-quality-uncertainty.md)
- [Target setting](16-target-setting-sbti.md)
