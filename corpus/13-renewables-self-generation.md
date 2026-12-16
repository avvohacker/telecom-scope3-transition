---
id: S3-TEL-13
title: "Renewables and self-generation: accounting for electricity"
level: applied
scope3_categories: [1, 2, 3]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: [location-based, market-based, contractual instruments]
key_sources: [GHGP-S2, GHGP-S3, GSMA-MNZ-2026, SBTI-CNZS-V2, GSMA-MNZ-2025, SBTI-CNZ-V2-CLAR-2026]
last_reviewed: 2026-12-03
status: v0.6
part: levers
order: 2
summary: "Explains location-based and market-based electricity accounting, renewable contracts, self-generation, guarantees of origin and the quality criteria for claims."
questions: ["How should renewable electricity be counted?", "What is the difference between location- and market-based Scope 2?", "When can a power purchase agreement support a market-based claim?"]
---

# Renewables and self-generation: accounting for electricity

## Two Scope 2 results, one inventory

The GHG Protocol Scope 2 Guidance requires companies to report two results where contractual instruments exist:

- **Location-based**: average emission intensity of the grid where the electricity is consumed.
- **Market-based**: emissions attributed through contractual instruments chosen by the company, or a residual-mix factor where no instrument exists. `[GHGP-S2, §4.1.2, pp. 26-27]`

Both results are reported. Neither replaces the other. A company can have a market-based result near zero and a location-based result that reflects a coal-heavy grid; that is not a contradiction, it is the point of dual reporting.

## Instruments

| Instrument | What it is | Accounting treatment |
|---|---|---|
| Physical power purchase agreement (PPA) | Direct contract for electricity and attributes from a specific generator | Purchased electricity; market-based using the instrument |
| Virtual or financial PPA | Contract for differences with a generator; attributes transferred via certificates | Market-based if it meets the quality criteria |
| Green tariff | Retail product with renewable attributes | Market-based if the supplier retires certificates on the customer's behalf |
| Renewable energy certificate (REC), guarantee of origin (GO) or equivalent | Tradable attribute representing one megawatt-hour | Market-based if tracked, redeemed and unique |
| On-site solar or wind | Generation behind the meter | Not purchased electricity: no Scope 2; direct emissions are Scope 1 (zero for solar and wind) |
| On-site diesel or gas generator | Combustion behind the meter | Scope 1 combustion; no Scope 2 |

## Quality criteria

The Scope 2 Guidance sets eight quality criteria for contractual instruments:

1. **Convey the GHG emission rate claim.** The instrument must convey the greenhouse gas emission rate attribute of the electricity generated.
2. **Unique claims.** It must be the only instrument carrying that claim for the same quantity of generation.
3. **Retirement for claims.** It must be tracked and retired, redeemed or claimed by or on behalf of the reporting company.
4. **Vintage.** It must be issued and redeemed as close as possible to the period of consumption.
5. **Market boundaries.** It must be sourced from the market in which the electricity is consumed, following the applicable regulatory boundary.
6. **Supplier or utility-specific emission factors.** The supplier must disclose whether and how certificates are used in the factor, unless a third party certifies the product.
7. **Direct contracts or purchasing.** Where no certificate exists, a verified direct contract or purchase must convey a unique ownership right to the claim.
8. **Residual mix.** Unclaimed electricity must be assigned a residual-mix factor, or the absence of one must be disclosed as a possible source of double counting. `[GHGP-S2, §7.5, pp. 63-65]`

An instrument that fails these criteria cannot be used in the market-based result.

## Residual mix

Where a company has no instrument for some of its consumption, the market-based method uses a residual-mix factor, which represents the untracked generation left in the market after certificates have been retired. Residual mix avoids double claiming: if one customer claims the renewable attributes, another cannot also claim them. If no residual mix is available, disclose the proxy used and the risk of double counting. `[GHGP-S2, §7.5, criterion 8]`

## Additionality

Additionality — the idea that a purchase causes new renewable generation that would not otherwise exist — is a procurement quality argument, not a GHG Protocol accounting criterion. The Scope 2 criteria require uniqueness, tracking and market boundaries, not proof of new build. Buyers who want to claim additionality should use long-term contracts with new projects and say so explicitly, rather than implying that every certificate is additional.

## Self-generation

### Solar and wind

On-site renewable generation consumed behind the meter is not purchased electricity, so it does not enter Scope 2. There are no direct combustion emissions, so Scope 1 is zero for the generation itself. The embodied emissions of panels, inverters, structures and batteries belong in Category 2 if capitalised, or Category 1 if expensed. `[GHGP-S3, §5.5, Categories 1-2]`

If the site also draws from the grid, only the purchased kWh enter Scope 2. If it exports to the grid, the export is not a negative Scope 2 entry; treat it under the applicable market rules and disclose.

### Diesel and hybrid systems

A diesel generator is Scope 1 for combustion and Category 3 for well-to-tank. A solar-battery-diesel hybrid reduces diesel litres, and therefore Scope 1 and Category 3, while adding capital goods in Category 2. The emissions reduction comes from the litres avoided, not from the renewable capacity installed.

### Fuel cells and combined heat and power

Fuel cells using natural gas or hydrogen have Scope 1 combustion emissions (zero for green hydrogen, but the upstream hydrogen chain belongs in Category 3). Account for the fuel actually consumed and disclose the hydrogen source.

## Telecom sector data

In 2023, operators disclosing to CDP purchased 37% of their electricity from renewables, or 54 TWh, up from 14% in 2019. Without those purchases, operational emissions would have been an estimated 16 MtCO2e higher, about 32%. Twelve operators matched 100% of their electricity use with renewable purchases. `[GSMA-MNZ-2025, Executive summary]` The share is rising, but most electricity is still grid electricity, so location-based emissions remain the physical reality. `[GSMA-MNZ-2026, Executive summary, p. 3]`

## What changes under SBTi V2.0

The SBTi Corporate Net-Zero Standard V2.0, in effect from 1 February 2027, bases Scope 2 targets on the location-based inventory. `[SBTI-CNZS-V2, Version history, p. 4; §3.1, p. 30]` Requirements for market instruments are addressed in the implementation hierarchy, not by treating certificates as an unlimited reduction. `[SBTI-CNZS-V2, Main Changes Document, p. 8]`

The standard is unchanged, but the SBTi now allows the other basis in practice. On 10 December 2026 the SBTi proposed to allow market-based inventory as a basis for scope 2 target setting, and that proposal has interim approval under the SBTi's Standard Operating Procedure (clause 157), so the market-based basis is available for use during the public comment period, which ends on 15 January 2027. `[SBTI-CNZ-V2-CLAR-2026, "What happens next"]`

Practical consequence: on the basis V2.0 prints, a company cannot meet a Scope 2 target by purchasing certificates alone. It must reduce physical electricity consumption and the carbon intensity of the electricity it actually consumes, or use instruments in the way the implementation hierarchy allows. While the interim approval holds, a company may also set the target on the market-based inventory, which takes the purchase of energy certificates into account. `[SBTI-CNZ-V2-CLAR-2026, "What happens next"]`

## Applying the two Scope 2 methods

For the same consumption, the location-based result is consumption multiplied by the grid factor. The market-based result multiplies the quantity covered by a qualifying instrument by that instrument's factor and the remaining quantity by the residual-mix factor; where an instrument conveys a zero-emission attribute the corresponding term is zero. Both results are reported. Category 3 still includes well-to-tank and transmission and distribution losses for the delivered electricity, with the treatment disclosed.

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
