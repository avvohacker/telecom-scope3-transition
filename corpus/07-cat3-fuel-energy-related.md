---
id: S3-TEL-07
title: "Scope 3 Category 3: fuel- and energy-related activities"
level: applied
scope3_categories: [3]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: [activity-based, supplier-specific]
key_sources: [GHGP-S2, GHGP-S3, ITU-SUP57, DESNZ-2026, IEA]
last_reviewed: 2026-12-05
status: v0.6
part: categories
order: 3
summary: "Covers Category 3 fuel- and energy-related activities: upstream fuel, transmission and distribution losses, and the parts that are easy to omit."
questions: ["What belongs in Category 3?", "How are transmission and distribution losses calculated?", "How does Category 3 differ from Scope 1 and Scope 2?"]
---

# Scope 3 Category 3: fuel- and energy-related activities

## Definition

Category 3 covers emissions related to the production of fuels and energy purchased and consumed by the reporting company that are not already included in Scope 1 or Scope 2. It has four components:

1. Extraction, production and transportation of fuels consumed (well-to-tank, WTT).
2. Extraction, production and transportation of fuels used to generate purchased electricity, heat, steam or cooling (electricity WTT).
3. Transmission and distribution (T&D) losses of purchased electricity.
4. Upstream emissions of electricity sold to tenants or customers, where the company resells electricity. `[GHGP-S3, §5.5, Category 3]` `[ITU-SUP57, Category 3]`

Category 3 is closely linked to Scope 1 and 2: every unit of energy has an upstream chain.

## What is not in Category 3

- **Combustion emissions** of fuels. Those are Scope 1.
- **Generation emissions** of purchased electricity. Those are Scope 2.
- **Upstream emissions of purchased goods**, which sit in Category 1 or 2.
- **Refrigerant leakage**, which is Scope 1.

## Calculation

```text
Category 3 = WTT of fuels consumed
           + WTT of purchased electricity
           + T&D losses of purchased electricity
           + upstream emissions of electricity resold
```

Per energy carrier:

```text
WTT emissions (kgCO2e) = activity (litres or kWh) x WTT factor
T&D losses (kgCO2e)    = electricity consumed (kWh) x loss factor
```

## Applying the factors

The UK 2026 DESNZ factors are 0.03682 kgCO2e per kilowatt-hour for electricity well-to-tank, 0.01299 kgCO2e per kilowatt-hour for transmission and distribution losses, and 0.61101 kgCO2e per litre for diesel well-to-tank `[DESNZ-2026, "WTT- fuels", "WTT- UK electricity" and "Transmission and distribution" worksheets]`.

For each energy carrier, well-to-tank emissions are activity multiplied by the upstream factor, and transmission and distribution losses are purchased electricity multiplied by the loss factor. The UK 2026 DESNZ values are the electricity well-to-tank factor, the transmission and distribution loss factor and the diesel well-to-tank factor cited in the calculation section; apply them to the reporting year's metered activity. Use the current DESNZ, IEA or national set for the reporting year. `[DESNZ-2026, "WTT- fuels", "WTT- UK electricity" and "Transmission and distribution" worksheets]` `[IEA, Emissions Factors 2025]`

## Interaction with Scope 2 methods

| Situation | Scope 2 | Category 3 |
|---|---|---|
| Grid electricity, location-based | Generation factor x kWh | WTT + T&D losses |
| Grid electricity, market-based with certificates | Residual mix or instrument factor x kWh | WTT + T&D losses, treatment disclosed |
| Renewable PPA, market-based | Near zero for the contracted volume | Losses and any upstream chain outside the instrument boundary |
| On-site solar consumed | No Scope 2 (not purchased) | No combustion; panel manufacturing is Category 2 or 1 |
| On-site diesel generator | No Scope 2; combustion is Scope 1 | WTT of diesel |
| Electricity resold to tenants | The tenant reports Scope 2 | The reseller reports upstream emissions and losses in Category 3 |

`[GHGP-S2, ch. 6]` `[ITU-SUP57, Category 3]`

Two rules prevent double counting:

1. If you use a **consumed** electricity factor that already includes T&D losses, do not add a separate loss line.
2. If you use a **generated** factor, add T&D losses separately in Category 3.

## Renewable electricity and Category 3

Market-based instruments change the attribution of generation emissions, not the physical fact that electricity travels through the grid. T&D losses remain associated with delivered electricity. The GHG Protocol Scope 2 Guidance sets quality criteria for instruments; the upstream fuel chain and losses are handled in Category 3 regardless of the instrument. Disclose how the boundary of the instrument interacts with losses. `[GHGP-S2, §7.5]`

For on-site renewable generation, there is no purchased electricity and no combustion. The embodied emissions of the panels, inverters and batteries belong in Category 2 (capital goods) if capitalised, or Category 1 if expensed. Do not report them in Category 3.

## Data sources

- **Fuel volumes**: generator logs, fuel cards, invoices, telemetry.
- **Electricity**: meter data, utility bills, landlord statements.
- **Factors**: DESNZ for the UK, IEA or national authorities elsewhere, and the Scope 2 guidance for the market-based boundary.
- **Resale**: tenant submetering and contracts.

## Reduction levers

Category 3 is largely determined by the carbon intensity of the energy system, so the levers are indirect:

1. **Reduce diesel use**: hybrid systems, batteries, solar, grid connection.
2. **Reduce electricity consumption**: network efficiency, cooling, decommissioning.
3. **Reduce losses**: voltage optimisation, power factor correction, efficient power systems.
4. **Choose lower-carbon energy contracts**: this changes the market-based Scope 2 result; the physical upstream chain remains.

## Pitfalls

- **Double counting T&D losses** with a consumed electricity factor.
- **Assuming renewables erase Category 3.** Losses and upstream fuel chains do not disappear.
- **Forgetting diesel WTT.** Backup generators can consume significant fuel even if they run rarely.
- **Treating self-generation as Scope 2.** On-site generation is not purchased electricity; combustion is Scope 1.
- **Ignoring electricity resale.** Landlords and wholesale operators that resell power have Category 3 obligations.
- **Using one country's WTT factors for another.** The upstream chain depends on where the fuel is produced and refined.

## Related documents

- [Emission factors](04-emission-factors.md)
- [Renewables and self-generation](13-renewables-self-generation.md)
- [Calculation recipes](20-calculation-recipes.md)
