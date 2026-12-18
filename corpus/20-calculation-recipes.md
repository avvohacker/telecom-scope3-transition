---
id: S3-TEL-20
title: "Calculation recipes for telecom Scope 3"
level: applied
scope3_categories: [1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company, equipment vendor]
methods: [activity-based, supplier-specific, average-data, spend-based]
key_sources: [GHGP-S3, GHGP-S2, DESNZ-2026, ITU-SUP57, PCAF, AMERICAN-TOWER-2025, CELLNEX-2025, IHS-2025]
last_reviewed: 2026-12-11
status: v0.6
part: practice
order: 2
summary: "Provides step-by-step calculation recipes for the main telecom Scope 3 categories, with formulas, inputs, sources and common errors."
questions: ["How do I calculate the main telecom Scope 3 categories?", "Which inputs does each recipe need?", "Which inputs come from a published source?"]
---

# Calculation recipes for telecom Scope 3

Every activity value and every factor below comes from a published source named in the recipe, or it is named as a required input to be supplied from the operator's own records and the current factor set. No recipe uses an invented activity or an invented factor.

## General formula

```text
emissions (kgCO2e) = activity data x emission factor
emissions (tCO2e)  = emissions (kgCO2e) / 1,000
```

## Unit conversions

The conversions are identities. One megawatt-hour is one thousand kilowatt-hours, one gigawatt-hour is one million kilowatt-hours and one terawatt-hour is one thousand gigawatt-hours. One terabyte is one thousand gigabytes and one petabyte is one thousand terabytes. One tonne is one thousand kilograms. Distance between kilometres and miles uses the exact definition of the mile in kilometres, applied by the unit library, not a rounded factor in prose.

Always take calorific values from the factor set, not from a general approximation.

## Recipe 1: purchased electricity (Scope 2)

```text
location-based = kWh x grid generation factor
market-based   = sum over instruments (kWh x instrument factor)
               + residual kWh x residual-mix factor
```

Grid factor 0.13096 kgCO2e/kWh. `[DESNZ-2026, "UK electricity"]` Multiply the metered kilowatt-hours by this factor, then convert kilograms to tonnes with the mass identity.


Report both methods where instruments exist. `[GHGP-S2, §1.5.1, p. 8]`

## Recipe 2: diesel generator (Scope 1 and Category 3)

```text
Scope 1     = litres x combustion factor
Category 3  = litres x well-to-tank factor
```

Combustion 2.58354 kgCO2e/L for diesel (average biofuel blend), WTT 0.61101 kgCO2e/L. `[DESNZ-2026, "Fuels" and "WTT- fuels"]` Multiply the metered litres by each factor for its own scope.


## Recipe 3: electricity well-to-tank and T&D losses (Category 3)

```text
WTT   = kWh x electricity WTT factor
T&D   = kWh x T&D loss factor
```

WTT 0.03682, losses 0.01299. `[DESNZ-2026, "WTT- UK electricity" and "Transmission and distribution"]` Multiply the metered kilowatt-hours by each factor; the factors in Recipes 1-3 are the UK 2026 DESNZ values.

If the electricity factor you used already includes losses, do not add the T&D line again.

## Recipe 4: purchased equipment with a supplier footprint (Category 1)

```text
emissions = units purchased x cradle-to-gate footprint per unit
```


Check that the footprint's functional unit is one unit as purchased, and that the boundary is cradle-to-gate.

## Recipe 5: purchased services with a spend factor (Category 1)

```text
emissions = spend x EEIO factor
```


Spend factors are sector averages. Use them for screening and for small categories.

## Recipe 6: network build (Category 2)

```text
emissions = sum over asset types (quantity x cradle-to-gate factor)
```


Capital goods are counted in the year of acquisition, not depreciated. `[GHGP-S3, §5.5, Category 2]`

## Recipe 7: inbound freight (Category 4)

```text
emissions = mass (t) x distance (km) x factor (kgCO2e per tonne-km)
```

