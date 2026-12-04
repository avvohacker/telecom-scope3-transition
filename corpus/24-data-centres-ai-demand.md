---
id: S3-TEL-24
title: "Data centres and AI demand: Scope 3 accounting"
level: applied
scope3_categories: [1, 2, 3, 11]
telecom_segments: [mobile network operator, fixed network operator, data centre operator, equipment vendor]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, GHGP-ICT, ITU-SUP57, IEA-ENERGY-AI, IEA-KEY-AI-2026, EU-DC-2024, ISO-IEC-30134-2, ESRS-2026-1563]
last_reviewed: 2026-12-04
status: v0.5
part: deep-dives
order: 1
summary: "Covers data centres and AI demand: boundary, PUE, embodied emissions, cloud allocation and disclosure."
questions: ["When is data-centre electricity Scope 2 rather than Category 1?", "How should PUE be used?", "How should AI hardware and cloud services be accounted for?"]
---

# Data centres and AI demand: Scope 3 accounting

Data centres sit at the intersection of a company's own operations and its value chain. The same megawatt-hour can be Scope 2 for the operator that controls the facility, Category 1 for the customer that buys a cloud service, or Category 3 for the fuel chain. AI workloads sharpen the accounting problem because they raise power density, shorten hardware refresh cycles and concentrate supply chains. This document sets out the boundary choices, the category map, the measurement data and the disclosure points that a telecom operator, data centre operator or cloud customer should settle before comparing numbers.

## 1. Boundary comes before the category

Start with control and contract. If the reporting company owns or controls the data centre, electricity is Scope 2 and fuel burned on site is Scope 1; upstream fuel production and grid losses are Category 3; servers, cooling equipment, power distribution and construction are Category 2 when they are capitalised. `[GHGP-S3, §5.4, Table 5.4]` `[GHGP-S3, §5.5, Category 2]` `[GHGP-S3, §5.5, Category 3]`

If the company buys colocation or cloud capacity, the service is Category 1. The provider's operational emissions stay in the provider's Scope 1-2, and the customer must not add the provider's electricity again as its own Scope 2. `[GHGP-S3, §5.5, Category 1]` `[GHGP-ICT, ch. 2, §2.3]`

For a telecom operator, the ITU-T Scope 3 guidance keeps Categories 1, 2, 3 and 11 among the priority categories, so a data-centre footprint cuts across the same category set. `[ITU-SUP57, §6, p. 8]` For a data centre operator that sells services, its own electricity is Scope 2, not Category 11. Category 11 covers the use of sold products; it does not reclassify the electricity the seller consumes to deliver a service. The customer's purchase of that service is Category 1. `[GHGP-S3, §5.5, Category 11]`

AI factories follow the same boundary test. A purpose-built facility controlled by the reporting company is an operational asset; the same facility used through a cloud contract is a purchased service. What changes with AI is the weight of accelerated servers, the power and cooling they require, and the speed at which they are replaced. `[IEA-ENERGY-AI, Ch. 2, "Energy for AI"]`

## 2. What the AI demand curve changes

The International Energy Agency (IEA) estimated data-centre electricity consumption at 415 TWh in 2024, about 1.5% of global electricity consumption, and projected 945 TWh by 2030 in its Base Case, just under 3% of global electricity. `[IEA-ENERGY-AI, Ch. 2, "Energy for AI"]` Its 2026 update put consumption at 485 TWh in 2025, up 17% year on year. `[IEA-KEY-AI-2026, Executive summary]` Consumption by AI-focused data centres rose 50%, and the central projection is that data-centre consumption roughly doubles by 2030 while AI-focused consumption triples. `[IEA-KEY-AI-2026, Executive summary, p. 10]`

Those are scenario estimates, not measured global totals. They are useful for materiality and risk, not for a company inventory. The boundary of "data centre" also varies between sources: some counts include only the computer room, some include cooling and power distribution, and some include dedicated AI factories.

