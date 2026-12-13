---
id: S3-TEL-00
title: "The telecom value chain and where emissions sit"
level: foundational
scope3_categories: [1, 2, 3, 8, 11, 13, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company, equipment vendor, device OEM, MVNO]
methods: []
key_sources: [GSMA-MNZ-2026, ITU-SUP57, OECD-NETWORKS, CONNECT-EUROPE-2026, GHGP-FAQ, ADEME-ARCEP, GSMA-MNZ-2024]
last_reviewed: 2026-12-03
status: v0.6
part: foundations
order: 1
summary: "Traces the telecom value chain from suppliers and network build to customers, showing where Scope 1, Scope 2 and each Scope 3 category sit."
questions: ["Which parts of a telecom value chain generate the largest Scope 3 emissions?", "How do network operators, tower companies, equipment vendors and device makers differ?", "Why does the same activity appear in different categories for different companies?"]
---

# The telecom value chain and where emissions sit

## Why the value chain dominates

For a telecom operator, most emissions are outside its own walls. The GSMA estimates that operational emissions (Scope 1 and Scope 2) were about 27% of the mobile industry's carbon footprint in 2024, while about 73% came from the value chain (Scope 3). `[GSMA-MNZ-2026, "Emissions from mobile operators", p. 14]` For European operators, Scope 3 is around 80% of total emissions, and 80–90% of that Scope 3 sits upstream in the supply chain, mainly purchased goods and services (Category 1) and capital goods (Category 2). `[CONNECT-EUROPE-2026, p. 69]`

Two consequences follow:

1. A credible telecom climate strategy is a procurement and product strategy, not only a facilities strategy.
2. Measurement quality depends on suppliers, because the largest categories are calculated from data the operator does not generate itself.

## Actors and control

| Actor | What it owns or controls | Where its main emissions sit |
|---|---|---|
| Mobile network operator (MNO) | Spectrum, radio and core network, IT, retail | Scope 1-2 for owned network energy; Scope 3 Category 1 (equipment, services), 2 (rollout), 3, 11 (devices and CPE), 8 (leased towers) |
| Fixed and converged operator | Access network, fibre, exchanges, data centres, CPE | Scope 1-2; Category 1-2 for network and CPE; Category 11 for routers and set-top boxes |
| Tower company (TowerCo) | Passive infrastructure: masts, shelters, power, cooling | Scope 1-2 for site energy it controls; Category 13 for capacity leased to operators; Category 1-2 for steel, concrete, batteries |
| Network equipment vendor | Radio units, baseband, routers, optical equipment | Scope 1-2 for manufacturing; Category 11 for equipment energy use in customer networks |
| Device OEM | Handsets, tablets, modems, wearables | Scope 1-2 for manufacturing; Category 11 for device use; Category 12 for end-of-life |
| Distributor and retailer | Logistics, warehousing, stores, returns | Scope 1-2 for buildings and fleet; Category 9 for transport to customers |
| Managed service provider | Outsourced network operations, field services, IT | Scope 1-2 for its own operations; its client reports the service in Category 1 |
| Data-centre and cloud provider | Compute, cooling, power | Scope 1-2 for its facilities; its telecom client reports purchased cloud in Category 1 |
| Recycler and refurbisher | Collection, repair, material recovery | Scope 1-2 for processing; avoided demand accrues to the party that changes purchasing |
| Investor | Equity, debt, infrastructure funds | Category 15 financed emissions |

## The physical flow

```text
raw materials -> component manufacturing -> equipment assembly
      -> distribution -> operator rollout (capital goods)
      -> network operation (electricity, fuels, cooling)
      -> service delivery -> customer devices and CPE (use phase)
      -> take-back, refurbishment, recycling, disposal
```

Each arrow is a boundary crossing and usually a Scope 3 category. The same tonne of CO2e can appear in several companies' inventories: a vendor's Scope 1 is an operator's Category 1; an operator's Scope 2 is a customer's Category 3; a device OEM's Category 11 is a customer's Scope 2. This is not an error. It reflects different reduction levers at each stage. `[GHGP-FAQ, Q13, p. 20]`

## The materiality profile

GSMA's 2026 analysis, covering 116 operators and 85% of mobile connections, found that four categories account for more than 70% of operator Scope 3 emissions. `[GSMA-MNZ-2026, Executive summary, p. 3]` `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`

