---
id: S3-TEL-10
title: "Scope 3 Category 11: use of sold products"
level: applied
scope3_categories: [11]
telecom_segments: [mobile network operator, fixed network operator, device OEM, equipment vendor]
methods: [average use profile, supplier data, customer data]
key_sources: [GHGP-S3, GHGP-ICT, ITU-SUP57, ECO-RATING, JRC-2020, GSMA-MNZ-2026]
last_reviewed: 2026-12-03
status: v0.6
part: categories
order: 6
summary: "Covers Category 11 use of sold products, including devices, customer premises equipment and the use-phase assumptions that drive the result."
questions: ["What is the Category 11 boundary for a telecom?", "How should device lifetime and use profiles be chosen?", "What is the difference between Category 11 and enablement?"]
---

# Scope 3 Category 11: use of sold products

## Definition

Category 11 covers the direct use-phase emissions of sold products over their expected lifetime. For products that consume energy directly — handsets, routers, set-top boxes, network equipment — this means the electricity or fuel consumed during use. `[GHGP-S3, §5.5, Category 11]`

The category is about products the company sells, not about the company's own operations. For a network operator, the electricity used by its own network is Scope 2; the electricity used by devices and CPE it sells is Category 11. Confusing the two inflates the inventory and double counts.

## What counts for telecom

| Sold item | In Category 11? | Why |
|---|---|---|
| Mobile handsets and tablets | Yes | Charging energy over the device's life |
| Routers, set-top boxes, optical network terminals | Yes | Continuous use, often 24/7 |
| IoT devices and smart meters sold or bundled | Yes | Energy use over lifetime, often low power but long life |
| Network equipment sold to another operator | Yes | The buyer's network energy use |
| Equipment leased to customers | Depends on the contract | If the operator retains control and reports the energy, it may be Scope 2 or Category 13; if the customer operates it, Category 11 |
| Connectivity service (voice, data) | Generally no | The network energy is the operator's Scope 2; the customer's use of the service is not a product use phase |
| Cloud and hosting service | Generally no in Category 11 | Data-centre energy is the provider's Scope 1-2; the customer reports purchased cloud in Category 1 |

ITU-T Supplement 57 describes Category 11 for telecom operators as the operation of products and services, including support equipment for power supply and cooling. It should be read together with the GHG Protocol: the operator's own network remains Scope 2. `[ITU-SUP57, Category 11, p. 58]` `[GHGP-S3, §5.5, Category 11]` The GHG Protocol ICT Sector Guidance treats a telecommunications network service as a product system with a functional unit and a defined boundary, which is the right frame when equipment is sold to another operator. `[GHGP-ICT, ch. 2, §2.3]`

## Methods

### Average use profile

```text
emissions per unit = average power (kW) x annual hours of use x lifetime (years)
                     x grid emission factor (kgCO2e/kWh)
total = units sold x emissions per unit
```

Use measured or label power where available, not nameplate maximum. Account for standby and network standby.

### Supplier or test data

Use the product's energy label, a test report or a supplier lifecycle assessment. For CPE, ask the vendor for average power in the field, not laboratory peak.

### Customer data

For equipment sold to other operators, use the customer's measured network energy where the contract allows. This is the most accurate method and the hardest to obtain.

### Lifetime and use assumptions

| Product | Typical lifetime assumption | Key assumption to disclose |
|---|---|---|
| Smartphone | 2-5 years | Replacement cycle, charging behaviour |
| Router or set-top box | 3-7 years | Hours powered per day, standby power |
| IoT sensor | 5-10 years | Duty cycle, battery chemistry |
| Network equipment | 5-10 years | Utilisation, cooling overhead |

These are modelling choices, not universal constants. State them and keep them stable across years.

## Worked example (illustrative)

An operator sells 100,000 set-top boxes. Each draws 8 W on average, runs 24 hours a day, lasts 5 years, and the grid factor is 0.25 kgCO2e/kWh.

```text
annual energy per unit = 0.008 kW x 8,760 h = 70.08 kWh
lifetime energy        = 70.08 kWh x 5 = 350.4 kWh
emissions per unit     = 350.4 kWh x 0.25 kgCO2e/kWh = 87.6 kgCO2e
total                  = 100,000 x 87.6 kg = 8,760,000 kgCO2e = 8,760 tCO2e
```

The inputs are invented. A real calculation would use the field power profile, including standby and active modes, and a country-specific grid factor.

## Why device use is often smaller than manufacturing

For smartphones, manufacturing dominates the lifecycle footprint. The Joint Research Centre's baseline found 77.2 kgCO2e per device over 4.5 years, with materials and manufacturing at about 76% and use at about 11%. `[CORDELLA-2021, §3.1.1, Figure 2]` The underlying JRC assessment reports the same baseline and gives the stage contributions in Table 30; the peer-reviewed article is cited for the figures because it is openly accessible. `[JRC-2020, §5.4.1.1, Table 30]` Eco Rating's 2025 statistics report a lifecycle profile of roughly 74% raw materials and manufacturing, 19% use and maintenance, 6% transport and 1% end-of-life. `[ECO-RATING, p. 21]` UNCTAD similarly notes that around 80% of a smartphone's lifecycle impact comes from manufacturing. `[UNCTAD-DER-2024, ch. III, p. 72]`

For always-on CPE, the balance shifts: a router that runs for years can consume more energy than was embodied in its manufacture. This is why Category 11 matters more for CPE than for handsets.

## Reduction levers

1. **Efficient CPE**: lower active and standby power, efficient power supplies.
2. **Power management**: automatic standby, scheduled shutdown, sleep modes.
3. **Longer life**: repairable, updatable devices, modular CPE.
4. **Right-sizing**: avoid over-specified equipment.
5. **Grid decarbonisation**: the same kWh becomes cleaner over time; this is exogenous to the product but affects the reported number.
6. **Customer engagement**: encourage settings that reduce energy use.

Do not claim a reduction from shifting energy to the customer. If the product uses less energy, Category 11 falls; if the customer uses it less, the same.

## Pitfalls

- **Including the operator's own network energy.** That is Scope 2.
- **Using nameplate power.** It overstates real use, often by a large factor.
- **Ignoring standby.** Always-on devices spend most of their time in low-power states, but standby still counts.
- **Assuming a single grid factor globally.** Use country-specific factors.
- **Changing lifetime assumptions to lower the number.** Disclose the assumption and keep it consistent; a change is a methodology change.
- **Double counting leased equipment.** Decide whether the operator or the customer reports the use phase, and write it into the contract.
- **Counting devices sold by third parties.** Only products the company sells belong in its Category 11.

## Related documents

- [Telecom value chain](00-telecom-value-chain.md)
- [Circular economy](14-circular-economy.md)
- [Network energy efficiency](12-network-energy-efficiency.md)
- [Calculation recipes](20-calculation-recipes.md)
