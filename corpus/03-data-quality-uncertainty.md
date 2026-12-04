---
id: S3-TEL-03
title: "Data quality, uncertainty and screening"
level: foundational
scope3_categories: [1, 2, 3, 8, 11, 15]
telecom_segments: [mobile network operator, fixed network operator, equipment vendor, device OEM]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, GHGP-S3-GUIDE, GHGP-FAQ, ITU-SUP57]
last_reviewed: 2026-12-03
status: v0.5
part: foundations
order: 4
summary: "Explains screening, data quality, uncertainty and the evidence needed to choose between supplier-specific, average-data and spend-based methods."
questions: ["How should a telecom screen its Scope 3 inventory?", "What makes emissions data good enough?", "How should uncertainty be reported?"]
---

# Data quality, uncertainty and screening

## The five data quality indicators

The Scope 3 Standard defines five indicators. They are dimensions of representativeness, not a single score. `[GHGP-S3, §7.3]`

| Indicator | Question it answers |
|---|---|
| Technological representativeness | Does the data reflect the actual technology used? |
| Temporal representativeness | Does it reflect the actual year or age of the activity? |
| Geographical representativeness | Does it reflect the actual country, region or site? |
| Completeness | Does it cover all relevant sites and normal fluctuations? |
| Reliability | Are the sources, collection methods and verification dependable? |

The standard provides an example scoring rubric in Box 7.2: data from the same technology, less than three years old, from the same area, covering all relevant sites and verified by measurement scores best; data from a different technology, older than ten years or from a different area scores worst. `[GHGP-S3, §7.3]` The scoring is judgemental and must be documented.

## A practical scoring rubric

The rubric below is a working aid, not a replacement for the standard. Score each dimension from 1 (best) to 5 (worst), then report the profile rather than a single average.

| Score | Technology | Vintage | Geography | Completeness | Reliability |
|---|---|---|---|---|---|
| 1 | Same technology and generation | Same reporting year | Same country and grid region | All sites, full year | Metered and verified |
| 2 | Similar technology | 1-2 years old | Same country | More than 90% of sites | Metered, not verified |
| 3 | Different technology, same category | 3-5 years old | Similar market | 75-90% of sites | Calculated from invoices |
| 4 | Broad category average | 5-10 years old | Regional average | 50-75% of sites | Estimated from spend |
| 5 | Generic global average | Older than 10 years | Global average | Less than 50% of sites | Assumption, no documentation |

## Primary versus secondary data

**Primary data** comes from a specific supplier or activity in the value chain: a product carbon footprint, a supplier's allocated emissions, metered electricity, litres of diesel, invoices with quantities.

**Secondary data** is not specific: industry averages, spend-based factors from environmentally extended input-output (EEIO) models, literature values.

The GHG Protocol notes that more specific data is not automatically more accurate. A supplier-specific footprint with a truncated boundary can be worse than a well-matched industry average. `[GHGP-S3-GUIDE, "Data quality"]` Judge specificity and accuracy separately.

A useful hierarchy for telecom procurement:

1. Supplier product carbon footprint, verified, cradle-to-gate, matching the purchased model.
2. Supplier product carbon footprint, unverified, matching the model.
3. Supplier average footprint for a product family.
4. Industry average for the equipment class.
5. Spend-based estimate using an EEIO factor.

Move down the hierarchy only when the data above is unavailable, and record why.

## Where uncertainty comes from

| Source | Telecom example | Mitigation |
|---|---|---|
| Parameter uncertainty | Diesel consumption estimated from run-hours rather than metered | Install metering or use generator logs |
| Model uncertainty | Spend-based factor does not reflect the actual equipment mix | Replace with physical data over time |
| Allocation uncertainty | Shared site energy split between two operators | Contractual allocation formula; sub-metering |
| Boundary uncertainty | Supplier footprint excludes upstream mining | Request cradle-to-gate and check the boundary |
| Temporal mismatch | Device footprint from a 2022 model used for 2026 sales | Request current model data |
| Unit errors | Gross versus net calorific value; kWh versus MWh | Unit checks in the calculation tool |

Do not invent a single percentage uncertainty. Describe the dominant sources and, where possible, provide a range from a sensitivity test (for example, low and high activity data with the same factor).

## Screening

Screening is a rough first estimate used to decide where to invest measurement effort. It should be:

- **Fast.** Use spend data, headcount, floor area, fleet lists and equipment counts.
- **Documented.** Record the method, factor source and year.
- **Explicitly provisional.** Label it a screening estimate in any internal report.
- **Replaced.** Set a date by which the largest categories move to a better method.

A screening exercise typically takes days, not months. The output is a ranked list of categories and a data improvement plan.

## Materiality thresholds

Define thresholds in a policy. A workable structure:

| Threshold | Consequence |
|---|---|
| Category above 5% of total Scope 3 | Supplier-specific or activity-based method required; annual refresh |
| Category 1-5% | Average-data method acceptable; refine every two years |
| Category below 1% | Estimate and disclose; review annually |
| Any excluded category | Written justification and estimated size |

Thresholds are a management tool, not a GHG Protocol requirement. The requirement is to include all relevant emissions and justify exclusions. `[GHGP-S3, §7.3]`

## Data quality documentation template

For each category, record:

1. **Method**: supplier-specific, average-data, spend-based or hybrid.
2. **Activity data**: source system, owner, unit, coverage, vintage.
3. **Emission factors**: source, geography, year, unit basis.
4. **Allocation**: formula and rationale (especially shared sites and multi-product suppliers).
5. **Completeness**: share of spend or activity covered by primary data.
6. **Quality score**: the five indicators.
7. **Known limitations**: what the number does not capture.
8. **Improvement action**: owner and date.

This template is the backbone of assurance readiness. See [Measurement workflow](19-measurement-workflow.md).

## Telecom-specific data gaps

- **Device footprints**: not every model has a published footprint; sales mix changes yearly.
- **Network equipment**: vendors publish corporate emissions more often than product footprints.
- **Tower energy**: sub-metering is uncommon on shared sites; allocation relies on contracts.
- **Cloud and content**: supplier emissions are allocated by spend or usage, not by service.
- **CPE in the field**: installed base and average power are estimated, not measured.
- **Repair and refurbishment**: data sits with service partners, not procurement.

Each gap should appear in the improvement plan with an owner. An honest gap is better than a false precision.
