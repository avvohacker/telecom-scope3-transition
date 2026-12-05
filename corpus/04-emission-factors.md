---
id: S3-TEL-04
title: "Emission factors: sources, matching and common errors"
level: foundational
scope3_categories: [1, 2, 3, 4, 5, 6, 7, 11]
telecom_segments: [mobile network operator, fixed network operator, equipment vendor, device OEM]
methods: [supplier-specific, average-data, spend-based]
key_sources: [DESNZ-2026, IEA, GHGP-S2, GHGP-S3-GUIDE, GHGP-ICT]
last_reviewed: 2026-12-05
status: v0.6
part: foundations
order: 5
summary: "Explains how to choose and match emission factors, including geography, technology, year, boundary and the difference between location- and market-based electricity factors."
questions: ["How do I choose an emission factor for a telecom activity?", "Why do factors for the same activity differ?", "When is a spend-based factor acceptable?"]
---

# Emission factors: sources, matching and common errors

## What an emission factor is

An emission factor (EF) converts activity data into emissions:

```text
emissions (kgCO2e) = activity data x emission factor
```

The factor must match the activity in four dimensions: **what** (technology or fuel), **where** (country or grid region), **when** (vintage), and **how measured** (unit basis, boundary). A mismatch in any dimension is a source of error.

## Factor hierarchy

Prefer, in order:

1. **Measured or supplier-specific factor** for the exact activity, with a documented boundary.
2. **Regional or national factor** for the same technology and year.
3. **Similar-market factor** with an explicit proxy justification.
4. **Global average** as a last resort.

This mirrors the calculation-method hierarchy in the Scope 3 guidance: more specific methods generally produce higher-quality data but cost more to apply. `[GHGP-S3-GUIDE, "Selecting calculation methods"]`

## Main sources

| Source | Coverage | Use for | Update cadence |
|---|---|---|---|
| DESNZ conversion factors `[DESNZ-2026, conversion factors workbook]` | United Kingdom | Electricity, fuels, travel, freight, waste, water, refrigerants | Annual, usually June |
| IEA emissions factors `[IEA, Emissions Factors 2025]` | International | Country electricity factors where no national source exists | Annual |
| National grid operators and regulators | Country | Location-based electricity factors, residual mix | Annual or quarterly |
| EPA eGRID | United States | US subnational grid factors | Annual |
| Association of Issuing Bodies (AIB) residual mix | Europe | Market-based Scope 2 where no contractual instrument exists | Annual |
| ecoinvent and other life-cycle databases | Global | Materials and components in product footprints | Periodic |
| EXIOBASE and other EEIO databases | Global | Spend-based Category 1 and 2 estimates | Periodic |
| Supplier product carbon footprints | Product-specific | Category 1 and 2 where available | Per model or year |
| Environmental Product Declarations (EPDs) | Product-specific | Construction materials, some equipment | Per product |

The UK 2026 set illustrates the level of detail available: grid electricity generated 0.13096 kgCO2e per kWh; transmission and distribution losses 0.01299 kgCO2e per kWh; the published consumed figure is their sum, 0.14396 kgCO2e per kWh (rounding aside); natural gas 0.18231 kgCO2e per kWh (gross calorific value); diesel (average biofuel blend) 2.58354 kgCO2e per litre; and an average diesel car 0.17265 kgCO2e per vehicle-kilometre. `[DESNZ-2026, "UK electricity", "Transmission and distribution", "Fuels" and "Passenger vehicles" worksheets]` These are UK factors; do not apply them globally.

DESNZ 2026 also gives the upstream well-to-tank (WTT) factors: 0.03682 kgCO2e per kWh for UK electricity generation and 0.61101 kgCO2e per litre for diesel (average biofuel blend). These belong in Category 3, not in the Scope 1 or Scope 2 totals. `[DESNZ-2026, "WTT- UK electricity" and "WTT- fuels" worksheets]`

## Matching rules

### Geography

Use the factor for the country where the activity occurs. For electricity, the grid region can matter more than the country: in the United States, eGRID subregions differ by a factor of several; in Europe, national mixes differ widely. For a multinational operator, build a country-by-country calculation, then aggregate.

