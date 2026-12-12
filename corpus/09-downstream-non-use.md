---
id: S3-TEL-09
title: "Scope 3 Categories 9, 10, 12, 13 and 14: downstream emissions other than use"
level: applied
scope3_categories: [9, 10, 12, 13, 14]
telecom_segments: [mobile network operator, fixed network operator, tower company, device OEM]
methods: [activity-based, average-data, spend-based]
key_sources: [GHGP-S3, ITU-SUP57, ITU-SUP64, GSMA-CIRC, ITU-L1037, NGMN-ESR]
last_reviewed: 2026-12-03
status: v0.6
part: categories
order: 5
summary: "Covers Categories 9, 10, 12, 13 and 14: downstream transport, processing, end-of-life, leased assets and franchises, and why most telecoms report them as small or not relevant."
questions: ["Which downstream categories apply to a telecom?", "How should end-of-life treatment of sold devices be estimated?", "When can a category be excluded?"]
---

# Scope 3 Categories 9, 10, 12, 13 and 14: downstream emissions other than use

## Category 9: downstream transportation and distribution

**Definition.** Transportation and distribution of products sold by the reporting company between its operations and the end consumer, in vehicles and facilities not owned or controlled by the company, plus third-party warehousing. It covers transport the reporting company does not pay for, and transport paid by the customer. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Low. Devices and CPE are high-value and light. The category matters for retail networks, last-mile delivery and returns.

**Method.**

```text
emissions = mass x distance x tonne-km factor
           + warehousing energy (if third-party operated)
```

If the company sells through distributors, the transport from the distributor to the retailer may be in the distributor's inventory; document where the boundary sits.

## Category 10: processing of sold products

**Definition.** Emissions from the processing of intermediate products sold by the reporting company by third parties in the reporting year. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Negligible for operators and device sellers. It can apply to a component vendor that sells sub-assemblies to an equipment manufacturer. If the company sells finished products, Category 10 does not apply.

**Method.** Quantity of intermediate product sold x processing emission factor. Most telecom companies should screen it out with a written justification.

## Category 12: end-of-life treatment of sold products

**Definition.** Emissions from the waste disposal and treatment of products sold by the reporting company at the end of their life. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Low in absolute terms but important for circularity claims. Covers handsets, CPE, network equipment sold to other operators, packaging and batteries.

**Method.**

```text
emissions = units sold x average mass per unit (t) x treatment factor (kgCO2e per t)
```

Treatment routes: reuse, recycling, incineration, landfill. Use the actual take-back route where the company collects devices, and the country's average waste handling where it does not. ITU-T Supplement 57 recommends using actual treatment for equipment taken back, and country, regional or global averages for the rest. `[ITU-SUP57, Category 12, p. 64]`

Material to treatment is units sold multiplied by average mass per unit, converted with the mass identity; treatment emissions are that mass multiplied by the treatment-specific factor for the route actually used. Use a treatment-specific factor: recycling has a different profile from landfill or incineration.

**Watch-outs.** Recycling emissions are not netted against avoided virgin material. Avoided emissions from recovery are reported separately. Do not count collected devices twice, once in Category 5 and once in Category 12.

## Category 13: downstream leased assets

**Definition.** Emissions from the operation of assets owned by the reporting company and leased to other entities in the reporting year, not included in Scope 1 or Scope 2. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Low to medium. Examples:

- A TowerCo leases site capacity to operators; the operators' energy use is the TowerCo's Category 13.
- An operator leases space, power or cooling in its data centre to a tenant.
- An operator leases fibre or ducts to another operator.
- A landlord leases offices to tenants.

**Method.**

```text
Category 13 emissions = lessee energy consumption attributable to the leased asset x factor
```

Where the lessee's energy is not metered, allocate by floor area, rack capacity, power draw or a contractual share.

**Double-counting rule.** Category 13 (lessor) and Category 8 (lessee) describe the same energy from two sides. At least one party must report it in Scope 1-2, otherwise the emissions disappear from the combined value chain. Write the reporting responsibility into the lease. `[NGMN-ESR, §2.2, p. 15]`

## Category 14: franchises

**Definition.** Emissions from the operation of franchises in the reporting year, not included in Scope 1 or Scope 2. The minimum boundary is the franchisee's Scope 1 and 2 emissions. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Low. Retail stores, service points and dealer networks operated as franchises. If the operator owns the stores, their energy is Scope 1-2 and their purchased goods are Category 1.

**Method.**

```text
emissions = sum over franchisees (franchisee Scope 1+2)
```

Collect data through the franchise agreement, or estimate from store area and national benchmarks.

## Downstream double-counting map

| Activity | Seller's category | Buyer's category | Risk |
|---|---|---|---|
| Device sold to customer | Category 11 (use), 12 (end-of-life) | Customer's Scope 2 for charging | Cross-entity double count is expected |
| Network equipment sold to operator | Category 11 (use-phase energy) | Buyer's Scope 2 | Define whose number is which |
| Tower capacity leased | Category 13 | Lessee's Category 8 or Scope 1-2 | "Disappearing" emissions if neither reports Scope 1-2 |
| Colocation space leased | Category 13 | Tenant's Scope 2 or Category 8 | Contract must state metering and reporting |
| Franchise store | Category 14 | Franchisee's Scope 1-2 | Franchisee may also report to another parent |

Double counting **across** companies is unavoidable: the same tonne appears in several inventories. Double counting **within** one inventory is an error. The distinction matters for targets: each company can only reduce what it controls or influences.

## Related documents

- [Category 11](10-cat11-use-of-sold-products.md)
- [Circular economy](14-circular-economy.md)
- [Scopes and boundaries](01-scopes-boundaries-consolidation.md)
- [Calculation recipes](20-calculation-recipes.md)