Freight factor 0.07835 kgCO2e per tonne-kilometre for an articulated lorry over 33 tonnes. `[DESNZ-2026, "Freighting goods", row 57]` Multiply the mass in tonnes by the distance in kilometres and by this factor.

## Recipe 8: operational waste (Category 5)

```text
emissions = waste mass by route (t) x treatment factor (tCO2e per t)
```

Landfill factors for the UK 2026 set: 520.58 kgCO2e per tonne for commercial and industrial waste (the workbook cell carries five decimals), and 9.00687 kgCO2e per tonne for mixed waste electrical and electronic equipment. `[DESNZ-2026, "Waste disposal", rows 52 and 59]` Multiply the waste mass in tonnes by the factor for the route actually used, then convert kilograms to tonnes with the mass identity.

Separate recycling, incineration and landfill routes; a single mixed factor hides the difference.

## Recipe 9: business travel by air (Category 6)

```text
emissions = passenger-km x factor by cabin class
```

Air travel factor 0.15282 kgCO2e per passenger-kilometre for a long-haul average passenger, with radiative forcing. `[DESNZ-2026, "Business travel- air", row 27]` Multiply the passenger-kilometres by this factor.

If you apply a radiative forcing multiplier, state it and keep it consistent across years.

## Recipe 10: employee commuting (Category 7)

```text
emissions = sum over modes (passenger-km x mode factor)
```


Use a survey where possible. Company cars belong in Scope 1, not here.

## Recipe 11: leased tower energy (Category 8)

```text
emissions = sites x energy per site (kWh) x factor
```


Use the energy per site that the tower company discloses, reconciled to the sites in the contract.

What the tower companies published for 2025: American Tower reports an operational energy intensity of **11.0 MWh per communications site** company-wide, and by region 2.0 in Europe, 1.9 in the United States and Canada, 0.5 in Latin America and 53.1 in Africa and Asia-Pacific `[AMERICAN-TOWER-2025, p. 4]`. Cellnex reports **1,421,442 MWh** of total energy consumption over **113,801 sites**, which is **12.5 MWh per site** by the arithmetic of this document, not a figure the company states `[CELLNEX-2025, pp. 67, 100]`. IHS Towers reports **3,833,903 MWh** over **37,590 towers**, which is **102.0 MWh per tower** by the same arithmetic, of which **3,426,268 MWh** is diesel burned at the towers `[IHS-2025, p. 4; p. 31]`.

**Which of the two to use.** The disclosed per-site figure, when the tower company publishes one, as American Tower does; otherwise the division of its published total by its published site count, declared as arithmetic and not as a company figure.

The three values are not comparable with each other, and the reason is the boundary rather than the tower. American Tower reports customer equipment energy in Scope 3 Category 13 and excludes it from the per-site energy; Cellnex divides the total energy used at a site by the energy its customers' equipment consumes, its Tower Energy Efficiency Index, so the energy it reports includes equipment it does not own `[CELLNEX-2025, p. 97]`; IHS Towers carries the diesel it generates for its tenants `[IHS-2025, p. 31]`. Two operators on the same grid can therefore report a six-fold difference per site without either being wrong. Fix the boundary before comparing, and state whose equipment the number covers.

If the TowerCo reports this energy in its Scope 1-2, the operator reports it in Category 8 to avoid a gap; confirm the contract and disclose the treatment. `[ITU-SUP57, Category 8]`

## Recipe 12: device or CPE use (Category 11)

```text
annual kWh per unit = average power (kW) x hours per year
lifetime kWh        = annual kWh x lifetime (years)
emissions per unit  = lifetime kWh x grid factor
total               = units sold x emissions per unit
```


## Recipe 13: end-of-life of sold devices (Category 12)

```text
emissions = units sold x mass per unit (t) x treatment factor (tCO2e per t)
```


Use the actual treatment route for collected devices and country averages for the rest.

## Recipe 14: investment (Category 15)

```text
attribution factor = outstanding investment / enterprise value including cash
financed emissions = attribution factor x investee Scope 1+2
```


For project finance, use outstanding project debt or equity divided by total project cost. `[PCAF, Part A, "Attribution of emissions", p. 67]`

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
