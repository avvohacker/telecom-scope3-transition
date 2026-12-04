---
id: S3-TEL-08
title: "Scope 3 Categories 4-8: transport, waste, travel, commuting and leased assets"
level: applied
scope3_categories: [4, 5, 6, 7, 8]
telecom_segments: [mobile network operator, fixed network operator, tower company, equipment vendor]
methods: [activity-based, average-data, spend-based]
key_sources: [GHGP-S3, ITU-SUP57, ITU-SUP64, NGMN-ESR, DESNZ-2026]
last_reviewed: 2026-12-03
status: v0.6
part: categories
order: 4
summary: "Covers Categories 4-8: upstream transport, waste, business travel, employee commuting and upstream leased assets, with telecom-specific boundary questions."
questions: ["Which activities belong in Categories 4-8?", "How should network-sharing and leased sites be treated?", "When is a Category 8 emission also in Category 1 or 2?"]
---

# Scope 3 Categories 4-8: other upstream categories

These categories are usually smaller than Categories 1, 2 and 11, but they are easy to measure and often reveal quick wins. They also matter for completeness: an inventory that ignores them is visibly partial.

## Category 4: upstream transportation and distribution

**Definition.** Transportation and distribution of products purchased by the reporting company between its tier-1 suppliers and its own operations, plus third-party transportation and distribution services purchased by the company, in vehicles and facilities not owned or controlled. Includes inbound logistics, outbound logistics paid by the company, and transport between own facilities. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Low to medium. Network equipment and devices are high-value and relatively light, so freight emissions per unit of spend are lower than for bulk commodities. Inbound freight from Asia to Europe, warehousing and reverse logistics still add up.

**Methods.**

```text
emissions = mass (tonnes) x distance (km) x factor (kgCO2e per tonne-km)
or
emissions = spend x freight EEIO factor (when quantities are unavailable)
```

Include warehousing energy if the warehouse is operated by a third party. Exclude transport paid for and controlled by the supplier, which sits in the supplier's own inventory and is embedded in the cradle-to-gate footprint.

**Data.** Bills of lading, freight invoices, shipment weights, distance tables, carrier emission reports.

## Category 5: waste generated in operations

**Definition.** Disposal and treatment of waste generated in the reporting year in facilities not owned or controlled by the company. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Low, but visible and linked to circularity. Typical streams: packaging, cable offcuts, decommissioned network equipment, batteries, contaminated equipment, construction and demolition waste, office waste.

**Methods.**

```text
emissions = waste mass by treatment route (tonnes) x treatment factor
```

Treatment routes: recycling, composting, incineration with or without energy recovery, landfill, hazardous waste treatment. Use contractor data where available; otherwise estimate from purchase and disposal records.

**Watch-outs.** Equipment sent for refurbishment is not waste; it is prepared for reuse. Waste from construction is often reported by the contractor, not the operator. Do not count the same tonne in Category 5 and Category 12.

## Category 6: business travel

**Definition.** Transportation of employees for business-related activities in vehicles owned or operated by third parties, such as aircraft, trains, buses and cars. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Low. Air travel usually dominates. Company-owned or leased vehicles are Scope 1, not Category 6.

**Methods.**

```text
air:    passenger-km x factor by cabin class (and optionally radiative forcing)
rail:   passenger-km x factor
car:    vehicle-km x factor, or fuel x factor
hotel:  room-nights x factor (optional but common)
```

**Data.** Travel management company reports, expense claims, airline mileage, rail bookings. Apply a radiative forcing multiplier only if your methodology states it; keep the choice consistent.

## Category 7: employee commuting

**Definition.** Transportation of employees between their homes and worksites in vehicles not owned or operated by the reporting company. Teleworking may be included. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Low to medium, depending on headcount and commuting patterns.

**Methods.**

```text
emissions = employees x average commuting distance x mode share x factor x working days
```

Use an annual survey for mode share and distance. Where no survey exists, use a national or city average and flag the proxy. Teleworking estimates combine home energy use and avoided commuting; the two must not be double counted.

**Watch-outs.** Company cars are Scope 1. Employee-owned vehicles used for business travel are Category 6, not Category 7. Electric vehicle charging at home is part of the employee's Scope 2, not the employer's.

## Category 8: upstream leased assets

**Definition.** Emissions from the operation of assets leased by the reporting company in the reporting year and not included in Scope 1 or Scope 2. The minimum boundary is the operation of the asset; cradle-to-gate emissions may be included. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Medium to high. Leased towers, leased IT equipment, leased offices, leased vehicles and leased data-centre capacity.

**Methods.**

```text
emissions = leased asset energy consumption x factor
           + optional cradle-to-gate emissions of the asset
```

For a tower lease, the split matters:

| Arrangement | Who reports site energy | Where the operator reports it |
|---|---|---|
| Operator operates the site | Operator | Scope 1-2 |
| TowerCo operates the site | TowerCo | Operator reports Category 8 service emissions |
| Shared site, operator-operated | Operator, allocated share | Scope 1-2 for its share |
| Shared site, TowerCo-operated | TowerCo | Category 8 for the leased share |

ITU-T Supplement 64 sets out allocation by sharing mode and consolidation approach. Under equity or financial control, owners bear passive-infrastructure emissions; under operational control, emissions are shared proportionally, often by equipment electricity use. `[ITU-SUP64, §10]`

**Contract clause.** State in the lease who measures, who reports and how the share is calculated. Without it, emissions can disappear between lessor and lessee. `[NGMN-ESR, §2.2, p. 15]`

**Watch-outs.** Category 8 and Category 13 are mirror images. If the TowerCo reports the asset under Category 13 and the operator under Category 8, and neither reports Scope 1-2, the emissions vanish from the combined total. See [Downstream categories](09-downstream-non-use.md).

## Materiality and effort

| Category | Typical materiality | Effort | Recommended approach |
|---|---|---|---|
| 4 | Low-medium | Low | Carrier or freight invoice data |
| 5 | Low | Low | Waste contractor data |
| 6 | Low | Low | Travel management report |
| 7 | Low-medium | Medium | Annual survey, refreshed every 2-3 years |
| 8 | Medium-high | Medium | Lease register, contracts, submetering |

## Related documents

- [Scopes and boundaries](01-scopes-boundaries-consolidation.md)
- [Downstream categories](09-downstream-non-use.md)
- [Calculation recipes](20-calculation-recipes.md)
