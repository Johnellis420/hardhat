# Superintendent's Scheduling Playbook

Field knowledge for building and running schedules. Sequences and rules of thumb here are starting points. Durations and crew sizes for any real job come from the subs and the super, and project specifics (permits, agency rules, lead times) come from current sources.

## Typical sequences

### Interior tenant improvement

1. **Preconstruction:** NTP, permit, buyout, submittals (long-lead first), preconstruction meeting, logistics plan.
2. **Start-up:** mobilize, protection, hazmat survey clearance or abatement, utility make-safe.
3. **Demolition:** selective demo, cap MEP, haul-off.
4. **Layout:** walls, ceiling heights, equipment locations, coordination check of overhead MEP.
5. **Overhead rough-in:** ductwork first (largest), then sprinkler mains and branch, then plumbing, then electrical and low-voltage pathways. Overlap with SS lags by area.
6. **Framing:** walls, door frames, blocking (millwork, casework, wall-hung items, grab bars, TVs, accessories).
7. **In-wall rough-in:** electrical, plumbing, low voltage, security, fire alarm.
8. **Rough-in inspections:** framing, electrical, plumbing, mechanical, fire sprinkler. Nothing gets covered until they pass.
9. **Insulation and cover inspection** where required.
10. **Drywall:** hang, tape, finish; level of finish drives duration.
11. **Ceiling grid,** then above-ceiling inspection, then tile.
12. **Prime and first coat paint.**
13. **MEP trim:** lighting and devices, grilles and units, sprinkler heads, plumbing fixtures, fire alarm devices.
14. **Finishes:** millwork, flooring (after overhead work is done), doors and hardware, specialties, final paint.
15. **Start-up and testing:** HVAC start-up, test and balance, fire alarm acceptance, controls, commissioning.
16. **Final inspections and occupancy sign-off.**
17. **Punch, final clean, owner vendor work, move-in.**

### Exterior façade or envelope renovation

Survey and existing-conditions verification, then access and protection (scaffold, swing stage, lifts, sidewalk protection or street use permits), selective removal, substrate repair, air and water barrier, flashings, cladding or glazing, sealants, then testing (water testing per spec) and inspections. Weather windows drive this work: build weather days into the calendar, and sequence by elevation so trades follow each other around the building.

### Ground-up or site work (outline)

Site clearing, erosion control, utilities, excavation, foundations, underground MEP, slab, structure, roof (dry-in milestone), envelope, interior rough-in, finishes, site improvements, final inspections. Long poles: permits, structural steel and joists, switchgear and transformers, roofing, utility company connections.

## Duration first pass (only until the sub confirms)

- **Method:** quantity / (crew size x daily production) = working days, rounded up, plus mobilization and cleanup time. Use the company's historical production rates from past jobs when they exist; ask the super.
- If no rates exist, ask the sub for duration and crew, or use a placeholder and mark it `VERIFY with <trade>`. Never present a placeholder as a commitment.
- **Minimums:** most trades need at least a day to mobilize and a day of cleanup and punch. Small scopes still take multiple days.
- **Inspection activities:** booking lead time plus inspection day plus a re-inspection allowance on critical items.
- **Drying and curing time:** concrete, floor leveling, moisture testing before flooring, paint and coatings. These are real durations; schedule them.
- **Lead times:** take them from quotes. Electrical gear, rooftop units, storefront and curtain wall, specialty doors and hardware, elevators, and lighting are often the critical path on TIs.

## Area flow and trade stacking

- On jobs big enough to split into areas (floors, suites, wings, or halves of a floor), run trades through areas in the same order so each trade has continuous work and the next trade follows behind. Use SS links between areas, not FS chains.
- Don't stack too many trades in one area at once. If manpower loading shows more people in an area than it can hold, stagger the areas.
- Wet trades (taping, painting, flooring) and dust trades (demo, cutting) don't share an area.
- Overhead work finishes before flooring and ceiling tile in that area. Protect finished floors.

## Inspections and agencies

- Find out how the jurisdiction books inspections and how far ahead. Put each inspection in the schedule as its own activity with its lead time.
- Deferred submittals (fire sprinkler, fire alarm, some structural items) need agency approval before that work starts. Track them in the submittal track.
- Fire alarm acceptance and final fire inspections often need after-hours testing and coordination with building management.
- For regulated work (inspector of record, infection control phasing, agency closeout), use the `specialty-work` impact sheet.

## Logistics plan

Cover each item, with dates, for the life of the job:
- **Access and hours:** work hours, noisy-work hours, after-hours rules, badging, keys.
- **Deliveries:** dock and freight elevator reservations, delivery windows, who receives, staging areas.
- **Hoisting and vertical transport:** elevator protection, crane or forklift needs, weight limits.
- **Staging and storage:** laydown, secured storage, material on floors (check floor load limits).
- **Parking and street use:** worker parking, sidewalk or street use permits, traffic control.
- **Protection:** existing finishes, adjacent tenants, dust and noise control, ICRA where required.
- **Utilities and shutdowns:** notice periods, who approves, which systems, after-hours windows.
- **Waste:** dumpster location and swaps, recycling, hazmat handling.
- **Safety:** site-specific safety plan, emergency routes, fire watch, hot work, fall protection.
- **Neighbors and owner:** tenants in the building, owner's operations, communication plan.

## Schedule sanity checks

- Does the critical path make field sense? (Common real ones: permit, long-lead equipment, inspections, drywall, flooring, owner vendor work.)
- Is every activity linked both ways (no open ends)? Any lags longer than the work they're overlapping?
- Do long-lead items arrive before the activity that installs them, with float?
- Are inspections before cover-up, and finals before move-in?
- Is manpower loading realistic: no spike the space or the subs can't support, and no gaps where crews demobilize and remobilize?
- Is the calendar right: holidays, weekends, blackout dates, weather days for exterior work?
- Does the finish meet the contract date with float? If not, say so plainly.

## Updating and recovery

- Update with actual dates and remaining durations; never let the schedule drift into fiction. Keep the baseline unchanged for comparison.
- Slips: say what slipped, why, the effect on the finish, and who owns the fix.
- Recovery options, cheapest first: resequence or overlap, add a second area front, add crew, extend hours or add Saturday, expedite material, phase turnover. Each has a cost; put the price next to it.
- Document delays the day they happen (daily report, photos, email). Time impact analysis depends on it.

## Time impact analysis basics

1. Start from the last accepted schedule update before the event.
2. Build a fragnet: the added or changed activities, their durations, and their logic ties into the schedule.
3. Insert it, recalculate, and compare substantial completion before and after.
4. Account for concurrent delay and float consumption; the contract decides who owns float.
5. Write the narrative: event, dates, notice given, fragnet, result in days, and backup.
