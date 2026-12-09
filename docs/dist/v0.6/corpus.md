# Telecom Scope 3 Transition corpus

Version 0.6. Generated from the individual Markdown documents in this repository. The frontmatter of each document is preserved so that a reader can recover its identifiers, boundary and source list.

All rights reserved. See LICENSE and docs/cite.html.

The individual documents remain the authoritative source; this file is a convenience export for reading and retrieval.


---

<!-- source: corpus/00-telecom-value-chain.md; id: S3-TEL-00 -->

---
id: S3-TEL-00
title: "The telecom value chain and where emissions sit"
level: foundational
scope3_categories: [1, 2, 3, 8, 11, 13, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company, equipment vendor, device OEM, MVNO]
methods: []
key_sources: [GSMA-MNZ-2026, GSMA-MNZ-2025, ITU-SUP57, OECD-NETWORKS]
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

Categories 8 (upstream leased assets) and 15 (investments) each accounted for around 10% of Scope 3 where they applied. Six categories (1, 2, 3, 8, 11 and 15) account for about 92% of Scope 3, and around 60% of operators disclose at least ten categories. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`

The global and national splits are not interchangeable. An OECD paper reports that, in a global assessment, the production and use of end-user devices represent about 57% of the annual carbon footprint of the ICT sector, compared with 26% for networks and 16% for data centres; a 2022 French study put devices at 79%, data centres at 16% and networks at 5%. The 2025 ADEME–Arcep update, which includes French use hosted in data centres abroad, reports 29.5 MtCO2e, or 4.4% of France's carbon footprint, with 50% from devices, 46% from data centres and 4% from networks. The differences are boundary effects, not revisions of one estimate. `[OECD-NETWORKS, p. 17]` `[ADEME-ARCEP, p. 4]`

The profile shifts with the business model:

- **Tower-heavy operators** that sold sites to TowerCos report less Scope 1-2 and more Category 8, because they now lease the infrastructure.
- **Wholesale and fibre-only operators** have a smaller device footprint and a larger share in Category 2 for civil works.
- **MVNOs** own little infrastructure; their footprint concentrates in Category 1 (wholesale access purchased) and Category 11 (devices sold).
- **Equipment vendors** report manufacturing emissions in Scope 1-2 and, more importantly, the energy their products consume in customers' networks in Category 11.
- **Device OEMs** carry a large Category 11 and Category 12 footprint, and their customers carry the same devices in Category 1.

## Where the numbers come from

Sector-level estimates combine operator disclosures to CDP (formerly the Carbon Disclosure Project), annual reports and GSMA modelling. They are useful for orientation, not for a company inventory. A single operator should use its own activity data and its own boundary. `[GSMA-MNZ-2026, Executive summary, p. 3]` `[ITU-SUP57, §6]` Disclosure coverage has widened: the 2024 edition analysed 70 operators representing about 55% of mobile connections, while the 2026 edition covers 116 operators and 85%. `[GSMA-MNZ-2024, "Annex: Methodology"]` `[GSMA-MNZ-2026, Executive summary, p. 3]`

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


---

<!-- source: corpus/01-scopes-boundaries-consolidation.md; id: S3-TEL-01 -->

---
id: S3-TEL-01
title: "Scopes, boundaries and consolidation"
level: foundational
scope3_categories: [1, 2, 3, 8, 13, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: []
key_sources: [GHGP-CORP, GHGP-S2, GHGP-S3, GHGP-CS-P1-2025, GHGP-ISO-2026, ITU-L1450, ITU-SUP57, ITU-SUP64, NGMN-ESR, CKH-GHG]
last_reviewed: 2026-12-05
status: v0.6
part: foundations
order: 2
summary: "Sets the boundary decisions that precede every Scope 3 number: consolidation approach, scopes, leases, joint ventures, network sharing and the treatment of sold services."
questions: ["Which consolidation approach should a telecom use?", "How should leases and network-sharing agreements be treated?", "What changes when a tower company or data-centre operator is in the value chain?"]
---

# Scopes, boundaries and consolidation

## The three scopes

| Scope | Definition | Telecom examples |
|---|---|---|
| Scope 1 | Direct emissions from sources owned or controlled by the company | Diesel generators, fleet fuel, refrigerant leakage from cooling, gas heating, owned vehicles |
| Scope 2 | Indirect emissions from purchased electricity, heat, steam and cooling | Network electricity, data-centre electricity, offices and stores |
| Scope 3 | All other indirect emissions in the value chain, in 15 categories | Purchased equipment, network rollout, device use, leased towers, investments |

The scopes are defined in the GHG Protocol Corporate Standard and operationalised for the value chain in the Scope 3 Standard. `[GHGP-CORP, ch. 4]` `[GHGP-S3, ch. 1]` Scope 2 has its own guidance, including dual reporting of location-based and market-based results. `[GHGP-S2, §7.4]`

## Consolidation approaches

A company must choose one approach and apply it consistently:

| Approach | Rule | Consequence for telecom |
|---|---|---|
| Equity share | Account for emissions in proportion to ownership | Joint ventures and associates contribute their share; tower stakes and fibre SPVs are partly included |
| Financial control | Account for 100% of emissions from entities the company financially controls | Leased assets usually fall outside; joint ventures often outside |
| Operational control | Account for 100% of emissions from operations the company operates | Shared sites need an operating agreement; the operator that runs the site carries the energy |

The choice changes the inventory materially. A company that operates a network it does not own may report the electricity under Scope 1-2 under operational control; under equity share it may report only its ownership share. `[GHGP-CORP, ch. 3-4]`

The Scope 3 Standard requires the consolidation approach to be disclosed together with the inventory. `[GHGP-S3, ch. 11]`

The Corporate Standard revision would change the financial-control test. The December 2025 phase 1 progress update proposes to define financial control by reference to the company's consolidated financial statements, applying the same accounting standard and consolidation methods, instead of a separate GHG-specific control test. Equity-method investees, associates and joint ventures outside the financial consolidation would leave Scope 1 and 2 and be reported in Category 15 at the owned percentage. `[GHGP-CS-P1-2025, §4.2]` The proposal is a draft, not a standard in force.

## Sector footprint and sector budget

A company boundary is not a sector boundary. ITU-T L.1450 defines both: Part I is the method for the environmental footprint of the ICT sector, built from national and organisational data with explicit treatment of imports, exports and life cycle stages; Part II turns a global carbon budget into a sector budget and a trajectory, using proportional contraction or an adjustment for the sector's net second-order effects. `[ITU-L1450, §1 Scope, p. 1]`

The distinction matters when an operator compares itself with "the sector". A company target is set against a company inventory under the GHG Protocol; a sector trajectory is derived from a different boundary and a different allocation of the budget. The two can be put side by side only after saying which boundary each uses, and a sector figure is not a benchmark that an individual company meets or misses on its own.

## Leased assets, towers and network sharing

Tower companies create the hardest boundary questions in telecom.

**Default position in sector guidance.** The ITU-T Scope 3 guidance for telecom operators treats leased towers as Category 8 (upstream leased assets) for the lessee, with the operational emissions of the asset reported by the party that controls them. Where the operator controls the site's power and cooling, it may include that energy in its Scope 1-2. `[ITU-SUP57, Category 8]` The GSMA, GeSI and ITU guidance is the reference used by operators such as CK Hutchison, which states that it includes fuel and electricity attributable to TowerCo-managed passive assets in Scope 1-2 where it has operational control, and its share of shared-site consumption by sub-metering or commercial agreement. `[CKH-GHG, p. 2]`

**What this means in practice.**

1. If the operator runs the site, site energy is Scope 1-2 and the tower structure's manufacturing emissions are Category 8 (or Category 2 if owned).
2. If the TowerCo runs the site, the TowerCo reports the energy in its Scope 1-2 and the operator reports the service in Category 8 (or Category 1, depending on the contract).
3. Manufacturing emissions of a leased tower are optional in Category 8 under the GHG Protocol, but ITU guidance recommends including cradle-to-gate emissions where data allow. `[ITU-SUP57, Category 8]`

**Network sharing.** ITU-T Supplement 64 (June 2026) sets out allocation methods for shared base station sites. It distinguishes passive sharing (masts, power, shelters), active sharing models — MORAN (multiple operators, shared radio access network), MOCN (multiple operators, shared core network), GWCN (gateway core network) and INS (infrastructure sharing) — and roles: MOP (master or main operator) and POP (participating operator). Under equity or financial control, owners bear passive-infrastructure emissions; under operational control, emissions are allocated proportionally, often by telecommunications equipment electricity use. In active sharing, participating operators lease radio capacity from the main operator and report proportional Category 8 emissions; allocation can use traffic or carrier counts. `[ITU-SUP64, §10]`

**Avoiding "disappearing" emissions.** If a TowerCo reports leased-asset emissions in Category 13 while the operator reports the same activity in Category 8, and neither reports Scope 1-2, the emissions disappear from the combined total. Contracts should state who measures and reports the energy. `[ITU-SUP57, Category 8]` `[NGMN-ESR, §2.2, p. 15]`

## Organizational boundary checklist

- List every legal entity and classify it: subsidiary, joint venture, associate, lease, franchise.
- Apply the chosen consolidation approach to each.
- Identify which entity operates each network site, data centre and office.
- For each leased asset, record whether the lease is an operating or finance lease and who controls energy.
- Document outsourcing: managed services, field maintenance, call centres, cloud.
- Record divestments and acquisitions in the reporting year.
- Disclose the approach, the entity list logic and any exclusions.

## Base year and recalculation

The base year is the reference for targets and progress. Under the SBTi Corporate Net-Zero Standard the base year must not be earlier than 2015, and Scope 1 and 2 targets must share a base year; Scope 3 targets may use a different one if data justify it. `[SBTI-CNZS, C16, p. 21]`

Recalculate the base year when a structural change would materially alter the inventory:

| Trigger | Example | Treatment |
|---|---|---|
| Acquisition or divestment | Sale of towers to a TowerCo | Recalculate base year and current year for the transferred activity |
| Outsourcing or insourcing | Transfer of network operations to a managed service provider | Recalculate to keep the boundary comparable |
| Methodology change | Switch from spend-based to supplier-specific data | Recalculate if the effect is material; disclose |
| Error correction | Unit error or double count | Correct and disclose |
| Organic growth or decline | More subscribers | No recalculation; explain in the report |

Define "material" in a policy before it is needed. A common threshold is 5% of the affected scope or category, but the choice must be justified and applied consistently.

## Exclusion thresholds in the draft revision

The current standard is qualitative: the completeness principle requires a company to account for all emissions in its inventory boundary and to disclose and justify exclusions. `[GHGP-CORP, ch. 1]` The December 2025 Corporate Standard progress update proposes to make it quantitative with separate thresholds: at least 99% of Scope 1 emissions, 99% of Scope 2 emissions and 95% of total required Scope 3 emissions, so that no more than 1%, 1% and 5% respectively may be excluded. Companies would have to quantify total emissions to justify an exclusion, and Scope 3 reporting would become a requirement of the Corporate Standard rather than an optional category. `[GHGP-CS-P1-2025, §5.1; §5.2]` The December 2025 document records that the Scope 2 threshold is under review by the Scope 2 technical working group. `[GHGP-CS-P1-2025, §5.2, fn. 14]`

The March 2026 Scope 3 progress update repeats the 95% rule as Revision B1, requires total required Scope 3 emissions to be quantified to show that exclusions stay within 5% (Revision B2), allows de minimis exclusions inside the same 5% (Revision B5), and requires required and optional emissions to be reported separately (Revision B7). `[GHGP-S3-P1-2026, §3.2; Revisions B1, B2, B5, B7]` The threshold would not apply to optional emissions. `[GHGP-S3-P1-2026, §3.2]`

For a telecom, the practical consequence is that a boundary statement would need to demonstrate coverage numerically, not only describe the perimeter. A group that excludes a joint venture, a small tower entity or an outsourced activity would have to size the exclusion against total required emissions.

## The consolidated standard (announced, not in force)

On 29 July 2026 GHG Protocol and the International Organization for Standardization (ISO) announced that they will publish a single, co-branded corporate standard. The consolidated Corporate Standard (version 3.0) will integrate the Corporate Standard, Scope 2 Guidance, Scope 3 Standard and the Actions and Market Instruments workstream with ISO 14064-1, in two parts: general requirements and the physical inventory, and actions and market instruments, with the part structure still subject to change. `[GHGP-ISO-2026, "Standard Development Plan", v2.0, §1; §6]` The plan estimates a consolidated draft for public consultation in the second quarter of 2027 and publication in the fourth quarter of 2028. `[GHGP-ISO-2026, "Standard Development Plan", v2.0, §9]`

Nothing in this corpus changes until that standard is published. Inventories should continue to be built on the current standards. Structuring the data so that required and optional emissions, scopes and data types can be separated will make the next standard easier to adopt.

## GWP sets and gases

Use one IPCC Assessment Report set consistently. The GHG Protocol requires reporting of the seven Kyoto gases and allows the use of AR5 or AR6 global warming potentials; the chosen set must be disclosed and not changed silently. Refrigerants are a common telecom error: R-410A and R-134a have high GWP values, so a small leak can be material in Scope 1.

## Boundary statement template

A defensible boundary statement answers six questions:

1. Which consolidation approach is used?
2. Which entities and sites are included?
3. How are leases, towers and shared sites treated?
4. Which Scope 3 categories are included, and which are excluded with justification?
5. Which base year and GWP set are used?
6. What changed compared with the previous report?

Without these six answers, a Scope 3 number cannot be compared with another company's.


---

<!-- source: corpus/02-scope3-categories.md; id: S3-TEL-02 -->

---
id: S3-TEL-02
title: "The 15 Scope 3 categories and their telecom relevance"
level: foundational
scope3_categories: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
telecom_segments: [mobile network operator, fixed network operator, equipment vendor, device OEM]
methods: []
key_sources: [GHGP-S3, GHGP-S3-P1-2026, GHGP-FAQ, ITU-SUP57, GSMA-MNZ-2026]
last_reviewed: 2026-12-05
status: v0.6
part: foundations
order: 3
summary: "Explains the 15 GHG Protocol Scope 3 categories and the telecom activities that typically fall into each, including where double counting can occur."
questions: ["Which Scope 3 categories matter most for a telecom?", "How do the 15 categories differ from the three scopes?", "When can one activity appear in more than one category?"]
---

# The 15 Scope 3 categories and their telecom relevance

## Structure

The Scope 3 Standard divides value-chain emissions into 15 categories. Categories 1–8 are upstream (before the company's operations); categories 9–15 are downstream (after its goods and services leave its control). The categories are intended to be mutually exclusive for one reporting company, so the same emission is not counted twice within an inventory. `[GHGP-S3, §5.4, Table 5.4]`

The boundary between categories follows the financial transaction: a purchased service is upstream, a sold product is downstream. `[GHGP-FAQ, Q2, p. 7]`

## Upstream categories

| # | Category | Minimum boundary | Telecom relevance |
|---|---|---|---|
| 1 | Purchased goods and services | Cradle-to-gate emissions of goods and services purchased in the reporting year, not included in Categories 2–8 | Very high. Network equipment, CPE, devices for resale, IT, content, outsourced operations, cloud |
| 2 | Capital goods | Cradle-to-gate emissions of capital goods purchased or acquired in the reporting year | High. Radio sites, fibre and civil works, data-centre equipment, vehicles, buildings |
| 3 | Fuel- and energy-related activities | Extraction, production and transport of fuels consumed; transmission and distribution losses; upstream emissions of purchased electricity | Medium to high. Depends on grid intensity and diesel use |
| 4 | Upstream transportation and distribution | Transport of purchased products between tier-1 suppliers and own operations, plus third-party logistics and warehousing | Low to medium. Inbound equipment logistics, warehousing |
| 5 | Waste generated in operations | Disposal and treatment of operational waste in facilities not owned or controlled | Low. Packaging, network scrap, construction waste |
| 6 | Business travel | Employee travel in third-party vehicles | Low. Air travel is usually the largest component |
| 7 | Employee commuting | Commuting and, optionally, teleworking | Low to medium. Large workforces, fleet and office footprint |
| 8 | Upstream leased assets | Operation of assets leased by the company and not included in Scope 1-2; cradle-to-gate optional | Medium to high. Leased towers, leased IT, leased offices, leased data-centre capacity |

## Downstream categories

| # | Category | Minimum boundary | Telecom relevance |
|---|---|---|---|
| 9 | Downstream transportation and distribution | Transport of sold products between own operations and the end consumer, paid by third parties; warehousing | Low. Device and CPE distribution, retail |
| 10 | Processing of sold products | Processing of intermediate products by third parties | Negligible for most telecom companies |
| 11 | Use of sold products | Direct use-phase emissions of sold products over their expected lifetime | High. Devices, routers, set-top boxes, IoT, equipment sold to other operators |
| 12 | End-of-life treatment of sold products | Waste disposal and treatment of sold products at end of life | Low but visible. E-waste, take-back |
| 13 | Downstream leased assets | Operation of assets owned by the company and leased to others, not in Scope 1-2 | Low to medium. Tower capacity, colocation, space and fibre leased to others |
| 14 | Franchises | Scope 1-2 emissions of franchisees | Low. Retail franchise stores |
| 15 | Investments | Scope 1-2 emissions of investees, proportional to the investment | Medium where material. Joint ventures, associates, infrastructure funds |

## Proposed Category 16 (draft, not in force)

The March 2026 Scope 3 progress update proposes a sixteenth category for "other value chain activities" that do not satisfy the required or optional boundaries of Scope 1, Scope 2 or categories 1 to 15. The category covers facilitated activities, where the reporting company earns direct transactional income from a third-party activity but never buys, sells or owns it, and it includes a licensing subcategory. All subcategories except 16.5 (distribution of fuel and/or energy) would be optional; 16.5 is the proposed required exception, and it covers distributors such as pipeline operators and oil and gas distributors. Insurance, underwriting and other financial services would move out of Category 15 into optional Category 16, leaving Category 15 to financed emissions. `[GHGP-S3-P1-2026, §3.15, §4.4-§4.5; Revisions B11, C3-C4]` The draft does not prescribe calculation methods for Category 16 and would require optional emissions to be reported separately from required emissions. `[GHGP-S3-P1-2026, Annex C; Revisions B7, B12]`

The 15 categories remain the current standard. A telecom group that earns transactional income from activities it does not own — a marketplace, device financing arranged by a partner, insurance sold with a handset, or licensed content and technology — should track the proposal, because those activities currently have no clear home in categories 1 to 15.

## Relevance criteria

The standard does not require every category to be quantified in detail, but it does require a relevance assessment and disclosure of exclusions. Criteria include size, influence, risk, stakeholder concern, outsourcing and sector guidance. `[GHGP-S3, Table 6.1]`

For telecom, sector guidance narrows the priority: ITU-T Supplement 57 identifies six most significant categories: 1, 2, 3, 8, 11 and 13. `[ITU-SUP57, §6, p. 8]` GSMA data confirm that Categories 1, 2, 3 and 11 account for more than 70% of operator Scope 3, with 8 and 15 material where applicable. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`

## A practical materiality band

The bands below are starting points for screening, not benchmarks. Every company must test them against its own data.

| Band | Categories | Action |
|---|---|---|
| Very high | 1, 2, 11 | Supplier-specific or average-data methods; annual data collection; targets |
| High | 3, 8, 15 (where applicable) | Activity-based calculation; contractual data for leases and investments |
| Medium | 4, 7, 13 | Estimate with average data; refine if the estimate exceeds the materiality threshold |
| Low | 5, 6, 9, 12, 14 | Estimate, disclose method, review annually |
| Negligible | 10 | Screen out with justification unless the company sells intermediate components |

## Category rules that are often missed

- **No double counting inside the inventory.** A service purchased from a supplier belongs in Category 1, not also in Category 4 or 5. The supplier reports its own operational emissions in its Scope 1-2. `[GHGP-S3, §5.4]`
- **Capital goods are counted once, in the year of acquisition.** The GHG Protocol does not allow depreciating capital goods emissions over their useful life. `[GHGP-S3, §5.5, Category 2, Box 5.4]`
- **Category 3 excludes the combustion emissions already in Scope 1 or 2.** It covers the upstream fuel chain and grid losses only. `[GHGP-S2, ch. 6]`
- **Category 11 covers use, not the operator's own network.** A network operator's own electricity is Scope 2; the use of devices and CPE it sells is Category 11. See [Category 11](10-cat11-use-of-sold-products.md).
- **Category 15 follows the money.** Equity and debt in joint ventures and funds belong there, not in Category 1. `[PCAF, Part A, "Attribution of emissions", p. 41]`

## What must be reported

For each category, the Scope 3 Standard requires:

1. Emissions in tonnes of CO2e.
2. A description of the method, data sources and allocation assumptions.
3. A description of data quality.
4. Any categories or activities excluded, with justification.
5. The percentage of emissions calculated using primary versus secondary data. `[GHGP-S3, ch. 11]`

This is the minimum. Sector guidance and assurance providers usually ask for more: a method statement per category, a data lineage trail and a comparison with the prior year.

## Category selection decision tree

```text
Does the company purchase the good or service?
  yes -> is it a capital asset with a life over one year?
           yes -> Category 2
           no  -> Category 1
  no  -> does the company sell a product that consumes energy?
           yes -> Category 11
           no  -> is the asset leased rather than owned?
                    as lessee -> Category 8
                    as lessor -> Category 13
                    neither  -> assess Categories 3-7, 9-10, 12, 14, 15 by activity
```

## Links

- Category 1: [Purchased goods and services](05-cat1-purchased-goods-services.md)
- Category 2: [Capital goods](06-cat2-capital-goods.md)
- Category 3: [Fuel- and energy-related activities](07-cat3-fuel-energy-related.md)
- Categories 4–8: [Other upstream](08-other-upstream.md)
- Categories 9–14: [Downstream other than use](09-downstream-non-use.md)
- Category 11: [Use of sold products](10-cat11-use-of-sold-products.md)
- Category 15: [Investments](11-cat15-investments.md)


---

<!-- source: corpus/03-data-quality-uncertainty.md; id: S3-TEL-03 -->

---
id: S3-TEL-03
title: "Data quality, uncertainty and screening"
level: foundational
scope3_categories: [1, 2, 3, 8, 11, 15]
telecom_segments: [mobile network operator, fixed network operator, equipment vendor, device OEM]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, GHGP-S3-P1-2026, GHGP-S3-GUIDE, GHGP-FAQ, ITU-SUP57]
last_reviewed: 2026-12-05
status: v0.6
part: foundations
order: 4
summary: "Explains screening, data quality, uncertainty and the evidence needed to choose between supplier-specific, average-data and spend-based methods."
questions: ["How should a telecom screen its Scope 3 inventory?", "What makes emissions data good enough?", "How should uncertainty be reported?"]
---

# Data quality, uncertainty and screening

## The five data quality indicators

The Scope 3 Standard defines five indicators. They are dimensions of representativeness, not a single score. `[GHGP-S3, §7.3]`

| Indicator | Question it answers |
|---|---|
| Technological representativeness | Does the data reflect the actual technology used? |
| Temporal representativeness | Does it reflect the actual year or age of the activity? |
| Geographical representativeness | Does it reflect the actual country, region or site? |
| Completeness | Does it cover all relevant sites and normal fluctuations? |
| Reliability | Are the sources, collection methods and verification dependable? |

The standard provides an example scoring rubric in Box 7.2: data from the same technology, less than three years old, from the same area, covering all relevant sites and verified by measurement scores best; data from a different technology, older than ten years or from a different area scores worst. `[GHGP-S3, §7.3]` The scoring is judgemental and must be documented.

## A practical scoring rubric

The rubric below is a working aid, not a replacement for the standard. Score each dimension from 1 (best) to 5 (worst), then report the profile rather than a single average.

| Score | Technology | Vintage | Geography | Completeness | Reliability |
|---|---|---|---|---|---|
| 1 | Same technology and generation | Same reporting year | Same country and grid region | All sites, full year | Metered and verified |
| 2 | Similar technology | 1-2 years old | Same country | More than 90% of sites | Metered, not verified |
| 3 | Different technology, same category | 3-5 years old | Similar market | 75-90% of sites | Calculated from invoices |
| 4 | Broad category average | 5-10 years old | Regional average | 50-75% of sites | Estimated from spend |
| 5 | Generic global average | Older than 10 years | Global average | Less than 50% of sites | Assumption, no documentation |

## Primary versus secondary data

**Primary data** comes from a specific supplier or activity in the value chain: a product carbon footprint, a supplier's allocated emissions, metered electricity, litres of diesel, invoices with quantities.

**Secondary data** is not specific: industry averages, spend-based factors from environmentally extended input-output (EEIO) models, literature values.

The GHG Protocol notes that more specific data is not automatically more accurate. A supplier-specific footprint with a truncated boundary can be worse than a well-matched industry average. `[GHGP-S3-GUIDE, "Data quality"]` Judge specificity and accuracy separately.

A useful hierarchy for telecom procurement:

1. Supplier product carbon footprint, verified, cradle-to-gate, matching the purchased model.
2. Supplier product carbon footprint, unverified, matching the model.
3. Supplier average footprint for a product family.
4. Industry average for the equipment class.
5. Spend-based estimate using an EEIO factor.

Move down the hierarchy only when the data above is unavailable, and record why.

## Draft data-quality revisions (March 2026)

The March 2026 Scope 3 progress update proposes to make data quality visible in the inventory structure, not only in the method note. Revision A1 would require reported Scope 3 emissions to be disaggregated by data type: emissions calculated from specific activity data and specific emission factors, emissions calculated with spend-based methods, and an "unclassified" share where the company cannot classify them. The parallel Corporate Standard work is considering a fifth tier for measured data, and the classification rules are not final. `[GHGP-S3-P1-2026, §2.2; Revision A1]` Revision A2 would require a company to disclose whether its inventory is verified. `[GHGP-S3-P1-2026, Revision A2]`

Two supporting revisions turn data quality into a target: companies should set data specificity goals (Revision A6) and data quality improvement targets (Revision A7). `[GHGP-S3-P1-2026, Revisions A6-A7]` Revision A8 would restrict corporate-level data allocation to homogeneous value chain partners and allow non-attributable corporate data to be allocated to a partner's sold products. `[GHGP-S3-P1-2026, Revision A8]` The revisions are draft and subject to change.

For a telecom, the data-type split maps onto the existing method hierarchy: supplier product footprints and metered energy are specific; spend-based Category 1 and 2 estimates are not. A data model that already tags each line with method and source can produce the new disclosure without a rebuild.

## Where uncertainty comes from

| Source | Telecom example | Mitigation |
|---|---|---|
| Parameter uncertainty | Diesel consumption estimated from run-hours rather than metered | Install metering or use generator logs |
| Model uncertainty | Spend-based factor does not reflect the actual equipment mix | Replace with physical data over time |
| Allocation uncertainty | Shared site energy split between two operators | Contractual allocation formula; sub-metering |
| Boundary uncertainty | Supplier footprint excludes upstream mining | Request cradle-to-gate and check the boundary |
| Temporal mismatch | Device footprint from a 2022 model used for 2026 sales | Request current model data |
| Unit errors | Gross versus net calorific value; kWh versus MWh | Unit checks in the calculation tool |

Do not invent a single percentage uncertainty. Describe the dominant sources and, where possible, provide a range from a sensitivity test (for example, low and high activity data with the same factor).

## Screening

Screening is a rough first estimate used to decide where to invest measurement effort. It should be:

- **Fast.** Use spend data, headcount, floor area, fleet lists and equipment counts.
- **Documented.** Record the method, factor source and year.
- **Explicitly provisional.** Label it a screening estimate in any internal report.
- **Replaced.** Set a date by which the largest categories move to a better method.

A screening exercise typically takes days, not months. The output is a ranked list of categories and a data improvement plan.

## Materiality thresholds

Define thresholds in a policy. A workable structure:

| Threshold | Consequence |
|---|---|
| Category above 5% of total Scope 3 | Supplier-specific or activity-based method required; annual refresh |
| Category 1-5% | Average-data method acceptable; refine every two years |
| Category below 1% | Estimate and disclose; review annually |
| Any excluded category | Written justification and estimated size |

Thresholds are a management tool. Under the current standard the requirement is to account for all Scope 3 emissions and justify exclusions. `[GHGP-S3, ch. 6]` The March 2026 draft would make completeness quantitative: at least 95% of total required Scope 3 emissions, with exclusions capped at 5% and total required emissions quantified to demonstrate the cap. `[GHGP-S3-P1-2026, §3.2; Revisions B1-B2]` `[GHGP-CS-P1-2025, §5.1]`

## Data quality documentation template

For each category, record:

1. **Method**: supplier-specific, average-data, spend-based or hybrid.
2. **Activity data**: source system, owner, unit, coverage, vintage.
3. **Emission factors**: source, geography, year, unit basis.
4. **Allocation**: formula and rationale (especially shared sites and multi-product suppliers).
5. **Completeness**: share of spend or activity covered by primary data.
6. **Quality score**: the five indicators.
7. **Known limitations**: what the number does not capture.
8. **Improvement action**: owner and date.

This template is the backbone of assurance readiness. See [Measurement workflow](19-measurement-workflow.md).

## Telecom-specific data gaps

- **Device footprints**: not every model has a published footprint; sales mix changes yearly.
- **Network equipment**: vendors publish corporate emissions more often than product footprints.
- **Tower energy**: sub-metering is uncommon on shared sites; allocation relies on contracts.
- **Cloud and content**: supplier emissions are allocated by spend or usage, not by service.
- **CPE in the field**: installed base and average power are estimated, not measured.
- **Repair and refurbishment**: data sits with service partners, not procurement.

Each gap should appear in the improvement plan with an owner. An honest gap is better than a false precision.


---

<!-- source: corpus/04-emission-factors.md; id: S3-TEL-04 -->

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


---

<!-- source: corpus/05-cat1-purchased-goods-services.md; id: S3-TEL-05 -->

---
id: S3-TEL-05
title: "Scope 3 Category 1: purchased goods and services"
level: applied
scope3_categories: [1]
telecom_segments: [mobile network operator, fixed network operator, MVNO, equipment vendor]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, GHGP-S3-GUIDE, ITU-SUP57, GSMA-MNZ-2026, GHGP-ICT]
last_reviewed: 2026-12-03
status: v0.6
part: categories
order: 1
summary: "Covers Category 1 purchased goods and services: network equipment, services, cloud, devices and the methods used to estimate their cradle-to-gate emissions."
questions: ["What belongs in Category 1 for a telecom?", "How should purchased cloud and data-centre services be treated?", "When should a supplier-specific factor replace a spend-based estimate?"]
---

# Scope 3 Category 1: purchased goods and services

## Definition

Category 1 covers the extraction, production and transportation of goods and services purchased or acquired by the reporting company in the reporting year, not already included in Categories 2–8. The minimum boundary is cradle-to-gate: everything up to the point where the good or service is delivered. `[GHGP-S3, §5.5, Category 1]`

For a telecom operator, Category 1 is usually the largest single category, at about 37% of Scope 3 in the GSMA 2026 analysis. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`

## What belongs in Category 1 for telecom

| Purchase | Typical treatment | Notes |
|---|---|---|
| Network equipment not capitalised (spares, repairs, consumables) | Supplier-specific or average-data | Capitalised equipment goes to Category 2 |
| Customer premises equipment (CPE) purchased for resale or lease | Supplier-specific | Routers, set-top boxes, optical network terminals, small cells |
| Mobile devices purchased for resale | Supplier-specific product carbon footprint | Handsets, tablets, wearables |
| IT hardware and software licences | Supplier-specific or spend-based | Laptops, servers, SaaS |
| Cloud and hosting services | Supplier-specific or spend-based | Allocate by usage or spend; avoid double counting with Category 2 data-centre equipment |
| Outsourced network operations and field services | Spend-based or supplier-specific | The supplier's own Scope 1-2, allocated to the contract |
| Call centres, marketing, professional services | Spend-based | Usually small but easy to include |
| Content and media rights | Spend-based | Material for pay-TV and streaming operators |
| Energy purchased for resale (for example to tenants) | Activity-based | The upstream emissions of the electricity sold; see Category 3 |
| Packaging and logistics materials | Average-data | Often counted with the product or in Category 5 |

**Boundary rule.** The decision between Category 1 and Category 2 follows the company's capitalisation policy, not the size of the invoice. If the asset is capitalised and has a useful life over one year, it is Category 2. Document the policy and apply it consistently. See [Category 2](06-cat2-capital-goods.md).

## Methods

### Supplier-specific

Use a product carbon footprint (PCF), a supplier-level allocation or a verified environmental product declaration (EPD).

```text
Category 1 emissions = sum over goods (quantity purchased x PCF per unit)
                     + sum over services (supplier emissions allocated to the contract)
```

Supplier-level allocation:

```text
allocated emissions = supplier Scope 1+2 (+ agreed upstream)
                      x (spend with supplier / supplier total revenue)
```

The allocation ratio is a proxy. Prefer product-level data where the purchase is concentrated.

### Average-data

Use an industry average factor per equipment class or material.

```text
emissions = quantity x average factor (kgCO2e per unit or per kg)
```

Average-data is appropriate when the supplier cannot provide a footprint and the category is not among the largest. It is weaker on technological representativeness.

### Spend-based

Use an environmentally extended input-output (EEIO) factor per unit of expenditure.

```text
emissions = spend in the reporting year x EEIO factor (kgCO2e per currency unit)
```

Spend-based methods are quick and complete but insensitive to supplier choice and efficiency. Use them for screening and for small, heterogeneous spend. `[GHGP-S3-GUIDE, "Spend-based method"]`

### Hybrid

Combine supplier-specific data for the largest suppliers with average or spend-based data for the tail. Report the share covered by each method. This is the normal end state for a mature telecom inventory.

## Choosing a method

```text
Is the purchase more than 5% of Category 1, or a strategic supplier?
  yes -> request a product carbon footprint or supplier allocation
           available and credible? -> supplier-specific
           not available? -> average-data + engagement plan
  no  -> is physical quantity available?
           yes -> average-data
           no  -> spend-based
