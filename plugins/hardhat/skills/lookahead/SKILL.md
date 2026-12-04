---
name: lookahead
description: Builds two- to three-week lookahead schedules and short-interval plans from the master schedule (MS Project, P6, PDF, or a description), subcontractor input, and field notes, then checks each activity for constraints such as open RFIs, unapproved submittals, deliveries, inspections, manpower, access, and predecessor work. Use when the user says "lookahead", "3 week lookahead", "two week schedule", "short interval plan", "what's coming up", "constraint check", or "are we ready for next week".
---

# Lookahead Schedule

Read `hardhat-profile.md` for mode and scheduling tool. The master schedule stays the source of truth; the lookahead never replaces it. If there is no master schedule yet, build one first with `schedule-builder`.

## Steps

1. **Get the master schedule window.** Accept an MS Project or P6 export (xml, xlsx, csv), a PDF, or a typed list. Pull activities starting, in progress, or finishing in the next 2–3 weeks (ask which).
2. **Break down by trade and area** into daily or two-to-three-day tasks with the responsible sub.
3. **Constraint check** each task:
   - Open RFIs affecting it (from the RFI log)
   - Submittals not yet approved, or materials not yet released/delivered (from the submittal log)
   - Inspections required before or after (rough-in, cover, above-ceiling, final)
   - Predecessor work complete?
   - Manpower confirmed by the sub?
   - Access, permits, building restrictions (after-hours, freight elevator, noise)
   - Owner/vendor items (furniture, low voltage, IT, signage)
4. **Mark each task** Ready / At risk / Blocked, with the constraint and the person who clears it.
5. **Compare to baseline**: list activities slipping against the master schedule and by how many days.

## Output

- Spreadsheet (xlsx skill if available): task rows, trade, area, date columns as a bar chart grid, status, constraint, owner.
- A one-page summary for the weekly sub meeting: blocked items, inspection calendar, deliveries, slipping activities.

## Mode notes

- **Solo**: keep it to a simple two-week grid plus a "call these people" list.
- **Veteran**: blocked and slipping items first.
- **Team**: explain the constraint check once; label "Draft for super/PM review".
