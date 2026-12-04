---
id: S3-TEL-21
title: "Enablement and avoided emissions: counting effects outside the inventory"
level: applied
scope3_categories: []
telecom_segments: [mobile network operator, fixed network operator, equipment vendor]
methods: [counterfactual baseline, ITU-T L.1480, project accounting]
key_sources: [ITU-L1480, GHGP-PRODUCT, GHGP-FAQ, BIESER-2024, GSMA-MNZ-2026]
last_reviewed: 2026-12-03
status: v0.6
part: practice
order: 3
summary: "Explains enablement and avoided emissions, why they sit outside the Scope 3 inventory and how to report them without overclaiming."
questions: ["What is the difference between avoided emissions and Scope 3 reductions?", "How should an enablement claim be constructed?", "Why are avoided emissions not netted against the inventory?"]
---

# Enablement and avoided emissions: counting effects outside the inventory

## The concept

Information and communication technology can reduce emissions in other sectors: teleworking avoids commuting, smart metering reduces energy use, dematerialisation avoids physical products, fleet telematics reduces fuel consumption. These effects are real, but they are not reductions in the reporting company's own inventory.

Three terms are often confused:

- **First-order effect**: the emissions caused by the ICT solution itself over its life cycle (manufacturing, use, end-of-life).
- **Second-order effect**: the emissions changed in the system where the solution is used, compared with a baseline.
- **Higher-order effect**: longer-term system changes, including rebound, structural shifts and economies of scale. `[ITU-L1480, §3.2]`

**Avoided emissions** and **enablement** both describe reductions outside the solution's life cycle or value chain. ITU-T L.1480 defines avoided emissions as reductions resulting from the use of a solution but occurring outside that solution's life cycle or value chain, and treats enablement as a parallel concept. `[ITU-L1480, §3.2]`

## Accounting rule

Avoided emissions are **not deducted** from Scope 1, 2 or 3. They are reported separately, using a project or counterfactual methodology. The GHG Protocol Product Standard is explicit that avoided emissions shall not be deducted from a product's inventory but may be reported separately, and the Scope 3 FAQ says the same for corporate inventories. `[GHGP-PRODUCT, §11.2-11.3.2]` `[GHGP-FAQ, Q12, pp. 19-20]`

This matters for targets: a company cannot meet a science-based target by claiming enablement. The target applies to its own inventory.

## The method

ITU-T L.1480 provides a structured approach:

1. **Define the solution and its functional unit.** What does it do, for whom, over what period?
2. **Define the baseline.** What would have happened without the solution? This is a counterfactual, not a comparison with an old product.
3. **Set the system boundary.** Which actors, activities and life-cycle stages are included?
4. **Calculate the first-order emissions** of the solution: manufacturing, use, end-of-life.
5. **Calculate the second-order effect**: baseline emissions minus emissions with the solution.
6. **Assess rebound and higher-order effects.** Lower costs or greater convenience can increase consumption.
7. **Calculate the net effect**: second-order effect minus first-order emissions, with rebound stated separately or included.
8. **Attribute and aggregate carefully.** Multiple actors may claim the same reduction; state the attribution rule.
9. **Verify and disclose.** Use a third party where the claim is material.

`[ITU-L1480, §3.2]`

## Worked example (illustrative)

A teleworking programme for 10,000 employees, two days a week, avoiding a 30 km round trip by car, for 46 weeks.

```text
Avoided car-km = 10,000 x 2 x 30 x 46 = 27,600,000 km
Avoided emissions = 27,600,000 x 0.17 kgCO2e/km = 4,692,000 kg = 4,692 tCO2e

First-order emissions (laptops, home energy, network):
  assume 300 tCO2e

Net effect = 4,692 - 300 = 4,392 tCO2e
```

The numbers are invented. A real assessment would model mode shift, home heating and cooling, office space retained or released, and rebound such as additional non-work travel.

## Telecom examples

| Solution | Baseline | Main uncertainty |
|---|---|---|
| Teleworking | Office attendance and commuting | Home energy, office space retained, rebound travel |
| Smart metering | Meter reading visits and energy use | Behavioural effect, persistence |
| Smart buildings | Conventional building controls | Baseline equipment, occupancy |
| Fleet telematics | Unmanaged routes and idling | Driver behaviour, rebound trips |
| Dematerialisation (e-billing, digital content) | Paper, printing, distribution | Device use, storage, rebound |
| Precision agriculture | Conventional input use | Yield and land-use effects |

## Double counting and aggregation

Enablement claims overlap. If an operator claims the avoided commuting of a teleworking customer, and the customer claims the same reduction, the same tonne is counted twice across the economy. This is inherent, like Scope 3 double counting across companies, but it becomes misleading when claims are added to produce a sector total.

Guardrails:

- State the attribution rule: who caused the change, and who may claim it.
- Do not add enablement claims across companies without deduplication.
- Keep enablement out of the inventory and out of target progress.
- Report gross avoided emissions, first-order emissions, rebound and net effect separately.

## Critique

A 2024 review of telecommunication operators' enablement assessments found inconsistency in denominators, scope coverage and methods, which limits comparability. Some operators excluded Scope 3 from the footprint used to calculate the enablement factor, which mechanically raises the ratio. `[BIESER-2024, abstract]`

The lesson is not that enablement is invalid; it is that a claim needs a transparent method, a conservative baseline and third-party review.

## Reporting template

```text
Solution:            what it is and what it replaces
Functional unit:     per user, per site, per year
Baseline:            counterfactual, with source and assumptions
System boundary:     actors, activities, life-cycle stages
First-order:         tCO2e over the assessment period
Second-order:        tCO2e, baseline minus solution
Rebound:             tCO2e, stated separately
Net effect:          second-order minus first-order
Attribution:         who claims the reduction, and why
Verification:        reviewer, date, scope
```

## Pitfalls

- **Deducting avoided emissions from the inventory.** Not allowed.
- **Comparing with an old product rather than a market baseline.** The baseline must describe what would otherwise happen.
- **Ignoring rebound.** Efficiency and cost savings can increase consumption.
- **Ignoring first-order emissions.** The network and devices have a footprint.
- **Claiming the customer's reduction.** Attribute it once and say so.
- **Using enablement to offset a missed target.** Targets apply to the inventory.

## Related documents

- [Category 11](10-cat11-use-of-sold-products.md)
- [Circular economy](14-circular-economy.md)
- [Transition plan components](18-transition-plan-components.md)