The emissions figure is narrower still. The IEA estimated 180 MtCO2 of indirect emissions from data-centre electricity in 2024, about 0.5% of fuel-combustion CO2. That estimate excludes backup generation and all embodied or upstream emissions. `[IEA-ENERGY-AI, §5.8.1, Figure 5.28, p. 246]` A company that reports only the electricity number therefore reports the smallest and best-measured part of the footprint.

AI also changes the hardware mix. Accelerated servers have higher embodied emissions per unit, shorter useful lives in some deployments, and supply chains concentrated in a small number of countries; the IEA flags critical-mineral concentration as an energy-security and supply-chain issue. `[IEA-ENERGY-AI, §6, "AI and energy security"]` For Scope 3, that means Category 2 and Category 1 data become more important, not less.

## 3. Operational emissions and PUE

Power usage effectiveness (PUE) is the ratio of total data-centre energy to information-technology (IT) equipment energy over a 12-month period. `[ISO-IEC-30134-2, §3.1.2]` It measures the overhead of cooling, power distribution and other infrastructure, not the efficiency of the IT work itself.

The European Union's Delegated Regulation (EU) 2024/1364 requires operators of data centres with an installed IT power demand of at least 500 kW to report energy and sustainability indicators to the European database. The regulation defines the PUE calculation as total data-centre energy divided by IT energy, and sets out the reporting indicators in its annexes. `[EU-DC-2024, Art. 1]` `[EU-DC-2024, Annex II]` `[EU-DC-2024, Annex III(a)]` The public database information is specified in Annex IV. `[EU-DC-2024, Annex IV]`

PUE is necessary but not sufficient. A low PUE at low utilisation can waste more energy than a higher PUE at high utilisation. Report PUE with IT energy, utilisation, the renewable energy factor (REF), the energy reuse factor (ERF) and, where relevant, water usage effectiveness (WUE). `[EU-DC-2024, Annex II]` `[EU-DC-2024, Annex III]`

Scope 2 has two results. The location-based result uses the average grid factor; the market-based result uses contractual instruments that meet the GHG Protocol quality criteria. A renewable energy factor in a data-centre report is not automatically the same as a market-based Scope 2 claim. Disclose the instrument, its boundary and whether it is used in the market-based result. `[GHGP-S2, §7.4]` `[GHGP-S2, §7.5]`

Backup generation is a separate stream. Fuel burned in on-site generators is Scope 1; the upstream fuel chain and transmission and distribution losses are Category 3. Refrigerant leakage is Scope 1. These streams are easy to omit when the reporting focus is electricity. `[GHGP-S3, §5.5, Category 3]`

## 4. Embodied emissions: hardware, buildings and accelerators

Category 2 covers the extraction, production and transportation of capital goods acquired in the reporting year. The GHG Protocol does not permit depreciating those emissions over the asset's useful life; the emissions are counted once, in the year of acquisition. `[GHGP-S3, §5.5, Category 2, Box 5.4]`

For a data centre operator, the capital goods include servers, storage, network equipment, power distribution, cooling plant, generators and the building itself. For a colocation customer, the provider's hardware and building are inside the purchased service and belong in Category 1; the customer should not also add the provider's capital goods to its own Category 2. The contract and the provider's product carbon footprint (PCF) determine what is included. `[GHGP-S3, §5.5, Category 1]` `[GHGP-ICT, ch. 2, §2.3]`

AI accelerators are the hard case. Their embodied emissions can be material per unit, their refresh cycles can be short, and supplier PCFs vary in boundary and format across vendors. Ask for a cradle-to-gate PCF per unit with the declared lifetime, utilisation assumption and boundary. Where a PCF is unavailable, use an average-data factor or a spend-based estimate and label it as such. `[GHGP-S3, §7.3]` `[GHGP-S3-GUIDE, "Data quality"]`

