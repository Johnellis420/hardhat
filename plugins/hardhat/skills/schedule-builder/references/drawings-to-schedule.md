# Building a Schedule from Drawings and Specs

How to read a plan set and project manual for scheduling: find the scope, find every piece of specialty equipment that needs its own line items, and assign each activity to the trade and the sub who will do it.

## Reading the set

Large PDF sets: outline first and read only the sheets needed (use the headroom or pdf-reading skills if available). Scanned sheets: rasterize and read them visually. Always record the sheet number for every item you pull, so the super can check it.

Go in this order:

1. **Cover and sheet index:** disciplines included, what's missing (no structural sheets on a job with new openings is a question), deferred submittals listed, and alternates.
2. **Code and general notes:** occupancy, construction type, sprinklered or not, special inspections, phasing notes, work hours, owner-furnished items, "by others" scope.
3. **Demolition plans:** demo extent, items to salvage or protect, hazardous material notes.
4. **Floor plans and enlarged plans:** areas and rooms to split the job into zones, wall types, rooms with special requirements.
5. **Reflected ceiling plans:** ceiling types and heights, hard lids vs grid, clouds and specialty ceilings, access panels.
6. **Finish plans and schedules:** flooring types (moisture testing and leveling), wall finishes, specialty finishes.
7. **Door, frame, and hardware schedules:** count, rated openings, specialty doors, electrified hardware and access control (long lead, coordination with security).
8. **Mechanical schedules:** RTUs, AHUs, VAVs and fan-powered boxes, exhaust fans, split systems, controls, kitchen or lab exhaust.
9. **Plumbing schedules:** fixtures, water heaters, pumps, interceptors, specialty gases.
10. **Electrical schedules and one-lines:** switchgear, panels, transformers, generators, UPS, lighting fixture schedule, lighting controls.
11. **Fire protection and fire alarm:** sprinkler scope, deferred submittals, alarm panel and devices.
12. **Low voltage, technology, security, AV:** who furnishes and installs.
13. **Specs, Division 01:** milestones, phasing, work hours, submittal review times, closeout, commissioning. These set durations and constraints in the schedule.
14. **Specs, Divisions 10-14 and equipment sections:** specialties, equipment, furnishings, special construction, conveying.

## Specialty equipment register

Build a register before the schedule. One row per equipment type (or per tag when they install at different times):

| Column | Notes |
|--------|-------|
| Item and tag | "RTU-1", "Walk-in cooler", "X-ray room shielding" |
| Spec section and sheet | Where it is shown and specified |
| Quantity | |
| Furnished by | GC / Owner (OFCI = owner furnished, contractor installed; OFOI = owner furnished, owner installed) / Vendor |
| Installed by | Trade and sub |
| Connected by | Electrical, plumbing, mechanical, low voltage connections |
| Lead time | From quotes; `VERIFY` when unknown |
| Rough-in needs | Blocking or backing, embeds, floor recess or depression, structural support or dunnage, roof curb, power, data, water, drain, gas, exhaust, shielding |
| Agency or vendor items | Deferred submittal, special inspection, vendor startup, certification, health department |
| Questions | Missing info, conflicts between sheets, unclear responsibility; these become RFIs |

What usually counts as specialty equipment on TIs and light commercial work:
- **Mechanical:** rooftop units and curbs, split systems, VRF, exhaust fans, kitchen hoods, fume hoods, controls
- **Electrical:** switchgear, new service or transformers, generators and transfer switches, UPS, specialty lighting and controls, EV chargers
- **Plumbing:** water heaters and boilers, grease interceptors, booster pumps, medical gas, lab gases, eyewash stations
- **Food service:** walk-in coolers and freezers, hoods with suppression, cooking lines, dish machines
- **Healthcare and lab:** imaging equipment and shielding, sterilizers, casework with services, cleanroom systems
- **Conveying:** elevators, lifts, dumbwaiters
- **Specialties and building equipment:** operable partitions, lockers, storage systems, security and access control, AV, signage, window coverings, demountable walls
- **Owner equipment:** furniture, IT racks, appliances, vending, safes, anything owner furnished that needs GC rough-in

## Equipment track in the schedule

Every specialty item gets its own chain, linked into the main sequence:

1. Submittal or shop drawings
2. Design review (Division 01 review time)
3. Fabrication and delivery (quoted lead time)
4. Rough-in and support work (linked into overhead or in-wall rough-in for that area)
5. Set or install (linked to the right point: before ceilings for overhead items, after finishes for owner equipment)
6. Connections (electrical, plumbing, mechanical)
7. Start-up, testing, vendor certification, inspection
8. Owner training, if required

Owner-furnished items also need the owner's delivery date as a milestone, since that's a schedule risk the GC doesn't control. Put it in the narrative.

## Assigning trades and subs

- Fill the `trade` column for every activity.
- Fill the `sub` column with the company when known, in this order:
  1. Awarded subcontracts (`sub-scope` buyout log)
  2. The company's self-perform matrix (`sub-roster`); use the company name, for example "DB Builders (self-perform)"
  3. Subs the user names in the conversation
  4. Otherwise leave `sub` blank. The trade name shows instead, and the narrative lists the trades not yet bought out.
- Never guess a sub's name from the roster just because they cover the trade. Buyout decides who does the work.

## Output from a drawing review

- Equipment register (xlsx), sorted by lead time, longest first
- The schedule (activity CSV, MS Project XML, and CPM report)
- RFI candidates for missing or conflicting information (`rfi`)
- Items for `estimate` and `specialty-work` if the drawings show regulated work or owner-furnished equipment that changes scope