```

## Product carbon footprint request checklist

Ask suppliers for:

1. **Boundary**: cradle-to-gate, with a list of included life-cycle stages.
2. **Functional unit**: one unit of the model sold, with configuration.
3. **Allocation**: how shared manufacturing and overheads are allocated.
4. **GWP set**: AR5 or AR6, 100-year horizon.
5. **Geography**: manufacturing locations and grid factors used.
6. **Vintage**: model year and data year.
7. **Verification**: internal review, third-party verification or none.
8. **Data quality**: primary versus secondary data share.

Reject or flag footprints that omit upstream mining, use a different functional unit or do not state the GWP set.

The GHG Protocol ICT Sector Guidance complements the Product Standard with a method for telecommunications network services, including a functional unit and a boundary for the service. `[GHGP-ICT, ch. 2, §2.3]`

## Data collection in practice

- Build a **spend cube** from accounts payable, tagged by category, supplier, country and business unit.
- Map the top 20 suppliers, which usually cover most of the spend.
- Add **physical quantities** for equipment, devices and CPE from procurement systems.
- Store PCFs in a supplier data register with model, year and verification status.
- Reconcile the Category 1 boundary with finance: excluded spend (taxes, salaries, intercompany) and capitalised spend.
- Keep invoices and contracts as evidence for assurance.

## Worked example (illustrative)

An operator buys 100,000 routers for resale. Each has a supplier footprint of 45 kgCO2e cradle-to-gate. It also spends EUR 20 million on outsourced field services, with an EEIO factor of 0.18 kgCO2e per euro.

```text
Routers       = 100,000 x 45 kgCO2e = 4,500,000 kgCO2e = 4,500 tCO2e
Services      = 20,000,000 x 0.18 kgCO2e/EUR = 3,600,000 kgCO2e = 3,600 tCO2e
Category 1    = 4,500 + 3,600 = 8,100 tCO2e
```

The numbers are invented to show the arithmetic. The service factor is a spend proxy, so it would be flagged as low quality in the data quality register.

## Supplier engagement

Category 1 is reduced by changing what is bought, not only by asking suppliers to decarbonise. Four levers:

1. **Specification**: efficiency, repairability, recycled content, design for disassembly.
2. **Supplier targets**: prefer suppliers with validated science-based targets and a transition plan.
3. **Product choice**: refurbished or remanufactured equipment where performance allows.
4. **Demand reduction**: longer refresh cycles, device-as-a-service, fewer SKUs.

See [Supplier engagement](15-supplier-engagement.md) and [Circular economy](14-circular-economy.md).

## Pitfalls

- **Double counting with Category 2** when capitalised equipment is also included in Category 1.
- **Double counting devices**: a device sold by the operator is Category 1 only if the operator purchases it; the OEM's manufacturing emissions and the operator's Category 1 are the same emissions seen from two companies, which is expected.
- **Cloud services**: purchased cloud is Category 1; owned servers are Category 2; do not count both for the same workload.
- **Content**: streaming rights and content production are often the largest Category 1 line for media-heavy operators, not network equipment.
- **Currency**: spend-based factors are currency- and year-specific. Convert consistently and state the base year.
- **EEIO coverage**: input-output factors include margins and are sector averages; they cannot show that one supplier is cleaner than another.
- **Intercompany purchases**: eliminate transactions within the consolidated boundary.

## Related documents

- [Category 2](06-cat2-capital-goods.md)
- [Emission factors](04-emission-factors.md)
- [Calculation recipes](20-calculation-recipes.md)
- [Supplier engagement](15-supplier-engagement.md)


---

<!-- source: corpus/06-cat2-capital-goods.md; id: S3-TEL-06 -->

---
id: S3-TEL-06
title: "Scope 3 Category 2: capital goods"
level: applied
scope3_categories: [2]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, ITU-SUP57, GSMA-MNZ-2026, WORLD-BANK-GREENTEL]
last_reviewed: 2026-12-05
status: v0.6
part: categories
order: 2
summary: "Covers Category 2 capital goods, including network equipment, buildings, data-centre hardware and the rule that emissions are counted in the year of acquisition."
questions: ["What is a capital good for a telecom?", "Can capital goods emissions be depreciated?", "How should construction and infrastructure be treated?"]
---

# Scope 3 Category 2: capital goods

## Definition

Category 2 covers the extraction, production and transportation of capital goods purchased or acquired by the reporting company in the reporting year. The minimum boundary is cradle-to-gate. `[GHGP-S3, §5.5, Category 2]`

Capital goods are final goods with a useful life of more than one year that the company uses to produce goods or provide services. For telecom: radio sites, antennas, baseband units, fibre and cable, ducts and civil works, data-centre equipment, buildings, vehicles and test equipment.

Category 2 is about 15% of operator Scope 3 in the GSMA 2026 analysis, second only to Category 1. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`

## Category 1 or Category 2?

| Test | Category 1 | Category 2 |
|---|---|---|
| Capitalised on the balance sheet with a life over one year | No | Yes |
| Consumed or expensed in the year | Yes | No |
| Example | Spare parts, repairs, devices for resale | New radio site, fibre build, data-centre fit-out |
| Counting rule | Year of purchase | Year of acquisition, once |

The GHG Protocol does not permit depreciating capital goods emissions over their useful life. A fibre build is counted in the year it is acquired, even though it will operate for decades. `[GHGP-S3, §5.5, Category 2, Box 5.4]`

## What belongs in Category 2 for telecom

| Asset | Typical method | Notes |
|---|---|---|
| Radio access network equipment | Supplier PCF or average per site | Radio units, baseband, antennas, power systems |
| Fibre and copper cable | Average factor per km or per tonne | Include cable, ducts and trenches separately |
| Civil works | Average factor per cubic metre of concrete or per km | Often the largest embodied component of a fibre build |
| Data-centre equipment | Supplier PCF or spend-based | Servers, cooling, UPS, generators |
| Buildings and fit-out | Average factor per square metre | Offices, exchanges, stores |
| Vehicles | Average factor per vehicle or per kg | Fleet electrification changes use-phase, not embodied much |
| Network sharing contribution | Allocation of shared asset | Use the sharing agreement and ITU-T Supplement 64 |

Spectrum licences are intangible assets and are not goods; they do not belong in Category 2. `[GHGP-S3, §5.5, Category 2]`

## Methods

### Supplier-specific

Use a product carbon footprint or an EPD per asset. For network equipment, ask for a cradle-to-gate footprint per configured unit, including the radio unit, baseband and power supply.

```text
Category 2 emissions = sum over assets (units acquired x cradle-to-gate footprint)
```

### Average-data

Use asset-class factors:

```text
macro site embodied emissions = number of sites x factor per site type
fibre emissions             = km of cable x factor per km
concrete emissions          = m3 of concrete x factor per m3
```

Asset-class factors are broad. Separate 4G and 5G sites, urban and rural, lattice and rooftop, because steel and concrete quantities differ.

### Spend-based

Use EEIO factors for the construction and equipment sectors. Suitable for the long tail of small capital purchases, not for a major rollout.

### Hybrid

Supplier data for radio and data-centre equipment, average factors for civil works, spend-based for miscellaneous assets. This is the usual approach.

## Sharing, transfers and leases

- **Shared sites.** Allocate the embodied emissions of shared infrastructure according to the sharing agreement. ITU-T Supplement 64 describes allocation by ownership and control: under equity or financial control, owners bear passive-infrastructure emissions; under operational control, emissions are shared proportionally. `[ITU-SUP64, §10]`
- **Acquired assets.** A used asset bought from another operator is a capital good acquired in the year, even if another company counted its manufacture earlier. Double counting across companies is inherent in value-chain accounting.
- **Finance leases.** If the company capitalises the asset, treat it as a capital good and disclose the treatment. If it is an operating lease, the asset is likely Category 8 for the lessee.
- **Decommissioning and transfers out.** Removing an asset does not create a negative Category 2 entry. Report disposals in Category 5 or 12 as appropriate.

## Worked example (illustrative)

An operator builds 500 macro sites and 2,000 km of fibre in a year.

```text
Macro sites: 500 x 12 tCO2e per site        = 6,000 tCO2e
Fibre:       2,000 km x 1.5 tCO2e per km    = 3,000 tCO2e
Civil works: 8,000 m3 concrete x 0.28 tCO2e/m3 = 2,240 tCO2e
Category 2 total                            = 11,240 tCO2e
```

The factors are invented for illustration. A real assessment separates equipment, cable, ducts, trenches and reinstatement, and uses country-specific concrete and steel factors.

## Reduction levers

1. **Build less**: share infrastructure, use existing ducts, prefer refurbished equipment.
2. **Build lighter**: higher-capacity equipment per site, remote radio units, lower-steel designs.
3. **Lower-carbon materials**: cement replacements, recycled steel, supplier EPDs.
4. **Design for disassembly and reuse**: modular shelters, standard racks, recoverable cable.
5. **Right-size**: avoid over-provisioning capacity that is never used.
6. **Refurbish instead of replace**: remanufactured radio units and power systems.

The World Bank's telecom greening guide notes a growing secondary market for refurbished network equipment, including basebands, radio modules, batteries, rectifiers and power equipment. `[WORLD-BANK-GREENTEL, p. 13]`

## Pitfalls

- **Double counting with Category 1** when equipment is expensed in one year and capitalised in another. Fix the capitalisation policy and apply it consistently.
- **Counting maintenance as capital.** Routine repairs are Category 1; replacements that extend life may be capital.
- **Attributing the whole tower** when only part of the capacity is used. Allocate by sharing agreement.
- **Ignoring civil works.** Concrete and steel can dominate a fibre or site build.
- **Mixing acquisition year and construction year.** Count when the asset is acquired, and disclose multi-year projects.
- **Using a spend factor for a strategic rollout.** EEIO factors cannot distinguish a modern efficient site from an old design.

## Related documents

- [Category 1](05-cat1-purchased-goods-services.md)
- [Network energy efficiency](12-network-energy-efficiency.md)
- [Circular economy](14-circular-economy.md)
- [Calculation recipes](20-calculation-recipes.md)


---

<!-- source: corpus/07-cat3-fuel-energy-related.md; id: S3-TEL-07 -->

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

## Worked example (illustrative quantities, UK 2026 factors)

A site consumes 1,000,000 kWh of grid electricity and 20,000 litres of diesel in backup generators.

```text
Electricity WTT: 1,000,000 kWh x 0.03682 kgCO2e/kWh = 36,820 kgCO2e
T&D losses:      1,000,000 kWh x 0.01299 kgCO2e/kWh = 12,990 kgCO2e
Diesel WTT:      20,000 L x 0.61101 kgCO2e/L        = 12,220.2 kgCO2e
Category 3 total                                    = 62,030.2 kgCO2e = 62.0 tCO2e
```

The WTT and T&D factors above are the UK 2026 DESNZ values; the activity quantities are illustrative. Use the current DESNZ, IEA or national set for the reporting year. `[DESNZ-2026, "WTT- fuels", "WTT- UK electricity" and "Transmission and distribution" worksheets]` `[IEA, Emissions Factors 2025]`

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


---

<!-- source: corpus/08-other-upstream.md; id: S3-TEL-08 -->

---
id: S3-TEL-08
title: "Scope 3 Categories 4-8: transport, waste, travel, commuting and leased assets"
level: applied
scope3_categories: [4, 5, 6, 7, 8]
telecom_segments: [mobile network operator, fixed network operator, tower company, equipment vendor]
methods: [activity-based, average-data, spend-based]
key_sources: [GHGP-S3, ITU-SUP57, ITU-SUP64, NGMN-ESR, DESNZ-2026]
last_reviewed: 2026-12-03
status: v0.6
part: categories
order: 4
summary: "Covers Categories 4-8: upstream transport, waste, business travel, employee commuting and upstream leased assets, with telecom-specific boundary questions."
questions: ["Which activities belong in Categories 4-8?", "How should network-sharing and leased sites be treated?", "When is a Category 8 emission also in Category 1 or 2?"]
---

# Scope 3 Categories 4-8: other upstream categories

These categories are usually smaller than Categories 1, 2 and 11, but they are easy to measure and often reveal quick wins. They also matter for completeness: an inventory that ignores them is visibly partial.

## Category 4: upstream transportation and distribution

**Definition.** Transportation and distribution of products purchased by the reporting company between its tier-1 suppliers and its own operations, plus third-party transportation and distribution services purchased by the company, in vehicles and facilities not owned or controlled. Includes inbound logistics, outbound logistics paid by the company, and transport between own facilities. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Low to medium. Network equipment and devices are high-value and relatively light, so freight emissions per unit of spend are lower than for bulk commodities. Inbound freight from Asia to Europe, warehousing and reverse logistics still add up.

**Methods.**

```text
emissions = mass (tonnes) x distance (km) x factor (kgCO2e per tonne-km)
or
emissions = spend x freight EEIO factor (when quantities are unavailable)
```

Include warehousing energy if the warehouse is operated by a third party. Exclude transport paid for and controlled by the supplier, which sits in the supplier's own inventory and is embedded in the cradle-to-gate footprint.

**Data.** Bills of lading, freight invoices, shipment weights, distance tables, carrier emission reports.

## Category 5: waste generated in operations

**Definition.** Disposal and treatment of waste generated in the reporting year in facilities not owned or controlled by the company. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Low, but visible and linked to circularity. Typical streams: packaging, cable offcuts, decommissioned network equipment, batteries, contaminated equipment, construction and demolition waste, office waste.

**Methods.**

```text
emissions = waste mass by treatment route (tonnes) x treatment factor
```

Treatment routes: recycling, composting, incineration with or without energy recovery, landfill, hazardous waste treatment. Use contractor data where available; otherwise estimate from purchase and disposal records.

**Watch-outs.** Equipment sent for refurbishment is not waste; it is prepared for reuse. Waste from construction is often reported by the contractor, not the operator. Do not count the same tonne in Category 5 and Category 12.

## Category 6: business travel

**Definition.** Transportation of employees for business-related activities in vehicles owned or operated by third parties, such as aircraft, trains, buses and cars. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Low. Air travel usually dominates. Company-owned or leased vehicles are Scope 1, not Category 6.

**Methods.**

```text
air:    passenger-km x factor by cabin class (and optionally radiative forcing)
rail:   passenger-km x factor
car:    vehicle-km x factor, or fuel x factor
hotel:  room-nights x factor (optional but common)
```

**Data.** Travel management company reports, expense claims, airline mileage, rail bookings. Apply a radiative forcing multiplier only if your methodology states it; keep the choice consistent.

## Category 7: employee commuting

**Definition.** Transportation of employees between their homes and worksites in vehicles not owned or operated by the reporting company. Teleworking may be included. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Low to medium, depending on headcount and commuting patterns.

**Methods.**

```text
emissions = employees x average commuting distance x mode share x factor x working days
```

Use an annual survey for mode share and distance. Where no survey exists, use a national or city average and flag the proxy. Teleworking estimates combine home energy use and avoided commuting; the two must not be double counted.

**Watch-outs.** Company cars are Scope 1. Employee-owned vehicles used for business travel are Category 6, not Category 7. Electric vehicle charging at home is part of the employee's Scope 2, not the employer's.

## Category 8: upstream leased assets

**Definition.** Emissions from the operation of assets leased by the reporting company in the reporting year and not included in Scope 1 or Scope 2. The minimum boundary is the operation of the asset; cradle-to-gate emissions may be included. `[GHGP-S3, §5.5, Categories 4-8]`

**Telecom relevance.** Medium to high. Leased towers, leased IT equipment, leased offices, leased vehicles and leased data-centre capacity.

**Methods.**

```text
emissions = leased asset energy consumption x factor
           + optional cradle-to-gate emissions of the asset
```

For a tower lease, the split matters:

| Arrangement | Who reports site energy | Where the operator reports it |
|---|---|---|
| Operator operates the site | Operator | Scope 1-2 |
| TowerCo operates the site | TowerCo | Operator reports Category 8 service emissions |
| Shared site, operator-operated | Operator, allocated share | Scope 1-2 for its share |
| Shared site, TowerCo-operated | TowerCo | Category 8 for the leased share |

ITU-T Supplement 64 sets out allocation by sharing mode and consolidation approach. Under equity or financial control, owners bear passive-infrastructure emissions; under operational control, emissions are shared proportionally, often by equipment electricity use. `[ITU-SUP64, §10]`

**Contract clause.** State in the lease who measures, who reports and how the share is calculated. Without it, emissions can disappear between lessor and lessee. `[NGMN-ESR, §2.2, p. 15]`

**Watch-outs.** Category 8 and Category 13 are mirror images. If the TowerCo reports the asset under Category 13 and the operator under Category 8, and neither reports Scope 1-2, the emissions vanish from the combined total. See [Downstream categories](09-downstream-non-use.md).

## Materiality and effort

| Category | Typical materiality | Effort | Recommended approach |
|---|---|---|---|
| 4 | Low-medium | Low | Carrier or freight invoice data |
| 5 | Low | Low | Waste contractor data |
| 6 | Low | Low | Travel management report |
| 7 | Low-medium | Medium | Annual survey, refreshed every 2-3 years |
| 8 | Medium-high | Medium | Lease register, contracts, submetering |

## Related documents

- [Scopes and boundaries](01-scopes-boundaries-consolidation.md)
- [Downstream categories](09-downstream-non-use.md)
- [Calculation recipes](20-calculation-recipes.md)


---

<!-- source: corpus/09-downstream-non-use.md; id: S3-TEL-09 -->

---
id: S3-TEL-09
title: "Scope 3 Categories 9, 10, 12, 13 and 14: downstream emissions other than use"
level: applied
scope3_categories: [9, 10, 12, 13, 14]
telecom_segments: [mobile network operator, fixed network operator, tower company, device OEM]
methods: [activity-based, average-data, spend-based]
key_sources: [GHGP-S3, ITU-SUP57, ITU-SUP64, GSMA-CIRC, ITU-L1037]
last_reviewed: 2026-12-03
status: v0.6
part: categories
order: 5
summary: "Covers Categories 9, 10, 12, 13 and 14: downstream transport, processing, end-of-life, leased assets and franchises, and why most telecoms report them as small or not relevant."
questions: ["Which downstream categories apply to a telecom?", "How should end-of-life treatment of sold devices be estimated?", "When can a category be excluded?"]
---

# Scope 3 Categories 9, 10, 12, 13 and 14: downstream emissions other than use

## Category 9: downstream transportation and distribution

**Definition.** Transportation and distribution of products sold by the reporting company between its operations and the end consumer, in vehicles and facilities not owned or controlled by the company, plus third-party warehousing. It covers transport the reporting company does not pay for, and transport paid by the customer. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Low. Devices and CPE are high-value and light. The category matters for retail networks, last-mile delivery and returns.

**Method.**

```text
emissions = mass x distance x tonne-km factor
           + warehousing energy (if third-party operated)
```

If the company sells through distributors, the transport from the distributor to the retailer may be in the distributor's inventory; document where the boundary sits.

## Category 10: processing of sold products

**Definition.** Emissions from the processing of intermediate products sold by the reporting company by third parties in the reporting year. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Negligible for operators and device sellers. It can apply to a component vendor that sells sub-assemblies to an equipment manufacturer. If the company sells finished products, Category 10 does not apply.

**Method.** Quantity of intermediate product sold x processing emission factor. Most telecom companies should screen it out with a written justification.

## Category 12: end-of-life treatment of sold products

**Definition.** Emissions from the waste disposal and treatment of products sold by the reporting company at the end of their life. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Low in absolute terms but important for circularity claims. Covers handsets, CPE, network equipment sold to other operators, packaging and batteries.

**Method.**

```text
emissions = units sold x average mass per unit (t) x treatment factor (kgCO2e per t)
```

Treatment routes: reuse, recycling, incineration, landfill. Use the actual take-back route where the company collects devices, and the country's average waste handling where it does not. ITU-T Supplement 57 recommends using actual treatment for equipment taken back, and country, regional or global averages for the rest. `[ITU-SUP57, Category 12, p. 64]`

**Worked example (illustrative).**

```text
2,000,000 devices x 0.17 kg each        = 340 tonnes of material
340 t x 0.5 tCO2e per tonne of e-waste   = 170 tCO2e
```

The factor is illustrative. Use a treatment-specific factor: recycling has a different profile from landfill or incineration.

**Watch-outs.** Recycling emissions are not netted against avoided virgin material. Avoided emissions from recovery are reported separately. Do not count collected devices twice, once in Category 5 and once in Category 12.

## Category 13: downstream leased assets

**Definition.** Emissions from the operation of assets owned by the reporting company and leased to other entities in the reporting year, not included in Scope 1 or Scope 2. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Low to medium. Examples:

- A TowerCo leases site capacity to operators; the operators' energy use is the TowerCo's Category 13.
- An operator leases space, power or cooling in its data centre to a tenant.
- An operator leases fibre or ducts to another operator.
- A landlord leases offices to tenants.

**Method.**

```text
Category 13 emissions = lessee energy consumption attributable to the leased asset x factor
```

Where the lessee's energy is not metered, allocate by floor area, rack capacity, power draw or a contractual share.

**Double-counting rule.** Category 13 (lessor) and Category 8 (lessee) describe the same energy from two sides. At least one party must report it in Scope 1-2, otherwise the emissions disappear from the combined value chain. Write the reporting responsibility into the lease. `[NGMN-ESR, §2.2, p. 15]`

## Category 14: franchises

**Definition.** Emissions from the operation of franchises in the reporting year, not included in Scope 1 or Scope 2. The minimum boundary is the franchisee's Scope 1 and 2 emissions. `[GHGP-S3, §5.5, Categories 9-14]`

**Telecom relevance.** Low. Retail stores, service points and dealer networks operated as franchises. If the operator owns the stores, their energy is Scope 1-2 and their purchased goods are Category 1.

**Method.**

```text
emissions = sum over franchisees (franchisee Scope 1+2)
```

Collect data through the franchise agreement, or estimate from store area and national benchmarks.

## Downstream double-counting map

| Activity | Seller's category | Buyer's category | Risk |
|---|---|---|---|
| Device sold to customer | Category 11 (use), 12 (end-of-life) | Customer's Scope 2 for charging | Cross-entity double count is expected |
| Network equipment sold to operator | Category 11 (use-phase energy) | Buyer's Scope 2 | Define whose number is which |
| Tower capacity leased | Category 13 | Lessee's Category 8 or Scope 1-2 | "Disappearing" emissions if neither reports Scope 1-2 |
| Colocation space leased | Category 13 | Tenant's Scope 2 or Category 8 | Contract must state metering and reporting |
| Franchise store | Category 14 | Franchisee's Scope 1-2 | Franchisee may also report to another parent |

Double counting **across** companies is unavoidable: the same tonne appears in several inventories. Double counting **within** one inventory is an error. The distinction matters for targets: each company can only reduce what it controls or influences.

## Related documents

- [Category 11](10-cat11-use-of-sold-products.md)
- [Circular economy](14-circular-economy.md)
- [Scopes and boundaries](01-scopes-boundaries-consolidation.md)
- [Calculation recipes](20-calculation-recipes.md)


---

<!-- source: corpus/10-cat11-use-of-sold-products.md; id: S3-TEL-10 -->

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


---

<!-- source: corpus/11-cat15-investments.md; id: S3-TEL-11 -->

---
id: S3-TEL-11
title: "Scope 3 Category 15: investments"
level: applied
scope3_categories: [15]
telecom_segments: [mobile network operator, fixed network operator, tower company, investor]
methods: [PCAF attribution, equity share, project finance]
key_sources: [GHGP-S3, GHGP-S3-P1-2026, PCAF, GSMA-MNZ-2026, ITU-SUP57]
last_reviewed: 2026-12-05
status: v0.6
part: categories
order: 7
summary: "Covers Category 15 investments, including subsidiaries, joint ventures, associates and project finance, with the PCAF attribution method."
questions: ["Which investments belong in Category 15?", "How does PCAF attribution work?", "How should a telecom avoid double counting an investee's emissions?"]
---

# Scope 3 Category 15: investments

## Definition

Category 15 covers emissions associated with the reporting company's investments in the reporting year, not already included in Scope 1 or Scope 2. It is designed primarily for financial institutions but applies to any company with equity or debt investments that are not consolidated. `[GHGP-S3, §5.5, Category 15]`

For telecom, Category 15 can be material: the GSMA 2026 analysis found that Category 15 accounted for around 10% of Scope 3 where it applied. `[GSMA-MNZ-2026, p. 33]` Typical sources are joint ventures, associates, infrastructure funds, fibre and data-centre special purpose vehicles, and tower company stakes.

The March 2026 draft would narrow the category to investments, which the draft calls financed emissions. All investment types listed in the revised category table would be required by default; insurance, underwriting and other financial services would move to the proposed optional Category 16. The boundary would include the investee's Scope 1, Scope 2 and required Scope 3 emissions. `[GHGP-S3-P1-2026, §4.3-§4.7; Revisions C2-C6]` The 5% exclusion threshold would apply to Category 15 like any other required category, but a separate justified-exclusion clause would let companies exclude specified instruments outside that threshold, subject to justification and disclosure. `[GHGP-S3-P1-2026, §4.8-§4.9; Revisions C7-C8]` These are draft revisions, not requirements in force.

## What belongs in Category 15

| Investment | In Category 15? | Note |
|---|---|---|
| Consolidated subsidiary | No | Its emissions are in the group's Scope 1-2 and Scope 3 |
| Joint venture accounted for by equity method | Usually yes, unless consolidated | Apply the chosen consolidation approach consistently |
| Associate with a minority stake | Yes | Proportional attribution |
| Infrastructure or venture fund | Yes | Use the fund's underlying portfolio emissions where available |
| Project finance for a fibre or data-centre SPV | Yes | Attribute by project debt or equity share |
| Listed shares held for trading | Yes | Financed emissions |
| Sovereign bonds | Depends on the standard | Often excluded from corporate inventories; disclose |

The key test is control and consolidation. If the entity is inside the organizational boundary, its emissions are already counted. If it is outside, it belongs in Category 15.

## The attribution factor

The Partnership for Carbon Accounting Financials (PCAF) standard provides the most widely used method:

```text
attribution factor = outstanding amount invested / enterprise value including cash (EVIC)
financed emissions = attribution factor x investee Scope 1+2 emissions
```

For project finance:

```text
attribution factor = outstanding project debt or equity / total project cost
```

For listed equity, the outstanding amount is the market value of the shares held; for corporate bonds, the book value of the debt. `[PCAF, Part A, "Attribution of emissions", p. 41]`

## Worked example (illustrative)

An operator holds a 30% equity stake in a fibre joint venture. The joint venture emits 40,000 tCO2e in Scope 1 and 2. The operator's share of the enterprise value is 30%.

```text
financed emissions = 0.30 x 40,000 tCO2e = 12,000 tCO2e
```

If the investment is debt rather than equity, replace the ownership share with the ratio of outstanding debt to total project cost. The numbers are invented to show the arithmetic.

## Data quality

PCAF uses a five-point data quality score:

| Score | Data used |
|---|---|
| 1 | Audited, reported emissions from the investee |
| 2 | Unaudited but reported emissions |
| 3 | Physical activity data with emission factors |
| 4 | Economic activity data with sector factors |
| 5 | Estimated or proxy data |

Report the score and the share of the portfolio covered. Category 15 is often the weakest part of a telecom inventory because investees do not report in a consistent format.

## Reduction levers

Influence is indirect:

1. **Engagement**: ask investees to measure, set targets and disclose.
2. **Financing conditions**: sustainability-linked loans, green bonds, covenants.
3. **Due diligence**: screen new investments for carbon intensity and transition plans.
4. **Capital allocation**: shift toward lower-carbon infrastructure.
5. **Exit**: divest, with the caveat that divestment transfers rather than reduces real-world emissions.

## Pitfalls

- **Double counting with Category 1 or 2.** If the company buys services from an investee, those purchases belong in Category 1, and the investee's emissions may also be in Category 15. They are different relationships; disclose the overlap.
- **Using ownership share for debt investments.** Debt attribution follows the outstanding amount, not equity.
- **Negative or zero EVIC.** Handle with a documented policy; do not create negative emissions.
- **Mixing consolidation approaches.** A joint venture cannot be both consolidated and in Category 15.
- **Ignoring Scope 3 of investees.** PCAF initially requires Scope 1 and 2; Scope 3 is optional but increasingly expected for material portfolios. The March 2026 draft would bring the investee's required Scope 3 into the Category 15 boundary. `[GHGP-S3-P1-2026, Revision C6]`
- **Stale data.** Investee emissions are often two years old; state the vintage.

## Related documents

- [Scopes and boundaries](01-scopes-boundaries-consolidation.md)
- [Scope 3 categories](02-scope3-categories.md)
- [Calculation recipes](20-calculation-recipes.md)


---

<!-- source: corpus/12-network-energy-efficiency.md; id: S3-TEL-12 -->

---
id: S3-TEL-12
title: "Network energy efficiency: where energy goes and how to measure it"
level: applied
scope3_categories: [2, 3, 11]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: [metering, benchmarking, energy intensity metrics]
key_sources: [GSMA-MNZ-2026, GSMAI-EE, ERICSSON-RAN, NGMN-ESR, ITU-L1390]
last_reviewed: 2026-12-03
status: v0.6
part: levers
order: 1
summary: "Explains where network energy goes and how to measure efficiency, traffic, intensity and the difference between total and per-unit energy."
questions: ["Where does a telecom network use the most energy?", "Which intensity metric should be used?", "How can efficiency gains be separated from traffic growth?"]
---

# Network energy efficiency

## Scale

Mobile operators consumed around 300 TWh of electricity in 2024, about 1% of global electricity use. `[GSMA-MNZ-2026, "Emissions from mobile operators", p. 22]` For most operators, networks account for the majority of electricity use; on average, around three-quarters of operators' electricity use is consumed in fixed and mobile access networks. `[GSMA-MNZ-2026, "Emissions from mobile operators", p. 22]` Data transmission energy intensity fell by an average of 15% per year between 2019 and 2025 across 18 operators, even as traffic grew. `[GSMA-MNZ-2026, "Emissions from mobile operators", p. 25]`

Efficiency is the main reason operational emissions have decoupled from traffic growth: between 2019 and 2024, mobile connections rose 10% and data traffic more than quadrupled, while operational emissions fell 13%. `[GSMA-MNZ-2026, Executive summary, p. 3]`

## Where the energy goes

| Network element | Share of network energy | Notes |
|---|---|---|
| Radio access network (RAN) | About 80% | Radio units, baseband, antennas, site power |
| Core network and data centres | Most of the remainder | Increasingly converged with IT |
| Operations, offices, retail, logistics | Small | Disclose whether they sit inside the network boundary |

RAN accounts for about 80% of mobile network energy. `[ERICSSON-RAN, "Breaking the energy curve in RAN"]` Within the RAN, radio units and baseband dominate equipment consumption; radios account for about 92% of the combined radio and baseband energy in one field study. `[ERICSSON-RAN, "Breaking the energy curve in RAN"]`

A GSMA Intelligence benchmark found 87% of network energy in the RAN and an average of 0.13 kWh per GB transferred in the RAN in 2021. `[GSMAI-EE, p. 11]`

## Metrics

| Metric | Formula | Use | Caveat |
|---|---|---|---|
| Energy per data volume | kWh / GB, MWh / PB | Compare transmission efficiency | Traffic definitions differ; busy-hour vs total |
| Energy per connection | kWh / connection | Compare networks with different traffic | Ignores data growth |
| Energy per revenue | kWh / currency | Financial benchmarking | Distorted by prices and inflation |
| Power usage effectiveness (PUE) | total facility energy / IT energy | Data centres | Does not capture IT efficiency |
| Renewable electricity share | renewable MWh / total MWh | Procurement progress | Depends on instrument quality |
| Scope 1+2 per subscriber | tCO2e / connection | Customer-facing intensity | Grid mix dominates |

Choose one primary metric and keep the definition stable. The GSMA recommends measuring energy per unit of data and per connection, and warns that definitions vary across operators. `[GSMA-MNZ-2026, "Emissions from mobile operators", p. 25]`

## Worked example (illustrative)

A network carries 2,000 PB of data in a year and consumes 260 GWh.

```text
2,000 PB = 2,000,000 TB = 2,000,000,000 GB
260 GWh = 260,000,000 kWh
intensity = 260,000,000 kWh / 2,000,000,000 GB = 0.13 kWh/GB
```

This matches the order of magnitude of the GSMA Intelligence benchmark, which is a useful sanity check, not a target.

## Levers

| Lever | Mechanism | Caveats |
|---|---|---|
| Sleep modes and cell shutdown | Turn off capacity when traffic is low | Coverage obligations; wake-up latency |
| Massive MIMO and beamforming | Direct energy to where it is needed | Higher idle power; benefits depend on load |
| Network modernisation | Newer radios use less energy per bit | Embodied emissions rise; net effect needs life-cycle check |
| Site consolidation | Fewer, more efficient sites | Coverage and resilience constraints |
| Free cooling and liquid cooling | Reduce cooling energy | Climate and site design |
| Voltage and power optimisation | Reduce losses in power systems | Requires equipment upgrades |
| Renewable electricity | Decarbonise the kWh that remains | Does not reduce energy use; instrument quality matters |
| Decommissioning legacy | Remove 2G/3G equipment | Service migration and customer impact |

ITU-T L.1390 describes 5G RAN energy-saving technologies, including dynamic scaling of resources to demand and AI-based control. `[ITU-L1390, §7.1, §8, §9]`

## The efficiency paradox

Efficiency gains can be offset by growth in traffic, devices and services. This is the rebound effect at network level. Two implications:

1. **Absolute targets** are needed alongside intensity metrics. The SBTi requires absolute reduction pathways for near-term targets.
2. **Embodied emissions** rise with faster equipment refresh. A site that is 20% more energy-efficient but replaced every three years may not reduce lifecycle emissions. See [Category 2](06-cat2-capital-goods.md).

## Measurement guidance

