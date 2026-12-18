---
id: S3-TEL-01
title: "Scopes, boundaries and consolidation"
level: foundational
scope3_categories: [1, 2, 3, 8, 13, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: []
key_sources: [GHGP-CORP, GHGP-S2, GHGP-S3, GHGP-CS-P1-2025, GHGP-ISO-2026, GHGP-S3-ISO-2026, ITU-L1450, ITU-SUP57, ITU-SUP64, NGMN-ESR, CKH-GHG, SBTI-CNZS, GHGP-S3-P1-2026]
last_reviewed: 2026-12-11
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

The Corporate Standard requires the consolidation approach to be disclosed together with the inventory. `[GHGP-CORP, ch. 9]`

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

The base year is the reference for targets and progress. Under the SBTi Corporate Net-Zero Standard the base year must not be earlier than 2015, and Scope 1 and 2 targets must share a base year; Scope 3 targets may use a different one if data justify it. `[SBTI-CNZS, §4.1, p. 21]`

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

The Scope 3 technical working group printed the state of that text at its second meeting of the consolidation phase on 8 October 2026 `[GHGP-S3-ISO-2026, p. 1]`. The pages call the material a working draft, do not cite it, and mark it draft for group discussion: this is meeting material for a draft, not a standard in force `[GHGP-S3-ISO-2026, p. 1; p. 2]`. The meeting records that the group weighed the GHG Protocol 95% threshold against the ISO significance test and chose to build a hybrid four-step text rather than poll between the two options `[GHGP-S3-ISO-2026, p. 11]`. The four steps are inclusion on qualitative criteria, screening of every Scope 3 subcategory and class, evaluation of significance against pre-determined magnitude criteria, and justification of exclusions `[GHGP-S3-ISO-2026, p. 16]`, and the page points to clause 6.4.4 for the full process `[GHGP-S3-ISO-2026, §6.4.4, p. 16]`. The ISO text declares no fixed percentage for itself: the exclusion threshold should not exceed a percentage the organisation sets in advance and discloses, measured against total estimated Scope 3 emissions from the Step 2 screening `[GHGP-S3-ISO-2026, §6.4.4, p. 16; p. 17]`. The presentation adds that no fixed percentage appears in the normative text, and that the 5% worked example in Annex A shows compatibility with the other side as one admissible choice `[GHGP-S3-ISO-2026, p. 17]`.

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