### Vintage

Use the factor for the reporting year or the closest available year. A 2019 factor applied to 2026 electricity overstates or understates emissions depending on grid decarbonisation. Document any proxy and its age.

### Technology

A diesel generator, a gas boiler and a petrol car have different factors. A 4G radio unit and a 5G massive-MIMO unit have different power profiles. Do not use a generic "equipment" factor when a technology-specific one exists.

### Unit basis

Check four traps:

- **Gross versus net calorific value** for fuels. The difference is typically a few per cent and is stated in the factor set.
- **Generated versus consumed electricity**. The consumed factor includes transmission and distribution losses; if you use it, do not add losses again in Category 3.
- **kWh versus MWh versus GWh versus TWh**. A factor of 0.13 kgCO2e/kWh is 130 kgCO2e/MWh and 130 tCO2e/GWh.
- **Per vehicle versus per passenger** for travel, and **per tonne-kilometre versus per shipment** for freight.

## Category 3 factors

Category 3 covers the upstream fuel chain and grid losses, not combustion:

| Component | Factor type | Note |
|---|---|---|
| Well-to-tank (WTT) of fuels | Upstream factor per litre or kWh | Add to Scope 1 combustion factor for total fuel impact |
| WTT of purchased electricity | Upstream factor per kWh | Often called "electricity WTT" |
| Transmission and distribution (T&D) losses | Loss factor per kWh | Separate from the generation factor; DESNZ publishes both |
| Electricity sold to tenants or customers | Upstream factor of the sold electricity | Report in Category 3 where the company resells electricity |

`[GHGP-S2, ch. 6]` `[DESNZ-2026, "WTT- fuels" and "Transmission and distribution" worksheets]`

## Worked conversion example

Illustrative only: a UK site uses 1,200,000 kWh of grid electricity in the reporting year.

```text
Scope 2 location-based = 1,200,000 kWh x 0.13096 kgCO2e/kWh
                       = 157,152 kgCO2e
                       = 157.2 tCO2e

T&D losses (Category 3) = 1,200,000 kWh x 0.01299 kgCO2e/kWh
                        = 15,588 kgCO2e
                        = 15.6 tCO2e

Consumed factor check    = 1,200,000 kWh x 0.14396 kgCO2e/kWh
                        = 172,752 kgCO2e
                        = 172.8 tCO2e, equal to the sum above (rounding aside)
```

Do not report 172.8 tCO2e in Scope 2 and also 15.6 tCO2e in Category 3 for the same losses; that is the double count the consumed factor is designed to prevent.

## Common errors

1. **Using a market-based factor for a location-based result.** The two methods answer different questions. Report both where the market offers instruments. `[GHGP-S2, §7.4]`
2. **Adding T&D losses twice.** Once in the consumed electricity factor, once in Category 3.
3. **Mixing GWP sets.** AR5 and AR6 values differ, especially for methane. The GHG Protocol requires the seven Kyoto gases, each with a global warming potential; use one IPCC Assessment Report set consistently and disclose it.
4. **Applying a UK factor to another country.** Grid intensity varies by an order of magnitude.
5. **Using a spend-based factor for capital goods without adjustment.** EEIO factors are sector averages and can misprice specialised equipment.
6. **Forgetting refrigerants.** Refrigerant leakage is Scope 1 and can be material at data centres and cooling-heavy sites.
7. **Treating renewable electricity as zero in the location-based result.** Market instruments affect the market-based result; the location-based result uses grid average. `[GHGP-S2, §7.4]`
8. **Using a combustion factor for a life-cycle question.** Combustion factors exclude extraction and transport; add WTT where the question is life-cycle.

## Factor governance

Keep a factor register with: factor identifier, value, unit, source, publication year, geography, technology, boundary, GWP set, date retrieved and owner. Version the register with the inventory. When a factor changes, quantify the effect and decide whether it is a methodology change requiring base-year recalculation.

## Related documents

- [Scope 2 and renewable instruments](13-renewables-self-generation.md)
- [Category 3](07-cat3-fuel-energy-related.md)
- [Calculation recipes](20-calculation-recipes.md)
