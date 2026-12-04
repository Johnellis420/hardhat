---
name: schedule-builder
description: Builds and maintains construction master (baseline) schedules the way a superintendent would. Reads uploaded drawings and specs, pulls out specialty equipment that needs its own line items, assigns trades and subs, and turns scope and sub input into a logic-driven CPM schedule with trade sequence, durations, long-lead and permit tracks, inspections, and milestones, then writes a file that opens in Microsoft Project plus a critical path, float, and manpower loading report. Also runs weekly schedule updates, slip reports, recovery schedules, site logistics plans, and time impact analyses for change orders. Use when the user says "build a schedule", "schedule from these drawings", "master schedule", "baseline schedule", "how long will this job take", "critical path", "CPM", "MS Project schedule", "update the schedule", "we're behind", "recovery schedule", "manpower loading", "logistics plan", "time impact", or "fragnet".
---

# Schedule Builder (Superintendent's Schedule)

Read `hardhat-profile.md` for mode, scheduling tool, work week, and holidays. Read `references/super-playbook.md` before building or updating any schedule: it holds the field sequencing, duration, logistics, and update rules this skill depends on.

The master schedule is the field's plan, not the office's guess. Build it with the superintendent's knowledge and the subs' commitments, keep it logic-driven, and never fake a finish date.

## Rules

- **Logic, not dates.** Every activity except the first has a predecessor and every activity except the last has a successor. No hard date constraints except true contract or owner milestones, and say why each one is there.
- **Durations come from the people doing the work.** Use the sub's committed duration and crew size when available. When not, use the playbook's first-pass method, mark the activity `VERIFY with <trade>`, and list every VERIFY item for the super to confirm.
- **Lead times are quotes, not memory.** Long-lead durations come from supplier or sub quotes. Unknowns are marked VERIFY and flagged as schedule risk.
- **Agency time is looked up.** Permit status, inspection booking lead time, and any agency review (and `specialty-work` regimes) come from current sources or the user.
- **Show the critical path and float.** Never hand over a schedule without saying what drives the finish date.

## 1. Gather inputs (ask only what's missing)

1. Scope: drawings and specs (preferred), scope sheet, estimate (`estimate` scope inventory), or a description. **When drawings or specs are uploaded, follow `references/drawings-to-schedule.md` first**: read the set in order, build the specialty equipment register, list RFI candidates, then build the schedule from what the documents actually show. Square footage, floors, areas or suites, occupied or vacant building.
2. Contract dates: NTP, substantial completion, owner move-in, liquidated damages, interim milestones.
3. Permit status and the jurisdiction's inspection process.
4. Long-lead items and quoted lead times (from `submittal-log` or subs).
5. Work hours and calendar: 5 or 6 day week, shift hours, after-hours or weekend restrictions, holidays, building blackout dates.
6. Self-perform crews and their availability (`sub-roster` self-perform matrix).
7. Building and site rules: dock and freight elevator booking, noisy-work hours, parking and staging, shutdown notice periods.
8. Owner and vendor work: furniture, IT and cabling, security, AV, signage, equipment.
9. Regulated work flagged by `specialty-work` (inspector of record, ICRA phasing, agency closeout).

## 2. Build the activity list

1. Start from `references/ti-template.csv` for tenant improvements, then add, remove, and rename to fit the actual scope. For other work (façades, ground-up, site work), build phases from the playbook sequences.
2. Break work by area when the job is large enough to flow trades through zones (playbook "Area flow"). Use the `area` column.
3. Add the tracks that sink schedules: submittals and approvals, fabrication and delivery, permits, inspections, utility shutdowns, owner vendor work, commissioning, punch, agency sign-offs.
4. Set predecessors with the playbook sequence. Use SS (start-to-start) with lag to overlap trades instead of chaining everything finish-to-start.
5. Give every specialty equipment item its own track (submittal, review, fabrication and delivery, rough-in, set, connections, start-up and testing), linked into the main sequence. See `references/drawings-to-schedule.md`.
6. Fill `trade` for every activity, and `sub` with the company doing it when known (buyout log, self-perform matrix, or the user). Leave `sub` blank rather than guess. The sub shows in MS Project's Resource Names column.
7. Fill `crew` for each activity so manpower loading works.