- Meter at the site or at least at the facility level; use OSS (operations support system) counters for equipment-level estimates.
- Define the boundary: network only, or network plus offices, retail and logistics.
- Define traffic: total bytes, busy-hour bytes, or downlink plus uplink.
- Normalise weather and site mix when comparing years.
- Reconcile energy invoices with meter data; bill variance is a common assurance finding.
- Report Scope 2 both location-based and market-based. `[GHGP-S2, §7.4]`

## Related documents

- [Renewables and self-generation](13-renewables-self-generation.md)
- [Category 2](06-cat2-capital-goods.md)
- [Target setting](16-target-setting-sbti.md)
- [Measurement workflow](19-measurement-workflow.md)


---

<!-- source: corpus/13-renewables-self-generation.md; id: S3-TEL-13 -->

---
id: S3-TEL-13
title: "Renewables and self-generation: accounting for electricity"
level: applied
scope3_categories: [1, 2, 3]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: [location-based, market-based, contractual instruments]
key_sources: [GHGP-S2, GHGP-S3, GSMA-MNZ-2026, SBTI-CNZS-V2, ITU-SUP57]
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
- **Market-based**: emissions attributed through contractual instruments chosen by the company, or a residual-mix factor where no instrument exists. `[GHGP-S2, §7.4]`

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

On-site renewable generation consumed behind the meter is not purchased electricity, so it does not enter Scope 2. There are no direct combustion emissions, so Scope 1 is zero for the generation itself. The embodied emissions of panels, inverters, structures and batteries belong in Category 2 if capitalised, or Category 1 if expensed. `[GHGP-S2, §7.4]`

If the site also draws from the grid, only the purchased kWh enter Scope 2. If it exports to the grid, the export is not a negative Scope 2 entry; treat it under the applicable market rules and disclose.

### Diesel and hybrid systems

A diesel generator is Scope 1 for combustion and Category 3 for well-to-tank. A solar-battery-diesel hybrid reduces diesel litres, and therefore Scope 1 and Category 3, while adding capital goods in Category 2. The emissions reduction comes from the litres avoided, not from the renewable capacity installed.

### Fuel cells and combined heat and power

Fuel cells using natural gas or hydrogen have Scope 1 combustion emissions (zero for green hydrogen, but the upstream hydrogen chain belongs in Category 3). Account for the fuel actually consumed and disclose the hydrogen source.

## Telecom sector data

In 2023, operators disclosing to CDP purchased 37% of their electricity from renewables, or 54 TWh, up from 14% in 2019. Without those purchases, operational emissions would have been an estimated 16 MtCO2e higher, about 32%. Twelve operators matched 100% of their electricity use with renewable purchases. `[GSMA-MNZ-2025, Executive summary]` The share is rising, but most electricity is still grid electricity, so location-based emissions remain the physical reality. `[GSMA-MNZ-2026, Executive summary, p. 3]`

## What changes under SBTi V2.0

The SBTi Corporate Net-Zero Standard V2.0, in effect from 1 February 2027, bases Scope 2 targets only on the location-based inventory. Requirements for market instruments are addressed in the implementation hierarchy, not by treating certificates as an unlimited reduction. `[SBTI-CNZS-V2, §3.3, p. 10]`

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


---

<!-- source: corpus/14-circular-economy.md; id: S3-TEL-14 -->

---
id: S3-TEL-14
title: "Circular economy: reducing waste and recovering resources"
level: applied
scope3_categories: [1, 2, 5, 12]
telecom_segments: [mobile network operator, fixed network operator, device OEM, equipment vendor]
methods: [activity-based, take-back metrics, lifetime extension]
key_sources: [GSMA-CIRC, ITU-L1024, ITU-EWASTE-2025, WORLD-BANK-GREENTEL, ECO-RATING]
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

ITU-T L.1024 estimates that extending the lifetime of desktops, laptops and Wi-Fi modems by five years could avoid 80–160 MtCO2e globally, and that reusing all Wi-Fi modems produced could avoid around 10–20 MtCO2e per year. `[ITU-L1024, Tables 29-30, p. 26]` The numbers are global estimates, not operator-specific, but the direction is robust: for energy-efficient devices, manufacturing dominates the lifecycle, so lifetime is the main lever.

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


---

<!-- source: corpus/15-supplier-engagement.md; id: S3-TEL-15 -->

---
id: S3-TEL-15
title: "Supplier engagement and procurement"
level: applied
scope3_categories: [1, 2]
telecom_segments: [mobile network operator, fixed network operator, equipment vendor]
methods: [supplier-specific, product carbon footprint, engagement targets]
key_sources: [GHGP-S3, GHGP-S3-GUIDE, SBTI-CNZS, ITU-SUP57, GSMA-MNZ-2026]
last_reviewed: 2026-12-03
status: v0.6
part: levers
order: 4
summary: "Covers supplier engagement and procurement: segmentation, requests, product carbon footprints, targets and the limits of a supplier questionnaire."
questions: ["How should a telecom prioritise suppliers for engagement?", "What should a supplier request ask for?", "How can procurement data improve the inventory?"]
---

# Supplier engagement and procurement

## Why engagement is the main lever

Categories 1 and 2 are usually more than half of a telecom operator's Scope 3: in the GSMA 2026 analysis they account for about 37% and 15% respectively, or 52% together. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]` The company does not own the factories or the mines, so it reduces these emissions by changing what it buys and by working with suppliers that decarbonise. Engagement is therefore both a measurement strategy and a reduction strategy.

## Segmentation

Do not engage every supplier in the same way. Segment on four dimensions:

| Dimension | Question | Action |
|---|---|---|
| Spend | How much do we buy? | Top 20 suppliers usually cover most of Category 1 |
| Emissions intensity | How carbon-intensive is the product or service? | Prioritise high-intensity categories even at lower spend |
| Influence | Can we change the specification or volume? | Focus where procurement has leverage |
| Readiness | Does the supplier measure and target? | Leaders can provide data now; laggards need a roadmap |

A simple matrix: high spend and high emissions = strategic partnership; high spend and low emissions = data request; low spend and high emissions = specification change; low spend and low emissions = estimate and monitor.

## The data request ladder

1. **Product carbon footprint (PCF)** per model, cradle-to-gate, verified or internally reviewed.
2. **Supplier-level emissions** with an allocation to the contract.
3. **CDP disclosure** or equivalent public report.
4. **Industry average** for the equipment class.
5. **Spend-based estimate** as a fallback.

Ask for the highest rung the supplier can deliver, and record which rung was used. See [Data quality](03-data-quality-uncertainty.md).

## What to ask for

A PCF request should specify:

- Functional unit (one unit of the model as sold).
- Life-cycle stages included (cradle-to-gate minimum).
- Manufacturing locations and grid factors.
- Allocation method for shared lines and overheads.
- GWP set and version.
- Data year and model year.
- Verification status.
- Share of primary data.

A supplier-level request should specify:

- Organizational boundary and consolidation approach.
- Scope 1, Scope 2 location-based and market-based, and Scope 3 categories.
- Revenue or production volume for allocation.
- Reporting year and assurance status.

## Contract clauses

Procurement contracts are the enforcement mechanism. Useful clauses:

1. **Data provision**: annual PCF or emissions data in a specified format, within a stated deadline.
2. **Improvement obligation**: a science-based target or a reduction roadmap, with milestones.
3. **Design requirements**: efficiency, repairability, recycled content, design for disassembly.
4. **Take-back**: supplier responsibility for end-of-life collection and recycling.
5. **Audit rights**: access to data and verification evidence.
6. **Remediation**: consequences for missing data or targets.

Keep clauses proportionate. A small supplier may need a simplified request.

## Engagement models

- **Bilateral**: quarterly reviews with strategic suppliers, joint roadmap, executive sponsorship.
- **Multi-party**: CDP supply chain, industry initiatives, GSMA working groups, joint audits.
- **Sector programmes**: align requests with other operators to reduce questionnaire fatigue.
- **Capacity building**: help suppliers measure for the first time, especially in emerging markets.

## Supplier transition plans

A credible supplier plan answers:

- What targets has the supplier set, and are they validated?
- Which levers will deliver the reduction (energy, materials, process, renewable electricity)?
- What capital is committed, and over what period?
- How does the plan handle its own Scope 3?
- What dependencies exist (grid, policy, technology)?
- How is progress reported and assured?

Use the answers to rank suppliers, not to replace the emissions data.

## Targets

Under V1.3.1, the SBTi accepts supplier engagement targets as a route to cover Scope 3 emissions, provided the target meets the applicable coverage threshold and timeframe. `[SBTI-CNZS, C17-C20]` V2.0 replaces fixed percentage coverage with a significance-based boundary: every category representing at least 5% of Categories 1-14 must be covered. It also expands supplier engagement into broader supplier or customer alignment pathways, measured as the share of in-transition or net-zero-aligned suppliers or customers. `[SBTI-CNZS-V2, §3.4, p. 10]` A pathway is a target-setting option; it does not waive the requirement to cover material categories.

For a telecom operator, the 5% test usually brings in Categories 1, 2, 3 and 11: Categories 1 and 2 alone are 52% of Scope 3, and the four together exceed 70%. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]` Categories 8 and 15 may also cross the threshold, depending on the business model.

Engagement targets should specify:

- Which suppliers or categories are covered.
- The metric: emissions reduction, percentage of suppliers with targets, or percentage of spend covered.
- The baseline and target year.
- How progress is verified.

## A 12-month engagement cycle

| Month | Activity |
|---|---|
| 1-2 | Refresh spend cube and supplier segmentation |
| 3 | Issue data requests to top suppliers |
| 4-5 | Follow up, check quality, fill gaps with estimates |
| 6 | Consolidate into the inventory; identify outliers |
| 7-8 | Bilateral reviews and improvement plans |
| 9-10 | Contract negotiations and specification changes |
| 11 | Verify data and prepare assurance evidence |
| 12 | Report progress and set next year's priorities |

## Common failures

- **Questionnaire without a decision.** Data is collected but not used in procurement.
- **Asking everyone.** Low-value suppliers get the same request as strategic ones, and response rates collapse.
- **No feedback loop.** Suppliers never learn how their data was used.
- **Inconsistent boundaries.** One supplier reports cradle-to-gate, another gate-to-gate.
- **Ignoring data quality.** A number is accepted because it arrived, not because it is credible.
- **No executive sponsorship.** Procurement incentives remain volume- and price-based.

## Related documents

- [Category 1](05-cat1-purchased-goods-services.md)
- [Category 2](06-cat2-capital-goods.md)
- [Data quality](03-data-quality-uncertainty.md)
- [Target setting](16-target-setting-sbti.md)


---

<!-- source: corpus/16-target-setting-sbti.md; id: S3-TEL-16 -->

---
id: S3-TEL-16
title: "Target setting with the Science Based Targets initiative"
level: applied
scope3_categories: [1, 2, 3, 11, 15]
telecom_segments: [mobile network operator, fixed network operator, equipment vendor, device OEM]
methods: [absolute contraction approach, sector pathway, supplier engagement]
key_sources: [SBTI-CNZS, SBTI-CNZS-V2, SBTI-ICT, ITU-L1470, GSMA-MNZ-2026]
last_reviewed: 2026-12-03
status: v0.6
part: targets-plans
order: 1
summary: "Explains the SBTi Corporate Net-Zero Standard, near-term and long-term targets, Scope 3 coverage and the changes introduced by V2."
questions: ["When does a telecom need a Scope 3 target?", "How much of Scope 3 must a target cover?", "What changes under SBTi V2?"]
---

# Target setting with the Science Based Targets initiative

## Status in December 2026

Two versions of the SBTi Corporate Net-Zero Standard are relevant:

| Version | Status | Applies to |
|---|---|---|
| V1.3.1 / V1.3.2 | Remains the applicable framework for target validation throughout 2026; available until 31 January 2028 | Companies submitting before the V2.0 transition |
| V2.0 | In effect from 1 February 2027 | Companies submitting from Q1 2027; both versions accepted during the transition to Q1 2028 |

`[SBTI-CNZS, §1]` `[SBTI-CNZS-V2, Version history, p. 4]`

V2.0 was approved by the SBTi Technical Council on 8 May 2026 and adopted by the Board of Trustees on 21 May 2026. Both dates, and the Q1 2027 to Q1 2028 transition, are stated in the Main Changes Document rather than in the standard. `[SBTI-CNZS-V2, Main Changes Document, p. 4]`

A company setting a target in 2026 should state which version it is using and why. A company preparing for 2027 should model both.

## V1.3.1 requirements for a telecom operator

| Requirement | Rule |
|---|---|
| Scope 3 target trigger | Required when Scope 3 is 40% or more of total Scope 1, 2 and 3 emissions |
| Near-term Scope 3 coverage | At least 67% of Scope 3 emissions |
| Long-term net-zero Scope 3 coverage | At least 90% of Scope 3 emissions |
| Near-term timeframe | 5-10 years from the submission date |
| Long-term timeframe | Net zero by 2050 at the latest |
| Base year | No earlier than 2015; Scope 1 and 2 share a base year; Scope 3 may differ if justified |
| Scope 1 and 2 ambition | 1.5°C aligned; cross-sector absolute contraction of at least 4.2% per year |
| Scope 3 ambition | Near-term well-below 2°C, at least 2.5% linear reduction per year; long-term 1.5°C, at least 90% reduction by 2050 |
| Reporting | Annual progress disclosure; recalculation when structural changes occur |

`[SBTI-CNZS, C4-C20, pp. 18-28]`

For almost every telecom operator, Scope 3 is far above 40% of the total, so a Scope 3 target is mandatory. `[GSMA-MNZ-2026, Executive summary, p. 3]`

## V2.0 changes that matter for telecom

| Topic | V1.3.1 | V2.0 |
|---|---|---|
| Scope 3 target boundary | Fixed percentage coverage (67% near-term, 90% long-term) | Relevance-based: all categories representing at least 5% of Categories 1-14 emissions |
| Near-term Scope 3 | Required when the 40% trigger is met | Required for Category A companies; optional for Category B |
| Long-term Scope 3 | Required for net-zero claims | Optional for all companies |
| Scope 2 basis | Location-based and market-based | Location-based only for target accounting; market instruments handled in the implementation hierarchy |
| Base year | No earlier than 2015 | Most recent comprehensive data; earlier reference years allowed if equivalence is validated |
| Assurance | Not required | Mandatory limited assurance for Category A companies, covering inventories and target-setting metrics |
| Intensity methods | Allowed in some cases | Scope 3 economic and physical intensity methods removed |
| Target cycle | 5-10 years, with a five-year review | All targets set on a five-year basis; mandatory five-year review retired in favour of continuous evaluation |
| Net-zero target | Central to the standard | Optional |

`[SBTI-CNZS-V2, pp. 9-10]`

The 5% relevance threshold matters: a telecom operator will normally cover Categories 1, 2, 3 and 11. Categories 1 and 2 alone are 52% of Scope 3, and the four together exceed 70%. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]` `[SBTI-CNZS-V2, §3.4, p. 10]` Categories 8 and 15 may also cross the threshold, depending on the business model.

V2 also permits optional exclusions in specified Scope 3 categories, including Categories 3, 7, 8, 9, 10 and 14, but an exclusion is not automatic and is not a substitute for the 5% test. The company must disclose which categories it excluded and justify each exclusion; a category that is material under the 5% test still has to be covered. `[SBTI-CNZS-V2, §3.4, p. 10]`

Do not assume that V2.0 is easier because long-term Scope 3 targets are optional. The relevance test can pull in categories that a company previously excluded, and the location-based Scope 2 rule removes the certificate shortcut.

## Sector guidance for ICT

The SBTi, ITU, GeSI and GSMA guidance for ICT companies covers mobile network operators, fixed network operators and data-centre operators. It provides decarbonisation pathways for the electricity and diesel used in ICT operations, and encourages companies to use the cross-sector absolute contraction approach for Scope 3, or, under V1.3.1, a supplier engagement target where appropriate; V2.0 replaces that option with supplier or customer alignment pathways. `[SBTI-ICT, "Scope 3"]` `[SBTI-CNZS-V2, §3.4, p. 10]`

The underlying sector pathways are set out in ITU-T L.1470, which aligns ICT trajectories with the Paris Agreement and the IPCC 1.5°C report. `[ITU-L1470, §9]`

## Choosing a method

```text
Does the company have a reliable Scope 3 inventory?
  no  -> build one; use screening estimates and a measurement roadmap
  yes -> are Categories 1, 2, 3 and 11 (and any other >=5% category) covered?
           no  -> extend the boundary before setting a target
           yes -> absolute contraction approach for Scope 1, 2 and 3
                    Scope 3 target covers the relevant categories
                    supplier or customer alignment pathway for the long tail, where the criteria allow it
```

The absolute contraction approach applies a uniform annual reduction rate to a base-year absolute value. It is simple, transparent and does not require a sector model. Sector pathways can be used where they exist and are more stringent.

## What a telecom target set looks like

A complete set typically includes:

1. **Scope 1 and 2 absolute target**, near-term, 1.5°C aligned.
2. **Scope 3 absolute target**, near-term, covering Categories 1, 2, 3 and 11 plus any other category above 5%.
3. **Scope 3 supplier engagement target** for the portion of the supply chain that cannot yet be covered by absolute reduction.
4. **Long-term net-zero target**, if the company makes a net-zero claim.
5. **Renewable electricity target**, optional but common, aligned with the electricity decarbonisation pathway.

The boundary of each target must be explicit: which categories, which entities, which gases, which base year and which consolidation approach.

## Progress and recalculation

- Report progress annually against the base year.
- Recalculate the base year for structural changes (acquisitions, divestments, outsourcing) that would materially alter the inventory.
- Keep methodology changes separate from performance changes; restate prior years when a change is material.
- Do not use offsets to meet a science-based target. Offsets may be used for residual emissions only after reductions, and must be disclosed separately.
- Treat renewable energy instruments carefully under V2.0; location-based accounting governs the target.

## Pitfalls

- **Setting a target on a partial inventory.** A 67% coverage target can hide the most carbon-intensive part of the value chain.
- **Using market-based Scope 2 to claim progress while the physical grid intensity is unchanged.** V2.0 closes this gap.
- **Assuming a supplier engagement target replaces an absolute target.** It can complement, not replace, the requirement for covered categories.
- **Choosing a base year with unusually high emissions.** Under V1.3.1, the base year must be representative and no earlier than 2015; V2.0 uses the most recent comprehensive data.
- **Ignoring Category 11.** For device sellers and CPE-heavy operators, use-phase emissions can exceed Scope 1 and 2.
- **Treating the target as the plan.** A target is an endpoint; the transition plan explains how to get there. See [Transition plan components](18-transition-plan-components.md).

## Related documents

- [Transition plan frameworks](17-transition-plan-frameworks.md)
- [Transition plan components](18-transition-plan-components.md)
- [Supplier engagement](15-supplier-engagement.md)
- [Renewables and self-generation](13-renewables-self-generation.md)


---

<!-- source: corpus/17-transition-plan-frameworks.md; id: S3-TEL-17 -->

---
id: S3-TEL-17
title: "Transition plan frameworks: TPT, IFRS S2 and what disclosure expects"
level: applied
scope3_categories: [1, 2, 3, 11, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company, equipment vendor]
methods: []
key_sources: [TPT, IFRS-S2, SBTI-CNZS, GHGP-ISO-2026, GSMA-MNZ-2026, ESRS-2026-1563]
last_reviewed: 2026-12-05
status: v0.6
part: targets-plans
order: 2
summary: "Explains the difference between a target, a transition plan and a disclosure framework, and summarises the TPT principles and IFRS S2 requirements."
questions: ["What is the difference between a target and a transition plan?", "What are the TPT principles and elements?", "What does IFRS S2 require?"]
---

# Transition plan frameworks: TPT, IFRS S2 and what disclosure expects

## Three different objects

A **target** is an endpoint. A **transition plan** is the route: actions, investment, governance and milestones. A **disclosure framework** defines what must be said about the plan. Confusing the three produces documents that announce ambition without explaining delivery.

| Object | Question it answers | Main reference |
|---|---|---|
| Inventory | Where are we now? | GHG Protocol Corporate and Scope 3 Standards |
| Target | Where are we going, and by when? | SBTi Corporate Net-Zero Standard |
| Transition plan | How will we get there, who pays, who decides? | TPT Disclosure Framework, IFRS S2 |
| Disclosure | What must we publish? | IFRS S2, jurisdictional rules |

## The Transition Plan Taskforce

The Transition Plan Taskforce (TPT) was created by the United Kingdom government at COP 26 to develop a framework for credible transition plan disclosures. It published its Disclosure Framework in October 2023 and sector guidance in April 2024, then completed its work and disbanded in October 2024. The IFRS Foundation assumed responsibility for the TPT's disclosure-specific materials in 2024. `[TPT, p. 21]`

The framework rests on three guiding principles:

1. **Ambition**: the plan is consistent with the goal of limiting warming to 1.5°C and with the entity's own targets.
2. **Action**: the plan describes concrete actions, investment and milestones, not only intentions.
3. **Accountability**: governance, incentives, metrics and assurance make the plan verifiable.

It is organised into five elements and 19 sub-elements:

| Element | What it covers |
|---|---|
| Foundations | Strategic ambition, business model and value chain, key assumptions, and the baseline for the plan |
| Implementation strategy | Actions across the value chain, capital expenditure and financing, and the resulting changes to the business |
| Engagement | Engagement with value-chain actors, industry, government and other stakeholders |
| Metrics and targets | The metrics, targets and milestones used to track delivery |
| Governance | Board oversight, management roles, incentives and controls |

`[TPT, p. 21]`

## IFRS S2

IFRS S2 *Climate-related Disclosures* requires an entity to disclose information about its climate-related transition plan, including key assumptions and dependencies, in paragraph 14(a)(iv). The standard does not mandate that a company have a transition plan; it requires disclosure of any plan it has. `[IFRS-S2, para. 14(a)(iv), p. 11]`

In June 2025 the IFRS Foundation published guidance on disclosing information about an entity's climate-related transition, including transition plans, in accordance with IFRS S2. The guidance builds on the TPT disclosure materials and adapts them for global application. `[IFRS-S2, June 2025 guidance, p. 11]`

The practical implication: if a telecom operator publishes a transition plan, IFRS S2 adopters will expect the TPT-style structure — ambition, actions, capex, engagement, metrics and governance — with assumptions and dependencies made explicit.

## What "credible" means to a reader

An investor, lender or auditor typically tests five things:

1. **Consistency**: do the target, the plan and the capex point in the same direction?
2. **Coverage**: does the plan address the material Scope 3 categories, not only Scope 1 and 2?
3. **Specificity**: are actions dated, costed and assigned to an owner?
4. **Dependencies**: does the plan state what it needs from grids, policy, suppliers and technology?
5. **Accountability**: are there milestones, incentives and a revision process?

A plan that says "we will increase renewable electricity and engage suppliers" without dates, volumes, euros or governance fails all five.

## Telecom-specific expectations

| Theme | What a telecom plan should address |
|---|---|
| Network energy | Absolute electricity reduction, efficiency metrics, site consolidation, legacy shutdown |
| Electricity supply | Renewable procurement, PPAs, on-site generation, location-based intensity |
| Supply chain | Category 1 and 2 reduction, supplier targets, product specifications, circularity |
| Sold products | Device and CPE efficiency, lifetime, take-back, customer use |
| Network rollout | Embodied emissions of 5G, fibre and data centres; sharing; refurbished equipment |
| Adaptation | Physical risk to sites, resilience, emergency preparedness |
| Policy | Grid decarbonisation, permitting, spectrum, e-waste regulation |
| Just transition | Skills, affordability, supply-chain labour conditions |

## Relationship to other standards

- **GHG Protocol**: defines the inventory that underpins the baseline.
- **SBTi**: validates the targets that the plan must deliver.
- **TPT / IFRS S2**: define the disclosure structure and the expectations for credibility.
- **ISO 14064-1**: provides an alternative inventory standard and verification framework. On 29 July 2026 GHG Protocol and ISO announced that they will consolidate ISO 14064-1 with the GHG Protocol Corporate Standard, Scope 2 Guidance, Scope 3 Standard and Actions and Market Instruments workstream into one co-branded corporate standard. `[GHGP-ISO-2026, "Standard Development Plan", v2.0, §1; §6]` The plan estimates a consultation draft for the second quarter of 2027 and publication in the fourth quarter of 2028. `[GHGP-ISO-2026, "Standard Development Plan", v2.0, §9]` Nothing in force changes yet; a transition plan should state which inventory standard its baseline uses and how it will handle the consolidation.
- **Jurisdictional rules**: the EU Corporate Sustainability Reporting Directive and its European Sustainability Reporting Standards (ESRS), national climate laws and listing rules may add requirements. The revised ESRS (2026) apply from FY2027; E1-6 covers climate targets and E1-8 covers gross Scope 1, 2 and 3 emissions `[ESRS-2026-1563, ESRS E1-6, para. 23; ESRS E1-8, para. 29]`.

The plan should be one document with one baseline, even if different audiences need different extracts.

## Assurance readiness

Before publishing, check:

- Every number traces to the inventory or to a named source.
- Every action has a date, an owner and a cost or funding source.
- Every target has a boundary and a base year.
- Every assumption is labelled and, where possible, tested with a sensitivity.
- Every dependency is named, including those outside the company's control.
- The governance section names the board committee and the management role.

## Related documents

- [Target setting](16-target-setting-sbti.md)
- [Transition plan components](18-transition-plan-components.md)
- [Measurement workflow](19-measurement-workflow.md)


---

<!-- source: corpus/18-transition-plan-components.md; id: S3-TEL-18 -->

---
id: S3-TEL-18
title: "Building the transition plan: levers, capex, governance and adaptation"
level: applied
scope3_categories: [1, 2, 3, 11, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: []
key_sources: [TPT, IFRS-S2, SBTI-CNZS, GSMA-MNZ-2026, ITU-SUP57]
last_reviewed: 2026-12-03
status: v0.6
part: targets-plans
order: 3
summary: "Explains the components of a deliverable transition plan: levers, capital expenditure, governance, milestones, adaptation and progress reporting."
questions: ["Which levers should a telecom transition plan include?", "How should capex and funding be disclosed?", "How should progress be governed?"]
---

# Building the transition plan: levers, capex, governance and adaptation

## The anatomy

A transition plan has ten parts. Each should be traceable to the inventory and to the targets.

1. **Baseline and boundary**: the inventory year, scopes and categories covered, consolidation approach, and known gaps.
2. **Ambition**: the long-term goal (net zero by 2050 or earlier) and the near-term targets.
3. **Strategic narrative**: how the business model changes, and why the plan is commercially coherent.
4. **Levers**: the actions that deliver the reductions, with volumes, dates and owners.
5. **Abatement and cost**: expected reductions, capex and opex, and dependencies.
6. **Financing**: how the plan is funded, including green bonds, sustainability-linked loans, PPAs and internal capital allocation.
7. **Governance**: board oversight, management accountability, incentives and controls.
8. **Engagement**: suppliers, customers, employees, policymakers and communities.
9. **Risk and adaptation**: physical and transition risks, resilience and just transition.
10. **Metrics, milestones and revision**: how progress is tracked and when the plan is updated.

## Telecom levers

| Lever | Primary category affected | Mechanism | Main dependency |
|---|---|---|---|
| Network energy efficiency | Scope 2, Category 3 | Fewer kWh per unit of traffic | Equipment refresh, software features |
| Legacy shutdown | Scope 2, Category 2 | Remove 2G/3G equipment and sites | Customer migration, regulation |
| Site consolidation and sharing | Scope 2, Category 2 | Fewer sites, shared infrastructure | Coverage obligations, contracts |
| Renewable electricity | Scope 2 (market-based), Category 3 | Lower emission factor per kWh | Instrument quality, grid access |
| On-site generation and storage | Scope 1, Scope 2, Category 3 | Displace diesel and grid electricity | Site space, permits, capex |
| Diesel displacement | Scope 1, Category 3 | Hybrid solar-battery systems | Site load, weather, maintenance |
| Data-centre efficiency | Scope 2, Category 3 | Better PUE, free cooling, workload management | IT architecture, climate |
| Network modernisation | Scope 2, Category 2 | More efficient equipment per bit | Embodied emissions trade-off |
| Circular equipment | Category 1, 2 | Refurbished and remanufactured units | Quality assurance, warranty |
| Device and CPE efficiency | Category 11 | Lower power per unit | Product design, procurement |
| Device lifetime and take-back | Category 1, 11, 12 | Fewer new units, more reuse | Customer behaviour, reverse logistics |
| Supplier engagement | Category 1, 2 | Supplier targets and data | Procurement leverage |
| Fleet electrification | Scope 1 | Replace petrol and diesel vehicles | Charging infrastructure |
| Building efficiency | Scope 2 | Lighting, HVAC, controls | Site leases, capex |
| Customer solutions | Outside the inventory | Enable customers to reduce emissions | Separate enablement accounting |

`[GSMA-MNZ-2026, ch. 4]` `[ITU-SUP57, §6]`

## Prioritisation

Rank levers on four criteria:

1. **Abatement potential**: tonnes CO2e in the target period.
2. **Cost**: euros per tonne abated, including capex and opex.
3. **Feasibility**: technology readiness, permits, supplier capacity, customer acceptance.
4. **Lock-in**: whether the action creates assets or contracts that constrain future options.

A marginal abatement cost curve (MACC) is a useful communication tool, but it is only as good as its assumptions. State the cost boundary, the discount rate and the excluded externalities.

## Capex and financing

A credible plan connects targets to money:

- **Capex plan**: network modernisation, fibre, data centres, on-site generation, storage, fleet, buildings.
- **Opex**: PPAs, renewable tariffs, maintenance, supplier premiums.
- **Financing instruments**: green bonds, sustainability-linked loans, export credit, vendor financing, internal carbon price.
- **Avoided costs**: diesel savings, energy efficiency, reduced site count, refurbishment versus new equipment.

Use the same capital planning process as the rest of the business. A transition plan that sits outside the capital allocation cycle is a communication document, not a plan.

## Governance

| Level | Responsibility |
|---|---|
| Board | Approves targets and plan; oversees delivery; reviews progress at least annually |
| Audit or sustainability committee | Reviews data, assurance and controls |
| Executive committee | Owns delivery; allocates capital; resolves trade-offs |
| Business units | Implement levers; report milestones |
| Procurement | Supplier data, contracts and specifications |
| Finance | Capex, opex, reporting and assurance |
| Internal audit | Tests controls and data lineage |

Incentives matter. If remuneration is tied only to revenue and cost, the plan competes with the bonus system and loses.

## Engagement

- **Suppliers**: data, targets, design changes, take-back. See [Supplier engagement](15-supplier-engagement.md).
- **Customers**: device lifetime, repair, take-back, efficient CPE, usage behaviour.
- **Employees**: skills, site changes, new ways of working.
- **Policymakers**: grid decarbonisation, permitting, spectrum, e-waste rules, universal service.
- **Investors**: consistency between the plan, capex and disclosure.

## Risk and adaptation

Transition risk includes policy, technology, market and reputational risk. Physical risk includes heat, flood, wildfire, storm and sea-level rise affecting sites, cables and data centres.

A telecom-specific adaptation assessment covers:

- Exposure of critical sites and cable routes.
- Redundancy and backup power.
- Emergency response and restoration times.
- Insurance and asset resilience.
- Supply-chain resilience for equipment.

Just transition covers skills, affordability of connectivity, and labour conditions in the supply chain. It belongs in the plan, not in a separate appendix.

## Metrics and milestones

Use a small set of indicators:

| Indicator | Frequency | Owner |
|---|---|---|
| Scope 1, 2 and 3 emissions by category | Annual | Sustainability |
| Scope 2 location-based and market-based | Annual | Sustainability |
| Network energy intensity (kWh/GB) | Quarterly | Network |
| Renewable electricity share and instrument quality | Quarterly | Energy procurement |
| Supplier data coverage and supplier targets | Annual | Procurement |
| Devices collected and refurbished | Quarterly | Circularity |
| Capex aligned with the plan | Annual | Finance |
| Milestones delivered | Quarterly | Programme office |

## Revision triggers

Review the plan when:

- A target is missed by a material margin.
- A structural change alters the boundary.
- A major technology or policy assumption changes.
- A significant acquisition or divestment occurs.
- The science or the standard is updated.

## Pitfalls

- **Plan without capex.** Ambition without funding.
- **Scope 1 and 2 only.** The bulk of telecom emissions is upstream and in sold products.
- **Offsets as a substitute for reductions.** Report them separately and only for residual emissions.
- **No adaptation.** A plan that ignores physical risk is incomplete.
- **No milestones.** Annual reporting on a 2050 target tells the reader nothing about delivery.
- **No revision process.** A plan that cannot change is not a plan.

## Related documents

- [Transition plan frameworks](17-transition-plan-frameworks.md)
- [Target setting](16-target-setting-sbti.md)
- [Measurement workflow](19-measurement-workflow.md)


---

<!-- source: corpus/19-measurement-workflow.md; id: S3-TEL-19 -->

---
id: S3-TEL-19
title: "The annual Scope 3 measurement workflow"
level: applied
scope3_categories: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company, equipment vendor]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, GHGP-S2, GHGP-CS-P1-2025, GHGP-S3-P1-2026, GHGP-ISO-2026, ITU-L1410, ITU-L1420, ITU-SUP57, SBTI-CNZS, TPT]
last_reviewed: 2026-12-05
status: v0.6
part: practice
order: 1
summary: "Sets out the annual Scope 3 measurement cycle, from boundary review and data collection to calculation, review, assurance and restatement."
questions: ["What does an annual Scope 3 workflow look like?", "Which controls should be in place before assurance?", "When should a base year be restated?"]
---

# The annual Scope 3 measurement workflow

## The cycle in ten steps

