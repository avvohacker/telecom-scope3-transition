---
id: S3-TEL-14
title: "Circular economy: reducing waste and recovering resources"
level: applied
scope3_categories: [1, 2, 5, 12]
telecom_segments: [mobile network operator, fixed network operator, device OEM, equipment vendor]
methods: [activity-based, take-back metrics, lifetime extension]
key_sources: [GSMA-CIRC, ITU-L1024, ITU-EWASTE-2025, WORLD-BANK-GREENTEL, ECO-RATING, DT-CR-2025, ITU-L1037]
last_reviewed: 2026-12-03
status: v0.6
part: levers
order: 3
summary: "Covers circular economy levers: lifetime extension, refurbishment, reuse, take-back, e-waste and the Scope 3 categories they affect."
questions: ["Which circular economy actions reduce Scope 3 emissions?", "How should refurbished equipment be accounted for?", "What happens at end of life?"]
---

# Circular economy: reducing waste and recovering resources

## Why circularity matters for Scope 3

Most of a telecom operator's footprint is embodied in equipment and devices. Circular practices reduce emissions by:

1. **Avoiding new production** (Category 1 and 2), which is the largest effect.
2. **Extending useful life**, which spreads embodied emissions over more years of service.
3. **Recovering materials**, which reduces waste (Category 5) and end-of-life emissions (Category 12), and avoids virgin material production elsewhere.

The first two are demand-side reductions inside the company's inventory. The third is mostly an avoided-emissions story that is reported separately. See [Enablement](21-enablement-avoided-emissions.md).

## The hierarchy

| Step | Telecom example | Emissions effect |
|---|---|---|
| Refuse | Avoid selling a device with a redundant charger; virtualise a network function | Avoided Category 1 and 2 |
| Reduce | Fewer SKUs, smaller packaging, higher-capacity equipment | Lower Category 1 and 2 |
| Reuse | Second-life handsets, redeployed network equipment | Avoided manufacturing; Category 1 falls |
| Repair | Screen and battery replacement, modular CPE | Extends life; lower annualised footprint |
| Refurbish | Factory refurbishment of phones, routers, radio units | Avoided manufacturing; quality assured |
| Repurpose | Network equipment redeployed to another site or market | Avoided Category 2 |
| Recycle | Material recovery from e-waste | Lower Category 12; avoided virgin material |
| Dispose | Landfill or incineration | Least preferred |

## Device take-back

GSMA's circularity commitment, signed by 17 leading operators as of December 2025, sets two targets for 2030:

- Collected used mobile devices must amount to at least **20%** of new mobile devices distributed directly to customers.
- **100%** of devices collected through take-back schemes must be repaired, reused or transferred to controlled recycling organisations. `[GSMA-CIRC, "Targets"]`

These targets define the metrics. The emissions benefit comes from the devices that are refurbished and resold rather than newly manufactured.

Deutsche Telekom reports 2,451,124 fixed-line devices refurbished and 224,077 mobile devices refurbished in 2025, and operates an internal marketplace, the Telekom Equipment Exchange, for reusable network technology across the group. `[DT-CR-2025, "Circular economy", p. 58]`

## Network equipment

Refurbished network equipment is a growing secondary market. Operators procure used or remanufactured basebands, radio modules, batteries, rectifiers and power equipment. `[WORLD-BANK-GREENTEL, p. 13]` The emissions logic is straightforward: a refurbished radio unit avoids the embodied emissions of a new one, provided it delivers the required performance and reliability.

Practical requirements:

- Test and warranty regimes equivalent to new equipment.
- Configuration management so refurbished units fit the network.
- Supplier contracts that allow repair and return.
- A decommissioning process that recovers equipment before scrap.

## Lifetime extension

ITU-T L.1024 estimates that extending the lifetime of desktops, laptops and Wi-Fi modems by five years could avoid 80–160 MtCO2e globally, and that reusing all Wi-Fi modems produced could avoid around 10–20 MtCO2e per year. `[ITU-L1024, Tables 29-30, p. 20]` The numbers are global estimates, not operator-specific, but the direction is robust: for energy-efficient devices, manufacturing dominates the lifecycle, so lifetime is the main lever.

Eco Rating data show that raw materials and manufacturing account for about 74% of a smartphone's global warming potential, with use and maintenance at about 19%, transport at 6% and end-of-life at 1%. `[ECO-RATING, p. 21]` Longer life therefore reduces annualised emissions even if the device becomes slightly less efficient with age.

## E-waste and regulation

The International Telecommunication Union reports that 81 countries have adopted e-waste legislation and 67 include extended producer responsibility (EPR) provisions. Countries with well-enforced rules report collection rates of up to 25%, against negligible rates where no legislation exists. `[ITU-EWASTE-2025, p. 2]`

EPR shifts responsibility to producers for collection and treatment. Operators and OEMs should map their obligations by country, including take-back targets, reporting and controlled recycling. ITU-T L.1037 sets requirements for collection, transport, storage, dismantling, valorisation and final disposal, including transboundary movements and environmentally sound management. `[ITU-L1037, §8]`

## Metrics

| Metric | Definition | Use |
|---|---|---|
| Take-back rate | Devices collected / new devices distributed | GSMA target: at least 20% by 2030 |
| Processing rate | Devices repaired, reused or controlled-recycled / devices collected | GSMA target: 100% |
| Collection rate | Devices collected / devices put on market (including historical stock) | Regulatory reporting |
| Reuse rate | Devices resold or redeployed / devices collected | Circular performance |
| Recycled content | Recycled material mass / total material mass | Procurement specification |
| Average device lifetime | Years in service before retirement | Category 11 and 1 modelling |
| Electronics disposal efficiency (EDE) | Responsibly disposed weight / total disposed weight | Waste management |
| Refurbishment volume | Units refurbished per year | Operational KPI |

Define each metric precisely. A take-back rate can be calculated against devices sold, devices distributed, or devices returned; the choice changes the number.

## Accounting treatment

| Practice | Where it appears | Note |
|---|---|---|
| Buy refurbished equipment instead of new | Category 1 or 2, lower quantity | The avoided manufacturing is not a separate negative line |
| Extend device life | Category 1 and 11 fall over time | Show the assumption in the model |
| Take back devices | Category 12 for end-of-life treatment | Category 5 only for operational waste, not sold products |
| Recycle materials | Category 12 treatment emissions | Avoided virgin material is reported separately |
| Redeploy network equipment | Category 2 avoided purchase | No double count with the original acquisition year |
| Packaging reduction | Category 1 or 5 | Depends on whether packaging is purchased or waste |

## Pitfalls

- **Claiming avoided emissions as a reduction.** Recovery of materials avoids emissions elsewhere; that is separate from the inventory.
- **Double counting take-back.** A collected device is not operational waste; it belongs in Category 12 if it was sold.
- **Counting refurbished units as new.** Use the actual quantity and footprint of the refurbished unit, not a new-unit factor.
- **Ignoring rebound.** Cheaper refurbished devices can increase total consumption.
- **Assuming recycling recovers everything.** Material recovery rates vary by metal and process.
- **Weak quality assurance.** A refurbished device that fails early creates a second replacement and erodes the benefit.

## Related documents

- [Category 1](05-cat1-purchased-goods-services.md)
- [Category 2](06-cat2-capital-goods.md)
- [Category 11](10-cat11-use-of-sold-products.md)
- [Category 12](09-downstream-non-use.md)
- [Supplier engagement](15-supplier-engagement.md)