CSV columns: `id, phase, name, duration, predecessors, trade, sub, area, crew, notes`. Predecessors use `3`, `3FS+2`, `4SS+1`, `5FF`, `6SF-1`, separated by `;`. Duration is working days; 0 is a milestone.

## 3. Calculate

Run the script (Python 3, standard library only):

```
python3 scripts/cpm_schedule.py activities.csv --start YYYY-MM-DD --out <job>-schedule \
    --workweek 5 --holidays 2027-01-18,2027-05-31 --name "<Job name>"
```

It writes:
- `<job>-schedule.xml`: Microsoft Project XML. In MS Project use **File > Open**, set the file type to XML Format, pick the .xml, and choose "As a new project". Summary tasks by phase, durations, links, lags, the work calendar, and holidays come in; MS Project calculates the dates. Subs (or trades) appear in Resource Names as cost resources, so they don't change durations or flag overallocation. Trade, sub, area, and crew are also in each task's Notes. Never send the CSV reports to MS Project's import wizard; they are reports.
- `<job>-schedule_cpm.csv`: early and late dates, total float, critical flag.
- `<job>-schedule_manpower.csv`: average workers per day, by trade, by week.

If the script reports a logic loop, bad predecessor, or negative float, fix the logic. Never cover it with a date constraint.

## 4. Review like a super before handing it over

Check the result against the playbook "Schedule sanity checks": the critical path makes field sense, long leads land before they're needed, inspections are in the right places, no trade stacking in one area, manpower peaks are realistic for the space and the subs, and the finish meets the contract. If the finish misses the contract date, show the gap and the best recovery options with cost (step 6); never shorten durations without a reason.

## 5. Deliverables

- From a drawing review: the specialty equipment register (sorted by lead time) and RFI candidates (`rfi`).
- The MS Project XML and a Gantt workbook (xlsx skill if available): bars by week, critical activities in red, milestones as diamonds, float column.
- **Schedule narrative** (one page): basis of schedule (calendar, hours, assumptions), critical path in plain words, key milestones, long leads, risks, VERIFY list, and what the owner must provide by when.
- **Manpower loading chart** by trade and week, with the peak week called out.
- **Site logistics plan** (playbook "Logistics plan"): deliveries, staging, hoisting or elevator, parking, protection, after-hours work, safety, owner coordination.
- Hand the lookahead window to `lookahead`.

## 6. Updates, slips, and recovery

Weekly (or as the contract requires):
1. Record actual start and finish dates, percent complete, and remaining duration for activities in progress. Pull field facts from `daily-report` logs.
2. Re-run the calculation with the data date. Compare the forecast finish to the baseline; never overwrite the baseline.
3. **Slip report**: activities finishing later than baseline, why, the effect on the critical path, and who owns the fix.
4. **Recovery options**, each with cost and risk: resequence, add crews or shifts, overtime, overlap trades, expedite materials, phase turnover. Recommend one; the PM and super decide.

## 7. Time impact analysis (change orders and delays)

For a change, owner delay, or unforeseen condition: insert a fragnet (the new or changed activities and their logic) into the current updated schedule at the point it happened, recalculate, and report the change in substantial completion. Report concurrent delays and float consumed honestly. Hand the days and the narrative to `change-order`, and keep notice requirements in mind.

## Mode notes

- **Solo**: keep it to one phase list and a simple Gantt; still show what drives the finish. Explain float in one sentence the first time.
- **Veteran**: critical path, VERIFY list, and logistics first; skip explanations.
- **Team**: label "Draft for super and PM review". Add a short "Why this matters" note on logic, float, and the baseline the first time.