| Step | Output | Typical timing |
|---|---|---|
| 1. Confirm boundary | Boundary statement, entity list, consolidation approach | Month 1 |
| 2. Refresh materiality | Ranked categories, screening estimates | Month 1-2 |
| 3. Select methods | Method statement per category | Month 2 |
| 4. Collect activity data | Data pack with owners and evidence | Month 3-6 |
| 5. Collect supplier data | PCFs, allocations, CDP data | Month 3-7 |
| 6. Calculate | Inventory model with version control | Month 7-8 |
| 7. Quality review | Data quality scores, reconciliations | Month 8-9 |
| 8. Internal review | Sign-off by finance, legal and operations | Month 9 |
| 9. Report and assure | Disclosure, assurance statement | Month 10-11 |
| 10. Improve | Improvement plan and next-year targets | Month 12 |

The calendar shifts with the financial year. The important discipline is that measurement starts early enough to feed the annual report, not after it.

Two draft changes affect the first step. The Corporate Standard revision would make Scope 3 a requirement of the Corporate Standard and set quantitative exclusion thresholds of 1% for Scope 1, 1% for Scope 2 and 5% for required Scope 3. `[GHGP-CS-P1-2025, §5.1; §5.2]` The Scope 3 revision would require at least 95% of total required Scope 3 emissions and quantification of total required emissions to justify exclusions. `[GHGP-S3-P1-2026, §3.2; Revisions B1-B2]` A boundary statement should therefore record how coverage is demonstrated, not only which entities are included.

## Roles

| Role | Responsibility |
|---|---|
| Chief sustainability officer | Owns the inventory and the plan |
| Sustainability team | Runs the process, maintains the model, prepares disclosure |
| Finance | Provides spend data, reconciles the boundary, signs off |
| Procurement | Owns supplier data and contracts |
| Network and operations | Provides energy, fuel, site and asset data |
| Human resources | Provides headcount, commuting and travel data |
| Legal | Reviews claims, boundaries and disclosure |
| Internal audit | Tests controls and data lineage |
| External assurance provider | Reviews the inventory and the report |

Use a RACI matrix (responsible, accountable, consulted, informed) for each category. Ambiguity about who owns a number is the most common cause of late data.

## Controls that prevent error

1. **Segregation of duties**: the person who prepares a number is not the only person who reviews it.
2. **Reconciliations**: energy invoices versus meter data; spend cube versus general ledger; device sales versus procurement quantities.
3. **Version control**: one model, dated versions, change log.
4. **Change control**: every methodology change is approved, documented and tested for materiality.
5. **Evidence retention**: invoices, contracts, PCFs, calculations and correspondence retained for the assurance period.
6. **Access control**: edit rights limited; read-only copies for reviewers.
7. **Unit tests**: automated checks for unit consistency and outliers.
8. **Restatement log**: prior-year changes explained.

## Data collection calendar

| Data | Source | Owner | Frequency |
|---|---|---|---|
| Electricity by site | Utility bills, meters, landlord statements | Facilities | Monthly |
| Fuel by site and fleet | Fuel cards, generator logs | Operations | Monthly |
| Network equipment purchases | Procurement, fixed asset register | Procurement, finance | Quarterly |
| Device and CPE sales | Sales systems | Commercial | Quarterly |
| Supplier PCFs | Supplier portal | Procurement | Annual |
| Spend by category | General ledger | Finance | Monthly |
| Freight | Logistics invoices | Supply chain | Quarterly |
| Waste | Waste contractors | Facilities | Quarterly |
| Business travel | Travel management company | HR, finance | Quarterly |
| Commuting | Employee survey | HR | Every 2-3 years |
| Investments | Treasury, legal | Finance | Annual |

## Calculating

ITU-T L.1420 provides an organizational ICT methodology that supplements ISO 14064-1 and the GHG Protocol; it covers Scope 1, Scope 2 and, where assessed, Scope 3, and specifies base-year, recalculation and reporting requirements. `[ITU-L1420, §8]`

- Use one calculation model with category modules.
- Keep factor and activity data separate so a factor update can be tested.
- Calculate location-based and market-based Scope 2 separately.
- Calculate each Scope 3 category independently, then reconcile totals.
- Store the calculation at the most granular level available (site, supplier, product, country) so it can be reaggregated.
- Never overwrite a prior year; create a new version.

## Life cycle assessment of goods, networks and services

A Scope 3 inventory measures a company; a life cycle assessment (LCA) measures a product system: one item of equipment, one network or one service. ITU-T L.1410 is the method for the second. It sets the four phases (goal and scope, inventory, impact assessment, interpretation), the boundary that decides which processes belong to the system, and the allocation between a network and the services it carries. `[ITU-L1410, cl. 7.2-7.3, p. 19]`

An operator needs it twice: to build a supplier's cradle-to-gate figure from components rather than take an industry average, and to state its own network footprint per unit of service. Part II of the recommendation covers the comparison with a reference product system, which is the framework behind any claim that a service avoids emissions elsewhere. `[ITU-L1410, Introduction, p. viii]`

L.1420 aggregates LCA results at organisational level, so per-network results can be summed under the organisational boundary and period instead of being re-estimated at each site. `[ITU-L1420, §8]`

## Quality review

For each category, check:

1. **Completeness**: does the activity data cover the full reporting period and all entities?
2. **Consistency**: is the same method used across sites and years?
3. **Accuracy**: do the units and factors match?
4. **Cut-off**: are purchases and sales recorded in the correct year?
5. **Allocation**: are shared costs and shared sites allocated on a stated basis?
6. **Documentation**: can a reviewer reproduce the number from the evidence?

Score each category with the five data quality indicators. See [Data quality](03-data-quality-uncertainty.md).

## Reporting

A complete disclosure includes:

- Scope 1, Scope 2 location-based and market-based, and Scope 3 by category.
- The consolidation approach and boundary.
- The methods and data sources per category.
- Data quality and the share of primary data.
- Data type: the share of emissions calculated from specific data, from spend-based methods and, where permitted, unclassified, if the March 2026 draft is adopted. `[GHGP-S3-P1-2026, §2.2; Revision A1]`
- Exclusions and their justification.
- Base year, GWP set and any restatements.
- Targets and progress.
- A statement on assurance.

The GHG Protocol requires reporting by category, not only a total. `[GHGP-S3, ch. 11]`

## Assurance

Assurance levels range from internal review to limited assurance to reasonable assurance. For a first cycle, limited assurance on Scope 1, Scope 2 and the largest Scope 3 categories is a common starting point.

Prepare an evidence pack:

- Boundary and methodology description.
- Data extract with source references.
- Calculation workbook.
- Factor register.
- Supplier documentation.
- Reconciliations and variance analysis.
- Management representations.

Expect the assurer to test samples, re-perform calculations and challenge assumptions. The most common findings are boundary inconsistencies, unit errors, double counting and undocumented estimates.

## Improvement plan

Rank improvements by materiality and feasibility:

| Improvement | Effort | Effect |
|---|---|---|
| Replace spend-based Category 1 with supplier PCFs for top suppliers | Medium | High |
| Sub-meter shared sites | High | High |
| Add country-specific electricity factors | Low | Medium |
| Survey commuting | Medium | Low |
| Automate device sales data | Low | Medium |
| Add cradle-to-gate data for leased towers | High | Medium |

Set one or two priorities per year. A plan that tries to fix everything at once fixes nothing.

## Common assurance findings

1. A category is described as "not material" without a screening estimate.
2. Scope 2 market-based is reported without location-based.
3. T&D losses are double counted.
4. Capital goods are depreciated over useful life.
5. Devices sold by third parties are included in the operator's Category 11.
6. Supplier PCFs use different functional units.
7. Base year is not recalculated after a divestment.
8. Renewable certificates are counted without evidence of retirement.

## Watching the standards process

The three draft or announced changes in this corpus affect method, not the current inventory: the Corporate Standard phase 1 update, the Scope 3 phase 1 update and the planned consolidation with ISO 14064-1. `[GHGP-CS-P1-2025, §1]` `[GHGP-S3-P1-2026, §1.1]` `[GHGP-ISO-2026, "Standard Development Plan", v2.0, §1]` Keep the published standard as the basis for the reporting year, record which draft or consultation each planned change comes from, and avoid restating a base year to a proposal that may change. The consolidated standard is estimated for publication in the fourth quarter of 2028, after a consultation draft in the second quarter of 2027. `[GHGP-ISO-2026, "Standard Development Plan", v2.0, §9]`

## Related documents

- [Data quality](03-data-quality-uncertainty.md)
- [Emission factors](04-emission-factors.md)
- [Calculation recipes](20-calculation-recipes.md)
- [Transition plan frameworks](17-transition-plan-frameworks.md)


---

<!-- source: corpus/20-calculation-recipes.md; id: S3-TEL-20 -->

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


---

<!-- source: corpus/21-enablement-avoided-emissions.md; id: S3-TEL-21 -->

---
id: S3-TEL-21
title: "Enablement and avoided emissions: counting effects outside the inventory"
level: applied
scope3_categories: []
telecom_segments: [mobile network operator, fixed network operator, equipment vendor]
methods: [counterfactual baseline, ITU-T L.1480, project accounting]
key_sources: [ITU-L1480, GHGP-PRODUCT, GHGP-FAQ, BIESER-2024, GSMA-MNZ-2026]
last_reviewed: 2026-12-03
status: v0.6
part: practice
order: 3
summary: "Explains enablement and avoided emissions, why they sit outside the Scope 3 inventory and how to report them without overclaiming."
questions: ["What is the difference between avoided emissions and Scope 3 reductions?", "How should an enablement claim be constructed?", "Why are avoided emissions not netted against the inventory?"]
---

# Enablement and avoided emissions: counting effects outside the inventory

## The concept

Information and communication technology can reduce emissions in other sectors: teleworking avoids commuting, smart metering reduces energy use, dematerialisation avoids physical products, fleet telematics reduces fuel consumption. These effects are real, but they are not reductions in the reporting company's own inventory.

Three terms are often confused:

- **First-order effect**: the emissions caused by the ICT solution itself over its life cycle (manufacturing, use, end-of-life).
- **Second-order effect**: the emissions changed in the system where the solution is used, compared with a baseline.
- **Higher-order effect**: longer-term system changes, including rebound, structural shifts and economies of scale. `[ITU-L1480, §3.2]`

**Avoided emissions** and **enablement** both describe reductions outside the solution's life cycle or value chain. ITU-T L.1480 defines avoided emissions as reductions resulting from the use of a solution but occurring outside that solution's life cycle or value chain, and treats enablement as a parallel concept. `[ITU-L1480, §3.2]`

## Accounting rule

Avoided emissions are **not deducted** from Scope 1, 2 or 3. They are reported separately, using a project or counterfactual methodology. The GHG Protocol Product Standard is explicit that avoided emissions shall not be deducted from a product's inventory but may be reported separately, and the Scope 3 FAQ says the same for corporate inventories. `[GHGP-PRODUCT, §11.2-11.3.2]` `[GHGP-FAQ, Q12, pp. 19-20]`

This matters for targets: a company cannot meet a science-based target by claiming enablement. The target applies to its own inventory.

## The method

ITU-T L.1480 provides a structured approach:

1. **Define the solution and its functional unit.** What does it do, for whom, over what period?
2. **Define the baseline.** What would have happened without the solution? This is a counterfactual, not a comparison with an old product.
3. **Set the system boundary.** Which actors, activities and life-cycle stages are included?
4. **Calculate the first-order emissions** of the solution: manufacturing, use, end-of-life.
5. **Calculate the second-order effect**: baseline emissions minus emissions with the solution.
6. **Assess rebound and higher-order effects.** Lower costs or greater convenience can increase consumption.
7. **Calculate the net effect**: second-order effect minus first-order emissions, with rebound stated separately or included.
8. **Attribute and aggregate carefully.** Multiple actors may claim the same reduction; state the attribution rule.
9. **Verify and disclose.** Use a third party where the claim is material.

`[ITU-L1480, §3.2]`

## Worked example (illustrative)

A teleworking programme for 10,000 employees, two days a week, avoiding a 30 km round trip by car, for 46 weeks.

```text
Avoided car-km = 10,000 x 2 x 30 x 46 = 27,600,000 km
Avoided emissions = 27,600,000 x 0.17 kgCO2e/km = 4,692,000 kg = 4,692 tCO2e

First-order emissions (laptops, home energy, network):
  assume 300 tCO2e

Net effect = 4,692 - 300 = 4,392 tCO2e
```

The numbers are invented. A real assessment would model mode shift, home heating and cooling, office space retained or released, and rebound such as additional non-work travel.

## Telecom examples

| Solution | Baseline | Main uncertainty |
|---|---|---|
| Teleworking | Office attendance and commuting | Home energy, office space retained, rebound travel |
| Smart metering | Meter reading visits and energy use | Behavioural effect, persistence |
| Smart buildings | Conventional building controls | Baseline equipment, occupancy |
| Fleet telematics | Unmanaged routes and idling | Driver behaviour, rebound trips |
| Dematerialisation (e-billing, digital content) | Paper, printing, distribution | Device use, storage, rebound |
| Precision agriculture | Conventional input use | Yield and land-use effects |

## Double counting and aggregation

Enablement claims overlap. If an operator claims the avoided commuting of a teleworking customer, and the customer claims the same reduction, the same tonne is counted twice across the economy. This is inherent, like Scope 3 double counting across companies, but it becomes misleading when claims are added to produce a sector total.

Guardrails:

- State the attribution rule: who caused the change, and who may claim it.
- Do not add enablement claims across companies without deduplication.
- Keep enablement out of the inventory and out of target progress.
- Report gross avoided emissions, first-order emissions, rebound and net effect separately.

## Critique

A 2024 review of telecommunication operators' enablement assessments found inconsistency in denominators, scope coverage and methods, which limits comparability. Some operators excluded Scope 3 from the footprint used to calculate the enablement factor, which mechanically raises the ratio. `[BIESER-2024, abstract]`

The lesson is not that enablement is invalid; it is that a claim needs a transparent method, a conservative baseline and third-party review.

## Reporting template

```text
Solution:            what it is and what it replaces
Functional unit:     per user, per site, per year
Baseline:            counterfactual, with source and assumptions
System boundary:     actors, activities, life-cycle stages
First-order:         tCO2e over the assessment period
Second-order:        tCO2e, baseline minus solution
Rebound:             tCO2e, stated separately
Net effect:          second-order minus first-order
Attribution:         who claims the reduction, and why
Verification:        reviewer, date, scope
```

## Pitfalls

- **Deducting avoided emissions from the inventory.** Not allowed.
- **Comparing with an old product rather than a market baseline.** The baseline must describe what would otherwise happen.
- **Ignoring rebound.** Efficiency and cost savings can increase consumption.
- **Ignoring first-order emissions.** The network and devices have a footprint.
- **Claiming the customer's reduction.** Attribute it once and say so.
- **Using enablement to offset a missed target.** Targets apply to the inventory.

## Related documents

- [Category 11](10-cat11-use-of-sold-products.md)
- [Circular economy](14-circular-economy.md)
- [Transition plan components](18-transition-plan-components.md)


---

<!-- source: corpus/22-csrd-esrs-2026.md; id: S3-TEL-22 -->

---
id: S3-TEL-22
title: "CSRD/ESRS (2026): E1-6, E1-8, value-chain cap, assurance and phase-in"
level: applied
scope3_categories: [1, 2, 3, 11, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company, data centre operator, equipment vendor]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [CSRD-2022-2464, CSRD-2026-470, ESRS-2023-2772, ESRS-2026-1563, ESRS-VC-2026-1560, GHGP-CORP, GHGP-S2, GHGP-S3]
last_reviewed: 2026-12-04
status: v0.6
part: regulation
order: 1
summary: "Explains the 2026 CSRD/ESRS changes: scope, E1-6 targets, E1-8 inventory, value-chain cap, assurance and phase-in."
questions: ["Who reports under the amended CSRD?", "What changed between E1-6 and E1-8 in 2026?", "How does the value-chain cap affect supplier requests?", "What assurance applies?"]
---

# CSRD/ESRS (2026): E1-6, E1-8, value-chain cap, assurance and phase-in

## The 2026 reset in one page

The EU sustainability reporting framework changed twice in 2026. The Corporate Sustainability Reporting Directive (CSRD) was adopted by Directive (EU) 2022/2464 `[CSRD-2022-2464, Art. 1]` and amended by Directive (EU) 2026/470, known as Omnibus I. The European Sustainability Reporting Standards (ESRS) were revised by Commission Delegated Regulation (EU) 2026/1563, which replaced Annexes I and II of the 2023 delegated regulation. The revised ESRS apply to financial years beginning on or after 1 January 2027. For a financial year beginning between 1 January and 31 December 2026, an undertaking within the scope of the 2023 ESRS may apply (i) the 2023 ESRS as amended by the Quick Fix, (ii) the 2026 ESRS, or (iii) that 2023 set with the eight reliefs listed in Article 2(1)(b); it must state which route it used `[ESRS-2026-1563, Art. 1; Art. 2(1)-(2)]`.

For a telecom, the immediate trap is the numbering. In the 2023 ESRS, E1-6 was the gross Scope 1, 2 and 3 emissions datapoint. In the 2026 ESRS, E1-6 is **Targets related to climate change**, and E1-8 is **Gross Scope 1, 2, 3 GHG emissions** `[ESRS-2023-2772, ESRS E1-6, para. 44]` `[ESRS-2026-1563, ESRS E1-6, para. 23]` `[ESRS-2026-1563, ESRS E1-8, para. 29]`. A template that maps “E1-6” to the emissions inventory is now wrong. The two datapoints must be read together: E1-8 supplies the gross inventory; E1-6 supplies the targets and their boundary.

The package also narrows the companies in scope, caps what reporters may demand from smaller suppliers, and fixes assurance at limited assurance. Those changes affect what a large telecom must collect and what it can rely on.

| Datapoint | ESRS 2023 | ESRS 2026 |
|---|---|---|
| Climate targets | E1-4 | E1-6 |
| Gross Scope 1, 2 and 3 emissions | E1-6 | E1-8 |

## Who reports, and from when

After Omnibus I, the individual reporting duty in Article 19a(1) of the Accounting Directive applies to undertakings that exceed **both** a net turnover of EUR 450 million and an average of 1,000 employees during the financial year. Article 29a(1) applies the same test to a parent undertaking on a consolidated basis `[CSRD-2026-470, Art. 2(4)(a); Art. 19a(1)]` `[CSRD-2026-470, Art. 2(5)(a); Art. 29a(1)]`. The test is cumulative: a company with EUR 2 billion of turnover and 600 employees is out, and so is a company with 4,000 employees and EUR 300 million of turnover. The word is “exceed”, so a figure exactly at a threshold does not meet it.

The new scope applies to financial years beginning on or after 1 January 2027 `[CSRD-2026-470, recital 31; Art. 5(2)]`. Member States must transpose the Directive by 19 March 2027, so the national text and any transitional option should be checked before a company concludes that it is in or out `[CSRD-2026-470, Art. 5(1)]`.

The earlier scope applies to financial years 2024 to 2026, with different start dates by category of undertaking and subject to national transposition. A company that reported in that period may fall outside the new scope from 2027; conversely, a company that did not report earlier may enter if it exceeds both new thresholds. The two tests should not be blended. The group and the individual undertaking are separate tests, and a group can be in scope even when a subsidiary is not.

| Financial years | Who reports under the amended CSRD | ESRS version |
|---|---|---|
| 2024-2025 | Companies under the earlier scope, subject to national transposition | ESRS 2023 |
| 2026 | A company within the 2023 ESRS scope chooses one of three Article 2 routes | 2023 with Quick Fix; 2026; or 2023 with Quick Fix plus the eight listed 2026 reliefs; state the route |
| 2027 onwards | Undertakings and groups exceeding both new thresholds | ESRS 2026 |

A large telecom group normally exceeds both thresholds and therefore reports from FY2027. A tower company, a data-centre operator or an equipment vendor may be in scope on its own figures, or may sit in the value chain of a reporting operator without being a reporter itself. The distinction matters: a non-reporting supplier is not free of requests, but the requests are capped.

## E1-6: climate targets, not emissions

E1-6 requires climate-related targets. The presentation follows the general target disclosures in ESRS 2, and the substance is in E1-6 `[ESRS-2026-1563, ESRS 2, GDR-T]` `[ESRS-2026-1563, ESRS E1-6, paras. 23-24]`. A target is not a substitute for the inventory. It is a commitment with a boundary, a base year, a pathway and a method.

The core requirements for a telecom are:

- **Absolute gross targets.** The undertaking reports absolute gross targets for Scope 1, Scope 2 and Scope 3, separately or combined `[ESRS-2026-1563, ESRS E1-6, para. 24(a); AR 12]`. A target may be expressed in intensity terms; if the undertaking sets only an intensity reduction target, it must disclose the associated absolute values for the target year and interim target year(s), except for financial-institution Scope 3 Category 15 targets that meet the conditions in AR 13 `[ESRS-2026-1563, ESRS E1-6, AR 13]`.
- **Coverage.** The target disclosure states its scope, including activities and geographical boundaries `[ESRS-2026-1563, ESRS 2, GDR-T, para. 51(c)]`; where the target's geography, GHGs or entities diverge from the E1-8 inventory, it also gives the percentages of Scopes 1, 2 and 3 covered and the GHGs covered `[ESRS-2026-1563, ESRS E1-6, para. 24(b)]`. A Scope 3 target that covers Categories 1 and 2 but not Category 11 is not wrong, but the gap must be visible.
- **Boundary alignment.** The target boundary is consistent with the E1-8 inventory boundary `[ESRS-2026-1563, ESRS E1-6, AR 16]`. This does not mean that every target must cover 100% of the inventory; it means that the target's perimeter, entities and categories are defined in the same way as the inventory to which progress is compared.
- **Scope 2 basis.** If the target covers Scope 2, the undertaking states whether progress is measured on the location-based or the market-based inventory `[ESRS-2026-1563, ESRS E1-6, AR 12]`. A market-based target can be legitimate, but it cannot be compared with a location-based inventory without a reconciliation.
- **Base year and method.** The target has a base year and baseline value `[ESRS-2026-1563, ESRS 2, GDR-T, para. 51(d); ESRS E1-6, AR 14]`, a methodology and the underlying climate and policy scenarios `[ESRS-2026-1563, ESRS E1-6, para. 24(c)]`. A science-based claim needs the required statement that the target is compatible with limiting warming to 1.5°C, benchmarked against a 1.5°C-aligned reference value `[ESRS-2026-1563, ESRS E1-6, para. 24(c); AR 17]`.
- **Gross progress.** Target progress is measured on gross emissions. Removals, carbon credits and avoided emissions are not counted as reductions in the target `[ESRS-2026-1563, ESRS E1-6, AR 12]`. They may be reported separately, but they do not close a gross gap.

For a telecom, the practical test is whether the target can be tied back to the inventory line by line. A target of “50% by 2030” is not usable until the reader knows the base year, the Scope 2 basis, the Scope 3 categories covered and the share of the inventory that those categories represent. An intensity target in grams of CO2e per gigabyte, or kilograms per subscriber, needs the absolute anchor for the same reason.

## E1-8: the gross inventory

E1-8 is the emissions inventory. It requires gross Scope 1, gross Scope 2 on both bases, and gross Scope 3 for each significant category, with the methodology and boundary needed to understand the numbers `[ESRS-2026-1563, ESRS E1-8, paras. 29-31]`.

| E1-8 line | What is reported | Telecom examples |
|---|---|---|
| Scope 1 | Gross direct emissions; the share covered by the EU Emissions Trading System is identified | Fleet fuel, backup diesel, refrigerant leakage, on-site generation |
| Scope 2, location-based | Gross indirect emissions from purchased electricity, heat, steam or cooling, using the grid average | Mobile and fixed network electricity; owned data centres |
| Scope 2, market-based | The same electricity with contractual instruments, residual mix and supplier-specific factors | Power purchase agreements (PPAs), renewable certificates, green tariffs |
| Scope 3 | Gross emissions for each significant category, with a total; biogenic CO2 is separate | Network equipment and services, capital goods, fuel and energy losses, devices and customer premises equipment, investments |
| Biogenic CO2 | Reported separately from the scopes | Biomass or biogenic waste used on site, where relevant |

The inventory boundary defaults to financial control under the GHG Protocol Corporate Standard. An undertaking may use the equity-share or operational-control approach where that is appropriate, but it must say so and apply it consistently `[ESRS-2026-1563, ESRS E1-8, AR 19]` `[GHGP-CORP, ch. 3]`. Leased assets and joint operations are resolved under ESRS 1 before the GHG Protocol choice is applied `[ESRS-2026-1563, ESRS 1, paras. 71-72; AR 36]`. Tower leases and network-sharing arrangements need the same boundary analysis. Scope 1 and Scope 2 emissions are also disaggregated between the consolidated accounting group and emissions excluded from it `[ESRS-2026-1563, ESRS E1-8, para. 30(c)]`.

The methodology requirements are specific. The inventory follows the GHG Protocol Corporate Standard; ISO 14064-1 may also be considered, but the ESRS requirements remain binding. The seven greenhouse gases are covered, using the most recent IPCC 100-year global warming potentials; older factors may be used where they are more suitable and the basis is explained. Removals, credits and allowances are not netted against the gross figures `[ESRS-2026-1563, ESRS E1-8, AR 20]`.

Scope 2 is dual. The location-based figure uses the grid average; the market-based figure uses contractual instruments that meet the Scope 2 quality criteria, with residual mix where no instrument is held. Both are reported, and the undertaking explains the instruments and the basis `[ESRS-2026-1563, ESRS E1-8, AR 23]` `[GHGP-S2, §7.4-7.5]`. A market-based reduction is not a reduction in the location-based inventory, and the two should not be added.

Scope 3 starts with a screen of total emissions, either against the 15 GHG Protocol categories or against the categories in EN ISO 14064-1. The undertaking identifies the significant categories, reports gross emissions for each one, and explains the screening and the data sources `[ESRS-2026-1563, ESRS E1-8, para. 30(a)(iii); AR 24(b)-(d)]` `[GHGP-S3, ch. 5]`. Each significant category is updated annually; the full inventory is refreshed at least every three years, and earlier after a significant event such as an acquisition, a divestment or a major change in the business `[ESRS-2026-1563, ESRS E1-8, AR 24(e)-(f)]`.

Cloud computing and data-centre services are a sub-category of Scope 3 Category 1 (purchased goods and services), not a separate category `[ESRS-2026-1563, ESRS E1-8, AR 24(g)]`. A telecom that buys cloud capacity should identify the purchased service and its allocation method; a telecom that owns data centres reports the electricity under Scope 2 and the embodied emissions of its own equipment under Scope 3 Category 2. The same emission must not be counted in both Category 1 and Category 2.

One relief does **not** apply here. ESRS 1 permits a partial reporting scope in limited circumstances, but it expressly excludes the E1-8 gross emissions metrics `[ESRS-2026-1563, ESRS 1, para. 91]`. Missing supplier data is not a reason to report a partial Scope 3 total. It is a reason to estimate, label the estimate and improve the data.

## Scope 3 in practice: significant categories and data gaps

Significance is a documented judgement, not a size ranking alone. The undertaking identifies the categories that are significant on the basis of magnitude and other relevant criteria, and it reports the screening method `[ESRS-2026-1563, ESRS E1-8, AR 24(c)]`. For most telecom operators the material categories are 1, 2, 3, 11 and 15; under the 15-category route the screen still covers 4 to 10 and 12 to 14. A category can be immaterial in one year and material after an acquisition or a change in the product mix.

The annual update rule has a practical consequence. A company can use a full inventory every three years for the smaller categories, but it must update each significant category every year. If Category 1 is significant, a three-year-old spend-based estimate is not enough for the current reporting year. The data can be estimated, but the estimate must be current and documented `[ESRS-2026-1563, ESRS E1-8, AR 24(e)-(f)]`.

Data gaps are normal in the value chain. The ESRS transition allows an undertaking, in its first three years of reporting, to explain the efforts made to obtain missing value-chain information, why it could not obtain it and how it plans to obtain it `[ESRS-2026-1563, ESRS 1, para. 123]`. That relief is about the explanation of the gap. It does not remove the E1-8 gross emissions disclosure, and it does not permit a partial inventory. The undertaking still reports the emissions it can calculate or estimate, and it explains the estimate.

The value-chain cap changes the request, not the inventory. A reporter can ask a protected supplier only for the Annex II datapoints, and it can use estimates for the rest. The estimate belongs in the reporter's inventory even when the supplier declines a request above the cap. The cap is not a licence to leave a significant category blank.

## The value-chain cap

A **protected undertaking** is an undertaking in the reporter's value chain that does not exceed, on its balance sheet date, an average of 1,000 employees during the preceding financial year `[CSRD-2026-470, Art. 2(4)(b); Art. 19a(3)]`. The threshold is “does not exceed”, so an undertaking with exactly 1,000 employees is protected. The protection applies to the undertaking in the value chain, not to the reporter.

The cap has four practical features:

- **The supplier may decline above-cap requests.** A protected undertaking has the right to decline to provide information beyond the voluntary standard for the purpose of CSRD reporting `[CSRD-2026-470, Art. 2(4)(b); Art. 19a(3)]`. A contract term that purports to override that right is not binding, and the reporter must tell the supplier when a request exceeds the cap and that the supplier may decline.
- **The cap is Annex II, not the whole voluntary standard.** Delegated Regulation (EU) 2026/1560 establishes the voluntary standard, but the value-chain cap comprises only the datapoints in its Annex II `[ESRS-VC-2026-1560, Art. 1(1); Art. 3(2); Annex II]`. The full voluntary standard in Annex I is broader. A reporter that sends the whole Annex I questionnaire to a protected supplier is asking for more than the cap allows.
- **Self-declaration is enough, unless it is manifestly wrong.** A reporter may rely on a supplier's self-declaration of protected status and is not required to verify it, but it must not rely on a declaration it knows, or could reasonably be expected to know, is manifestly incorrect `[CSRD-2026-470, Art. 2(4)(b); Art. 19a(3)]`. The self-declaration should be dated and kept with the request record.
- **The cap is specific to CSRD reporting.** It does not create a general duty on suppliers to provide information, and it does not by itself prohibit voluntary sharing. It also does not replace requests made for due diligence, procurement, risk management or another legal purpose; those requests stand or fall on their own legal basis. Recital 12 makes clear that reporters should ask only for what they need and should ask for less than the cap when they do not need all of it `[CSRD-2026-470, recital 12]`.

The cap applies from financial years beginning on or after 1 January 2027 `[ESRS-VC-2026-1560, Art. 4]`. A reporter preparing for FY2027 should segment its supplier base now: protected undertakings, non-protected undertakings, and suppliers for which it has no reliable employee count. The first group gets the Annex II request; the second can be asked for the fuller ESRS data that the reporter needs; the third needs a documented assumption or a self-declaration.

A practical request pack has five parts: the legal basis, the Annex II field list, the period and boundary, the self-declaration form, and a short explanation of what happens if the supplier declines. The pack should not ask a 600-employee supplier for a full Category 1, 2 and 3 breakdown if the reporter can estimate the missing part. The cap is a ceiling, not a target.

## Assurance

CSRD assurance is **limited assurance only**. The opinion is normally expressed by the statutory auditor or audit firm that audits the financial statements; a Member State may allow another statutory auditor or audit firm, or an accredited independent assurance services provider (IASP) `[CSRD-2026-470, Art. 2(12)(a); Art. 34(1)(aa), (3)-(4)]`. The opinion covers four objects: compliance with the Directive and the ESRS, the process used to identify the reported information, the Article 29d mark-up requirement where applicable, and the EU Taxonomy disclosures `[CSRD-2026-470, Art. 34(1)(aa)]`. The previous path to reasonable assurance was removed, and the Commission's limited assurance standards are due by 1 July 2027 `[CSRD-2026-470, recitals 4-5; Art. 1(3)]`.

Until the harmonised standard is adopted, national requirements and professional standards govern the engagement. That does not make the opinion optional. It means the evidence pack should be built to the four objects, not only to the emissions number.

For E1-6 and E1-8, an assurance provider is likely to test:

- **Completeness of the inventory boundary.** Which entities, leases, joint arrangements and outsourced operations are in, and why. The financial-control choice and any departure from it should be documented `[ESRS-2026-1563, ESRS E1-8, AR 19]`.
- **Scope 2 dual reporting.** The location-based factor, the contractual instruments, the residual mix and the reconciliation between the two bases `[ESRS-2026-1563, ESRS E1-8, AR 23]`.
- **Scope 3 screening and significance.** The Scope 3 screen (15 GHG Protocol categories or EN ISO 14064-1 categories), the criteria used, the significant categories, the annual update and the three-year full refresh `[ESRS-2026-1563, ESRS E1-8, AR 24]`.
- **Estimates.** The method, the source data, the assumptions, the uncertainty and the reason direct data were not used. An estimate is acceptable; an unexplained estimate is not.
- **Target arithmetic.** Base-year emissions, the target boundary, the Scope 2 basis, the coverage share and the reconciliation to the E1-8 inventory `[ESRS-2026-1563, ESRS E1-6, para. 24; AR 12, AR 14, AR 16]`.
- **Value-chain cap compliance.** The supplier segmentation, the self-declarations, the requests that exceeded the cap and the notification given to the supplier. The assurance opinion must respect the protections for value-chain undertakings `[CSRD-2026-470, Art. 2(12)(b); Art. 34(2a)]`.

The evidence pack should be assembled during the year, not after the draft statement. A supplier request log, a self-declaration register, a calculation workbook with version control and a restatement log are more useful than a last-minute file collection.

## Phase-in and transition

The ESRS transitional provisions run from the first financial year in which the undertaking is subject to the reporting requirements. Earlier voluntary application does not start the clock `[ESRS-2026-1563, ESRS 1, para. 121]`. The phase-in list in ESRS 1 para. 125 covers specific disclosures, including some E1-11 anticipated financial effects. It does not include E1-6 or E1-8. Gross emissions and climate targets are therefore due in the first reporting year, subject to the materiality assessment and the other general requirements.