Construction emissions are often missed because they sit in a capital project rather than an equipment purchase. Concrete, steel, fit-out and generator installation are Category 2 when capitalised. Decommissioning waste from the company's own operations is Category 5; end-of-life treatment of sold products is Category 12. `[GHGP-S3, §5.5, Category 5]` `[GHGP-S3, §5.5, Category 12]`

## 5. Cloud, colocation and allocation

A purchased cloud or colocation service is Category 1. The customer can use the provider's PCF, a metered allocation or a spend-based estimate. Metered allocation by IT load or by contracted capacity is more defensible than a revenue-based split when the provider can supply the data. Disclose the allocation key, the reporting period and whether the provider's PCF covers the same boundary. `[GHGP-S3, §5.5, Category 1]` `[GHGP-S3, §7.3]`

Shared infrastructure needs an explicit allocation rule. A customer with racks in a colocation facility may control its own IT equipment but not the building's cooling plant. The contract should say who reports the electricity, the PUE and the embodied emissions, and on what share. Without that rule, the same megawatt-hour can appear in both parties' inventories or in neither. `[GHGP-ICT, ch. 2, §2.3]`

Renewable electricity claims need the same discipline as any other Scope 2 claim. The customer cannot count the provider's renewable certificates as its own market-based reduction unless the contractual chain and the quality criteria support it. `[GHGP-S2, §7.5]`

## 6. Measurement and data quality

The minimum data set for a data centre is total energy, IT energy, PUE, utilisation, the renewable energy factor and, where relevant, water consumption. For embodied emissions, add the asset inventory, the PCF or average factor, the declared lifetime and the utilisation assumption. For cloud services, add the provider's allocation method and the share of the service used. `[EU-DC-2024, Annex II]` `[GHGP-S3, §7.3]`

Data quality is multi-dimensional. The GHG Protocol's indicators cover technological representativeness, temporal representativeness, geographical representativeness, completeness and reliability. A recent PCF from a different technology or geography may be less representative than an older, better-matched average. Document the choice rather than treating "supplier-specific" as automatically better. `[GHGP-S3, §7.3]`

AI workloads add a measurement problem. No common metric yet covers training and inference across hardware generations; energy per training run, per inference or per token depends on the model, the hardware, the batch size and the utilisation. A company can report such a metric internally, but should state those assumptions before comparing it across operators. `[GHGP-S3, §7.3]`

## 7. Reporting and disclosure

The EU data-centre reporting obligation is annual and applies to operators at or above 500 kW of installed IT power. The reported indicators cover energy, water, renewable energy, heat reuse and the sustainability indicators in the annexes; part of the data is published in the European database. `[EU-DC-2024, Art. 1]` `[EU-DC-2024, Annex IV]`

For a telecom operator subject to the Corporate Sustainability Reporting Directive (CSRD), the data-centre figures feed the climate statement rather than replacing it. Under the revised European Sustainability Reporting Standards (ESRS 2026), gross Scope 1, 2 and 3 emissions are disclosed under E1-8; E1-6 covers climate targets, not the inventory `[ESRS-2026-1563, ESRS E1-6, para. 23; ESRS E1-8, para. 29]`. Cloud computing and data-centre services are a sub-category of Scope 3 Category 1, while electricity for owned data centres is Scope 2 and owned equipment is Category 2 `[ESRS-2026-1563, ESRS E1-8, AR 24(g)]`. The operator still needs the Scope 3 category map, the boundary, the calculation methods and the data quality disclosure required by the GHG Protocol and the ESRS `[GHGP-S3, ch. 11]`.

A useful disclosure states the boundary, the categories included, total and IT energy, PUE, utilisation, the renewable energy factor, the embodied data source, the allocation method for cloud and colocation, and the categories excluded. For AI, it also states the hardware mix, the assumed lifetime and whether training and inference are separated. `[GHGP-S3, ch. 11]` `[EU-DC-2024, Annex IV]`

## 8. Reduction levers and pitfalls