| Category | Share of operator Scope 3 |
|---|---|
| 1. Purchased goods and services | about 37% |
| 2. Capital goods | about 15% |
| 3. Fuel- and energy-related activities | material, varies with grid and fuel mix |
| 11. Use of sold products | material, varies with device and CPE sales |

Categories 8 (upstream leased assets) and 15 (investments) each accounted for around 10% of Scope 3 where they applied. Six categories (1, 2, 3, 8, 11 and 15) account for about 92% of Scope 3 `[GSMA-MNZ-2026, p. 14]`, and around 60% of operators disclose at least ten categories `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`.

The global and national splits are not interchangeable. An OECD paper reports that, in a global assessment, the production and use of end-user devices represent about 57% of the annual carbon footprint of the ICT sector, compared with 26% for networks and 16% for data centres; a 2022 French study put devices at 79%, data centres at 16% and networks at 5%. The 2025 ADEME–Arcep update, which includes French use hosted in data centres abroad, reports 29.5 MtCO2e, or 4.4% of France's carbon footprint, with 50% from devices, 46% from data centres and 4% from networks. The differences are boundary effects, not revisions of one estimate. `[OECD-NETWORKS, p. 17]` `[ADEME-ARCEP, p. 4]`

The profile shifts with the business model:

- **Tower-heavy operators** that sold sites to TowerCos report less Scope 1-2 and more Category 8, because they now lease the infrastructure.
- **Wholesale and fibre-only operators** have a smaller device footprint and a larger share in Category 2 for civil works.
- **MVNOs** own little infrastructure; their footprint concentrates in Category 1 (wholesale access purchased) and Category 11 (devices sold).
- **Equipment vendors** report manufacturing emissions in Scope 1-2 and, more importantly, the energy their products consume in customers' networks in Category 11.
- **Device OEMs** carry a large Category 11 and Category 12 footprint, and their customers carry the same devices in Category 1.

## Where the numbers come from

Sector-level estimates combine operator disclosures to CDP (formerly the Carbon Disclosure Project), annual reports and GSMA modelling. They are useful for orientation, not for a company inventory. The GSMA figures are an industry aggregate covering 116 operators and 85% of mobile connections `[GSMA-MNZ-2026, Executive summary, p. 3]`; a single operator should use its own activity data and its own boundary. Disclosure coverage has widened: the 2024 edition analysed 70 operators representing about 55% of mobile connections, while the 2026 edition covers 116 operators and 85%. `[GSMA-MNZ-2024, "Annex: Methodology"]` `[GSMA-MNZ-2026, Executive summary, p. 3]`

ITU-T Supplement 57, the sector-specific Scope 3 guidance for telecom operators, prioritises six categories: 1 (purchased goods and services), 2 (capital goods), 3 (fuel- and energy-related activities), 8 (upstream leased assets), 11 (use of sold products) and 13 (downstream leased assets). It is intended to supplement, not replace, the GHG Protocol. `[ITU-SUP57, §6, p. 8]`

## Design implications

1. **Build the inventory around procurement.** Category 1 and 2 together are usually more than half of Scope 3. A spend cube and a supplier data programme matter more than another office energy audit.
2. **Separate network energy from sold-product energy.** An operator's own network electricity is Scope 2. The electricity used by devices and CPE it sells is Category 11. Mixing them double counts. See [Category 11](10-cat11-use-of-sold-products.md).
3. **Decide the tower boundary explicitly.** Whether site energy is Scope 1-2 or Category 8 changes the inventory by a large amount. See [Scopes and boundaries](01-scopes-boundaries-consolidation.md).
4. **Treat device sales as a product decision.** Selling fewer, longer-lived, repairable devices reduces Category 1 and 11 simultaneously. See [Circular economy](14-circular-economy.md).
5. **Do not count enablement as a reduction.** Connectivity can avoid emissions elsewhere, but avoided emissions are reported separately. See [Enablement](21-enablement-avoided-emissions.md).

## Open questions for a specific company

- Which entities are consolidated, and under which approach?
- Are towers owned, leased or shared, and who controls site energy?
- Are devices sold by the operator or only by third parties?
- Which services are outsourced, and how are those suppliers' emissions allocated?
- Does the company hold equity in network joint ventures or infrastructure funds?

The answers determine the boundary before any number is calculated.