The three-year value-chain transition is separate. For the first three financial years, an undertaking that cannot obtain all necessary value-chain information explains its efforts, the reasons and its plans `[ESRS-2026-1563, ESRS 1, para. 123]`; after that period it must meet the value-chain reporting requirements using information directly obtained from value-chain undertakings or estimates, as appropriate `[CSRD-2026-470, Art. 2(4)(b); Art. 19a(3)]`. The transition is not a deferral of E1-8. It is a relief on the explanation of missing value-chain information, and it sits alongside the rule that E1-8 cannot use the partial-scope relief `[ESRS-2026-1563, ESRS 1, para. 91]`.

The practical timeline for a large telecom is therefore:

| Date | What changes | What to do |
|---|---|---|
| FY2024-2025 | Reporting under the earlier scope | Apply the 2023 ESRS and national rules; do not backfill 2026 datapoints |
| FY2026 | Three Article 2 routes: 2023 with Quick Fix; 2026; or 2023 with Quick Fix plus eight listed 2026 reliefs | State the route; do not combine outside Article 2 |
| 19 March 2027 | Member State transposition deadline | Check the national text and any transitional option |
| FY2027 | New scope and mandatory 2026 ESRS | Report E1-6 and E1-8 in the first year; apply the cap to supplier requests |
| 1 July 2027 | Deadline for the Commission's limited assurance standards | Prepare evidence to the four assurance objects now |
| FY2027 onwards | Annual update of significant Scope 3 categories; full inventory at least every three years | Build the annual cycle into the reporting calendar |

A company that reports for FY2025 or FY2026 is not automatically applying the 2026 ESRS. The 2024 and 2025 telecom reports in this corpus that apply the ESRS follow the 2023 set; reports outside the ESRS follow other frameworks. For FY2026, a company within the 2023 ESRS scope chooses one of the three Article 2 routes; the 2026 set is mandatory from FY2027. A report should state which route or version it used; a reader should not assume that a 2025 report uses 2026 datapoints.

## Telecom implementation checklist

1. **Test the scope at both levels.** Apply the EUR 450 million and 1,000-employee test to the individual undertaking and, separately, to the group on a consolidated basis. Check the national transposition before relying on a threshold.
2. **Choose and state the ESRS route.** For FY2026, choose one of the three Article 2 routes; for FY2027, plan for the 2026 set. Do not combine the sets outside those routes; the third route is limited to the eight listed reliefs.
3. **Separate the E1-6 and E1-8 workstreams.** Give the inventory and the targets different owners, then reconcile them. A target that cannot be tied to the inventory is not assured easily.
4. **Fix the inventory boundary.** Decide financial control, equity share or operational control; map leases, tower arrangements and network sharing; document the choice.
5. **Report Scope 2 on both bases.** Reconcile location-based and market-based figures; list the contractual instruments and the residual mix; explain any target basis.
6. **Screen total Scope 3 emissions.** Use the 15 GHG Protocol categories or the EN ISO 14064-1 categories; document the significance criteria, the significant categories, the annual update and the three-year full refresh.
7. **Treat cloud and data centres correctly.** Put purchased cloud and data-centre services in Category 1 as a sub-category; put owned data-centre electricity in Scope 2; put owned equipment in Category 2; avoid double counting.
8. **Segment suppliers before sending requests.** Identify protected undertakings, use the Annex II fields, collect dated self-declarations and do not ask for the full ESRS from a protected supplier.
9. **Estimate the gap and label it.** Use the method hierarchy, record the source and assumptions, and explain why direct data were not available. Do not leave a significant category blank.
10. **Build the assurance file during the year.** Keep the boundary memo, the calculation workbook, the supplier log, the self-declaration register, the target arithmetic and the restatement log together.

## Worked example: reading E1-6 and E1-8 together

The numbers below are illustrative. They show how the two datapoints connect; they are not a benchmark or a company inventory.

| E1-8 line | Illustrative value (tCO2e) | Note |
|---|---:|---|
| Scope 1 | 90,000 | Fleet, backup generation and refrigerant leakage |
| Scope 2, location-based | 310,000 | Grid average for networks and owned data centres |
| Scope 2, market-based | 240,000 | PPAs and certificates; the difference is not a location-based reduction |
| Scope 3 Category 1 | 1,050,000 | Includes 80,000 for purchased cloud and data-centre services |
| Scope 3 Category 2 | 260,000 | Network and data-centre capital goods |
| Scope 3 Category 3 | 55,000 | Fuel- and energy-related activities |
| Scope 3 Category 11 | 180,000 | Devices and customer premises equipment |
| Scope 3 Category 15 | 20,000 | Investments |
| Total Scope 3, significant categories | 1,565,000 | Arithmetic on the rows above; not a target |

An E1-6 target might say: “Reduce absolute Scope 1 and 2 emissions by 50% by 2030 from a 2024 base year, and absolute Scope 3 emissions by 30% by 2030 from the same base year, covering Categories 1, 2, 3, 11 and 15.” The target disclosure would then state the base-year values, the Scope 2 basis, the share of the inventory covered and the method used. The E1-8 table would show the gross inventory for the reporting year. The two tables are consistent only if the boundary and the Scope 2 basis match.

The example also shows why a market-based reduction cannot be used as the whole story. The market-based Scope 2 figure is 70,000 tCO2e lower than the location-based figure, but that difference is an accounting effect of the contractual instruments. The location-based line still reports 310,000 tCO2e. A target that uses the market-based figure must say so, and the inventory still shows both.

## Common errors

- **Using the old E1-6 for emissions.** In the 2026 ESRS, E1-6 is targets and E1-8 is the gross inventory. A crosswalk is needed, not a find-and-replace.
- **Treating a target as the inventory.** A target can cover part of the inventory. E1-8 still reports every significant category, whether or not the target covers it.
- **Omitting Scope 3 because supplier data are missing.** The partial-scope relief excludes E1-8. Estimate the missing part and explain the estimate.
- **Reporting only market-based Scope 2.** E1-8 requires both bases. A market-based number alone hides the location-based exposure.
- **Sending the full ESRS questionnaire to a protected supplier.** The cap is Annex II of the 2026/1560 voluntary standard, not the whole standard. Ask only for what is needed.
- **Assuming the cap applies to every supplier or every request.** It applies to protected undertakings and to CSRD reporting requests. It does not create a general supplier duty or cover due diligence requests.
- **Assuming reasonable assurance is still coming.** The path was removed. The statutory level is limited assurance, with standards due by 1 July 2027.
- **Applying the phase-in to E1-8.** The phase-in list does not defer the gross emissions metrics. The three-year value-chain transition explains data gaps; it does not remove the disclosure.
- **Mixing ESRS versions.** A FY2025 report prepared under the ESRS follows the 2023 set; the 2026 set is available only for FY2026 under Article 2 and mandatory from FY2027. The 2026 standards are not retroactive.

## Related documents

- [Target setting with the SBTi](16-target-setting-sbti.md) for the target method and the SBTi criteria.
- [Transition plan components](18-transition-plan-components.md) for the levers that deliver an E1-6 target.
- [Measurement workflow](19-measurement-workflow.md) for the annual inventory cycle and controls.
- [Supplier engagement](15-supplier-engagement.md) for request design and supplier segmentation.
- [Data centres and AI demand](24-data-centres-ai-demand.md) for the cloud and data-centre boundary.
- [Category 1: purchased goods and services](05-cat1-purchased-goods-services.md) and [Category 15: investments](11-cat15-investments.md) for the category methods.
- [Scopes, boundaries and consolidation](01-scopes-boundaries-consolidation.md) for financial control, leases and network sharing.


---

<!-- source: corpus/23-esrs-e1-1-transition-plan.md; id: S3-TEL-23 -->

---
id: S3-TEL-23
title: "ESRS E1-1: the climate transition plan disclosure"
level: applied
scope3_categories: [1, 2, 3, 11, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company, data centre operator, equipment vendor]
methods: []
key_sources: [ESRS-2026-1563, TPT, IFRS-S2, SBTI-CNZS-V2, CSRD-2026-470]
last_reviewed: 2026-12-04
status: v0.6
part: regulation
order: 2
summary: "ESRS E1-1 is the transition plan datapoint in the 2026 European Sustainability Reporting Standards. It asks for the plan's assumptions, levers, investment, governance, locked-in emissions and progress; if no qualifying plan is in place, it requires a statement of that fact and whether and when a plan is expected. It is a disclosure requirement, not a prescription of one plan format."
questions: ["Does ESRS E1-1 require every reporting company to have a transition plan?", "Which elements must an E1-1 disclosure contain?", "How does E1-1 connect to the E1-6 targets and the E1-8 inventory?", "What should a telecom disclose about capital expenditure in fossil-fuel activities?", "How do the TPT framework and IFRS S2 relate to E1-1?"]
---

# ESRS E1-1: the climate transition plan disclosure

## A disclosure datapoint, not a plan template

ESRS E1-1 is the climate transition plan datapoint in the European Sustainability Reporting Standards (ESRS) revised by Commission Delegated Regulation (EU) 2026/1563. It sits in the climate change standard, E1, alongside the climate targets in E1-6 and the gross emissions inventory in E1-8. It applies to an undertaking that is within the scope of the Corporate Sustainability Reporting Directive (CSRD), as amended by Directive (EU) 2026/470, and that reports under the 2026 ESRS `[CSRD-2026-470, Art. 19a]` `[ESRS-2026-1563, ESRS E1-1, paras. 11-13]`.

E1-1 does not impose a single transition plan methodology. It requires a disclosure about the plan the undertaking uses or, if it has none with the key features in paragraph 12(a), a statement of that fact and whether and when it expects to adopt one. The distinction matters: the ESRS tells a reporter what to make visible, while frameworks such as the Transition Plan Taskforce (TPT) Disclosure Framework and IFRS S2 describe how a credible plan can be organised and governed `[TPT, pp. 15-16, 21]` `[IFRS-S2, para. 14(a)(iv), p. 11]`.

A plan that exists only in a sustainability report is weak evidence. E1-1 asks how the plan is connected to strategy, capital allocation and decision-making. A plan that exists only in a capital allocation model is also incomplete: it still needs the assumptions, dependencies and emissions consequences that a reader can test.

## What the disclosure must contain

The 2026 E1-1 requirements can be read as a set of questions. The table groups them for a telecom reader; it is a reading aid, not a substitute for the legal text.

| Question | What E1-1 expects | Telecom evidence |
|---|---|---|
| Is there a plan? | Whether the undertaking has a transition plan; if it does not, that fact and whether and when it expects to adopt one | Board decision, plan owner, adoption timetable |
| Is the plan ambitious enough? | Whether the plan and its targets are compatible with limiting global warming to 1.5°C; if not, why | Target method, scenario, sector pathway, residual emissions |
| What will change? | Decarbonisation levers and key actions, including their expected contribution and timing | Network efficiency, renewable electricity, fleet electrification, circular equipment, supplier engagement |
| Who pays? | Investment and funding needed to deliver the plan, including capital expenditure and operating expenditure | Capex plan, power purchase agreements, lease vs build, grant or subsidy assumptions |
| What is locked in? | Significant locked-in greenhouse gas emissions from key assets and products | Legacy diesel generation, long-lived buildings, sold devices, network architectures |
| What fossil-fuel capex is reported? | CapEx invested during the reporting period in coal, oil and gas economic activities, if any | The reported amount, defined by the NACE (Nomenclature of Economic Activities) codes in footnote 23; not a generic exposure test |
| What is assumed? | Key assumptions and dependencies, including external assumptions | Grid decarbonisation, supplier delivery, technology cost, regulation, customer demand |
| Who decides? | Whether the plan was approved by the governing bodies and how it is governed | Board approval, committee oversight, executive incentives, audit trail |
| Is it integrated? | How the plan is embedded in and aligned with overall strategy and financial planning | Strategy, budget, capex committee, risk register, remuneration |
| Is it working? | Progress made in implementing the plan, and how progress is measured | Milestones, leading indicators, capex spent, emissions reduced, corrective action |

The list is demanding because it connects four things that are often reported separately: the emissions baseline, the target, the delivery actions and the money. A telecom can have a credible target and a credible capex plan and still fail E1-1 if the three use different boundaries or different years.

## No plan is a disclosure, not a pass

E1-1 recognises that an undertaking may not yet have a transition plan. If it does not have a plan with the key features listed in paragraph 12(a), it must disclose that fact and indicate whether, and if so when, it expects to adopt one `[ESRS-2026-1563, ESRS E1-1, para. 13]`. This is not a loophole: it makes the absence visible. It is also not a requirement to set a date when the undertaking does not expect to adopt a plan; the disclosure then says so.

The disclosure is also not a substitute for the climate targets. E1-6 requires the targets, including their boundary, base year and method; E1-1 describes the route to them `[ESRS-2026-1563, ESRS E1-6, paras. 23-24]`. A company that publishes a target without a plan can still comply with E1-1 by making the paragraph 13 statement; the plan itself is not mandatory. A company that publishes a plan without a target has an E1-1 narrative that cannot be tied to a measurable endpoint.

For a group, the plan boundary should be explicit. If the plan covers the consolidated group but the target covers only some entities, or if the plan covers Scopes 1 and 2 but the largest exposure is Category 1, the reader needs to see the difference. The ESRS target disclosures require coverage information where the target boundary differs from the inventory `[ESRS-2026-1563, ESRS E1-6, para. 24(b)]`, and AR 16 requires the target boundary to be consistent with E1-8 `[ESRS-2026-1563, ESRS E1-6, AR 16]`. An E1-1 plan that uses a different perimeter needs an explicit bridge.

## How E1-1 relates to TPT and IFRS S2

The TPT framework is organised around three guiding principles and five elements. The principles are ambition, action and accountability. The five elements cover foundations, implementation strategy, engagement, metrics and targets, and governance `[TPT, pp. 15-16, 21]`. E1-1 overlaps with all five, but it is not a verbatim copy of the TPT template. A telecom can use the TPT structure to assemble the evidence and then map the relevant parts into E1-1.

IFRS S2 requires disclosure of any climate-related transition plan the entity has, including key assumptions used and the dependencies on which the plan relies, as part of climate-related strategy `[IFRS-S2, para. 14(a)(iv), p. 11]`. The datapoint is conditional on a plan existing; it does not add the E1-1 absence statement. The adjacent strategy disclosures cover current and anticipated changes to the business model and how the entity plans to achieve its targets `[IFRS-S2, para. 14(a)(i), (v), p. 11]`. The wording is shorter than E1-1, but the logic is similar: the plan is part of the strategy, not a separate sustainability annex.

| Framework | Main object | What it adds to an E1-1 answer |
|---|---|---|
| ESRS E1-1 | Regulatory disclosure | Specific datapoints, boundary and assurance expectations |
| TPT Disclosure Framework | Plan structure | Ambition, action and accountability; five elements and 19 sub-elements |
| IFRS S2 | Investor-facing climate disclosure | Strategy, transition plan, targets and actions in one narrative |
| SBTi Corporate Net-Zero Standard | Target validation | Target boundary, coverage and pathway criteria |

The SBTi standard is relevant to the ambition test, not to the E1-1 format. Under the SBTi Corporate Net-Zero Standard V2, a company must cover every Scope 3 category that represents at least 5% of its Categories 1-14 inventory, and it must disclose and justify any optional exclusion of a category `[SBTI-CNZS-V2, §3.4, p. 10]`. An E1-1 plan that claims to be SBTi-aligned should therefore show the same category coverage as the validated target. A plan that covers only the categories with the largest reductions, while omitting a material category, is not aligned with the target it claims to implement.

## How E1-1 relates to E1-6 and E1-8

The three datapoints form a chain:

1. **E1-8** reports the gross Scope 1, Scope 2 and Scope 3 inventory for the reporting year, including the significant Scope 3 categories and the methodology `[ESRS-2026-1563, ESRS E1-8, paras. 29-31]`.
2. **E1-6** reports the climate targets, including absolute gross targets, the base year, the Scope 2 basis, the coverage and the method `[ESRS-2026-1563, ESRS E1-6, paras. 23-24]`.
3. **E1-1** reports the plan that connects the inventory to the target: levers, investment, governance, assumptions, locked-in emissions and progress.

A reconciliation table is the simplest way to make the chain visible. Each row should show the inventory line, the target coverage, the planned reduction, the main lever, the investment and the milestone. If a category is material in E1-8 but outside the target, the table should say so. If a target uses market-based Scope 2, the table should show both Scope 2 bases and explain which one the target uses.

The accounting boundary is a common failure point. E1-8 defaults to financial control under the GHG Protocol Corporate Standard; an undertaking may instead use the equity-share or operational-control approach as defined in that standard `[ESRS-2026-1563, ESRS E1-8, AR 19]`. A transition plan that uses operational control, or that includes a joint venture outside the inventory boundary, will not reconcile without an explicit bridge. Tower leases, network-sharing agreements and data-centre contracts are the usual places where the bridge is missing.

## A telecom checklist

1. **State whether a plan exists.** If it does, name the plan, its owner, its approval date and its boundary. If it does not, state when one will be adopted.
2. **State the ambition test.** Say whether the plan and its targets are compatible with 1.5°C. If they are not, explain the gap and the conditions under which the plan would become compatible.
3. **Map the levers to the inventory.** For each material category, name the lever, the expected reduction, the timing and the evidence. Do not aggregate a portfolio of actions into a single percentage without a bridge.
4. **Put money against the levers.** Show the capex and opex needed, the funding source and the assumptions. Distinguish committed spend from planned spend.
5. **Disclose fossil-fuel capex.** Report the CapEx amounts invested during the reporting period in coal, oil and gas economic activities, if the undertaking has them. The scope is defined by the NACE codes in footnote 23 to E1-1, not by a generic exposure test. Do not bury it in a generic “other” line.
6. **Quantify or qualify locked-in emissions.** Identify the assets and products that could keep emitting beyond the target year, and explain how the plan addresses them.
7. **Name the dependencies.** Grid decarbonisation, supplier delivery, technology cost, regulation and customer demand are assumptions, not certainties. State what happens if they fail.
8. **Show governance.** State whether the governing bodies approved the plan and how progress is reviewed, challenged and corrected.
9. **Integrate with financial planning.** Show where the plan appears in the budget, the capex committee, the risk register and remuneration.
10. **Report progress.** Use milestones and leading indicators, not only annual emissions. Explain any deviation and the corrective action.

## Worked example: a complete E1-8 / E1-6 / E1-1 reconciliation (illustrative)

The numbers below are invented to show the arithmetic and the boundary checks. They are not a benchmark, a company plan or a forecast. The example uses a 2024 base year, a 2025 current inventory and one 2030 near-term target; a real plan would repeat the bridge for each interim and long-term target year.

E1-8 supplies the gross inventory lines `[ESRS-2026-1563, ESRS E1-8, paras. 29-31]`. E1-6 supplies the target and its coverage `[ESRS-2026-1563, ESRS E1-6, paras. 23-24; AR 16]`. E1-1 supplies the levers, capex and milestones `[ESRS-2026-1563, ESRS E1-1, para. 12(a)]`; the table follows the TPT implementation-strategy logic of actions, investment and milestones `[TPT, pp. 15-16, 21]`.

The inventory reports market-based and location-based Scope 2. The target and the total use market-based Scope 2; the location-based line is a memo and is not added to the total or used in the gap. The E1-6 target is an absolute reduction of 50% for Scope 1+2 combined and 30% for the covered Scope 3 categories (1, 2, 3, 11 and 15), against 2024. The row-level 2030 targets allocate those percentages pro rata to each line for reconciliation; they are not separate E1-6 targets. The target boundary covers 94.0% of the E1-8 inventory (1,895,000 / 2,015,000) and 92.9% of Scope 3 (1,565,000 / 1,685,000). The remaining 120,000 tCO2e of Scope 3 is reported in E1-8 but lies outside the target.

| E1-8 line | 2024 base (tCO2e) | 2025 current (tCO2e) | 2030 E1-6 target (tCO2e) | E1-1 lever | Planned reduction vs 2024 (tCO2e) | Capex 2025-2030 (EUR million) | Milestone | Residual gap (tCO2e) |
|---|---:|---:|---:|---|---:|---:|---|---:|
| Scope 1 | 90,000 | 84,000 | 45,000 | Fleet electrification; refrigerant and heating replacement | 15,000 | 45 | 2027: 40% electric fleet; 2030: 70% | 30,000 |
| Scope 2, market-based | 240,000 | 220,000 | 120,000 | Network efficiency; renewable power purchase agreements (PPAs) | 140,000 | 260 | 2026: 60% renewable; 2028: 80%; 2030: 90% | −20,000 |
| Scope 2, location-based (memo) | 310,000 | 285,000 | n/a | Reported under E1-8; not the target basis | n/a | n/a | Both bases reported annually | n/a |
| Scope 1+2, market-based (subtotal) | 330,000 | 304,000 | 165,000 | Combined portfolio | 155,000 | 305 | 2030 target gate | 10,000 |
| Scope 3 Category 1 | 1,050,000 | 1,030,000 | 735,000 | Supplier engagement; circular equipment | 180,000 | 30 | 2027: suppliers covering 70% of spend; 2030: 100% | 135,000 |
| Scope 3 Category 2 | 260,000 | 255,000 | 182,000 | Circular equipment; supplier engagement | 40,000 | 20 | 2027: refurbished equipment 20%; 2030: 35% | 38,000 |
| Scope 3 Category 3 | 55,000 | 52,000 | 38,500 | Follows the Scope 2 energy levers | 8,000 | 0 | 2028 factor review | 8,500 |
| Scope 3 Category 11 | 180,000 | 175,000 | 126,000 | Device efficiency; lifetime extension and take-back | 45,000 | 25 | 2027: repair score; 2030: 30% devices recovered | 9,000 |
| Scope 3 Category 15 | 20,000 | 19,500 | 14,000 | Investee engagement | 5,000 | 5 | 2027: targets for material investees | 1,000 |
| Scope 3 covered (subtotal) | 1,565,000 | 1,531,500 | 1,095,500 | Combined portfolio | 278,000 | 80 | 2030 target gate | 191,500 |
| Target boundary total | 1,895,000 | 1,835,500 | 1,260,500 | Combined portfolio | 433,000 | 385 | 2028 reforecast; 2030 target gate | 201,500 |
| Other Scope 3 outside target | 120,000 | 120,000 | n/a | No lever in this plan | 0 | 0 | E1-8 only | n/a |
| Total E1-8 inventory (memo) | 2,015,000 | 1,955,500 | n/a | — | 433,000 | 385 | Annual inventory | n/a |

The arithmetic is:

- Projected 2030 target-boundary emissions are 1,895,000 − 433,000 = 1,462,000 tCO2e.
- The 2030 target is 165,000 + 1,095,500 = 1,260,500 tCO2e.
- The residual gap is 1,462,000 − 1,260,500 = 201,500 tCO2e. That is 10.6% of the 2024 target-boundary base and 16.0% above the target.

The planned levers cover 433,000 of the 634,500 tCO2e required, or 68.2%. Scope 1+2 accounts for 10,000 tCO2e of the gap and covered Scope 3 for 191,500 tCO2e. Category 1 alone accounts for 135,000 tCO2e, or 67.0% of the total gap. The Scope 2 market-based line over-delivers by 20,000 tCO2e against its allocated target, but that does not close the 30,000 tCO2e Scope 1 shortfall; the combined Scope 1+2 gap is 10,000 tCO2e. The offset is available only because E1-6 sets a combined Scope 1+2 target. It is not a credit against Scope 3, and the negative row gap should not be read as a transferable surplus.

The 385 million capex is about EUR 889 per tonne of planned reduction (385,000,000 / 433,000), undiscounted. That average is not a marginal cost and should not be used to rank levers. More importantly, the 201,500 tCO2e gap has no lever or capex line in the table. The plan therefore does not yet reconcile to the 2030 target: E1-1 should disclose the shortfall, name the additional levers and funding required, and state when the plan will be updated. The 2028 reforecast is the milestone that should trigger that update if the gap remains.

The boundary checks are as important as the arithmetic. The 120,000 tCO2e outside the target is not part of the gap; it is inventory that E1-8 must still report. The 70,000 tCO2e difference between location-based and market-based Scope 2 in 2024 is an accounting difference, not a reduction, and it is not added to the market-based total. The target uses 100% of Scope 1+2 and 92.9% of Scope 3; E1-6 would disclose the coverage percentages and the target's market-based Scope 2 basis `[ESRS-2026-1563, ESRS E1-6, para. 24(b); AR 12]`.

This table reconciles one 2030 target on one perimeter. The next example builds the locked-in and long-term bridge; the location-based trajectory still needs its own. A complete E1-1 answer says which of those bridges exist and which do not.

## Worked example: locked-in emissions against a 2040 net-zero target (illustrative)

The numbers below continue the invented company in the previous example and are equally illustrative: the same 2024 base of 1,895,000 tCO2e on the target boundary, and the same 120,000 tCO2e of Scope 3 outside it. The company adds a 2040 net-zero target: a 95% gross reduction against 2024 on the same boundary, with the remaining 5% neutralised by removals and disclosed separately. E1-1 asks for the plan's significant locked-in emissions from key assets and products `[ESRS-2026-1563, ESRS E1-1, paras. 11-13]`; E1-6 supplies the long-term target, its boundary and its coverage `[ESRS-2026-1563, ESRS E1-6, paras. 23-24]`.

The example states the definition of locked-in emissions it uses. Locked-in emissions are the 2040 gross emissions implied by the 2025 asset base, contracts and product portfolio, including the measures already committed in the 2030 plan but excluding any decision not yet taken. A company that instead reports cumulative emissions over the remaining life of its assets will produce a much larger number; the two are not comparable, and the definition belongs next to the figure. The 970,000 tCO2e below is not the 1,462,000 tCO2e projected for 2030 in the previous table: it is ten years later, after committed measures and asset retirement have worked through.

| E1-8 line | 2040 locked-in before additional levers (tCO2e) | Additional 2031-2040 lever | Further reduction (tCO2e) | Projected 2040 (tCO2e) | 2040 target, allocated pro rata (tCO2e) | Residual gap (tCO2e) |
|---|---:|---|---:|---:|---:|---:|
| Scope 1 | 60,000 | Fleet completion; low-global-warming-potential refrigerants; generator replacement | 55,000 | 5,000 | 4,500 | 500 |
| Scope 2, market-based | 60,000 | Fully renewable supply; heat electrification | 55,000 | 5,000 | 12,000 | −7,000 |
| Scope 1+2, market-based (subtotal) | 120,000 | Combined portfolio | 110,000 | 10,000 | 16,500 | −6,500 |
| Scope 3 Category 1 | 600,000 | Supplier net-zero requirements; design and circularity | 450,000 | 150,000 | 52,500 | 97,500 |
| Scope 3 Category 2 | 120,000 | Longer asset lives; refurbished network equipment | 105,000 | 15,000 | 13,000 | 2,000 |
| Scope 3 Category 3 | 30,000 | Follows the Scope 2 and fuel levers | 25,000 | 5,000 | 2,750 | 2,250 |
| Scope 3 Category 11 | 90,000 | Device efficiency standards; take-back and repair | 75,000 | 15,000 | 9,000 | 6,000 |
| Scope 3 Category 15 | 10,000 | Investee transition plans | 8,000 | 2,000 | 1,000 | 1,000 |
| Scope 3 covered (subtotal) | 850,000 | Combined portfolio | 663,000 | 187,000 | 78,250 | 108,750 |
| Target boundary total | 970,000 | Combined portfolio | 773,000 | 197,000 | 94,750 | 102,250 |
| Other Scope 3 outside target (memo) | 120,000 | Held flat; no lever in this plan | 0 | 120,000 | n/a | n/a |
| Total E1-8 inventory (memo) | 1,090,000 | — | 773,000 | 317,000 | n/a | n/a |

The 2040 target is a single target on the target boundary. The row-level figures allocate its 5% residual pro rata to each line for reconciliation; they are not separate E1-6 targets, and no negative row gap is transferable outside the boundary that the target combines.

The arithmetic is:

- The 2040 gross ceiling is 1,895,000 × 5% = 94,750 tCO2e.
- Locked-in emissions of 970,000 tCO2e fall to 197,000 tCO2e after 773,000 tCO2e of further levers, a 79.7% cut of the locked-in base.
- That is an 89.6% gross reduction against 2024, not 95%. The gap against the target is 197,000 − 94,750 = 102,250 tCO2e.
- Allocated pro rata, the ceiling is 5% of each line's 2024 base. Category 1 contributes 97,500 tCO2e, or 95.4% of the gap. Scope 1+2 over-delivers by 6,500 tCO2e; because the 2040 target is set on the combined boundary, that offsets part of the Scope 3 shortfall. With separate scope sub-targets, the Scope 3 gap would be 108,750 tCO2e and the offset would not be available.

Neutralisation is a separate ledger. The 5% residual at the ceiling is 94,750 tCO2e; the plan has 25,000 tCO2e of contracted removals by 2040, leaving 69,750 tCO2e of residual emissions without a removal contract. Removals do not close the gross gap: E1-6 progress is measured on gross emissions, and removals, credits and avoided emissions are not counted as reductions `[ESRS-2026-1563, ESRS E1-6, AR 12]`; E1-8 does not net removals against the inventory `[ESRS-2026-1563, ESRS E1-8, AR 20]`. Buying removals for all 197,000 tCO2e of projected 2040 emissions would not make the gross target: the company would still have to abate 102,250 tCO2e to reach the 95% reduction. The net-zero claim therefore rests on two numbers that must both be shown, a gross pathway and a neutralisation balance.

| What remains uncovered in 2040 | tCO2e | Why | Where it is disclosed |
|---|---:|---|---|
| Locked-in emissions above the 2040 ceiling | 102,250 | No 2031-2040 lever in the plan reaches them; Category 1 is 97,500 tCO2e of the total | E1-1 shortfall, additional levers and funding; E1-6 target progress on gross emissions |
| Residual emissions without a removal contract | 69,750 | 94,750 tCO2e residual at the ceiling against 25,000 tCO2e of contracted removals | Separate removals disclosure; not a gross reduction |
| Scope 3 outside the target boundary | 120,000 | The target covers 94.0% of the E1-8 inventory, and the net-zero target uses the same boundary | E1-8 inventory; E1-6 coverage disclosure `[ESRS-2026-1563, ESRS E1-6, para. 24(b)]` |
| Gross emissions not matched by the 2040 target | 222,250 | 102,250 + 120,000 | — |

The 69,750 tCO2e is not added to the 222,250 tCO2e. It sits inside the gross ceiling and is a neutralisation gap, not a gross one. The 120,000 tCO2e outside the boundary is not reachable by either target, and a net-zero claim that covers 94.0% of the inventory is not the same claim as one that covers all of it.

The example also shows why locked-in emissions belong in E1-1 and not only in the inventory. The same 2024 base produces two different answers depending on the question: 1,462,000 tCO2e projected for 2030 against a near-term target, and 970,000 tCO2e locked in for 2040 against a net-zero target, of which 197,000 tCO2e survives the plan's additional levers. Neither figure is a forecast; both are bridges a reader can test. A complete answer would add the annual path between 2030 and 2040, the growth and retirement assumptions behind the locked-in figure, the removal contracts and the boundary of the long-term target.

## Common errors

- **Treating E1-1 as optional because the plan is voluntary.** The plan may be voluntary; the disclosure is not, for an undertaking in scope.
- **Answering with a narrative and no numbers.** The disclosure needs levers, investment, assumptions and progress, not only ambition.
- **Claiming 1.5°C alignment without a method.** The statement must be supported by the target method and the scenario used.
- **Omitting fossil-fuel capex.** Capital expenditure invested in the period in coal, oil and gas economic activities is a specific datapoint where it exists, not a reputational footnote. The NACE scope in footnote 23 governs the answer.
- **Ignoring locked-in emissions.** Long-lived assets and sold products can keep emissions going after the target year.
- **Using a different boundary from E1-6 or E1-8.** A plan that cannot be reconciled with the inventory and the target is not auditable.
- **Presenting a plan without governance.** Approval, oversight and incentives are part of the accountability test.
- **Reporting progress only as a percentage.** Show the baseline, the absolute reduction and the milestones behind it.
- **Assuming the plan is static.** A plan is a living document; E1-1 should say when it is reviewed and how it is updated.

## Source check

This document was checked against Commission Delegated Regulation (EU) 2026/1563, ESRS E1-1 paragraphs 11-13 and Application Requirements (AR) 1-5; ESRS E1-6 paragraphs 23-24 and AR 16; ESRS E1-8 paragraphs 29-31 and AR 19; and IFRS S2 paragraph 14(a)(i)-(v). Two distinctions drive the wording. First, paragraph 12(b) is a separate datapoint on CapEx invested during the reporting period in coal, oil and gas economic activities, defined by footnote 23's NACE codes; it is not the forward-looking investment and funding disclosure in paragraph 12(a) and AR 2(c). Second, IFRS S2 14(a)(iv) requires disclosure of any plan the entity has, not a statement that it has none. The absence statement and its timing are an ESRS E1-1 requirement, not an IFRS S2 one.

## Related documents

- [CSRD/ESRS (2026)](22-csrd-esrs-2026.md) for the scope, E1-6 targets, E1-8 inventory, value-chain cap and assurance.
- [Transition plan frameworks](17-transition-plan-frameworks.md) for the TPT principles, elements and IFRS S2.
- [Transition plan components](18-transition-plan-components.md) for levers, governance and delivery.
- [Target setting with the SBTi](16-target-setting-sbti.md) for target boundaries and Scope 3 coverage.
- [Measurement workflow](19-measurement-workflow.md) for the annual inventory and evidence trail.
- [Data centres and AI demand](24-data-centres-ai-demand.md) for the cloud, colocation and owned-facility boundary.


---

<!-- source: corpus/24-data-centres-ai-demand.md; id: S3-TEL-24 -->

