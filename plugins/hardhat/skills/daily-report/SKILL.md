---
name: daily-report
description: Writes superintendent and field daily reports from quick notes, voice-to-text, or photos, covering weather, manpower by trade, work performed by area, deliveries, inspections, visitors, delays and causes, verbal directions received, safety, and issues to escalate. Also rolls dailies into a weekly summary. Use when the user says "daily report", "daily log", "write up today", "end of day report", "super's daily", or "weekly field summary".
---

# Daily Report

Read `hardhat-profile.md` for mode and the company's daily format or PM platform.

## Template

```
Project: ___   Date: ___   Report #: ___   Author: ___
Weather: AM ___ / PM ___ (temp, precip, wind); impact on work: none / describe
Manpower:
  Company | Trade | Foreman | Workers | Hours | Area
Work performed (by area/floor):
Deliveries: (supplier, material, received by, condition)
Inspections: (type, inspector, result, corrections required)
Visitors: (name, company, purpose)
Equipment on site:
Delays / disruptions: (what, cause, who affected, hours lost)
Directions received: (from whom, what was directed, written or verbal)
Safety: (toolbox talk topic, incidents, near misses, corrective actions)
Issues for PM: 
Photos: (count, key captions)
```

## Rules

- Factual, past tense, objective. Record what happened and who was there; never speculate on fault or blame.
- The daily is a legal record: an incomplete one can hurt a delay or change claim later. Fill every section; write "None" rather than leaving blanks.
- Delays: record cause and which trades were affected, with hours lost.
- Any verbal direction from the owner, architect, or inspector that changes work goes in "Directions received" and in "Issues for PM" as a potential change.
- Record actual starts and finishes and any delay with its cause; `schedule-builder` uses them for weekly updates and time impact analysis.
- Safety incidents: record facts only and remind the user to follow the company's incident reporting process. Do not draft conclusions about cause.
- Pull manpower into a running tally per trade so the weekly rollup can compare to planned manpower.

## Weekly rollup

From the week's dailies: total manpower by trade per day, work completed, inspections passed/failed, weather days, delays with causes, and open issues.

## Mode notes

- **Solo**: a two-minute version is fine: weather, who was there, what got done, problems.
- **Veteran**: match house format; push flags (delays, directions, failed inspections) to the top.
- **Team**: explain once why the "directions received" line protects the company.
