---
id: S3-TEL-13
title: "Renewables and self-generation: accounting for electricity"
level: applied
scope3_categories: [1, 2, 3]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: [location-based, market-based, contractual instruments]
key_sources: [GHGP-S2, GHGP-S3, GSMA-MNZ-2026, SBTI-CNZS-V2, ITU-SUP57]
last_reviewed: 2026-12-03
status: v0.1
---

# Renewables and self-generation: accounting for electricity

## Two Scope 2 results, one inventory

The GHG Protocol Scope 2 Guidance requires companies to report two results where contractual instruments exist:

- **Location-based**: average emission intensity of the grid where the electricity is consumed.
- **Market-based**: emissions attributed through contractual instruments chosen by the company, or a residual-mix factor where no instrument exists. `[GHGP-S2]`

Both results are reported. Neither replaces the other. A company can have a market-based result near zero and a location-based result that reflects a coal-heavy grid; that is not a contradiction, it is the point of dual reporting.

## Instruments

| Instrument | What it is | Accounting treatment |
|---|---|---|
| Physical power purchase agreement (PPA) | Direct contract for electricity and attributes from a specific generator | Purchased electricity; market-based using the instrument |
| Virtual or financial PPA | Contract for differences with a generator; attributes transferred via certificates | Market-based if it meets the quality criteria |
| Green tariff | Retail product with renewable attributes | Market-based if the supplier retires certificates on the customer's behalf |
| Renewable energy certificate (REC), guarantee of origin (GO) or equivalent | Tradable attribute representing 1 MWh | Market-based if tracked, redeemed and unique |
| On-site solar or wind | Generation behind the meter | Not purchased electricity: no Scope 2; direct emissions are Scope 1 (zero for solar and wind) |
| On-site diesel or gas generator | Combustion behind the meter | Scope 1 combustion; no Scope 2 |

## Quality criteria

The Scope 2 Guidance sets eight quality criteria for contractual instruments. The most important are:

1. Convey the direct greenhouse gas emission rate attribute of the electricity produced.
2. Be the only instrument carrying that claim for the same quantity of generation.
3. Be tracked, redeemed, retired or cancelled by or on behalf of the reporting company.
4. Be issued and redeemed as close as possible to the period of consumption.
5. Be sourced from the same market in which the electricity is consumed.
6. Supplier-specific factors must be based on delivered electricity, including certificates retired on behalf of customers. `[GHGP-S2]`

An instrument that fails these criteria cannot be used in the market-based result.

## Residual mix

Where a company has no instrument for some of its consumption, the market-based method uses a residual-mix factor, which represents the untracked generation left in the market after certificates have been retired. Residual mix avoids double claiming: if one customer claims the renewable attributes, another cannot also claim them. If no residual mix is available, disclose the proxy used and the risk of double counting. `[GHGP-S2]`

## Additionality

Additionality — the idea that a purchase causes new renewable generation that would not otherwise exist — is a procurement quality argument, not a GHG Protocol accounting criterion. The Scope 2 criteria require uniqueness, tracking and market boundaries, not proof of new build. Buyers who want to claim additionality should use long-term contracts with new projects and say so explicitly, rather than implying that every certificate is additional.

## Self-generation

### Solar and wind

On-site renewable generation consumed behind the meter is not purchased electricity, so it does not enter Scope 2. There are no direct combustion emissions, so Scope 1 is zero for the generation itself. The embodied emissions of panels, inverters, structures and batteries belong in Category 2 if capitalised, or Category 1 if expensed. `[GHGP-S2]`

If the site also draws from the grid, only the purchased kWh enter Scope 2. If it exports to the grid, the export is not a negative Scope 2 entry; treat it under the applicable market rules and disclose.

### Diesel and hybrid systems

A diesel generator is Scope 1 for combustion and Category 3 for well-to-tank. A solar-battery-diesel hybrid reduces diesel litres, and therefore Scope 1 and Category 3, while adding capital goods in Category 2. The emissions reduction comes from the litres avoided, not from the renewable capacity installed.

### Fuel cells and combined heat and power

Fuel cells using natural gas or hydrogen have Scope 1 combustion emissions (zero for green hydrogen, but the upstream hydrogen chain belongs in Category 3). Account for the fuel actually consumed and disclose the hydrogen source.

## Telecom sector data

In 2023, operators disclosing to CDP purchased 37% of their electricity from renewables, or 54 TWh, up from 14% in 2019. Without those purchases, operational emissions would have been an estimated 16 MtCO2e higher, about 32%. Twelve operators matched 100% of their electricity use with renewable purchases. `[GSMA-MNZ-2025]` The share is rising, but most electricity is still grid electricity, so location-based emissions remain the physical reality. `[GSMA-MNZ-2026]`

## What changes under SBTi V2.0

The SBTi Corporate Net-Zero Standard V2.0, in effect from 31 January 2027, bases Scope 2 targets only on the location-based inventory. Requirements for market instruments are addressed in the implementation hierarchy, not by treating certificates as an unlimited reduction. `[SBTI-CNZS-V2]`

Practical consequence: a company cannot meet a Scope 2 target under V2.0 by purchasing certificates alone. It must reduce physical electricity consumption and the carbon intensity of the electricity it actually consumes, or use instruments in the way the implementation hierarchy allows.

## Worked example (illustrative)

A site consumes 10,000 MWh. The grid factor is 0.40 kgCO2e/kWh. A PPA covers 6,000 MWh with a zero-emission attribute; the residual mix is 0.55 kgCO2e/kWh for the remaining 4,000 MWh.

```text
Location-based = 10,000,000 kWh x 0.40 = 4,000,000 kgCO2e = 4,000 tCO2e
Market-based   = 6,000,000 x 0 + 4,000,000 x 0.55
               = 2,200,000 kgCO2e = 2,200 tCO2e
```

Both are reported. Category 3 still includes well-to-tank and T&D losses for the delivered electricity, with the treatment disclosed. The numbers are invented.

## Pitfalls

- **Claiming "100% renewable" while reporting only the market-based result.** Report both.
- **Using certificates from another market.** The same-market criterion exists to prevent this.
- **Vintage mismatch.** Certificates issued years before or after the consumption period fail the proximity criterion.
- **Double claiming.** Confirm that certificates are retired in the company's name and not resold.
- **Treating self-generation as Scope 2.** It is not purchased electricity.
- **Ignoring Category 3.** Renewable instruments do not erase losses or upstream fuel chains.
- **Assuming additionality.** State what the instrument demonstrably delivers.

## Related documents

- [Emission factors](04-emission-factors.md)
- [Category 3](07-cat3-fuel-energy-related.md)
- [Target setting](16-target-setting-sbti.md)
- [Calculation recipes](20-calculation-recipes.md)
