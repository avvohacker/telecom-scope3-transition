---
id: S3-TEL-19
title: "The annual Scope 3 measurement workflow"
level: applied
scope3_categories: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company, equipment vendor]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, GHGP-CS-P1-2025, GHGP-S3-P1-2026, GHGP-ISO-2026, ITU-L1410, ITU-L1420, ITU-SUP57]
last_reviewed: 2026-12-05
status: v0.6
part: practice
order: 1
summary: "Sets out the annual Scope 3 measurement cycle, from boundary review and data collection to calculation, review, assurance and restatement."
questions: ["What does an annual Scope 3 workflow look like?", "Which controls should be in place before assurance?", "When should a base year be restated?"]
---

# The annual Scope 3 measurement workflow

## The cycle in ten steps

| Step | Output | Typical timing |
|---|---|---|
| 1. Confirm boundary | Boundary statement, entity list, consolidation approach | Month 1 |
| 2. Refresh materiality | Ranked categories, screening estimates | Month 1-2 |
| 3. Select methods | Method statement per category | Month 2 |
| 4. Collect activity data | Data pack with owners and evidence | Month 3-6 |
| 5. Collect supplier data | PCFs, allocations, CDP data | Month 3-7 |
| 6. Calculate | Inventory model with version control | Month 7-8 |
| 7. Quality review | Data quality scores, reconciliations | Month 8-9 |
| 8. Internal review | Sign-off by finance, legal and operations | Month 9 |
| 9. Report and assure | Disclosure, assurance statement | Month 10-11 |
| 10. Improve | Improvement plan and next-year targets | Month 12 |

The calendar shifts with the financial year. The important discipline is that measurement starts early enough to feed the annual report, not after it.

Two draft changes affect the first step. The Corporate Standard revision would make Scope 3 a requirement of the Corporate Standard and set quantitative exclusion thresholds of 1% for Scope 1, 1% for Scope 2 and 5% for required Scope 3. `[GHGP-CS-P1-2025, §5.1; §5.2]` The Scope 3 revision would require at least 95% of total required Scope 3 emissions and quantification of total required emissions to justify exclusions. `[GHGP-S3-P1-2026, §3.2; Revisions B1-B2]` A boundary statement should therefore record how coverage is demonstrated, not only which entities are included.

## Roles

| Role | Responsibility |
|---|---|
| Chief sustainability officer | Owns the inventory and the plan |
| Sustainability team | Runs the process, maintains the model, prepares disclosure |
| Finance | Provides spend data, reconciles the boundary, signs off |
| Procurement | Owns supplier data and contracts |
| Network and operations | Provides energy, fuel, site and asset data |
| Human resources | Provides headcount, commuting and travel data |
| Legal | Reviews claims, boundaries and disclosure |
| Internal audit | Tests controls and data lineage |
| External assurance provider | Reviews the inventory and the report |

Use a RACI matrix (responsible, accountable, consulted, informed) for each category. Ambiguity about who owns a number is the most common cause of late data.

## Controls that prevent error

1. **Segregation of duties**: the person who prepares a number is not the only person who reviews it.
2. **Reconciliations**: energy invoices versus meter data; spend cube versus general ledger; device sales versus procurement quantities.
3. **Version control**: one model, dated versions, change log.
4. **Change control**: every methodology change is approved, documented and tested for materiality.
5. **Evidence retention**: invoices, contracts, PCFs, calculations and correspondence retained for the assurance period.
6. **Access control**: edit rights limited; read-only copies for reviewers.
7. **Unit tests**: automated checks for unit consistency and outliers.
8. **Restatement log**: prior-year changes explained.

## Data collection calendar

| Data | Source | Owner | Frequency |
|---|---|---|---|
| Electricity by site | Utility bills, meters, landlord statements | Facilities | Monthly |
| Fuel by site and fleet | Fuel cards, generator logs | Operations | Monthly |
| Network equipment purchases | Procurement, fixed asset register | Procurement, finance | Quarterly |
| Device and CPE sales | Sales systems | Commercial | Quarterly |
| Supplier PCFs | Supplier portal | Procurement | Annual |
| Spend by category | General ledger | Finance | Monthly |
| Freight | Logistics invoices | Supply chain | Quarterly |
| Waste | Waste contractors | Facilities | Quarterly |
| Business travel | Travel management company | HR, finance | Quarterly |
| Commuting | Employee survey | HR | Every 2-3 years |
| Investments | Treasury, legal | Finance | Annual |

## Calculating

ITU-T L.1420 provides an organizational ICT methodology that supplements ISO 14064-1 and the GHG Protocol; it covers Scope 1, Scope 2 and, where assessed, Scope 3, and specifies base-year, recalculation and reporting requirements. `[ITU-L1420, §8]`

The ITU-T Scope 3 guidance for telecommunication operators sits under that recommendation: its introduction names L.1420 as the ICT-organisation methodology and supplies the practical value-chain guidance that L.1420 does not give. `[ITU-SUP57, Introduction, p. 5]`