---
id: S3-TEL-24
title: "Data centres and AI demand: Scope 3 accounting"
level: applied
scope3_categories: [1, 2, 3, 11]
telecom_segments: [mobile network operator, fixed network operator, data centre operator, equipment vendor]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, GHGP-ICT, ITU-SUP57, IEA-ENERGY-AI, IEA-KEY-AI-2026, EU-DC-2024, ISO-IEC-30134-2, ESRS-2026-1563]
last_reviewed: 2026-12-04
status: v0.6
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

If PUE falls from 1.4 to 1.3 at the same IT energy, total energy falls from 14,000 to 13,000 MWh, saving 300 tCO2e at the same grid factor. If the servers and accelerators last five years instead of four, their annual embodied charge falls from 62.5 to 50 tCO2e. Neither change affects the other; report both. `[ISO-IEC-30134-2, §3.1.2]`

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


---

<!-- source: corpus/reference/glossary.md; id: S3-TEL-REF-01 -->

---
id: S3-TEL-REF-01
title: "Glossary of terms and acronyms"
level: reference
scope3_categories: []
telecom_segments: [all]
methods: []
key_sources: [GHGP-CORP, GHGP-S3, GHGP-S2, SBTI-CNZS, TPT]
last_reviewed: 2026-12-03
status: v0.6
part: reference
order: 1
summary: "Defines the acronyms and technical terms used across the corpus, with links to the source standards."
questions: ["What does a term mean?", "Which acronyms are used in the corpus?", "Where does a definition come from?"]
---

# Glossary

Definitions are written for telecom practitioners. Where a standard defines a term, the definition follows that standard and the source key is given.

## A-C

**Activity data.** A quantity that describes an emitting activity, such as litres of diesel, kilowatt-hours of electricity, tonnes of equipment purchased or passenger-kilometres flown. Emissions are calculated by multiplying activity data by an emission factor. `[GHGP-S3, §5.5]`

**Attribution factor.** In financed-emissions accounting, the share of a borrower's or investee's emissions assigned to the financier, usually the ratio of the amount invested to the enterprise value or total project cost. `[PCAF, Part A, ch. 5]`

**Avoided emissions.** Emission reductions that occur outside a product's life cycle or value chain as a consequence of using it, compared with a baseline. They are reported separately from Scope 1, 2 and 3 and are not deducted from the inventory. `[GHGP-PRODUCT, §11.2-11.3.2]` `[ITU-L1480, §3.2]`

**Base year.** The reference year against which targets and progress are measured. Under the SBTi Corporate Net-Zero Standard, the base year must not be earlier than 2015. `[SBTI-CNZS, C16, p. 21]`

**Capital goods.** Final goods with a useful life of more than one year that are used by the reporting company to produce or provide goods and services. In telecom: radio sites, fibre, data-centre equipment, vehicles, buildings. `[GHGP-S3, §5.5]`

**CO2e (carbon dioxide equivalent).** A common unit that converts the global warming potential of each greenhouse gas to the equivalent amount of carbon dioxide. The conversion depends on the IPCC Assessment Report used (AR5 or AR6).

**Consolidation approach.** The rule that determines which entities' emissions enter a corporate inventory: operational control, financial control or equity share. `[GHGP-CORP, ch. 3-4]`

**Contractual instrument.** For Scope 2 market-based accounting, a contract or certificate that conveys the emission-rate attribute of a specific quantity of electricity, such as a power purchase agreement (PPA), a renewable energy certificate (REC) or a guarantee of origin (GO). `[GHGP-S2, §7.5]`

**Customer premises equipment (CPE).** Equipment located at a customer's site and used to receive or terminate a telecom service, such as a router, set-top box, optical network terminal or small cell.

**Data quality indicator (DQI).** One of five dimensions used to judge data: technological representativeness, temporal representativeness, geographical representativeness, completeness and reliability. `[GHGP-S3, §7.3]`

## D-H

**Direct use-phase emissions.** Emissions from the use of sold products that occur directly while the product is used, for example fuel burned by a vehicle or electricity consumed by a device. `[GHGP-S3, §5.5]`

**Downstream emissions.** Scope 3 emissions that occur after the reporting company's goods or services leave its control, for example distribution to customers, use of sold products and end-of-life treatment.

**Emission factor (EF).** A coefficient that converts activity data into emissions, expressed for example in kilograms of CO2e per kilowatt-hour, per litre or per kilogram of material.

**Enablement (enabling effect).** The reduction in emissions in another sector or system caused by using an information and communication technology (ICT) solution, assessed against a baseline. `[ITU-L1480, §3.2]`

**Equity share.** A consolidation approach in which a company accounts for emissions from entities in proportion to its ownership share. `[GHGP-CORP, ch. 3-4]`

**Financed emissions.** Emissions associated with loans and investments, reported in Scope 3 Category 15. `[PCAF, Part A, ch. 5]`

**Global warming potential (GWP).** A factor that expresses the warming effect of a greenhouse gas relative to carbon dioxide over a chosen horizon, usually 100 years.

**Greenhouse gas (GHG).** A gas that traps heat in the atmosphere. The Kyoto Protocol basket covered by the GHG Protocol comprises carbon dioxide (CO2), methane (CH4), nitrous oxide (N2O), hydrofluorocarbons (HFCs), perfluorocarbons (PFCs), sulphur hexafluoride (SF6) and nitrogen trifluoride (NF3). `[GHGP-CORP, ch. 1]`

## I-O

**Location-based method.** A Scope 2 accounting method that uses the average emission intensity of the grid where electricity is consumed. `[GHGP-S2, §7.4]`

**Market-based method.** A Scope 2 accounting method that uses the emission attributes of contractual instruments chosen by the reporting company, or residual-mix factors where no instrument exists. `[GHGP-S2, §7.4]`

**Minimum boundary.** The emissions a company must include for a given Scope 3 category, as defined in the Scope 3 Standard. Companies may include more, but not less, and must document exclusions. `[GHGP-S3, §5.5]`

**Mobile network operator (MNO).** A company that owns or controls radio spectrum and operates a mobile network. An MVNO (mobile virtual network operator) resells access without owning the radio network.

**Operational control.** A consolidation approach in which a company accounts for 100% of emissions from operations over which it has full authority to introduce and implement operating policies. `[GHGP-CORP, ch. 3-4]`

**Primary data.** Data from a specific supplier or activity in the reporting company's value chain, such as a product carbon footprint or metered fuel use. `[GHGP-S3, §7.3]`

## P-S

**Product carbon footprint (PCF).** The life-cycle greenhouse gas emissions of a product, usually cradle-to-gate or cradle-to-grave, expressed per functional unit. `[GHGP-PRODUCT, ch. 2]`

**Radio access network (RAN).** The part of a mobile network that connects user devices to the core network: radio units, baseband units, antennas and site infrastructure. The RAN typically accounts for about 80% of network energy use. `[ERICSSON-RAN, "Breaking the energy curve in RAN"]`

**Scope 1.** Direct greenhouse gas emissions from sources owned or controlled by the reporting company. `[GHGP-CORP, ch. 4]`

**Scope 2.** Indirect emissions from the generation of purchased electricity, heat, steam or cooling consumed by the reporting company. `[GHGP-S2, §7.4]`

**Scope 3.** All other indirect emissions that occur in the value chain of the reporting company, divided into 15 categories. `[GHGP-S3, §5.5]`

**Secondary data.** Data not specific to the reporting company's value chain, such as industry averages, spend-based factors or literature values. `[GHGP-S3, §7.3]`

**Spend-based method.** A Category 1 or 2 calculation method that multiplies expenditure by an emission factor per unit of currency, typically derived from environmentally extended input-output (EEIO) models. `[GHGP-S3-GUIDE, "Spend-based method"]`

**Supplier-specific method.** A calculation method that uses data provided by the supplier of a good or service, such as a verified product carbon footprint or supplier-level emissions allocated to the purchased quantity. `[GHGP-S3-GUIDE, "Supplier-specific method"]`

## T-Z

**Tower company (TowerCo).** An independent company that owns or operates passive site infrastructure — towers, masts, shelters, power — and leases capacity to operators.

**Transition plan.** An entity's time-bound plan for how it will adapt its strategy, operations and value chain to a low-carbon economy, including targets, actions, investment and governance. `[TPT, pp. 15-16, 21]`

**Transmission and distribution (T&D) losses.** Electricity lost between generation and consumption. They are reported in Scope 3 Category 3, not in Scope 2. `[GHGP-S2, ch. 6]`

**Upstream emissions.** Scope 3 emissions that occur before the reporting company's own operations, for example extraction and production of purchased goods, inbound logistics and business travel.

**Well-to-tank (WTT).** The emissions from extracting, processing and transporting a fuel up to the point of combustion, also called upstream or supply-chain emissions of fuel.

**Wholesale/retail split.** In telecom, the distinction between network services sold to other operators (wholesale) and services sold to end customers (retail); it matters for allocating emissions between Category 11 and Category 13.


---

<!-- source: corpus/reference/verification.md; id: S3-TEL-REF-03 -->

---
id: S3-TEL-REF-03
title: "Verification register: figures, locators and residual estimates"
level: reference
scope3_categories: []
telecom_segments: [all]
methods: []
key_sources: []
last_reviewed: 2026-12-05
status: v0.6
part: reference
order: 3
summary: "Records the verification status of figures, locators, corrections and residual estimates."
questions: ["Which figures are verified?", "What remains estimated?", "What corrections have been applied?"]
---

# Verification register

This register records the check of the quantitative claims in the methodological documents against a primary source. The eleven [company data cards](company-data-cards.md) have their own source table and comparability notes. The register has four parts:

1. the method and the status codes;
2. the corrections applied to the corpus;
3. the verified figures, with the locator used in the text;
4. the numbers that remain estimated, modelled or illustrative, and why.

The register is a working audit trail, not a third-party assurance opinion. A figure marked verified is consistent with the cited source at the stated locator; it is not a statement that the source itself is correct.

## 1. Method and status codes

Each number was traced to the publisher's document, not to a search snippet. Where the publisher provides printed page numbers, the locator uses them. Where pagination is unstable or absent, the locator uses a section, table, box or criterion number. For the GHG Protocol Scope 3 Standard, printed pages run two behind the PDF page (PDF page 33 is printed page 31); the text therefore uses section and table locators for that source.

| Code | Meaning |
|---|---|
| V | Verified against the primary document at the stated locator |
| D | Derived by arithmetic from verified values; the derivation is shown |
| M | The source's own model or sector estimate, not a measurement |
| I | Illustrative input invented to show arithmetic; not a benchmark |
| R | A rule, threshold or definition, not an estimate of emissions |
| X | Removed or corrected because the source did not support the claim |

The corpus review date is 2026-12-05. Sources published after that date are outside the scope of this check.

## 2. Corrections applied

| Item | Original text | Correction | Source and locator |
|---|---|---|---|
| GSMA materiality | "The 2024 report found over 90% of Scope 3 in five categories, adding Category 15 to the four above." | Replaced with the 2026 finding: six categories (1, 2, 3, 8, 11, 15) account for about 92% of Scope 3; about 60% of operators disclose at least ten categories. | GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33 |
| GSMA operational share | 27% operational / 73% value chain, cited to the whole report | Locator added: p. 14. The executive summary gives the same split as "around a quarter" and "three-quarters". | GSMA-MNZ-2026, "Emissions from mobile operators", p. 14; Executive summary, p. 3 |
| GSMA network share | "For most operators, networks account for more than three-quarters of electricity use." | Corrected to: networks are the majority; on average, around three-quarters of operators' electricity use is consumed in fixed and mobile access networks. | GSMA-MNZ-2026, "Emissions from mobile operators", p. 22 |
| ITU Sup57 priorities | "prioritises Categories 1, 2, 11 and 3, and also addresses 8 and 13" | Corrected to six most significant categories: 1, 2, 3, 8, 11 and 13. | ITU-SUP57, §6, p. 8 |
| SBTi Scope 3 ambition | V1 table gave only the 4.2%/yr Scope 1+2 rate | Added the Scope 3 near-term minimum: well-below 2°C, at least 2.5% linear reduction per year; long-term 1.5°C and at least 90% by 2050. | SBTI-CNZS, p. 18 |
| DESNZ average car | 0.16591 kgCO2e per vehicle-kilometre | Corrected to the 2026 workbook value, 0.17265 kgCO2e per vehicle-kilometre for an average diesel car. | DESNZ-2026, "Passenger vehicles" worksheet, "Average car" row |
| Scope 2 criteria | Six criteria described as "the most important" | Replaced with the complete set of eight criteria in §7.5, with the correct scope of each. | GHGP-S2, §7.5, pp. 63-65 |
| NGMN cooling | "Cooling can account for up to 40% of RAN energy depending on climate and site design." | Removed. The cited NGMN report contains no cooling share; its only 40% figure concerns supplier concentration. | NGMN-ESR, checked in full text; no supporting passage |
| Scope 2 revision | Bibliography said a market-based method update was published in October 2026 | Removed. The 2015 edition remains the current text; the public consultation ran from 20 October 2025 to 31 January 2026. | GHG Protocol, Scope 2 Guidance page, accessed 2026-12-03 |
| Connect Europe | European 80% Scope 3 figure implied to be GSMA | Reattributed to Connect Europe, p. 69. | CONNECT-EUROPE-2026, p. 69 |
| Deutsche Telekom | Refurbishment volumes cited to GSMA circularity material | Reattributed to the Deutsche Telekom CR Report 2025. | DT-CR-2025, "Circular economy" |
| E-waste policy | 81 countries / 67 EPR / 25% collection cited to ITU-T L.1037 | Reattributed to the ITU-D policy report, second edition 2025. | ITU-EWASTE-2025, p. 2 |
| JRC smartphone footprint | 77.2 kgCO2e, 76% materials and manufacturing, 11% use, cited to the JRC report | The JRC PDF returned HTTP 403. The figures are confirmed in the open-access article by the same authors; the citation now points to the article. | CORDELLA-2021, §3.1.1, Figure 2 |

### 2.1 Later corrections

The table above records the v0.2 verification pass. The table below records the twelve corrections made in v0.4 and v0.5, when the 2026 CSRD/ESRS package, the TPT framework wording and the SBTi V2 boundary were checked again. The four corrections from the independent E1-1 and IFRS S2 check and the four from the company-card cross-check are recorded under v0.6.

| Item | Original text | Correction | Source and locator |
|---|---|---|---|
| CSRD scope | Earlier company-size thresholds and start dates were presented as the current test | Omnibus I applies a cumulative test of more than EUR 450 million net turnover and more than 1,000 employees, for financial years beginning on or after 1 January 2027; Member States transpose by 19 March 2027 | CSRD-2026-470, Art. 2(4)(a), Art. 5(1)-(2), Art. 19a(1) |
| ESRS numbering | E1-6 treated as the gross Scope 1, 2 and 3 inventory | In the 2026 ESRS, E1-6 is climate targets and E1-8 is the gross inventory; old templates need a crosswalk, not a find-and-replace | ESRS-2026-1563, ESRS E1-6, para. 23; ESRS E1-8, para. 29 |
| E1-6 intensity targets | Absolute targets described as the only permitted form | Absolute gross targets are required; an intensity target must disclose the associated absolute values, except for qualifying financial-institution Category 15 targets | ESRS-2026-1563, ESRS E1-6, para. 24(a); AR 13 |
| E1-6 target coverage | Target boundary assumed to equal the inventory boundary | Where the target boundary differs, the undertaking discloses the percentage of Scopes 1, 2 and 3 covered and the GHGs covered | ESRS-2026-1563, ESRS E1-6, para. 24(b); AR 16 |
| E1-8 Scope 3 screening | The 15 GHG Protocol categories described as the only permitted screen | The screen may use the 15 GHG Protocol categories or the categories in EN ISO 14064-1; the criteria and data sources are documented | ESRS-2026-1563, ESRS E1-8, para. 30(a)(iii); AR 24(b)-(d) |
| E1-8 global warming potentials | Only the latest IPCC factors described as permitted | The most recent IPCC 100-year values are the default; older factors may be used where more suitable, with the basis explained | ESRS-2026-1563, ESRS E1-8, AR 20 |
| E1-8 disaggregation | Consolidated and excluded emissions not separated | Scope 1 and Scope 2 are disaggregated between the consolidated accounting group and emissions excluded from it | ESRS-2026-1563, ESRS E1-8, para. 30(c) |
| Value-chain cap | A reporter could send the full ESRS questionnaire to any supplier | A protected undertaking may be asked only for the Annex II datapoints; the full voluntary standard is broader than the cap | ESRS-VC-2026-1560, Art. 1(1), Art. 3(2), Annex II |
| Assurance | A path to reasonable assurance was still described as available | The statutory level is limited assurance only; the Commission's standards are due by 1 July 2027 | CSRD-2026-470, Art. 2(12)(a), Art. 34(1)(aa); recitals 4-5 |
| FY2026 routes | The 2026 ESRS described as available for all earlier reports | A FY2026 reporter within the 2023 ESRS scope chooses one of three Article 2 routes and states which one; the 2026 set is mandatory from FY2027 | ESRS-2026-1563, Art. 1, Art. 2(1)-(2) |
| TPT principles | Five principles and 19 sub-elements | Three guiding principles (ambition, action, accountability), five elements and 19 sub-elements | TPT, pp. 15-16, 21 |
| SBTi V2 exclusions | The 5% test presented as the only boundary rule | V2 also permits optional exclusions in specified categories, including 3, 7, 8, 9, 10 and 14, with disclosure and justification; an exclusion is not automatic | SBTI-CNZS-V2, §3.4, p. 10 |
**v0.6 corrections.** The independent E1-1 and IFRS S2 check and the company-card cross-check in v0.6 corrected eight statements.

| Item | Original text | Correction | Source and locator |
|---|---|---|---|
| E1-1 absence of a plan | An undertaking without a plan “states that it has no plan and explains when it expects to adopt one” | Paragraph 13 requires the undertaking to disclose the fact and indicate whether, and if so when, it expects to adopt a plan; it does not require a date when no adoption is expected | ESRS-2026-1563, ESRS E1-1, para. 13 |
| E1-1 fossil-fuel capex | Capital expenditure in coal, oil and gas activities, including through investments and joint ventures where material | Paragraph 12(b) requires the CapEx amounts invested during the reporting period in coal, oil and gas economic activities, if the undertaking has them; footnote 23 defines the activity scope by NACE codes | ESRS-2026-1563, ESRS E1-1, para. 12(b), fn. 23 |
| E1-1 without a target | A company with a target but no plan described as having an incomplete E1-1 disclosure | A company without a qualifying plan can comply with E1-1 through the paragraph 13 statement; a transition plan is not mandatory | ESRS-2026-1563, ESRS E1-1, paras. 12(a), 13 |
| IFRS S2 transition plan | IFRS S2 14(a)(iv) described as requiring targets and actions, or a statement that no plan exists | Paragraph 14(a)(iv) requires disclosure of any plan the entity has, including key assumptions and dependencies; it does not require a statement of absence, and the adjacent subparagraphs cover targets and actions | IFRS-S2, para. 14(a)(ii)-(v), p. 11 |
| Equinix derived total | The Equinix card gave the printed 2024 total but not the printed Scope 1+2 subtotals or the arithmetic of the rounding difference | The card keeps the sum of the rounded components and records the Data Summary subtotals 273,970 tCO2e (2023), 273,263 tCO2e (2024) and 264,179 tCO2e (2025); the 2024 derived total is 100 tCO2e below the printed total because each component is rounded to the nearest 100 tCO2e before addition | EQUINIX-2025, p. 3 |
| BT category shares | Category 1 65.3%, Category 2 7.9% and Category 1+2 73.2% presented as verified shares | Replaced with the absolute values (1,862,225, 225,138 and 2,087,363 tCO2e) and marked category not verifiable: the publisher serves the 2026 edition of the Carbon Reduction Plan, so the 2025 category table could not be retrieved at the review date | BT-CRP-2025, pp. 7-8 (not verified in this pass) |
| Vodafone category coverage | All 15 categories assessed, stated without a page locator | Verified in the ESG Addendum and located at the Scope 3 methodology page: all 15 categories are assessed for inclusion in reporting | VODAFONE-ESG-2025, Scope 3 methodology, p. 12 |
| T-Mobile US target boundary | The reported 50% reduction in total Scopes 1–3 presented without its use-phase boundary | Qualified: the company figure excludes Category 11 indirect use-phase emissions, as the data-table footnote states | TMOBILE-2025, p. 3, data-table footnote |

### 2.2 Bibliographic corrections

- `ITU-L1420` was dated 2021 in the bibliography. The current edition is ITU-T L.1420 (02/2012), approved on 6 February 2012; the entry and the citation in Document 19 now use that edition.
- Seven entries that were listed but not cited in the body were integrated with a locator: `GHGP-ICT` (Document 05), `GSMA-MNZ-2024` (Document 00), `ITU-L1420` (Document 19), `ITU-L1037` (Document 14), `JRC-2020` (Document 10), `ADEME-ARCEP` (Document 00) and `OECD-NETWORKS` (Document 00). The bibliography now has 87 entries, all cited.

## 3. Verified figures

### 3.1 GSMA Mobile Net Zero 2026

| Figure | Value | Locator | Status |
|---|---|---|---|
| Operators in the disclosure dataset | 116 operators, 85% of mobile connections | Executive summary, p. 3 | V |
| Operational emissions, 2024 | 115 MtCO2e; 0.2% of global GHG emissions | Executive summary, p. 3 | V |
| Operational vs value-chain share | 27% operational, 73% Scope 3 | "Emissions from mobile operators", p. 14 | V |
| Scope 3 total | 310 MtCO2e | "Emissions from mobile operators", p. 14 | V |
| Category 1 share | about 37% of Scope 3 | "Emissions from supply chains and customers", p. 33 | V |
| Category 2 share | about 15% of Scope 3 | "Emissions from supply chains and customers", p. 33 | V |
| Four-category concentration | Categories 1, 2, 3 and 11: more than 70% of Scope 3 | "Emissions from supply chains and customers", p. 33 | V |
| Categories 8 and 15 | about 10% each where they apply | "Emissions from supply chains and customers", p. 33 | V |
| Six-category concentration | Categories 1, 2, 3, 8, 11 and 15: about 92% of Scope 3 | "Emissions from supply chains and customers", p. 33 | V |
| Disclosure depth | about 60% of operators disclose at least ten categories | "Emissions from supply chains and customers", p. 33 | V |
| Electricity use, 2024 | about 300 TWh, about 1% of global electricity use | "Emissions from mobile operators", p. 22 | V |
| Access-network share | on average, around three-quarters of operators' electricity use | "Emissions from mobile operators", p. 22 | V |
| Decoupling, 2019-2024 | connections +10%, data traffic more than 4x, operational emissions -13% | Executive summary, p. 3 | V |
| 2025 preliminary change | about -3% | Executive summary, p. 3 | V |
| 2030 trajectory | -33% if trends continue, against -45% under the SBT pathway | Executive summary, p. 3 | V |
| Required annual reduction | around 7% per year | Executive summary, p. 3 | V |
| Near-term SBTs | 81 operators; 77 validated | Executive summary, p. 3 | V |
| Net-zero targets | 50 submitted; 46 validated | Executive summary, p. 3 | V |
| Energy intensity improvement | -15% per year, 2019-2025, 18 operators | "Emissions from mobile operators", p. 25 | V |

### 3.2 GSMA Mobile Net Zero 2025

| Figure | Value | Locator | Status |
|---|---|---|---|
| Renewable electricity share, 2023 | 37% (54 TWh), up from 14% in 2019 | Executive summary | V |
| Emissions avoided by renewables | 16 MtCO2e, about 32% of operational emissions | Executive summary | V |
| Operators with 100% renewable matching | 12 | Executive summary | V |
| Electricity use, 2023 | about 290 TWh, about 1% of global electricity use | Executive summary | V |
| Network share of electricity | more than three-quarters for most operators | Executive summary | V |

### 3.3 GHG Protocol

| Figure or rule | Value | Locator | Status |
|---|---|---|---|
| Scope 3 categories | 15, mutually exclusive for one reporting company | GHGP-S3, §5.4, Table 5.4 | R |
| Relevance criteria | Size, influence, risk, stakeholder concern, outsourcing, sector guidance | GHGP-S3, Table 6.1 | R |
| Category 2 accounting | Total cradle-to-gate emissions in the year of acquisition; no depreciation | GHGP-S3, §5.5, Category 2, Box 5.4 | R |
| Category 11 boundary | Direct use-phase emissions of sold products over their expected lifetime | GHGP-S3, §5.5, Category 11 | R |
| Data quality indicators | Five dimensions: technological, temporal, geographical representativeness, completeness, reliability | GHGP-S3, §7.3 | R |
| Data quality rubric | Box 7.2 example scoring | GHGP-S3, Box 7.2 | R |
| Dual Scope 2 reporting | Location-based and market-based results both reported | GHGP-S2, §7.4 | R |
| Scope 2 quality criteria | Eight criteria, not six | GHGP-S2, §7.5, pp. 63-65 | R |
| Consolidation disclosure | Approach disclosed with the inventory | GHGP-S3, ch. 11 | R |
| Corporate boundaries | Operational control, financial control or equity share | GHGP-CORP, ch. 3 | R |

### 3.4 SBTi Corporate Net-Zero Standard

| Figure or rule | Value | Locator | Status |
|---|---|---|---|
| Scope 3 target trigger, V1 | 40% or more of total Scope 1+2+3 | SBTI-CNZS, C4, p. 24 | R |
| Near-term Scope 3 coverage, V1 | at least 67% | SBTI-CNZS, C17, p. 25 | R |
| Long-term Scope 3 coverage, V1 | at least 90% | SBTI-CNZS, C20, p. 24 | R |
| Scope 1+2 minimum rate, V1 | 4.2% per year linear | SBTI-CNZS, p. 18 | R |
| Scope 3 minimum rate, V1 | 2.5% per year linear, well-below 2°C | SBTI-CNZS, p. 18 | R |
| Base year, V1 | no earlier than 2015 | SBTI-CNZS, C16, p. 21 | R |
| Near-term timeframe, V1 | 5-10 years from submission | SBTI-CNZS, p. 28 | R |
| V2 approval and effect | Technical Council 8 May 2026; Board of Trustees 21 May 2026; effective 1 February 2027 | SBTI-CNZS-V2, version history p. 4; Main Changes Document, p. 4 | R |
| V2 company categories | Category A and Category B | SBTI-CNZS-V2, p. 8 | R |
| V2 Scope 3 boundary | every category at least 5% of Categories 1-14 | SBTI-CNZS-V2, §3.4, p. 10 | R |
| V2 Scope 2 basis | location-based inventory only for target accounting | SBTI-CNZS-V2, §3.3, p. 10 | R |
| V2 long-term Scope 3 | optional for all companies | SBTI-CNZS-V2, §3.4, p. 10 | R |
| V2 base year | most recent comprehensive data; earlier reference years if equivalence is validated | SBTI-CNZS-V2, §2.2, p. 9 | R |
| V2 assurance | mandatory limited assurance for Category A, inventories and target-setting metrics | SBTI-CNZS-V2, §2.5, p. 9 | R |
| V2 target cycle | all targets on a five-year basis; mandatory five-year review retired | SBTI-CNZS-V2, §3.5, p. 10 | R |

### 3.5 ITU and other telecom sources

| Figure | Value | Locator | Status |
|---|---|---|---|
| Sup57 priority categories | 1, 2, 3, 8, 11 and 13 | ITU-SUP57, §6, p. 8 | R |
| Sup57 Category 11 | starts p. 58 | ITU-SUP57, Category 11, p. 58 | R |
| Sup57 Category 12 | starts p. 64; method table on p. 66 | ITU-SUP57, Category 12, pp. 64-66 | R |
| Sup64 allocation | operational boundaries and allocation methods for shared sites | ITU-SUP64, §8 and §10 | R |
| L.1024 lifetime extension | 80-160 MtCO2e globally | ITU-L1024, Tables 29-30 | M |
| L.1024 modem reuse | about 10-20 MtCO2e per year | ITU-L1024, Tables 29-30 | M |
| E-waste legislation | 81 countries; 67 with EPR | ITU-EWASTE-2025, p. 2 | V |
| E-waste collection | up to 25% where rules are enforced; negligible without legislation | ITU-EWASTE-2025, p. 2 | V |
| TPT framework | three guiding principles, five elements and 19 sub-elements | TPT, pp. 15-16, 21 | R |
| IFRS S2 transition plan | paragraph 14(a)(iv) | IFRS-S2, para. 14(a)(iv), p. 11 | R |
| OECD network footprint | 57% devices, 26% networks, 16% data centres; France 79/16/5 | OECD-NETWORKS, p. 17 | M |
| France digital footprint, 2022 | 29.5 MtCO2e, 4.4% of the national carbon footprint; 50% devices, 46% data centres, 4% networks | ADEME-ARCEP, p. 4 | M |
| Connect Europe Scope 3 share | around 80%; 80-90% of it upstream | CONNECT-EUROPE-2026, p. 69 | V |
| World Bank refurbished equipment | basebands, radio modules, batteries, rectifiers, power equipment | WORLD-BANK-GREENTEL, p. 13 | V |
| CK Hutchison tower treatment | operational control; TowerCo passive assets in Scope 1-2 where controlled | CKH-GHG, pp. 1-2 | V |
| Eco Rating lifecycle profile | 74% materials/manufacturing, 19% use, 6% transport, 1% end-of-life | ECO-RATING, p. 21 | V |
| JRC/Cordella smartphone footprint | 77.2 kgCO2e over 4.5 years; 76% materials and manufacturing; 11% use | CORDELLA-2021, §3.1.1, Figure 2 | V |
| UNCTAD smartphone manufacturing share | around 80% | UNCTAD-DER-2024, ch. III, p. 72 | V |
| UNCTAD ICT electricity share | about 4% of global electricity in the use stage, 2020 | UNCTAD-DER-2024, ch. III, p. 72 | V |
| UNCTAD ICT GHG share | about 1.4% of global GHG emissions, 2020 | UNCTAD-DER-2024, ch. III, p. 72 | V |

### 3.6 Emission factors and finance

| Figure | Value | Locator | Status |
|---|---|---|---|
| UK grid electricity, generated | 0.13096 kgCO2e/kWh | DESNZ-2026, "UK electricity" worksheet | V |
| UK grid electricity, consumed | 0.14396 kgCO2e/kWh (generated + T&D; derived) | DESNZ-2026, "UK electricity" and "Transmission and distribution" worksheets (sum) | V |
| UK transmission and distribution losses | 0.01299 kgCO2e/kWh | DESNZ-2026, "Transmission and distribution" worksheet | V |
| Natural gas | 0.18231 kgCO2e/kWh (gross CV) | DESNZ-2026, "Fuels" worksheet | V |
| Diesel (average biofuel blend) | 2.58354 kgCO2e/litre | DESNZ-2026, "Fuels" worksheet | V |
| Petrol (average biofuel blend) | 2.075 kgCO2e/litre | DESNZ-2026, "Fuels" worksheet | V |
| Average diesel car | 0.17265 kgCO2e/km | DESNZ-2026, "Passenger vehicles" worksheet | V |
| PCAF attribution factor | outstanding amount / company value; EVIC for listed companies | PCAF, Part A, "Attribution of emissions", p. 41 | R |
| PCAF data quality score | five-point scale, 1 highest and 5 lowest | PCAF, Part A, Table 5.1-2, p. 46 | R |

DESNZ 2026 also gives WTT factors of 0.03682 kgCO2e/kWh for UK electricity generation and 0.61101 kgCO2e/litre for diesel (average biofuel blend); Docs 07 and 20 use these values.

### 3.7 Data centres and AI

| Figure | Value | Locator | Status |
|---|---|---|---|
| Data-centre electricity consumption, 2024 | 415 TWh, about 1.5% of global electricity | IEA-ENERGY-AI, Ch. 2, "Energy for AI" | M |
| Data-centre electricity consumption, 2030 | 945 TWh in the Base Case, just under 3% of global electricity | IEA-ENERGY-AI, Ch. 2, "Energy for AI" | M |
| Data-centre electricity consumption, 2025 | 485 TWh, up 17% year on year | IEA-KEY-AI-2026, Executive summary | M |
| AI-focused data-centre electricity, 2025 | up 50% year on year | IEA-KEY-AI-2026, Executive summary, p. 10 | M |
| Indirect CO2 from data-centre electricity, 2024 | 180 MtCO2, about 0.5% of fuel-combustion CO2; excludes backup generation and embodied emissions | IEA-ENERGY-AI, §5.8.1, Figure 5.28, p. 246 | M |
| EU data-centre reporting threshold | installed IT power demand of at least 500 kW | EU-DC-2024, Art. 1 | R |
| PUE definition | total data-centre energy divided by IT equipment energy over 12 months | ISO-IEC-30134-2, §3.1.2 | R |

### 3.8 CSRD and ESRS (2026)

| Figure or rule | Value | Locator | Status |
|---|---|---|---|
| CSRD scope threshold | more than EUR 450 million net turnover and more than 1,000 average employees; both must be exceeded | CSRD-2026-470, Art. 2(4)(a); Art. 19a(1) | R |
| CSRD scope start | financial years beginning on or after 1 January 2027 | CSRD-2026-470, recital 31; Art. 5(2) | R |
| ESRS (2026) application | mandatory from FY2027; for FY2026, undertakings within the 2023 ESRS scope may choose the 2023 set with Quick Fix, the 2026 set, or 2023 with Quick Fix plus eight listed reliefs; route stated | ESRS-2026-1563, Art. 2 | R |
| E1-6 subject | climate-related targets | ESRS-2026-1563, ESRS E1-6, para. 23 | R |
| E1-8 subject | gross Scope 1, 2 and 3 GHG emissions | ESRS-2026-1563, ESRS E1-8, para. 29 | R |
| Value-chain cap | protected undertaking at or below 1,000 employees; only Annex II datapoints of Regulation (EU) 2026/1560 | CSRD-2026-470, Art. 2(4)(b); Art. 19a(3); ESRS-VC-2026-1560, Art. 3(2) | R |
| Value-chain transition | first three financial years; explain missing information, then direct data or estimates | CSRD-2026-470, Art. 2(4)(b); Art. 19a(3); ESRS-2026-1563, ESRS 1, para. 123 | R |
| Limited assurance | the only statutory level; reasonable assurance removed; standards due 1 July 2027 | CSRD-2026-470, recitals 4-5; Art. 2(12)(a) | R |

