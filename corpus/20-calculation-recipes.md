---
id: S3-TEL-20
title: "Calculation recipes for telecom Scope 3"
level: applied
scope3_categories: [1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company, equipment vendor]
methods: [activity-based, supplier-specific, average-data, spend-based]
key_sources: [GHGP-S3, GHGP-S2, DESNZ-2026, ITU-SUP57, PCAF]
last_reviewed: 2026-12-05
status: v0.6
part: practice
order: 2
summary: "Provides step-by-step calculation recipes for the main telecom Scope 3 categories, with formulas, inputs, examples and common errors."
questions: ["How do I calculate the main telecom Scope 3 categories?", "Which inputs does each recipe need?", "How should illustrative numbers be labelled?"]
---

# Calculation recipes for telecom Scope 3

Examples use round activity inputs and are illustrative. Recipes 1-3 use the DESNZ 2026 UK factors cited there; the factors in the remaining recipes are invented. They show the arithmetic and the unit handling, not benchmarks. Replace every input with your own data and the current factor set.

## General formula

```text
emissions (kgCO2e) = activity data x emission factor
emissions (tCO2e)  = emissions (kgCO2e) / 1,000
```

## Unit conversions

| From | To | Multiply by |
|---|---|---|
| kWh | MWh | 0.001 |
| MWh | GWh | 0.001 |
| GWh | TWh | 0.001 |
| GB | TB | 0.001 |
| TB | PB | 0.001 |
| kg | tonnes | 0.001 |
| km | miles | 0.6214 |
| litres diesel | kWh (approx.) | 10.0 (net calorific value, indicative only) |

Always take calorific values from the factor set, not from a general approximation.

## Recipe 1: purchased electricity (Scope 2)

```text
location-based = kWh x grid generation factor
market-based   = sum over instruments (kWh x instrument factor)
               + residual kWh x residual-mix factor
```

Example: 1,200,000 kWh, grid factor 0.13096 kgCO2e/kWh. `[DESNZ-2026, "UK electricity"]`

```text
1,200,000 x 0.13096 = 157,152 kgCO2e = 157.2 tCO2e
```

Report both methods where instruments exist. `[GHGP-S2, §7.4]`

## Recipe 2: diesel generator (Scope 1 and Category 3)

```text
Scope 1     = litres x combustion factor
Category 3  = litres x well-to-tank factor
```

Example: 20,000 litres, combustion 2.58354 kgCO2e/L for diesel (average biofuel blend), WTT 0.61101 kgCO2e/L. `[DESNZ-2026, "Fuels" and "WTT- fuels"]`

```text
Scope 1    = 20,000 x 2.58354 = 51,670.8 kgCO2e = 51.7 tCO2e
Category 3 = 20,000 x 0.61101 = 12,220.2 kgCO2e = 12.2 tCO2e
```

## Recipe 3: electricity well-to-tank and T&D losses (Category 3)

```text
WTT   = kWh x electricity WTT factor
T&D   = kWh x T&D loss factor
```

Example: 1,200,000 kWh, WTT 0.03682, losses 0.01299. `[DESNZ-2026, "WTT- UK electricity" and "Transmission and distribution"]`

```text
WTT   = 1,200,000 x 0.03682 = 44,184 kgCO2e = 44.2 tCO2e
T&D   = 1,200,000 x 0.01299 = 15,588 kgCO2e = 15.6 tCO2e
Total = 59.8 tCO2e
```

The factors in Recipes 1-3 are the UK 2026 DESNZ values; the factors in the remaining recipes are invented for illustration and are not source factors or benchmarks.

If the electricity factor you used already includes losses, do not add the T&D line again.

## Recipe 4: purchased equipment with a supplier footprint (Category 1)

```text
emissions = units purchased x cradle-to-gate footprint per unit
```

Example: 100,000 routers x 45 kgCO2e.

```text
100,000 x 45 = 4,500,000 kgCO2e = 4,500 tCO2e
```

Check that the footprint's functional unit is one unit as purchased, and that the boundary is cradle-to-gate.

## Recipe 5: purchased services with a spend factor (Category 1)

```text
emissions = spend x EEIO factor
```

Example: EUR 20,000,000 x 0.18 kgCO2e/EUR.

```text
20,000,000 x 0.18 = 3,600,000 kgCO2e = 3,600 tCO2e
```

Spend factors are sector averages. Use them for screening and for small categories.

## Recipe 6: network build (Category 2)

```text
emissions = sum over asset types (quantity x cradle-to-gate factor)
```

Example: 500 macro sites x 12 tCO2e, 2,000 km fibre x 1.5 tCO2e/km.

```text
Sites = 500 x 12   = 6,000 tCO2e
Fibre = 2,000 x 1.5 = 3,000 tCO2e
Total = 9,000 tCO2e
```

Capital goods are counted in the year of acquisition, not depreciated. `[GHGP-S3, §5.5, Category 2]`

## Recipe 7: inbound freight (Category 4)

```text
emissions = mass (t) x distance (km) x factor (kgCO2e per tonne-km)
```

Example: 400 t x 8,000 km x 0.062 kgCO2e/t-km.

```text
400 x 8,000 x 0.062 = 198,400 kgCO2e = 198.4 tCO2e
```

## Recipe 8: operational waste (Category 5)

```text
emissions = waste mass by route (t) x treatment factor (tCO2e per t)
```

Example: 1,200 t mixed waste x 0.15 tCO2e/t.

```text
1,200 x 0.15 = 180 tCO2e
```

Separate recycling, incineration and landfill routes; a single mixed factor hides the difference.

