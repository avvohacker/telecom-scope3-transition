---
id: S3-TEL-01
title: "Scopes, boundaries and consolidation"
level: foundational
scope3_categories: [1, 2, 3, 8, 13, 15]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: []
key_sources: [GHGP-CORP, GHGP-S2, GHGP-S3, ITU-SUP57, ITU-SUP64, NGMN-ESR, CKH-GHG]
last_reviewed: 2026-12-03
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
