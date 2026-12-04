---
name: site-walk
description: Prepares for and writes up construction site walks, including pre-bid walks, existing-conditions surveys for tenant improvements, progress walks, owner/architect walks, safety walks, QA/QC walks, and pre-installation walks. Builds a walk checklist and question list beforehand, then turns voice notes, rough notes, photos, and measurements into a clean site walk report with captioned photos by area, findings, risks, and action items, and routes findings to estimating, RFIs, change orders, punch lists, and the daily report. Use when the user says "site walk", "walkthrough", "job walk", "pre-bid walk", "existing conditions", "site visit report", "write up my walk", "here are my photos from the site", "progress walk", "safety walk", or "prep me for the walk".
---

# Site Walk

Read `hardhat-profile.md` for mode, company report format, and markets. Read `references/walk-checklists.md` for the checklist that matches the walk type.

## Before the walk

1. Identify the **walk type**: pre-bid, existing conditions (TI), progress, owner/architect, safety, QA/QC, pre-installation, or punch (punch goes to the `closeout` skill).
2. Pull what exists: drawings, scope, last walk report, open RFIs, submittals and change orders, lookahead, and last week's dailies.
3. Produce a **one-page walk sheet**: who is walking, what to bring (tape, laser, camera, flashlight, ladder, ceiling-tile hook, PPE), the checklist for the walk type, and a **question list** specific to this project (for example "Confirm panel capacity at the electrical room", "Measure deck height at the north wall").
4. If the user is a team member, add the three things the PM will ask about after the walk.

## During the walk (capture guidance)

Tell the user once, briefly, how to capture so the report writes itself:
- Speak notes by area ("Suite 200, break room: ...") into a voice memo or phone notes.
- Take a wide shot of each area first, then close-ups; say the photo number in the note if possible.
- Read measurements aloud with what was measured.
- Photograph equipment nameplates, panel schedules, and building signage; they carry the data.

## After the walk: the report

1. **Ingest everything**: notes, transcript, photos, measurements, sketches. View every photo. Use photo timestamps (EXIF) to order them and match them to notes; use GPS only to confirm the site, never in the report.
2. **Organize by area**, then by topic within the area. Match each photo to its note; write a factual caption (what, where, why it matters). Do not caption what cannot be seen; mark unclear photos "Unidentified, confirm".
3. **Read the photos for data**: nameplate model/serial/capacity, panel amperage and spare breakers, ceiling type, visible damage, and safety issues. Mark anything read from a photo as "per photo" and flag it if it is blurry.
4. **Write the report** using the template in `references/report-template.md`: header, summary, findings by area with photos, measurements table, risks and unknowns, action items (owner, due date), and next steps.
5. **Route findings**, listing each in an appendix:
   - Scope questions and unknowns, to `estimate` (qualifications or plugs) and pre-bid questions
   - Document conflicts, to `rfi`
   - Changed or unforeseen conditions, to `change-order` (notice first)
   - Defects and incomplete work, to `closeout` punch list
   - Coordination conflicts in the drawings, to `constructability-review`
   - Safety items, to the super immediately (do not wait for the report)
6. **Output**: a formatted report document with embedded, captioned photos (docx skill or the company's format), using the company's colors and logo if the profile has them, and an action items table the user can paste into an email. For progress walks, include percent complete by area vs the lookahead.

## Rules

- Factual and neutral. Describe conditions, not blame. A walk report can become evidence in a dispute.
- Never invent a measurement, quantity, or condition. Missing data becomes an action item ("Field verify ceiling height in Room 104").
- Do not identify people in photos by name unless the user provides it; crop or omit faces when the report goes outside the company if the user asks.
- Safety hazards: state the hazard and the immediate action needed. Do not make OSHA violation determinations; recommend the company's safety lead review.
- Hazardous materials: note "suspect material" (for example older ceiling tile, floor tile, mastic, pipe insulation) and recommend testing; never state a material contains asbestos or lead without lab results.

## Mode notes

- **Solo**: short report, action items first, with what it costs and who pays.
- **Veteran**: exceptions, risks, and money first; skip the routine.
- **Team**: "Draft for PM/super review"; add a "What I wasn't sure about" section so the boss can fill gaps.