## Recipe 9: business travel by air (Category 6)

```text
emissions = passenger-km x factor by cabin class
```

Example: 2,000,000 passenger-km x 0.15 kgCO2e/passenger-km.

```text
2,000,000 x 0.15 = 300,000 kgCO2e = 300 tCO2e
```

If you apply a radiative forcing multiplier, state it and keep it consistent across years.

## Recipe 10: employee commuting (Category 7)

```text
emissions = sum over modes (passenger-km x mode factor)
```

Example: 5,000 employees, 30 km round trip, 220 days, 60% car and 40% rail.

```text
Total distance = 5,000 x 30 x 220 = 33,000,000 km
Car 60%        = 19,800,000 km x 0.17 = 3,366,000 kgCO2e = 3,366 tCO2e
Rail 40%       = 13,200,000 km x 0.04 = 528,000 kgCO2e   = 528 tCO2e
Total          = 3,894 tCO2e
```

Use a survey where possible. Company cars belong in Scope 1, not here.

## Recipe 11: leased tower energy (Category 8)

```text
emissions = sites x energy per site (kWh) x factor
```

Example: 1,500 sites x 12,000 kWh x 0.40 kgCO2e/kWh.

```text
1,500 x 12,000 x 0.40 = 7,200,000 kgCO2e = 7,200 tCO2e
```

**The 12,000 kWh is a superseded placeholder.** It was never a published figure; it is kept so that a calculation written against an earlier version of this document can still be followed, and it should not be used for a new one. Use instead the energy per site that the tower company discloses, reconciled to the sites in the contract.

What the tower companies published for 2025: American Tower reports an operational energy intensity of **11.0 MWh per communications site** company-wide, and by region 2.0 in Europe, 1.9 in the United States and Canada, 0.5 in Latin America and 53.1 in Africa and Asia-Pacific `[AMERICAN-TOWER-2025, p. 4]`. Cellnex reports **1,421,442 MWh** of total energy consumption over **113,801 sites**, which is **12.5 MWh per site** by the arithmetic of this document, not a figure the company states `[CELLNEX-2025, p. 101]`. IHS Towers reports **3,833,903 MWh** over **37,590 towers**, which is **102.0 MWh per tower** by the same arithmetic, of which **3,426,268 MWh** is diesel burned at the towers `[IHS-2025, p. 31]`.

**Which of the two to use.** The disclosed per-site figure, when the tower company publishes one, as American Tower does; otherwise the division of its published total by its published site count, declared as arithmetic and not as a company figure. Keep 12,000 kWh only where no site data exist, and say so in the filing rather than passing an example off as a measurement.

The three values are not comparable with each other, and the reason is the boundary rather than the tower. American Tower reports customer equipment energy in Scope 3 Category 13 and excludes it from the per-site energy; Cellnex divides the total energy used at a site by the energy its customers' equipment consumes, its Tower Energy Efficiency Index, so the energy it reports includes equipment it does not own `[CELLNEX-2025, p. 97]`; IHS Towers carries the diesel it generates for its tenants `[IHS-2025, p. 31]`. Two operators on the same grid can therefore report a six-fold difference per site without either being wrong. Fix the boundary before comparing, and state whose equipment the number covers.

If the TowerCo reports this energy in its Scope 1-2, the operator reports it in Category 8 to avoid a gap; confirm the contract and disclose the treatment. `[ITU-SUP57, Category 8]`

## Recipe 12: device or CPE use (Category 11)

```text
annual kWh per unit = average power (kW) x hours per year
lifetime kWh        = annual kWh x lifetime (years)
emissions per unit  = lifetime kWh x grid factor
total               = units sold x emissions per unit
```

Example: 100,000 set-top boxes, 8 W, 24/7, 5 years, 0.25 kgCO2e/kWh.

```text
0.008 kW x 8,760 h = 70.08 kWh/year
70.08 x 5 = 350.4 kWh
350.4 x 0.25 = 87.6 kgCO2e per unit
100,000 x 87.6 = 8,760,000 kgCO2e = 8,760 tCO2e
```

## Recipe 13: end-of-life of sold devices (Category 12)

```text
emissions = units sold x mass per unit (t) x treatment factor (tCO2e per t)
```

Example: 2,000,000 devices x 0.17 kg, treatment 0.5 tCO2e/t.

```text
2,000,000 x 0.17 kg = 340,000 kg = 340 t
340 x 0.5 = 170 tCO2e
```

Use the actual treatment route for collected devices and country averages for the rest.

## Recipe 14: investment (Category 15)

```text
attribution factor = outstanding investment / enterprise value including cash
financed emissions = attribution factor x investee Scope 1+2
```

Example: 30% share of a joint venture emitting 40,000 tCO2e.

```text
0.30 x 40,000 = 12,000 tCO2e
```

For project finance, use outstanding project debt or equity divided by total project cost. `[PCAF, Part A, "Attribution of emissions", p. 41]`

## Quality checks before submission

1. Every activity value has a source and an owner.
2. Every factor has a source, year and unit basis.
3. Units cancel correctly (kg to tonnes, kWh to MWh).
4. No category double counts another.
5. Scope 2 reports both methods.
6. Category 3 does not repeat the electricity generation factor.
7. Rounding is applied once, at the end, not at each step.
8. Results are compared with the prior year and large variances are explained.

## Related documents

- [Emission factors](04-emission-factors.md)
- [Data quality](03-data-quality-uncertainty.md)
- [Category 11](10-cat11-use-of-sold-products.md)
- [Category 15](11-cat15-investments.md)