## 4. Numbers that remain estimated, modelled or illustrative

The corpus distinguishes four kinds of non-measured number. None of them should be read as a company-specific result.

### 4.1 Sector and industry estimates

These are the source's own estimates, usually built from voluntary disclosures and modelling. They are the best available orientation for the sector, but they are not measurements of any one operator.

| Number | Where it appears | Why it remains an estimate |
|---|---|---|
| 115 MtCO2e operational emissions; 310 MtCO2e Scope 3; 27%/73% split | Doc 00, 12 | GSMA models the sector from disclosures by 116 operators covering 85% of connections. The remaining 15% is not observed directly. |
| 37% Category 1; 15% Category 2; 92% across six categories; 60% disclosure depth | Doc 00, 02, 05, 06, 11, 15 | Category shares depend on each operator's business model, boundary and disclosure completeness. The 92% is a modelled aggregate, not a sum of independently audited shares. |
| 300 TWh; 1% of global electricity; 15%/yr intensity improvement; 0.13 kWh/GB; 87% RAN share | Doc 12 | GSMA and GSMA Intelligence estimates from operator disclosures and selected benchmarks. The 300 TWh covers mobile network operators, not tower companies or fixed-only operators. The 0.13 kWh/GB and 87% come from a benchmark of participating operators, not a census. |
| 37% renewable electricity; 54 TWh; 16 MtCO2e avoided; 12 operators at 100% | Doc 13 | GSMA 2025 estimate from CDP disclosures. The 16 MtCO2e is a counterfactual: it is what emissions would have been without the purchases, not an observed reduction. |
| 57% devices / 26% networks / 16% data centres; France 79/16/5 | Doc 00 | OECD literature synthesis. The split depends on the system boundary and the country; the France case is not a global default. |
| France 29.5 MtCO2e; 50% devices / 46% data centres / 4% networks | Doc 00 | ADEME–Arcep 2025 update. It includes French use hosted in data centres abroad, so it is not comparable with the 2022 French 79/16/5 split. |
| 80% of smartphone impact from manufacturing; 4% of electricity and 1.4% of GHG for ICT | Doc 10 | UNCTAD synthesis of external studies. The underlying studies use different boundaries and years; the figures are indicative. |
| 74/19/6/1 lifecycle profile | Doc 14 | Eco Rating statistics aggregate manufacturer declarations under a common method. They are model results, not measurements of a specific device. |
| 77.2 kgCO2e per smartphone; 76% materials and manufacturing; 11% use | Doc 10 | Life-cycle model for a representative smartphone over 4.5 years. The result depends on the device configuration, grid mix and use assumptions. |
| 80-160 MtCO2e and 10-20 MtCO2e from lifetime extension | Doc 14 | ITU global scenario estimates. They assume reuse at scale and a particular baseline; they are not operator-specific potentials. |
| Up to 25% e-waste collection | Doc 14 | Reported rate for countries with well-enforced rules, not a global average. The global formal collection rate is much lower (22% in 2022, ITU e-waste monitor). |
| -33% by 2030 vs -45% SBT pathway; around 7%/yr | Doc 12, 16 | Projection from current trends, not a forecast of any company. The 45% and 7% are pathway requirements, not observed outcomes. |

### 4.2 Derived arithmetic

These numbers are exact arithmetic on verified inputs. They are not independent estimates, but they inherit the uncertainty of the inputs.

| Derivation | Result | Where |
|---|---|---|
| Category 1 + Category 2 | 37% + 15% = 52% of Scope 3 | Doc 15 |
| Scope 2 location-based + T&D | 157.2 + 15.6 = 172.8 tCO2e, equal to 1,200,000 x 0.14396 | Doc 04 |
| Set-top box lifetime energy | 0.008 kW x 8,760 h x 5 years x 0.25 kgCO2e/kWh = 87.6 kgCO2e/unit | Doc 10 |
| Network intensity example | 260,000,000 kWh / 2,000,000,000 GB = 0.13 kWh/GB | Doc 12 |
| Market-based example | 6,000,000 x 0 + 4,000,000 x 0.55 = 2,200 tCO2e | Doc 13 |
| Category 1 example | 100,000 x 45 kg + 20,000,000 x 0.18 kg/EUR = 8,100 tCO2e | Doc 05 |
| Category 2 example | 500 x 12 + 2,000 x 1.5 + 8,000 x 0.28 = 11,240 tCO2e | Doc 06 |

### 4.3 Illustrative inputs

These numbers are invented to show the arithmetic. They are labelled "illustrative" in the text and must not be used as benchmarks or default factors.

| Illustrative input | Where |
|---|---|
| 45 kgCO2e per router; 0.18 kgCO2e per euro of services; 100,000 routers; EUR 20 million services | Doc 05 |
| 12 tCO2e per macro site; 1.5 tCO2e per km of fibre; 0.28 tCO2e per m3 of concrete; 500 sites; 2,000 km; 8,000 m3 | Doc 06 |
| 1,000,000 kWh and 20,000 litres in the Category 3 example; the WTT and T&D factors are DESNZ 2026 | Doc 07 |
| 8 W set-top box; 24 hours/day; 5-year life; 0.25 kgCO2e/kWh; 100,000 units | Doc 10 |
| 2,000 PB; 260 GWh | Doc 12 |
| 10,000 MWh; 0.40 kgCO2e/kWh grid; 6,000 MWh PPA; 0.55 kgCO2e/kWh residual mix | Doc 13 |
| 0.17 kgCO2e/km average car in the worked example; 0.15 tCO2e/t waste; 0.5 tCO2e/t e-waste; 1.5% refrigerant leakage | Doc 20 |
| All other invented factors and round inputs in the calculation recipes | Doc 20 |

The DESNZ 2026 factors in Doc 20 Recipes 1-3 are sourced, not illustrative; the table lists the remaining invented inputs.

### 4.4 Rules and thresholds (not estimates)

These are criteria, not measurements. They are included here because readers often mistake them for empirical findings.

| Rule | Value | Source |
|---|---|---|
| SBTi Scope 3 trigger | 40% of total emissions | SBTI-CNZS, C4 |
| SBTi near-term Scope 3 coverage, V1 | 67% | SBTI-CNZS, C17 |
| SBTi long-term Scope 3 coverage, V1 | 90% | SBTI-CNZS, C20 |
| SBTi minimum annual reduction, V1 | 4.2% Scope 1+2; 2.5% Scope 3 | SBTI-CNZS, p. 18 |
| SBTi base year, V1 | no earlier than 2015 | SBTI-CNZS, C16 |
| SBTi V2 materiality threshold | 5% of Categories 1-14 | SBTI-CNZS-V2, §3.4 |
| GHG Protocol categories | 15 | GHGP-S3, Table 5.4 |
| Scope 2 quality criteria | 8 | GHGP-S2, §7.5 |
| Paris-aligned global reduction | at least 90% by 2050 | SBTI-CNZS, p. 18 |

### 4.5 Figures with a known evidence limitation

| Figure | Limitation | Treatment |
|---|---|---|
| GSMA Intelligence 87% RAN share and 0.13 kWh/GB | The full GSMA Intelligence report was not downloaded; the figures come from a public excerpt of p. 11. | Retained as a benchmark with the page locator, but flagged as a secondary excerpt in this register. |
| GSMA 2025 printed pagination | The PDF used for verification has no reliable printed page numbers. | Citations use the "Executive summary" section rather than a page. |
| ITU L.1390, L.1470 and L.1480 page numbers | The recommendations were checked by section structure; page numbers vary by edition and language. | Citations use section names or numbers. |
| JRC report Table 30 | The JRC repository PDF returned HTTP 403. | The smartphone figures remain cited to the open-access Cordella et al. article; Document 10 also cites the JRC baseline and Table 30, located in the publisher's indexed PDF text. |
| AT&T exact GHG values | The 2025 Sustainability Update prints the 2023-2025 series at million precision, not exact tonnes. | Exact values are taken from the official Corporate Responsibility KPIs table linked from ATT-2025; the card and locator state that the PDF page carries the rounded series. |
| T-Mobile US data tables | The publisher's PDF returns HTTP 403 to automated clients. | The table was read from the publisher's PDF text; the values and page are cited to the official PDF. |
| Equinix GHG values | The Data Summary rounds each figure independently to the nearest 100 tCO2e; the printed 2024 total is 100 tCO2e above the component sum. | The card uses the printed components and a derived total for 2024, marks it (D), and gives the more precise 2025 figures from the Sustainability Report p. 14. |
| Cellnex 2023 comparability | 2023 is the 2024-report value and was not restated by the 2025 report, which restates 2024. | The card shows 2023 from the 2024 report, 2024 from the 2025 report and states that the series is not like-for-like. |
| UNCTAD 1.4% and 4% | Verified through the official chapter PDF text; the PDF is image-heavy in places. | Retained with chapter and page locator. |

## 5. What was not verified

- Company-specific inventories: the eleven data cards in [`company-data-cards.md`](company-data-cards.md) verify reported totals, category shares, target statements and their locators against company reports, but do not audit the underlying models or assurance or independently assess target progress.
- Supplier product carbon footprints: no supplier PCF was audited for this register.
- Country-level grid factors other than the United Kingdom: the corpus cites the IEA database and national sources but does not reproduce every factor.
- The future effect of SBTi V2.0: the standard is in transition; the register records the text as published, not later interpretations.
- Any figure whose only source is a search snippet and not a retrieved primary document is marked as a limitation in §4.5 rather than presented as verified.

## 6. Reproduction

The source PDFs, extracted text and checking scripts used for this register are working files and are not part of the repository. To reproduce a check, retrieve the document from the bibliography link and go to the locator in the table. Page numbers are printed pages unless the locator says "PDF".


---

<!-- source: corpus/reference/company-data-cards.md; id: S3-TEL-REF-04 -->

---
id: S3-TEL-REF-04
title: "Company data cards: eleven telecom and digital infrastructure companies, 2023-2025"
level: reference
scope3_categories: [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15]
telecom_segments: [mobile network operator, fixed network operator, converged operator, tower company, data centre operator]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GSMA-MNZ-2026, DT-AR-2024, DT-AR-2025, VODAFONE-AR-2025, VODAFONE-ESG-2025, TELEFONICA-AR-2023, TELEFONICA-AR-2025, TELEFONICA-AENOR-2025, ORANGE-URD-2025, BT-AR-2025, BT-AR-2026, BT-ESG-2025, BT-CRP-2025, BT-SCOPE3-2025, BT-METHOD-2025, TIM-SR-2023, TIM-AR-2024, TIM-AR-2025, TIM-CTP-2026, ESRS-2026-1563, ATT-2025, ATT-GHG-2025, VERIZON-2024, VERIZON-2025, VERIZON-EMISSIONS, TMOBILE-2025, TMOBILE-CRR-2025, CELLNEX-2024, CELLNEX-2025, EQUINIX-2025, EQUINIX-REPORT-2025]
last_reviewed: 2026-12-05
status: v0.6
part: reference
order: 4
summary: "Provides company data cards for eleven telecom and digital infrastructure companies, with reported totals, category shares, target progress, disclosure completeness and source locators."
questions: ["What did each company report?", "Are the company totals comparable?", "What targets have companies set, and how far have they progressed?", "Where does each figure come from?"]
---

# Company data cards: Deutsche Telekom, Vodafone, Telefónica, Orange, BT, TIM, AT&T, Verizon, T-Mobile US, Cellnex and Equinix

These eleven cards put the sector shares in this corpus beside the reported inventories of eleven large operators and digital-infrastructure companies. Each card gives the three-year Scope 3 series, the perimeter and method that make the series intelligible, the source and page, and a comparison with the GSMA aggregate. The cards reproduce reported figures; they do not audit the underlying inventories.

## Scope and comparability

The cards use the latest official report that provides a reported three-year series at the corpus review date, 2026-12-05. The year labels and category coverage are not interchangeable:

- Deutsche Telekom, Telefónica, Orange, TIM, AT&T, Verizon, T-Mobile US, Cellnex and Equinix report calendar years 2023, 2024 and 2025.
- Vodafone and BT Group report fiscal years ending 31 March. Their "FY25" is the year from 1 April 2024 to 31 March 2025, not calendar 2025.
- A company may restate prior years after a divestment, a methodology change or an update to emission factors. Where a later report restates a year, the card uses the latest restated figure and says so. Cellnex is a partial exception: 2024 is the 2025-report restatement, while 2023 is still the 2024-report value, so its three rows are not a like-for-like series.
- AT&T publishes the exact 2023-2025 figures in its Corporate Responsibility KPIs table; the PDF update prints the same series at million precision. Equinix publishes its data summary rounded to the nearest 100 tCO2e. Those precisions are stated in the cards.
- Three further Scope 3 totals differ from the sum of their rounded category rows by one tonne: Deutsche Telekom 2024, Telefónica 2024 and Orange 2024. The table keeps the printed total. The T-Mobile US 2023 and AT&T 2025 cards record the other one-tonne differences.
- The absolute values are reported by the company. Scope 3 shares and category percentages are arithmetic on those reported values (status D), as is a total marked (D); they are not independent measurements.
- The Scope 2 location column records a location-based value only where the cited source prints one that the card can locate, with the exact page in the card's Source and page field. `n.d.` means the cited source prints no location-based Scope 2 figure for that perimeter, even where the company reports on both bases: BT and Vodafone print it only for regions or for a wider perimeter than the card series. `n.v.` means the cited edition could not be retrieved. No cell is estimated, summed from regional cells, or derived from the market-based figure.
- The GSMA comparison uses the aggregate in this corpus: 115 MtCO2e operational emissions and 310 MtCO2e Scope 3 for 2024, a 27%/73% split, and approximate category shares. It is a sector aggregate of 116 operators covering 85% of mobile connections, not a same-year peer group for these eleven companies. The comparison is structural, not a like-for-like benchmark.

Perimeters also differ in ways that no percentage can remove: consolidation approach (financial control, operational control or the consolidated Group), business model (mobile, fixed, tower or data centre), treatment of joint ventures and associates, treatment of leased assets and customer premises equipment, the set of Scope 3 categories included, and whether Scope 2 is market-based or location-based. The method labels below are therefore part of the result, not background.

## Summary

| Company | Reporting year | Scope 3 | Scope 1+2 | Scope 3 share | Main source |
|---|---|---:|---:|---:|---|
| Deutsche Telekom | 2025 | 8.507 MtCO2e | 0.240 MtCO2e (market) | 97.3% | [DT-AR-2025, p. 133] |
| Vodafone | FY25 | 6.61 MtCO2e | 0.27 MtCO2e (market) | 96.1% | [VODAFONE-AR-2025, p. 7] |
| Telefónica | 2025 | 2.800 MtCO2e | 0.129 MtCO2e (market) | 95.6% | [TELEFONICA-AR-2025, p. 103] |
| Orange | 2025 | 4.055 MtCO2e | 0.852 MtCO2e (market) | 82.6% | [ORANGE-URD-2025, pp. 381-382] |
| BT Group | FY25 | 2.854 MtCO2e | 0.650 MtCO2e (location) | 81.5% | [BT-AR-2025, p. 71] |
| TIM | 2025 | 2.202 MtCO2e | 0.032 MtCO2e (market) | 98.6% | [TIM-AR-2025, p. 188] |
| AT&T | 2025 | 7.832 MtCO2e | 3.835 MtCO2e (market) | 67.1% | [ATT-2025, p. 13] |
| Verizon | 2025 | 11.999 MtCO2e | 1.162 MtCO2e (market) | 91.2% | [VERIZON-2025, p. 1] |
| T-Mobile US | 2025 | 4.991 MtCO2e | 0.094 MtCO2e (market) | 98.1% | [TMOBILE-2025, p. 3] |
| Cellnex | 2025 | 0.603 MtCO2e | 0.005 MtCO2e (market) | 99.2% | [CELLNEX-2025, p. 101] |
| Equinix | 2025 | 1.624 MtCO2e | 0.264 MtCO2e (market) | 86.0% | [EQUINIX-2025, p. 3] |

The shares are not a ranking of climate performance. A high Scope 3 share can reflect a large purchased-goods and capital-goods footprint, a large investment portfolio, a small operational footprint, or a boundary that leaves more activities outside Scope 1 and 2.

**Target progress.** The table records the target statement each company publishes, its base year and target year, the Scope 3 coverage of the target, and the latest progress figure in the cited source. The rows are not a ranking. Target definitions, base years, fiscal calendars and perimeters differ, and a larger percentage or an earlier target year is not evidence of greater ambition or better performance. Where a company reports progress against a target on a different base or perimeter, the cell says so. Most percentages are company-reported; a percentage marked (D) is arithmetic on the cited reported values. The cards do not recalculate the underlying models.

| Company | Target | Base year | Target year | Scope 3 coverage | Latest data | Source and page |
|---|---|---|---|---|---|---|
| Deutsche Telekom | Net zero by 2040; −55% Scopes 1–3 by 2030 and −90% by 2040 | 2020 | 2030 / 2040 | 12 categories; target covers total reported Scope 3 | 2025 Scope 3 8.507 MtCO2e; −26.6% vs 2020 | [DT-AR-2025, pp. 125, 135] |
| Vodafone | Halve Scope 3 by 2030; −90% Scopes 1–3 and net zero by 2040 | FY20 | FY30 / FY40 | All 15 categories assessed; no full category table | FY25 Scope 3 6.61 MtCO2e; −8% vs FY20 | [VODAFONE-AR-2025, pp. 40-41] |
| Telefónica | Net zero by 2040; −90% Scopes 1–3 | 2015 (Scopes 1+2); 2016 (Scope 3) | 2040 | 9 significant categories (1, 2, 3, 4, 6, 7, 11, 13, 15) | 2025 Scope 3 2.800 MtCO2e; −91% Scope 1+2 and −34% significant Scope 3 vs base | [TELEFONICA-AR-2025, pp. 92, 98-99, 103] |
| Orange | −45% Scopes 1–3 by 2030; −90% by 2040 | 2020 | 2030 / 2040 | 10 categories (1–7, 9, 11, 13) | 2025 Scope 3 4.055 MtCO2e; total −24.5%; Scope 3 −16.4% vs 2018 | [ORANGE-URD-2025, pp. 381-382] |
| BT Group | −42% supply-chain Scope 3 by end FY31; net zero value chain by end FY41 | FY17 | FY31 / FY41 | Supply-chain categories 1–8; value-chain target covers 11 reported categories | FY25 Scope 3 2.854 MtCO2e; supply chain −25% and net Scope 3 −30% vs FY17 | [BT-AR-2025, pp. 33-34, 71] |
| TIM | Net zero by 2050; −83% Scope 1+2 by 2030; −15% Scope 3 by 2030 and −55% by 2040 | 2024 | 2030 / 2040 / 2050 | 13 categories (8, 10 excluded); target covers total reported Scope 3 | 2025 Scope 3 2.193 MtCO2e (slightly up vs 2024) and total 2.224 MtCO2e; −3.4% total vs 2024 plan base (D) | [TIM-CTP-2026, pp. 5-6, 16] |
| AT&T | −63% Scope 1+2 by 2030; carbon neutral Scope 1+2 by 2035 | 2015 | 2030 / 2035 | No Scope 3 target; 11 categories in the inventory (10 reported lines) | 2025 Scope 1+2 −57%; Scope 3 7.832 MtCO2e | [ATT-2025, p. 6] |
| Verizon | −40% Scope 3 by 2035; −53% Scope 1+2 by 2030; net zero operations by 2035 | 2019 | 2030 / 2035 | Categories 1–7, 9, 11, 12; Category 15 not calculated | 2025 Scope 3 11.999 MtCO2e; −34% vs 2019; Scope 1+2 −73% | [VERIZON-2025, p. 3]; [VERIZON-EMISSIONS, "Emissions reduction and sourcing targets and progress"] |
| T-Mobile US | Net zero by 2040; −55% Scopes 1–3 by 2030; −90% by 2040 | 2020 | 2030 / 2040 | Reported categories 1–7, 9, 11, 12, 15; target covers total Scope 1–3 | 2025 total Scopes 1–3 −50% (excludes Category 11 indirect use-phase); Scope 3 4.991 MtCO2e | [TMOBILE-2025, p. 3, data-table footnote]; [TMOBILE-CRR-2025, p. 41] |
| Cellnex | Net zero by 2050; −90% Scope 3 by 2050; −70% Scope 1+2 by 2030 | 2020 | 2030 / 2050 | 8 categories (1, 2, 3, 6, 7, 8, 13, 15) | 2025 Scope 3 0.603 MtCO2e; −51% vs 2020; procurement (3.1+3.2) −38% | [CELLNEX-2025, pp. 84-85, 88, 101] |
| Equinix | Net zero by 2040; −90% Scopes 1–3 by 2040; −50% Scope 1+2 and fuel/energy Scope 3 by 2030 | 2019 | 2030 / 2040 | Total Scope 3; no category table in the data summary | 2025 Scope 3 1.624 MtCO2e; +24% vs 2019 | [EQUINIX-REPORT-2025, pp. 12, 14] |

The target years are the years the company states, not milestones inferred from a chart. Deutsche Telekom's 55% and 90% are reductions in total Scopes 1–3; Vodafone's 50% is a Scope 3 reduction and its 90% is the long-term value-chain target; Telefónica's 90% is the net-zero reduction across Scopes 1–3; Orange's percentages are total Scope 1–3 reductions; BT's 42% covers supply-chain emissions only, while its net-zero target covers the value chain; TIM's 2026 Climate Transition Plan sets net zero by 2050, an 83% Scope 1+2 reduction by 2030 and Scope 3 reductions of 15% by 2030 and 55% by 2040, all against 2024 and excluding Sparkle; AT&T has no Scope 3 target; Verizon's 40% is a Scope 3 target and its 53% is a Scope 1+2 target, both from its emissions reporting page rather than a printed report page; T-Mobile's target is net zero by 2040 with a 55% reduction by 2030 across Scopes 1–3, and its reported 50% progress excludes Category 11 indirect use-phase emissions, as its data-table footnote states [TMOBILE-2025, p. 3, data-table footnote]; Cellnex's 90% is a Scope 3 reduction and its 70% is a Scope 1+2 reduction; Equinix's 90% covers Scopes 1–3 and its 50% covers Scope 1+2 and fuel- and energy-related Scope 3 separately.

The TIM target row uses the 2026 plan's 2024 base and 2025 inventory, which exclude the Sparkle Group; the TIM inventory table above uses the Annual Report 2025 perimeter. Do not mix the two series. The −3.4% total is arithmetic on the plan's 2,223.5 ktCO2e 2025 total and 2,302.8 ktCO2e 2024 base; the plan rounds this to about 3%. The plan reports a slight increase in 2025 Scope 3, so the row gives no Scope 3 reduction percentage.

**Category completeness.** The matrix records whether each company publishes a separate value for each of the 15 GHG Protocol Scope 3 categories. It does not measure the size of a category, the quality of a company's management, or the ambition of its target. `R` means a separate category value is reported in the cited inventory; `A` means the category is assessed but no separate value is published; `S` means the category is reported separately but excluded from the headline total; `T` means only a Scope 3 total is published, with no category table; `X` means the category is excluded as not relevant or not applicable; `N` means the category is not reported or not calculated. A row with more `R` marks is more granular, not better.

| Category | DT | VOD | TEF | ORA | BT | TIM | ATT | VZ | TMUS | CLNX | EQIX |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Purchased goods and services | R | A | R | R | R | R | R | R | R | R | T |
| 2. Capital goods | R | A | R | R | R | R | R | R | R | R | T |
| 3. Fuel- and energy-related activities | R | A | R | R | R | R | R | R | R | R | T |
| 4. Upstream transportation and distribution | R | A | R | R | R | R | A | R | R | N | T |
| 5. Waste generated in operations | R | A | S | R | R | R | R | R | R | N | T |
| 6. Business travel | R | A | R | R | R | R | R | R | R | R | T |
| 7. Employee commuting | R | A | R | R | R | R | R | R | R | R | T |
| 8. Upstream leased assets | X | A | A | X | R | X | N | X | N | R | T |
| 9. Downstream transportation and distribution | R | A | X | R | X | R | A | R | R | N | T |
| 10. Processing of sold products | X | A | X | X | X | X | N | X | N | N | T |
| 11. Use of sold products | R | A | R | R | R | R | R | R | R | N | T |
| 12. End-of-life treatment of sold products | R | A | S | X | R | R | N | R | R | N | T |
| 13. Downstream leased assets | R | A | R | R | R | R | R | X | N | R | T |
| 14. Franchises | X | A | S | X | X | R | N | X | N | N | T |
| 15. Investments | R | R | R | X | X | R | R | N | R | R | T |

DT = Deutsche Telekom; VOD = Vodafone; TEF = Telefónica; ORA = Orange; BT = BT Group; TIM = TIM; ATT = AT&T; VZ = Verizon; TMUS = T-Mobile US; CLNX = Cellnex; EQIX = Equinix.

The matrix has to be read with the perimeters in the company sections. `R` for Category 15 can cover a different set of investments at each company; `X` can mean not relevant, not applicable or excluded for another reason; and `A` can mean a category is included in another category or in an aggregate. Vodafone assesses all 15 categories but publishes only one category share; Equinix publishes only a total in the Data Summary; AT&T reports Categories 4 and 9 together. The matrix therefore records disclosure granularity, not completeness of the physical inventory, and it does not support a ranking of companies. The category sets and their sources are in the company sections above.

## Deutsche Telekom

