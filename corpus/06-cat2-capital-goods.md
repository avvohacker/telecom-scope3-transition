---
id: S3-TEL-06
title: "Scope 3 Category 2: capital goods"
level: applied
scope3_categories: [2]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, ITU-SUP57, GSMA-MNZ-2026, WORLD-BANK-GREENTEL]
last_reviewed: 2026-12-05
status: v0.6
part: categories
order: 2
summary: "Covers Category 2 capital goods, including network equipment, buildings, data-centre hardware and the rule that emissions are counted in the year of acquisition."
questions: ["What is a capital good for a telecom?", "Can capital goods emissions be depreciated?", "How should construction and infrastructure be treated?"]
---

# Scope 3 Category 2: capital goods

## Definition

Category 2 covers the extraction, production and transportation of capital goods purchased or acquired by the reporting company in the reporting year. The minimum boundary is cradle-to-gate. `[GHGP-S3, §5.5, Category 2]`

Capital goods are final goods with a useful life of more than one year that the company uses to produce goods or provide services. For telecom: radio sites, antennas, baseband units, fibre and cable, ducts and civil works, data-centre equipment, buildings, vehicles and test equipment.

Category 2 is about 15% of operator Scope 3 in the GSMA 2026 analysis, second only to Category 1. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`

## Category 1 or Category 2?

| Test | Category 1 | Category 2 |
|---|---|---|
| Capitalised on the balance sheet with a life over one year | No | Yes |
| Consumed or expensed in the year | Yes | No |
| Example | Spare parts, repairs, devices for resale | New radio site, fibre build, data-centre fit-out |
| Counting rule | Year of purchase | Year of acquisition, once |

The GHG Protocol does not permit depreciating capital goods emissions over their useful life. A fibre build is counted in the year it is acquired, even though it will operate for decades. `[GHGP-S3, §5.5, Category 2, Box 5.4]`

## What belongs in Category 2 for telecom

| Asset | Typical method | Notes |
|---|---|---|
| Radio access network equipment | Supplier PCF or average per site | Radio units, baseband, antennas, power systems |
| Fibre and copper cable | Average factor per km or per tonne | Include cable, ducts and trenches separately |
| Civil works | Average factor per cubic metre of concrete or per km | Often the largest embodied component of a fibre build |
| Data-centre equipment | Supplier PCF or spend-based | Servers, cooling, UPS, generators |
| Buildings and fit-out | Average factor per square metre | Offices, exchanges, stores |
| Vehicles | Average factor per vehicle or per kg | Fleet electrification changes use-phase, not embodied much |
| Network sharing contribution | Allocation of shared asset | Use the sharing agreement and ITU-T Supplement 64 |

Spectrum licences are intangible assets and are not goods; they do not belong in Category 2. `[GHGP-S3, §5.5, Category 2]`

## Methods

### Supplier-specific

Use a product carbon footprint or an EPD per asset. For network equipment, ask for a cradle-to-gate footprint per configured unit, including the radio unit, baseband and power supply.

```text
Category 2 emissions = sum over assets (units acquired x cradle-to-gate footprint)
```

### Average-data

Use asset-class factors:

```text
macro site embodied emissions = number of sites x factor per site type
fibre emissions             = km of cable x factor per km
concrete emissions          = m3 of concrete x factor per m3
```

Asset-class factors are broad. Separate 4G and 5G sites, urban and rural, lattice and rooftop, because steel and concrete quantities differ.

### Spend-based

Use EEIO factors for the construction and equipment sectors. Suitable for the long tail of small capital purchases, not for a major rollout.

### Hybrid

Supplier data for radio and data-centre equipment, average factors for civil works, spend-based for miscellaneous assets. This is the usual approach.

## Sharing, transfers and leases

- **Shared sites.** Allocate the embodied emissions of shared infrastructure according to the sharing agreement. ITU-T Supplement 64 describes allocation by ownership and control: under equity or financial control, owners bear passive-infrastructure emissions; under operational control, emissions are shared proportionally. `[ITU-SUP64, §10]`
- **Acquired assets.** A used asset bought from another operator is a capital good acquired in the year, even if another company counted its manufacture earlier. Double counting across companies is inherent in value-chain accounting.
- **Finance leases.** If the company capitalises the asset, treat it as a capital good and disclose the treatment. If it is an operating lease, the asset is likely Category 8 for the lessee.
- **Decommissioning and transfers out.** Removing an asset does not create a negative Category 2 entry. Report disposals in Category 5 or 12 as appropriate.

## Worked example (illustrative)

An operator builds 500 macro sites and 2,000 km of fibre in a year.

```text
Macro sites: 500 x 12 tCO2e per site        = 6,000 tCO2e
Fibre:       2,000 km x 1.5 tCO2e per km    = 3,000 tCO2e
Civil works: 8,000 m3 concrete x 0.28 tCO2e/m3 = 2,240 tCO2e
Category 2 total                            = 11,240 tCO2e
```

The factors are invented for illustration. A real assessment separates equipment, cable, ducts, trenches and reinstatement, and uses country-specific concrete and steel factors.

## Reduction levers

1. **Build less**: share infrastructure, use existing ducts, prefer refurbished equipment.
2. **Build lighter**: higher-capacity equipment per site, remote radio units, lower-steel designs.
3. **Lower-carbon materials**: cement replacements, recycled steel, supplier EPDs.
4. **Design for disassembly and reuse**: modular shelters, standard racks, recoverable cable.
5. **Right-size**: avoid over-provisioning capacity that is never used.
6. **Refurbish instead of replace**: remanufactured radio units and power systems.

The World Bank's telecom greening guide notes a growing secondary market for refurbished network equipment, including basebands, radio modules, batteries, rectifiers and power equipment. `[WORLD-BANK-GREENTEL, p. 13]`

## Pitfalls

- **Double counting with Category 1** when equipment is expensed in one year and capitalised in another. Fix the capitalisation policy and apply it consistently.
- **Counting maintenance as capital.** Routine repairs are Category 1; replacements that extend life may be capital.
- **Attributing the whole tower** when only part of the capacity is used. Allocate by sharing agreement.
- **Ignoring civil works.** Concrete and steel can dominate a fibre or site build.
- **Mixing acquisition year and construction year.** Count when the asset is acquired, and disclose multi-year projects.
- **Using a spend factor for a strategic rollout.** EEIO factors cannot distinguish a modern efficient site from an old design.

## Related documents

- [Category 1](05-cat1-purchased-goods-services.md)
- [Network energy efficiency](12-network-energy-efficiency.md)
- [Circular economy](14-circular-economy.md)
- [Calculation recipes](20-calculation-recipes.md)
