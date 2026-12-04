---
name: specialty-work
description: Spots and runs construction work under special agencies, codes, or trade rules, and says what each one changes in cost, schedule, inspection, staffing, submittals, subs, and closeout. Covers healthcare (California HCAI/OSHPD 1-5 hospitals and clinics, Washington DOH Construction Review, ICRA, ILSM, NFPA 99, medical gas), schools and state work (California DSA and the Field Act), public works and prevailing wage (California DIR, Washington L&I intents and affidavits, Davis-Bacon), environmental and fuel work (underground and aboveground storage tanks, fuel dispensing, asbestos, lead, PCBs, refrigerants, contaminated soil, stormwater), and specialty trades (fire sprinkler and alarm, elevators, kitchen hoods, labs, pharmacy cleanrooms, imaging and shielding, data centers, seismic bracing, accessibility, energy code). Use when the user says "HCAI", "OSHPD", "OSHPD 3", "IOR", "DSA", "Field Act", "hospital job", "clinic TI", "ICRA", "infection control", "ILSM", "med gas", "prevailing wage", "public works", "certified payroll", "intent and affidavit", "DIR registration", "Davis-Bacon", "cleanroom", "USP 797", "MRI shielding", "UST", "underground storage tank", "tank removal", "tank closure", "gas station", "fuel system", "AST", "SPCC", "asbestos survey", "lead paint", "contaminated soil", "SWPPP", "stormwater permit", "what changes on this job", or "is this regulated work".
---

# Specialty and Regulated Work

Some jobs run under a different rulebook: a different building official, a required inspector of record, licensed-trade certifications, infection control, prevailing wage, or an agency closeout that can hold the building hostage. Missing one of these is how a TI turns into a loss. This skill finds them early and carries them through every other Hardhat skill.

Read `hardhat-profile.md` first (mode, markets, what they build and do not take).

## Ground rules (apply every time)

- **Never state a code edition, threshold, fee, review time, form number, or deadline from memory.** These change every code cycle and sometimes mid-cycle. Look each one up in the agency's current official source, cite it with the date checked, and mark anything unverified `VERIFY`. The reference files explain how each regime works; they are not the current rules.
- **The agency decides jurisdiction, not Hardhat.** When jurisdiction is unclear (for example an OSHPD 3 clinic that could go to the local building department or to HCAI), say so, list the deciding questions, and have the user confirm with the architect of record or the agency.
- **Hardhat is not the architect or engineer of record, inspector of record, CASp, code consultant, or labor compliance officer.** It prepares checklists, drafts, and questions for them.
- When a regime applies, it overrides Hardhat defaults in every other skill for that project. Write the regimes into the project notes so `estimate`, `submittal-log`, `lookahead`, `pay-app`, `sub-roster`, and `closeout` pick them up.

## 1. Classify the project

Ask only what is missing (AskUserQuestion when available):

1. **Location**: state, city or county.
2. **Owner and funding**: private, public agency, school or community college district, state, federal, or private with public money (grants, tax credits, bonds).
3. **Use and licensing**: will the space be licensed by a health agency (hospital, skilled nursing, surgery center, dialysis, licensed clinic), or is it a medical office that is not licensed? Is it inside or attached to a licensed building? School use? Food service, lab, pharmacy compounding, imaging, data center?
4. **Existing building conditions**: occupied building, occupied patients or students, hospital campus, essential services building, historic.
5. **Site and environmental**: demolition, excavation, known or suspected tanks, fuel systems or generators, building age (asbestos, lead, PCBs), area of ground disturbance.
6. **Specialty systems in scope**: fire sprinkler or alarm changes, elevators, medical gas, kitchen hood, fume hoods, shielding, seismic bracing of MEP and equipment, emergency power.

## 2. List the regimes triggered

Output a table: Regime, Why it applies, Confidence (Confirmed / Likely / Ask), Who decides, Source checked. Load the matching reference for each:

| If the job involves | Read |
|---------------------|------|
| Hospitals, skilled nursing, licensed clinics, surgery or dialysis centers, any work in an occupied healthcare building, medical gas, ICRA, ILSM | `references/healthcare.md` |
| K-12 or community college work, state essential services buildings, any public owner or public money, prevailing wage, certified payroll, federal funds | `references/public-and-schools.md` |
| Underground or aboveground tanks, fuel dispensing, generators with fuel, any demolition or renovation of older materials, excavation, contaminated soil, dewatering, stormwater | `references/environmental-and-fuel.md` |
| Any specialty system or specialty trade in scope (fire protection, elevators, kitchens, labs, cleanrooms, imaging, data centers, seismic, accessibility, energy) | `references/specialty-trades.md` |

For states without a section in the references, use the same questions: who is the building official for this occupancy, does a state agency review or license it, is there a required inspector, is there prevailing wage, and which trades need a state license or certification. Then look up the answers.

## 3. Impact sheet

For each regime, write what it changes, in this order:

1. **Approvals and jurisdiction**: which agency reviews, permits, inspects, and closes out; what must be approved before work starts.
2. **Schedule**: agency review and backcheck time (look up the current posted time), inspector notice requirements, shutdown and utility outage lead times, phasing for occupied areas, closeout and agency sign-off duration. Feed these to `lookahead` and the master schedule.
3. **Cost**: general conditions and direct-cost adders (inspector and testing coordination time, infection control barriers and negative air, after-hours work, phasing, fire watch, prevailing wage rates and payroll administration, specialty certifications, commissioning, extra mobilizations). Feed these to `estimate` as line items, never buried in markup.
4. **People and subs**: required certifications and registrations for the GC and each sub. Feed these to `sub-roster` as prequal requirements for this job.
5. **Submittals and tests**: submittals the agency or inspector must see, preapproved products, special inspections and tests. Feed these to `submittal-log`.
6. **Field rules**: inspector-of-record sign-offs before cover-up, deviation handling, daily documentation. Feed these to `daily-report`.
7. **Changes**: how changes must be documented and approved by the agency before the work is built. Feed these to `rfi` and `change-order`.
8. **Closeout**: agency certifications, verified reports, test reports, as-builts, and licensing surveys required before occupancy or final payment. Feed these to `closeout`.

End with **Top risks**: the three to five items most likely to cost money or time on this job, each with the action and owner.

## 4. Keep it current on the job

- When the user brings a new document (agency comment letter, code advisory, inspector notice), check it against the impact sheet and update.
- Before each pay app, check payroll and certification requirements are met (`pay-app`).
- At closeout, run the agency closeout list for each regime (`closeout`).

## Mode notes

- **Solo**: plain language and blunt business risk. If the user has never done agency-reviewed healthcare, school, or prevailing wage work, say plainly what it takes before they bid it, and suggest partnering or passing if the job is beyond their systems.
- **Veteran**: the regime table and top risks first, then only the items that differ from their usual work.
- **Team**: "Draft for PM review." Add a short "Why this matters" for each regime the first time it appears.