| Year | Scope 3 (tCO2e) | Scope 1+2 market (tCO2e) | Scope 2 location (tCO2e) | Total market (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| 2023 | 10,360,124 | 257,559 | 3,979,565 | 10,617,683 | 97.6% | [DT-AR-2024, p. 135] |
| 2024 | 9,733,536 | 252,568 | 4,002,218 | 9,986,103 | 97.5% | [DT-AR-2025, p. 133] |
| 2025 | 8,507,234 | 240,165 | 3,736,800 | 8,747,399 | 97.3% | [DT-AR-2025, p. 133] |

**Perimeter.** The consolidated Group, on the same scope of consolidation as the financial statements, with 326 fully consolidated companies (59 German and 267 foreign). It includes T-Mobile US. The inventory covers 12 of the 15 GHG Protocol categories; categories 8 (upstream leased assets), 10 (processing of sold products) and 14 (franchises) are excluded as not relevant. [DT-AR-2025, pp. 132-133, 264]

**Method.** GHG Protocol Corporate Standard and Scope 2 Guidance. Market-based Scope 2 is the leading method; location-based Scope 2 is reported alongside it. Scope 3 is calculated from supplier data and indirect statistical data, with 58% of 2025 Scope 3 based on primary data (60% in 2024). Categories 1 and 2 use supplier-specific emissions factors per euro of procurement, with fallbacks. [DT-AR-2025, pp. 132-134]

**Source and page.** 2025 and restated 2024: [DT-AR-2025, p. 133]. 2023: [DT-AR-2024, p. 135]. Location-based Scope 2 is 3,979,565 tCO2e for 2023 [DT-AR-2024, p. 135], and 4,002,218 tCO2e for 2024 and 3,736,800 tCO2e for 2025 [DT-AR-2025, p. 133]. The 2024 figure in the 2024 report was 10,141,734 tCO2e; the 2025 report restated it to 9,733,536 tCO2e after updated factors and method changes. The 2023 figure is the restated figure from the 2024 report.

**GSMA comparison.** Scope 3 is 97.3% of the market-based footprint, against the GSMA aggregate of 73% [GSMA-MNZ-2026, p. 14]. Category 1 is 36.0% of Scope 3 and Category 2 is 21.6%, so Category 1+2 is 57.6%, against the GSMA's approximate 37%, 15% and 52% [GSMA-MNZ-2026, p. 33]. Category 11 is 16.0%, Category 13 is 10.1% and Category 15 is 1.3%. The upstream share is higher than the GSMA aggregate, but the company includes T-Mobile US and a large device and network procurement base.

**Caveat.** The 2025 report says retrospective adjustments had not yet been made for 51% of Scope 3 emissions in categories 1, 2 and 4. The figures are therefore reported estimates, not measurements. [DT-AR-2025, p. 133]

## Vodafone

| Fiscal year | Scope 3 (MtCO2e) | Scope 1+2 market (MtCO2e) | Scope 2 location (MtCO2e) | Total market (MtCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| FY23 | 8.21 | 0.92 | n.d. | 9.13 (D) | 89.9% | [VODAFONE-AR-2025, p. 7] |
| FY24 | 7.17 | 0.69 | n.d. | 7.86 (D) | 91.2% | [VODAFONE-AR-2025, p. 7] |
| FY25 | 6.61 | 0.27 | n.d. | 6.88 (D) | 96.1% | [VODAFONE-AR-2025, p. 7] |

**Perimeter.** Continuing operations, on a fiscal year ending 31 March. Vodafone Spain and Vodafone Italy are treated as discontinued operations and excluded from the continuing-operations series. The annual report notes that prior periods were restated for the new shape of the Group and for the Scope 3 methodology. [VODAFONE-AR-2025, pp. 7, 36]

**Method.** GHG Protocol. Scope 2 is reported on both market-based and location-based bases; the table uses the market-based method and the location column is `n.d.` because the cited tables print location-based Scope 2 only for the Group including discontinued operations (1.95 MtCO2e in FY24 and 2.07 MtCO2e in FY25), while continuing operations are given only as a combined Scope 1+2 location-based figure (2.17 MtCO2e in FY25). [VODAFONE-AR-2025, p. 41] Scope 3 is calculated with a spend-based and product-specific hybrid for purchased goods and transport, and with modelled data from Vodafone's carbon accounting process. All 15 categories are assessed; the company does not publish a full category table in the annual report. [VODAFONE-ESG-2025, Scope 3 methodology, p. 12]

**Source and page.** The three-year table is [VODAFONE-AR-2025, p. 7]; the FY25 narrative and the Category 15 share are [VODAFONE-AR-2025, p. 36]. The 2025 ESG Addendum and methodology give the category and calculation detail. [VODAFONE-ESG-2025, pp. 9-12]

**GSMA comparison.** Scope 3 is 96.1% of the continuing-operations footprint, against 73% for the GSMA aggregate [GSMA-MNZ-2026, p. 14]. Vodafone does not disclose Category 1 and Category 2 shares in the annual report, so its Category 1+2 share cannot be compared with the GSMA's 52%. Category 15 (investments) is 23% of Scope 3, above the GSMA's approximate 10% where Category 15 applies [GSMA-MNZ-2026, p. 33]. The company says the investment share makes total Scope 3 sensitive to equity stakes, especially in India.

**Caveat.** The 96.1% share is higher than in FY23 because Scope 1+2 fell faster than Scope 3, not because Scope 3 rose. The company's own comparison is affected by the disposal of Spain and Italy and by the restatement of prior years.

## Telefónica

| Year | Scope 3 (tCO2e) | Scope 1+2 market (tCO2e) | Scope 2 location (tCO2e) | Total market (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| 2023 | 1,970,583 | 337,119 | 1,036,537 | 2,307,702 | 85.4% | [TELEFONICA-AR-2023, p. 113] |
| 2024 | 2,775,774 | 150,500 | 721,983 | 2,926,275 | 94.9% | [TELEFONICA-AR-2025, p. 103] |
| 2025 | 2,800,109 | 129,432 | 705,207 | 2,929,541 | 95.6% | [TELEFONICA-AR-2025, p. 103] |

**Perimeter.** The 2023 inventory uses operational control and five material categories: 1, 2, 3, 6 and 11. Category 15 is calculated separately and is outside the 2023 headline. The 2024 column was restated in the 2025 report after a new 15-category screening and divestments; it uses the same operational-control approach as 2023 but a wider significant-category set. The 2025 inventory uses financial control and nine significant categories: 1, 2, 3, 4, 6, 7, 11, 13 and 15. Categories 5, 12 and 14 are reported separately but excluded from the 2025 headline. [TELEFONICA-AR-2025, pp. 100-104; TELEFONICA-AR-2023, p. 113] [TELEFONICA-AENOR-2025, p. 2]

**Method.** GHG Protocol Corporate Standard and Corporate Value Chain Standard, with ITU/GeSI/GSMA telecom guidance. Category 1 and 2 use a hybrid of supplier-specific data and spend-based factors; Category 11 and 13 use device counts, energy use and country grid factors. Scope 2 is dual-reported; the table uses the market-based result. The 2025 report says 62% of Scope 3 was calculated with primary data (38% estimated or modelled). [TELEFONICA-AR-2025, pp. 100-105]

**Source and page.** 2025 and restated 2024: [TELEFONICA-AR-2025, p. 103]. 2023: [TELEFONICA-AR-2023, p. 113]. Location-based Scope 2 is 1,036,537 tCO2e for 2023 [TELEFONICA-AR-2023, p. 113], and 721,983 tCO2e for 2024 and 705,207 tCO2e for 2025 [TELEFONICA-AR-2025, p. 103]. The 2025 report does not restate 2023 to the 2025 financial-control and nine-category basis, so the three rows are not a like-for-like series.

**GSMA comparison.** Scope 3 is 95.6% of the market-based footprint, against 73% for the GSMA aggregate [GSMA-MNZ-2026, p. 14]. Category 1 is 65.4% and Category 2 is 14.0%, so Category 1+2 is 79.4%, against the GSMA's approximate 52% [GSMA-MNZ-2026, p. 33]. Category 13 is 10.8% and Category 11 is 2.9%; the company moved customer-premises equipment emissions into downstream leased assets. Category 15 is 0.8%. The very high Category 1 share reflects the weight of network and device purchasing and a narrower operational footprint than the GSMA average.

**Caveat.** The 2025 headline excludes 17,830 tCO2e in categories 5, 12 and 14; including them gives a gross Scope 3 of 2,817,939 tCO2e and a total of 2,947,371 tCO2e (D) [TELEFONICA-AENOR-2025, p. 9]. The 2023 headline excludes Category 15 (35,060 tCO2e); including it gives 2,005,643 tCO2e (D) [TELEFONICA-AR-2023, p. 113]. Do not compare the 2023 and 2025 shares without these boundary changes.

## Orange

| Year | Scope 3 (tCO2e) | Scope 1+2 market (tCO2e) | Scope 2 location (tCO2e) | Total market (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| 2023 | 4,742,048 | 981,036 | 1,063,777 | 5,723,084 | 82.9% | [ORANGE-URD-2025, pp. 381-382] |
| 2024 | 4,330,724 | 1,030,064 | 1,104,385 | 5,360,789 | 80.8% | [ORANGE-URD-2025, pp. 381-382] |
| 2025 | 4,054,932 | 851,608 | 1,025,455 | 4,906,540 | 82.6% | [ORANGE-URD-2025, pp. 381-382] |

**Perimeter.** Financial control, covering all financially consolidated subsidiaries. The 2023 and 2024 figures are restated for the deconsolidation of Orange Energia at the end of June 2025; the restated Group totals equal the digital-sector totals. Scope 3 reporting covers 100% of consolidated revenue. [ORANGE-URD-2025, pp. 381-392]

**Method.** GHG Protocol, supplemented by ITU L.1420 and the ITU/GSMA/GeSI Scope 3 guide. The assessed set is 10 categories: 1, 2, 3, 4, 5, 6, 7, 9, 11 and 13. Categories 8, 10, 12, 14 and 15 are not quantified as not material or not applicable. Market-based Scope 2 is the headline basis; location-based Scope 2 is also reported. The 2025 report says 79% of Scope 3 was calculated with primary data. [ORANGE-URD-2025, pp. 382-392]

**Source and page.** The three-year E1-6 table is [ORANGE-URD-2025, pp. 381-382]; the category values are on p. 383; the method and boundary text is at pp. 388-392. The by-scope table on p. 383 prints location-based Scope 2 of 1,063,777 tCO2e for 2023, 1,104,385 tCO2e for 2024 and 1,025,455 tCO2e for 2025. [ORANGE-URD-2025, p. 383]

**GSMA comparison.** Scope 3 is 82.6% of the market-based footprint, against 73% for the GSMA aggregate [GSMA-MNZ-2026, p. 14]. Category 1 is 52.0% and Category 2 is 22.4%, so Category 1+2 is 74.4%, against the GSMA's approximate 52% [GSMA-MNZ-2026, p. 33]. Category 11 is 5.0% and Category 13 is 8.4%. Category 15 is not quantified. The mix is closer to the GSMA aggregate than Deutsche Telekom's or Telefónica's, but Category 2 is still above the GSMA's 15%.

**Caveat.** Orange Energia is outside the 2025 perimeter. The 2023 and 2024 figures are restated and therefore differ from the figures first published in the 2024 report. Use the restated series in the table for a consistent comparison; do not splice it onto the earlier edition.

## BT Group

| Fiscal year | Scope 3 (tCO2e) | Scope 1+2 location (tCO2e) | Scope 2 location (tCO2e) | Total (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| FY23 | 3,360,519 | 681,719 | n.d. | 4,042,238 (D) | 83.1% | [BT-AR-2025, p. 71] |
| FY24 | 3,132,656 | 680,353 | n.d. | 3,813,009 (D) | 82.2% | [BT-AR-2025, p. 71] |
| FY25 | 2,853,536 | 649,572 | n.d. | 3,503,108 | 81.5% | [BT-AR-2025, p. 71] |

**Perimeter.** BT Group's wholly owned and joint operations and subsidiaries, with a fiscal year ending 31 March. The reported set is 11 categories: 1-8 and 11-13. Categories 9 and 10 are not applicable; Category 14 is excluded as too small; Category 15 is excluded because most investee emissions are already in Scopes 1 and 2. [BT-METHOD-2025, p. 1; BT-SCOPE3-2025, p. 5]

**Method.** GHG Protocol Corporate Standard and Corporate Value Chain Standard. Scope 2 is dual-reported; BT's headline and target use the location-based method, which is why the table uses location-based Scope 1+2. Category 1 and 2 are primarily spend-based EEIO estimates refined with supplier CDP data and product life-cycle assessments; the other categories use process or hybrid methods. [BT-AR-2025, p. 71; BT-SCOPE3-2025, pp. 2-5]

**Source and page.** The three-year table is [BT-AR-2025, p. 71]; the FY25 total is printed in Table 5 at [BT-AR-2025, p. 70] and the category table is [BT-CRP-2025, pp. 7-8, not verified in this pass]. The table prints location-based Scope 2 only as UK and non-UK columns (FY23 441,713 + 56,121; FY24 458,247 + 60,770; FY25 443,863 + 59,111 tCO2e), with no worldwide Scope 2 total, so the column stays `n.d.` rather than summing the two regions. [BT-AR-2025, p. 71] BT says Scope 3 is 81% of its end-to-end footprint. [BT-SCOPE3-2025, p. 2]

**GSMA comparison.** Scope 3 is 81.5% of the location-based footprint, against 73% for the GSMA aggregate [GSMA-MNZ-2026, p. 14]. The GSMA figure uses market-based Scope 2, so BT's like-for-like market-based share is 85.3% (D): 2,853,536 / (2,853,536 + 489,938) [BT-ESG-2025, p. 10]. The category table gives absolute values: Category 1 is 1,862,225 tCO2e, Category 2 is 225,138 tCO2e and Category 1+2 is 2,087,363 tCO2e, against the GSMA's approximate 37%, 15% and 52% of Scope 3 [BT-CRP-2025, pp. 7-8, not verified in this pass] [GSMA-MNZ-2026, p. 33]. Category 11 is 207,907 tCO2e and Category 13 is 220,544 tCO2e; Category 15 is zero in the reported set. **Category not verifiable: the publisher serves the 2026 edition.** The 2025 Carbon Reduction Plan could not be retrieved at the review date, so the card publishes the absolute values recorded in the earlier check and no category shares. BT's Category 2 value is unusually low and its Category 1 value unusually high; much upstream transport is counted inside Category 1 rather than Category 4.

**Caveat.** The FY25 figures above are from the FY25 Annual Report. BT's FY26 report, published in June 2026, restates FY25 to 2,691,172 tCO2e Scope 3, 654,765 tCO2e Scope 1+2 location-based and 3,345,937 tCO2e total [BT-AR-2026, p. 71]. The restatement is not carried back to FY23 or FY24, so the three-year series in this card uses the FY25 report vintage. The latest FY25 point is the FY26 restatement; do not mix the two.

## TIM

TIM S.p.A. (Telecom Italia) reports a consolidated Group inventory; no standalone TIM S.p.A. Scope 3 figure was found in the reports used here. The 2023 row is the pre-NetCo perimeter; the 2024 and 2025 rows are post-NetCo.

| Year | Scope 3 (tCO2e) | Scope 1+2 market (tCO2e) | Scope 2 location (tCO2e) | Total market (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| 2023 | 1,928,756 | 336,687 | 408,431 | 2,265,443 | 85.1% | [TIM-SR-2023, p. 141] |
| 2024 | 2,170,925 | 152,944 | 350,081 | 2,323,869 | 93.4% | [TIM-AR-2025, p. 188] |
| 2025 | 2,202,376 | 31,853 | 302,249 | 2,234,229 | 98.6% | [TIM-AR-2025, p. 188] |

**Perimeter.** The 2023 inventory covers TIM S.p.A. and the companies consolidated line by line at 31 December 2023, before the disposal of FiberCop/NetCo; it reports only Categories 1, 2 and 11. The 2024 inventory is the post-NetCo Group; the 2024 row uses the 2025-report restatement, which covers 13 categories after adding Categories 4, 5, 6, 7, 9, 13, 14 and 15 to the five first reported. The 2025 inventory covers the same 13 categories, excluding Categories 8 and 10 as not relevant. Scope 1 and 2 are split by financial and operational control. [TIM-SR-2023, p. 141] [TIM-AR-2025, pp. 188-193]

**Method.** The 2023 report uses the Global Reporting Initiative (GRI) standards and the GHG Protocol. Categories 1 and 2 are spend-based with Eurostat NACE factors; Category 11 uses sell-out data and manufacturer life-cycle data. The 2024 and 2025 reports follow the Corporate Sustainability Reporting Directive (CSRD), Italian Legislative Decree 125/24 and the European Sustainability Reporting Standards applicable to those years, which are the 2023 set; the revised ESRS (2026) apply from FY2027 and do not retroactively change these figures `[ESRS-2026-1563, Art. 2]`. They use the GHG Protocol Corporate Standard and Scope 3 Standard. Categories 1 and 2 remain spend-based, with the average-data method for devices; Category 3 is activity-based; Category 11 uses the product-use method. Scope 2 is market-based in the table. [TIM-SR-2023, p. 141] [TIM-AR-2025, pp. 191-193]

**Source and page.** 2023: [TIM-SR-2023, p. 141]. 2024 restated and 2025: [TIM-AR-2025, p. 188]; location-based Scope 2 is 408,431 tCO2e for 2023 (408,430.773 tCO2e; 408,430,773 kgCO2eq printed) [TIM-SR-2023, p. 140], and 350,081 tCO2e for 2024 and 302,249 tCO2e for 2025 (350,081.45 and 302,249.37 printed) [TIM-AR-2025, p. 188]. The category table is [TIM-AR-2025, p. 193]. The 2024 report first published 2,025,399.85 tCO2e for Scope 3 with five categories [TIM-AR-2024, p. 193]; the 2025 report restates it to 2,170,925.37 tCO2e with 13 categories. The increase is the eight added categories; the five original categories were not restated. [TIM-AR-2025, pp. 188-190]

**GSMA comparison.** Scope 3 is 98.6% of the market-based footprint, against 73% for the GSMA aggregate [GSMA-MNZ-2026, p. 14]. Category 1 is 71.0% of Scope 3, Category 2 is 14.1% and Category 1+2 is 85.1%, against the GSMA's approximate 37%, 15% and 52% [GSMA-MNZ-2026, p. 33]. Category 11 is 7.0%, Category 13 is 2.9% and Category 15 is 1.0%. The very high Category 1 share reflects the weight of network and device procurement and the narrow post-NetCo operational footprint.

**Caveat.** The three rows are not a like-for-like series. 2023 covers three categories and includes the pre-NetCo perimeter; 2024 is the 2025-report restatement to 13 categories; 2025 covers 13 categories but excludes 8 and 10. The 2025 Scope 1+2 value is 31,853 tCO2e, far below 2024, so the rise in the Scope 3 share is not evidence of a rising Scope 3 trend. Do not splice the 2024 first-published figure onto the 2025 restatement. [TIM-AR-2025, pp. 188-190] [TIM-AR-2025, p. 193]

## AT&T

| Year | Scope 3 (tCO2e) | Scope 1+2 market (tCO2e) | Scope 2 location (tCO2e) | Total market (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| 2023 | 11,004,731 | 4,228,354 | 4,816,513 | 15,233,085 | 72.24% | [ATT-2025, p. 13; KPI table] |
| 2024 | 8,540,371 | 4,148,777 | 4,479,117 | 12,689,148 | 67.30% | [ATT-2025, p. 13; KPI table] |
| 2025 | 7,831,937 | 3,834,951 | 4,553,005 | 11,666,888 | 67.13% | [ATT-2025, p. 13; KPI table] |

**Perimeter.** AT&T Inc. reports global operations under operational control, with network operations in the United States and Mexico and business customers worldwide. The 2025 Scope 3 table covers Categories 1, 2, 3, 4+9, 5, 6, 7, 11, 13 and 15; Categories 8, 10, 12 and 14 are not in the 2025 table. [ATT-GHG-2025, pp. 2, 9]

**Method.** GHG Protocol Corporate Standard, Scope 2 Guidance and Corporate Value Chain Standard. Operational control; Scope 2 market-based; Scope 3 uses supplier-specific, spend-based and activity data; the inventory applies IPCC AR6 global warming potentials where available and AR5 otherwise. [ATT-GHG-2025, pp. 2-3, 7]

**Source and page.** The exact 2023-2025 figures are in the Corporate Responsibility KPIs table linked from [ATT-2025, KPI table], which also prints location-based Scope 2 of 4,816,513 tCO2e for 2023, 4,479,117 tCO2e for 2024 and 4,553,005 tCO2e for 2025 [ATT-2025, KPI table]; the 2025 Sustainability Update prints the same series at million precision and the 2025 total on p. 13 [ATT-2025, p. 13]. The KPI table carries the 2024 restatement; the update says the 2024 value was restated for a data-methodology adjustment. [ATT-2025, p. 13]

**GSMA comparison.** Scope 3 is 67.1% of the market-based footprint, below the GSMA aggregate of 73% [GSMA-MNZ-2026, p. 14]. Category 1 is 36.2% of Scope 3 and Category 2 is 28.3%, so Category 1+2 is 64.5%, against the GSMA's approximate 37%, 15% and 52% [GSMA-MNZ-2026, p. 33]. Category 13 is 9.5%, Category 11 is 4.2% and Category 15 is 0.2%. AT&T is the only company in this set below the GSMA share because its Scope 1+2 is 3.835 MtCO2e, 32.9% of the footprint, reflecting fleet and purchased electricity.

**Caveat.** Scope 3 fell from 11.005 MtCO2e in 2023 to 8.540 MtCO2e in 2024 and 7.832 MtCO2e in 2025, but 2024 was restated for a methodology adjustment, so the first step is not a pure reduction. The 2025 category lines sum to 7,831,938 tCO2e, one tonne above the reported total. [ATT-2025, KPI table]

## Verizon

| Year | Scope 3 (tCO2e) | Scope 1+2 market (tCO2e) | Scope 2 location (tCO2e) | Total market (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| 2023 | 15,124,184 | 2,464,848 | 3,511,076 | 17,589,032 (D) | 85.99% | [VERIZON-2024, p. 18] |
| 2024 | 13,743,238 | 1,724,394 | 3,596,917 | 15,467,632 (D) | 88.85% | [VERIZON-2024, p. 18] |
| 2025 | 11,999,234 | 1,162,229 | 3,335,994 | 13,161,463 (D) | 91.17% | [VERIZON-2025, p. 1] |

**Perimeter.** Verizon Communications Inc., consolidated, on a calendar year. The 2025 inventory excludes Frontier Communications Parent, Inc., acquired in January 2026. Scope 3 covers Categories 1-7, 9, 11 and 12; Categories 8, 10, 13 and 14 are not applicable and Category 15 is not calculated. [VERIZON-2025, pp. 1, 3; VERIZON-2024, p. 18]

**Method.** GHG Protocol Corporate Standard, Scope 2 Guidance and Corporate Value Chain Standard. Scope 2 is market-based in the table; Scope 3 uses spend-based and supplier-specific data for purchased goods and capital goods, with activity data for the other categories. The 2025 schedule received limited assurance from Ernst & Young LLP. [VERIZON-2025, pp. 1-3; VERIZON-2024, p. 18]

**Source and page.** 2023 and 2024: [VERIZON-2024, p. 18]. 2025: [VERIZON-2025, p. 1]; location-based Scope 2 is 3,511,076 tCO2e for 2023 and 3,596,917 tCO2e for 2024 [VERIZON-2024, p. 18], and 3,335,994 tCO2e for 2025 [VERIZON-2025, p. 3]. The Scope 3 category schedule is [VERIZON-2025, p. 3]. The 2025 report recalculated the 2019 baseline to 18,189,022 tCO2e after emission-factor and boundary updates, but it does not restate 2023 or 2024. [VERIZON-2025, pp. 3-4]

**GSMA comparison.** Scope 3 is 91.2% of the market-based footprint, against 73% for the GSMA aggregate [GSMA-MNZ-2026, p. 14]. Category 1 is 71.0% of Scope 3 and Category 2 is 4.3%, so Category 1+2 is 75.3%, against the GSMA's approximate 37%, 15% and 52% [GSMA-MNZ-2026, p. 33]. Category 11 is 18.6%; Category 15 is not calculated. The very high Category 1 share reflects network, device and services procurement.

**Caveat.** The series mixes the 2024 report for 2023-2024 with the 2025 assurance schedule for 2025. Scope 1+2 fell from 2.465 MtCO2e in 2023 to 1.162 MtCO2e in 2025, so part of the rising Scope 3 share is a smaller denominator, not a rising Scope 3 total. Frontier is outside all three years. [VERIZON-2025, p. 1; VERIZON-2024, p. 18]

## T-Mobile US

| Year | Scope 3 (tCO2e) | Scope 1+2 market (tCO2e) | Scope 2 location (tCO2e) | Total market (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| 2023 | 5,747,794 | 289,364 | n.v. | 6,037,157 | 95.21% | [TMOBILE-2025, p. 3] |
| 2024 | 5,073,675 | 251,298 | n.v. | 5,324,973 | 95.28% | [TMOBILE-2025, p. 3] |
| 2025 | 4,991,221 | 94,243 | 2,618,452 | 5,085,464 | 98.15% | [TMOBILE-2025, p. 3] |

**Perimeter.** T-Mobile US, Inc., consolidated, on a calendar year. All years are recast for the 2025 acquisitions of Ka'ena, Vistar Media, Blis and UScellular's wireless operations, and 2025 also reflects the Lumos and Metronet joint ventures. Scope 3 covers Categories 1-7, 9, 11, 12 and 15; Categories 8, 10, 13 and 14 are not reported. [TMOBILE-2025, p. 3]

**Method.** GHG Protocol. Scope 2 is market-based in the table and location-based alongside it. Category 11 is split into direct and indirect use-phase emissions; the data table reports each Scope 3 category separately. All years were recast to the 2025 organizational boundary. [TMOBILE-2025, p. 3]

**Source and page.** The three-year environmental table is [TMOBILE-2025, p. 3]; the recast note and the renewable-procurement note are on the same page. The 2025 location-based Scope 2 value, 2,618,452 tCO2e, was read from that table in the earlier verification pass. The 2023 and 2024 cells are `n.v.` because the publisher's PDF returned HTTP 403 to automated retrieval in this pass, so no value could be read for those years; they are not inferred from the 2025 figure or from any other company's disclosure. The 2023 total is printed as 6,037,157 tCO2e, one tonne below the sum of its printed components; the table uses the reported total. [TMOBILE-2025, p. 3]

**GSMA comparison.** Scope 3 is 98.1% of the market-based footprint, against 73% for the GSMA aggregate [GSMA-MNZ-2026, p. 14]. Category 1 is 32.4% of Scope 3 and Category 2 is 20.8%, so Category 1+2 is 53.2%, close to the GSMA's 52% [GSMA-MNZ-2026, p. 33]. Category 11 is 31.9% and Category 15 is 0.6%; the large use-phase share reflects sold devices and equipment.

**Caveat.** Market-based Scope 2 is zero in 2025 because renewable electricity procurement was extended to all consolidated subsidiaries; location-based Scope 2 is 2,618,452 tCO2e. The 98.1% share is therefore inflated by a zero market-based denominator and is not comparable with a location-based share. The 2024 and 2023 market-based figures include acquired businesses that were not covered by the renewable procurement in those years. [TMOBILE-2025, p. 3]

## Cellnex

| Year | Scope 3 (tCO2e) | Scope 1+2 market (tCO2e) | Scope 2 location (tCO2e) | Total market (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| 2023 | 414,709 | 42,227 | 346,207 | 456,936 | 90.76% | [CELLNEX-2024, p. 186] |
| 2024 | 803,745 | 20,541 | 331,703 | 824,286 | 97.51% | [CELLNEX-2025, p. 101] |
| 2025 | 603,073 | 5,165 | 288,926 | 608,238 | 99.15% | [CELLNEX-2025, p. 101] |

**Perimeter.** Cellnex Telecom, S.A. Group, a tower and telecom-infrastructure company, on a calendar year. The 2025 report excludes Austria, Ireland and MBA Datacenters and restates 2024 and 2020 to that perimeter; 2023 is the 2024-report value and is not restated. Scope 3 covers Categories 1, 2, 3, 6, 7, 8, 13 and 15; it does not report Category 11. [CELLNEX-2025, p. 101; CELLNEX-2024, p. 186]

**Method.** ISO 14064-1:2018 and the GHG Protocol. Scope 2 is market-based in the table; location-based Scope 2 is 288,926 tCO2e in 2025. The inventory received limited assurance from TÜV Rheinland. [CELLNEX-2025, p. 101]

**Source and page.** 2025 and restated 2024: [CELLNEX-2025, p. 101]. 2023: [CELLNEX-2024, p. 186]. Location-based Scope 2 is 346,207 tCO2e for 2023 (346,206.87 printed) [CELLNEX-2024, p. 186], and 331,703 tCO2e for 2024 and 288,926 tCO2e for 2025 [CELLNEX-2025, p. 101]. The 2023 source reports 5,088.03, 37,139.14 and 414,708.87 tCO2e; the table rounds them to the nearest tonne. The 2024 report first published 297,577.28 tCO2e for 2024; the 2025 report restates it to 803,745 tCO2e. [CELLNEX-2024, p. 186; CELLNEX-2025, p. 101]

**Restatement.** The 2024 Scope 3 figure exists in two published versions and both are kept here. **297,577.28 tCO2e**, published in 2025 in the 2024 Integrated Annual Report, is the original; **803,745 tCO2e**, published in 2026 in the 2025 Integrated Annual Report, is the restatement that follows the perimeter change described above. The table's 2024 row carries the 2026 value because that is the version a reader comparing 2024 with 2025 needs; the restated figure, 2.7 times the original, is a boundary and method effect and is not a reduction or an increase in emissions. A reader working from a 2025 filing will still meet the original, so it is recorded here rather than replaced. [CELLNEX-2024, p. 186; CELLNEX-2025, p. 101]

**GSMA comparison.** Scope 3 is 99.2% of the market-based footprint, against 73% for the GSMA aggregate [GSMA-MNZ-2026, p. 14]. Category 1 is 9.0% of Scope 3 and Category 2 is 64.0%, so Category 1+2 is 73.0%, against the GSMA's approximate 37%, 15% and 52% [GSMA-MNZ-2026, p. 33]. Category 8 is 12.7%, Category 13 is 7.9% and Category 15 is 0.3%; there is no Category 11. The mix reflects tower construction and leased-site assets, not a mobile operator's device and network footprint.

**Caveat.** The three rows are not a like-for-like series. 2023 is on the 2024-report perimeter; 2024 is the 2025-report restatement; 2025 is on the 2025 perimeter. The jump from 456,936 tCO2e in 2023 to 824,286 tCO2e in 2024 is a boundary and method change, not a trend. The 2023 share is 90.8%, not the 99.2% of 2025. [CELLNEX-2025, p. 101; CELLNEX-2024, p. 186]

## Equinix

| Year | Scope 3 (tCO2e) | Scope 1+2 market (tCO2e) | Scope 2 location (tCO2e) | Total market (tCO2e) | Scope 3 share | Locator |
|---|---:|---:|---:|---:|---:|---|
| 2023 | 1,234,100 | 274,000 | 2,536,000 | 1,508,100 | 81.83% | [EQUINIX-2025, p. 3] |
| 2024 | 1,441,900 | 273,200 | 2,482,200 | 1,715,100 (D) | 84.07% | [EQUINIX-2025, p. 3] |
| 2025 | 1,623,900 | 264,200 | 2,478,700 | 1,888,100 | 86.01% | [EQUINIX-2025, p. 3] |

**Perimeter.** Equinix, Inc., global colocation and data-centre operations, on a calendar year. The 2025 Data Summary reports Scope 1, Scope 2 location-based and market-based, and Scope 3 market-based; it does not publish a Scope 3 category table. Values are rounded to the nearest 100 tCO2e. The company updated its GHG boundary in 2025, and the adjustments explain small differences from earlier editions. [EQUINIX-2025, p. 3]

**Method.** GHG Protocol, with market-based Scope 2 in the table. The 2025 report says emissions are assured to ISO 14064-3:2019; about 46% of Scope 3 is upstream supplier activity related to purchased goods and services. The 2025 report gives more precise 2025 values than the rounded Data Summary. [EQUINIX-REPORT-2025, pp. 14, 20]

**Source and page.** The three-year table is [EQUINIX-2025, p. 3], which prints location-based Scope 2 of 2,536,000 tCO2e for 2023, 2,482,200 tCO2e for 2024 and 2,478,700 tCO2e for 2025. [EQUINIX-2025, p. 3] The Data Summary prints Scope 1+2 subtotals of 273,970 tCO2e (2023), 273,263 tCO2e (2024) and 264,179 tCO2e (2025), while each component is rounded to the nearest 100 tCO2e; the card keeps the sum of the rounded components, 274,000, 273,200 and 264,200 tCO2e. The 2024 derived total is therefore 100 tCO2e below the printed 1,715,200 tCO2e: each figure was rounded before addition, so the difference is a rounding effect, not a missing emission. The 2025 report gives 30,161 tCO2e Scope 1, 234,018 tCO2e Scope 2 market-based, 1,623,917 tCO2e Scope 3 and 1,888,096 tCO2e total for 2025 [EQUINIX-REPORT-2025, p. 14].

**GSMA comparison.** Scope 3 is 86.0% of the market-based footprint, against 73% for the GSMA aggregate [GSMA-MNZ-2026, p. 14]. The Data Summary does not publish Category 1, 2 or 15 shares, so no category comparison is possible. The 2025 report's 46% upstream supplier share is not a Category 1+2 share and should not be compared with the GSMA's 52% [EQUINIX-REPORT-2025, p. 20].

**Caveat.** The data summary rounds each figure independently; the 2025 report is more precise. The 2024 total in the table is derived from the printed components because the printed total is 100 tCO2e higher, and the printed Scope 1+2 subtotals are listed under Source and page. The series is otherwise on the 2025 boundary, but the 2023 and 2024 values are rounded and the company does not disclose a category table in this source. [EQUINIX-2025, p. 3; EQUINIX-REPORT-2025, p. 14]

## Comparison with the GSMA shares

The GSMA aggregate for 2024 is 115 MtCO2e operational, 310 MtCO2e Scope 3 and a 27%/73% split [GSMA-MNZ-2026, p. 14]. The operational figure is Scope 1 + Scope 2 **market-based**, so the ten companies that report market-based Scope 2 are on the same Scope 2 basis as the aggregate. BT's headline is location-based; its market-based share is 85.3% (D) [BT-ESG-2025, p. 10]. The GSMA's approximate Scope 3 category shares are 37% for Category 1, 15% for Category 2 and 52% for Category 1+2; it also reports about 10% each for Categories 8 and 15 where they apply, and more than 70% across Categories 1, 2, 3 and 11 [GSMA-MNZ-2026, p. 33].

| Company | Year | Scope 3 (Mt) | Scope 3 share* | Cat. 1 | Cat. 2 | Cat. 1+2 | Cat. 15 |
|---|---|---:|---:|---:|---:|---:|---:|
| GSMA aggregate | 2024 | 310 | 73% | 37% | 15% | 52% | ~10% where applicable |
| Deutsche Telekom | 2025 | 8.507 | 97.3% | 36.0% | 21.6% | 57.6% | 1.3% |
| Vodafone | FY25 | 6.61 | 96.1% | n.d. | n.d. | n.d. | 23.0% |
| Telefónica | 2025 | 2.800 | 95.6% | 65.4% | 14.0% | 79.4% | 0.8% |
| Orange | 2025 | 4.055 | 82.6% | 52.0% | 22.4% | 74.4% | n.d. |
| BT Group | FY25 | 2.854 | 81.5% (85.3% market) | n.v. | n.v. | n.v. | n.v. |
| TIM | 2025 | 2.202 | 98.6% | 71.0% | 14.1% | 85.1% | 1.0% |
| AT&T | 2025 | 7.832 | 67.1% | 36.2% | 28.3% | 64.5% | 0.2% |
| Verizon | 2025 | 11.999 | 91.2% | 71.0% | 4.3% | 75.3% | n.c. |
| T-Mobile US | 2025 | 4.991 | 98.1% | 32.4% | 20.8% | 53.2% | 0.6% |
| Cellnex | 2025 | 0.603 | 99.2% | 9.0% | 64.0% | 73.0% | 0.3% |
| Equinix | 2025 | 1.624 | 86.0% | n.d. | n.d. | n.d. | n.d. |

\* Market-based Scope 2 for every company except BT; BT is shown on its location-based headline, with the market-based equivalent in brackets. The GSMA aggregate is market-based. n.d. = not disclosed in the cited source; n.c. = not calculated; n.v. = category values not verifiable in this pass. BT's absolute category values are in the BT card: the publisher serves the 2026 edition of the Carbon Reduction Plan, so the 2025 category table could not be retrieved at the review date.

Ten of the eleven companies report a higher Scope 3 share than the GSMA's 73%; AT&T is below it at 67.1%. Every company that discloses a Category 1+2 split is above the GSMA's 52%. That is not evidence that the GSMA is wrong. The GSMA figure is a weighted aggregate of 116 operators with different business models, and its 2024 data are one year older than the company cards. A company with a small owned network, a large procurement base, a large investment portfolio or a wider value-chain boundary will sit above the aggregate; a company with a large operational footprint, such as AT&T's fleet and purchased electricity, can sit below it.

The category mix is more informative than the total share:

- **Deutsche Telekom** is close to the GSMA on Category 1 (36.0% against 37%), but its Category 2 share is higher (21.6% against 15%) and its Category 15 share is much lower (1.3% against about 10% where applicable).
- **Vodafone** stands out for Category 15 at 23% of Scope 3. Its total share is also the fifth highest, but the company does not publish Category 1 and 2 shares, so no upstream comparison is possible.
- **Telefónica** has the third-highest Category 1 share (65.4%) and the second-highest Category 1+2 share (79.4%). Its Category 11 share is only 2.9% because customer-premises equipment is counted in Category 13 (10.8%).
- **Orange** has a Category 2 share of 22.4%, above the GSMA's 15%; Deutsche Telekom is just above it at 21.6%, while TIM (14.1%) and Telefónica (14.0%) are closest to the GSMA's 15%. Orange's Category 1 is 52.0% and Category 1+2 is 74.4%.
- **BT Group** publishes absolute category values (Category 1 1,862,225 tCO2e, Category 2 225,138 tCO2e, Category 1+2 2,087,363 tCO2e) but no verifiable shares in this pass: the publisher serves the 2026 edition of the Carbon Reduction Plan. The absolute split still shows a low Category 2 and a high Category 1, because much upstream transport is counted inside Category 1 rather than Category 4.
- **TIM** shares the highest Category 1 share (71.0%, level with Verizon) and has a Category 1+2 share of 85.1%. Its Category 2 share (14.1%) is close to the GSMA's 15%, but the post-NetCo operational footprint is small and the 2023 row is not comparable.
- **AT&T** is the only company below the GSMA total share (67.1%). Its Category 1 (36.2%) is close to the GSMA's 37%, but Category 2 is 28.3%, almost double the GSMA's 15%, and Category 13 is 9.5%. Its Scope 1+2 is 32.9% of the footprint, against 27% for the GSMA.
- **Verizon** has a Category 1 share of 71.0% and a Category 1+2 share of 75.3%, with Category 11 at 18.6%. Category 15 is not calculated, so its Scope 3 total is not directly comparable with companies that include investments.
- **T-Mobile US** has the highest Category 11 share (31.9%) and a Category 1+2 share of 53.2%, close to the GSMA's 52%. Its 98.1% total share is inflated by a zero market-based Scope 2 denominator, not by a zero operational footprint.
- **Cellnex** has the highest Category 2 share (64.0%) and the lowest Category 1 share (9.0%) in the set. Its Category 8 (12.7%) and Category 13 (7.9%) reflect leased tower sites, and it reports no Category 11. It is a tower company, not a mobile operator.
- **Equinix** is the only company in the set without published Category 1, 2 or 15 shares in the source used here. Its 86.0% total share is comparable with the GSMA at the total level only; its 46% upstream supplier share is not a Category 1+2 share.

The comparison also exposes definitional differences that a reader should not smooth away:

- Telefónica changes consolidation approach from operational control in 2023 to financial control in 2025 and changes its significant-category set; 2023 is not restated to the 2025 basis.
- Orange restates 2023 and 2024 after deconsolidating Orange Energia.
- BT uses location-based Scope 2 for its headline, while the other ten use market-based Scope 2. This affects the denominator of the Scope 3 share.
- Vodafone reports continuing operations only, after treating Spain and Italy as discontinued.
- AT&T restated 2024 for a methodology adjustment; the exact 2023-2025 values are in the KPI table, while the PDF prints the series at million precision.
- Verizon mixes the 2024 report for 2023-2024 with the 2025 assurance schedule for 2025; the 2019 baseline was recalculated in 2025, but 2023 and 2024 were not restated. Frontier is outside the 2025 perimeter.
- T-Mobile US recast all years for 2025 acquisitions and extended renewable electricity procurement to consolidated subsidiaries in 2025, which is why market-based Scope 2 is zero.
- Cellnex restated 2024 but not 2023, so its three-year series is not like-for-like.
- Equinix rounds its data summary to the nearest 100 tCO2e and updated its GHG boundary in 2025; its 2024 total is derived from rounded components.
- Category 15 is not quantified by Orange, is zero in BT's reported set, is not calculated by Verizon and is 23% at Vodafone. Equinix does not publish a category table in its data summary. A comparison of Category 15 shares across the eleven would be meaningless without those boundary notes.

## What the cards do not establish

The cards verify that the reported numbers appear at the cited page or table and that the percentages follow from the reported values. They do not verify the emission factors, activity data or models behind those numbers, and they do not reproduce each company's assurance opinion. The figures are company-reported estimates; limited assurance covers the reporting process, not every input. The cards report each company's own target statement and progress figures, but they do not independently assess progress, verify target ambition or judge whether a target is science-based. They also do not avoid double counting across companies or create a peer group with a common boundary. For a filing or a board paper, use the company report and its assurance statement, and state the perimeter and method alongside the number.