The operational levers are cooling efficiency, power-distribution efficiency, free cooling, heat reuse and the choice of location. PUE captures some of this, but not the carbon intensity of the grid or the embodied emissions of the equipment. `[ISO-IEC-30134-2, §3.1.2]` `[EU-DC-2024, Annex III]`

Utilisation is the lever that PUE misses. Consolidating workloads, scheduling flexible training jobs and avoiding idle capacity can reduce total energy without changing PUE. Hardware lifetime extension, refurbishment and reuse reduce annual embodied emissions; the accounting treatment depends on whether the asset is owned or purchased as a service. `[GHGP-S3, §5.5, Category 2]`

Procurement matters for both operational and embodied emissions: renewable electricity contracts that meet the Scope 2 quality criteria, low-carbon concrete and steel, and supplier PCFs with a declared boundary. `[GHGP-S2, §7.5]` `[GHGP-S3, §5.5, Category 1]`

The common pitfalls are treating PUE as a target rather than a diagnostic, claiming renewable electricity without the contractual chain, ignoring embodied emissions because they are hard to measure, double counting a provider's electricity in the customer's Scope 2, using spend-based factors for AI hardware whose price is volatile, and assuming that efficiency reduces total demand when it may lower the cost of consuming more. `[GHGP-S2, §7.5]` `[IEA-ENERGY-AI, Ch. 2, "Energy for AI"]`

## 9. Worked example (illustrative)

The inputs below are round, explicitly illustrative numbers. They show the arithmetic, not a benchmark.

A data centre uses 10,000 MWh of IT energy in a year. At a PUE of 1.4, total energy is 14,000 MWh. With a grid factor of 0.30 tCO2e/MWh, the location-based Scope 2 result is 4,200 tCO2e. `[ISO-IEC-30134-2, §3.1.2]`

The capital goods acquired in the year are 100 servers at 1.5 tCO2e each (150 tCO2e), 20 accelerators at 5 tCO2e each (100 tCO2e) and 500 tCO2e of construction, for 750 tCO2e in Category 2. `[GHGP-S3, §5.5, Category 2]`

Using an illustrative upstream and losses rate of 10% of total energy, Category 3 is 1,400 MWh × 0.30 = 420 tCO2e. The illustrated total is 4,200 + 750 + 420 = 5,370 tCO2e. The operational share is 78%, the embodied share is 14% and the upstream energy share is 8%. `[GHGP-S3, §5.5, Category 3]`

If PUE falls from 1.4 to 1.3 at the same IT energy, total energy falls from 14,000 to 13,000 MWh, saving 300 tCO2e at the same grid factor. If the servers and accelerators last five years instead of four, their annual embodied charge falls from 250 to 200 tCO2e. Neither change affects the other; report both. `[ISO-IEC-30134-2, §3.1.2]`

## 10. Checklist

1. Map every facility to control: owned, leased, colocation, cloud or AI factory.
2. Assign each emission stream to Scope 1, Scope 2, Category 1, Category 2, Category 3 or Category 11.
3. Collect total and IT energy, PUE, utilisation, renewable energy factor and water data.
4. Collect asset-level PCFs or average factors for servers, accelerators, cooling and construction.
5. State the allocation key for shared infrastructure and cloud services.
6. State the Scope 2 method and the quality of the renewable instruments.
7. Disclose the boundary, exclusions, data quality and AI assumptions.
8. Reconcile the operational, embodied and upstream totals before setting a target.

## Related documents

- [Category 1: purchased goods and services](05-cat1-purchased-goods-services.md)
- [Category 2: capital goods](06-cat2-capital-goods.md)
- [Category 3: fuel- and energy-related activities](07-cat3-fuel-energy-related.md)
- [Category 11: use of sold products](10-cat11-use-of-sold-products.md)
- [Network energy efficiency](12-network-energy-efficiency.md)
- [Renewables and self-generation](13-renewables-self-generation.md)