- Use one calculation model with category modules.
- Keep factor and activity data separate so a factor update can be tested.
- Calculate location-based and market-based Scope 2 separately.
- Calculate each Scope 3 category independently, then reconcile totals.
- Store the calculation at the most granular level available (site, supplier, product, country) so it can be reaggregated.
- Never overwrite a prior year; create a new version.

## Life cycle assessment of goods, networks and services

A Scope 3 inventory measures a company; a life cycle assessment (LCA) measures a product system: one item of equipment, one network or one service. ITU-T L.1410 is the method for the second. It sets the four phases (goal and scope, inventory, impact assessment, interpretation), the boundary that decides which processes belong to the system, and the allocation between a network and the services it carries. `[ITU-L1410, cl. 7.2-7.3, p. 19]`

An operator needs it twice: to build a supplier's cradle-to-gate figure from components rather than take an industry average, and to state its own network footprint per unit of service. Part II of the recommendation covers the comparison with a reference product system, which is the framework behind any claim that a service avoids emissions elsewhere. `[ITU-L1410, Introduction, p. viii]`

L.1420 aggregates LCA results at organisational level, so per-network results can be summed under the organisational boundary and period instead of being re-estimated at each site. `[ITU-L1420, §7.2]`

## Quality review

For each category, check:

1. **Completeness**: does the activity data cover the full reporting period and all entities?
2. **Consistency**: is the same method used across sites and years?
3. **Accuracy**: do the units and factors match?
4. **Cut-off**: are purchases and sales recorded in the correct year?
5. **Allocation**: are shared costs and shared sites allocated on a stated basis?
6. **Documentation**: can a reviewer reproduce the number from the evidence?

Score each category with the five data quality indicators. See [Data quality](03-data-quality-uncertainty.md).

## Reporting

A complete disclosure includes:

- Scope 1, Scope 2 location-based and market-based, and Scope 3 by category.
- The consolidation approach and boundary.
- The methods and data sources per category.
- Data quality and the share of primary data.
- Data type: the share of emissions calculated from specific data, from spend-based methods and, where permitted, unclassified, if the March 2026 draft is adopted. `[GHGP-S3-P1-2026, §2.2; Revision A1]`
- Exclusions and their justification.
- Base year, GWP set and any restatements.
- Targets and progress.
- A statement on assurance.

The GHG Protocol requires reporting by category, not only a total. `[GHGP-S3, ch. 11]`

## Assurance

Assurance levels range from internal review to limited assurance to reasonable assurance. For a first cycle, limited assurance on Scope 1, Scope 2 and the largest Scope 3 categories is a common starting point.

Prepare an evidence pack:

- Boundary and methodology description.
- Data extract with source references.
- Calculation workbook.
- Factor register.
- Supplier documentation.
- Reconciliations and variance analysis.
- Management representations.

Expect the assurer to test samples, re-perform calculations and challenge assumptions. The most common findings are boundary inconsistencies, unit errors, double counting and undocumented estimates.

## Improvement plan

Rank improvements by materiality and feasibility:

| Improvement | Effort | Effect |
|---|---|---|
| Replace spend-based Category 1 with supplier PCFs for top suppliers | Medium | High |
| Sub-meter shared sites | High | High |
| Add country-specific electricity factors | Low | Medium |
| Survey commuting | Medium | Low |
| Automate device sales data | Low | Medium |
| Add cradle-to-gate data for leased towers | High | Medium |

Set one or two priorities per year. A plan that tries to fix everything at once fixes nothing.

## Common assurance findings

1. A category is described as "not material" without a screening estimate.
2. Scope 2 market-based is reported without location-based.
3. T&D losses are double counted.
4. Capital goods are depreciated over useful life.
5. Devices sold by third parties are included in the operator's Category 11.
6. Supplier PCFs use different functional units.
7. Base year is not recalculated after a divestment.
8. Renewable certificates are counted without evidence of retirement.

## Watching the standards process

The three draft or announced changes in this corpus affect method, not the current inventory: the Corporate Standard phase 1 update, the Scope 3 phase 1 update and the planned consolidation with ISO 14064-1. `[GHGP-CS-P1-2025, §1]` `[GHGP-S3-P1-2026, §1.1]` `[GHGP-ISO-2026, "Standard Development Plan", v2.0, §1]` Keep the published standard as the basis for the reporting year, record which draft or consultation each planned change comes from, and avoid restating a base year to a proposal that may change. The consolidated standard is estimated for publication in the fourth quarter of 2028, after a consultation draft in the second quarter of 2027. `[GHGP-ISO-2026, "Standard Development Plan", v2.0, §9]`

## Related documents

- [Data quality](03-data-quality-uncertainty.md)
- [Emission factors](04-emission-factors.md)
- [Calculation recipes](20-calculation-recipes.md)
- [Transition plan frameworks](17-transition-plan-frameworks.md)
