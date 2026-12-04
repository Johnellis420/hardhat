---
name: submittal-log
description: Builds and maintains construction submittal registers and reviews submittals against the specifications before they go to the design team. Extracts required submittals from spec sections, sets required-by dates from lead times and the schedule, tracks status and ball-in-court, and flags long-lead risk. Use when the user says "build a submittal log", "submittal register", "review this submittal", "check this shop drawing against the spec", "update the submittal log", "what submittals are late", or drops new submittals into the project folder.
---

# Submittal Log and Review

Read `hardhat-profile.md` for mode and the company's submittal log location/format.

## Build the register

1. From the project manual, read Part 1 of each spec section (the "Submittals" or "Action Submittals / Informational Submittals / Closeout Submittals" articles).
2. One row per required item: product data, shop drawings, samples, mockups, calcs, certifications, LEED/sustainability, and closeout items (O&M, warranties, attic stock).
3. Assign the responsible sub from the buyout (ask if unknown).
4. Compute dates working backward: **need on site** (from the schedule) minus **fabrication/lead time** minus **design review time** (from Division 01; ask if not stated) minus **GC review time** = **submit-by date**.
5. If `specialty-work` flagged regimes, add their items: agency-reviewed deferred submittals (fire sprinkler, fire alarm), inspector-of-record and TIO items, preapproved or certified equipment, and agency closeout documents.
6. Mark long-lead items (switchgear, RTUs, storefront, elevators, specialty doors and hardware, fixtures) for early release.

Log columns: Submittal #, Spec section, Description, Type, Sub, Submit-by, Date received from sub, Date sent to A/E, Date returned, Action (Approved / Approved as noted / Revise and resubmit / Rejected / For record), Ball in court, Lead time, Need on site, Release date, Notes.

## Update from new files

When the user adds submittals or design team responses (PDFs, emails, filenames), match each to its row, update dates and action, and list what changed in a short table. Do not rebuild the log.

## GC review before forwarding

Check against the spec section and drawings:
- Manufacturer and model are listed, or the substitution procedure (Division 01) was followed
- Performance criteria, sizes, ratings, finishes, colors, and quantities match
- Dimensions coordinate with other trades and field conditions
- All required items in the package are present (no partial submittals unless allowed)
- Deviations are clouded and called out by the sub

Output a review memo: pass/flag list with spec paragraph references, and a recommendation (forward / return to sub for correction). Suggest stamp language consistent with the company's practice; GC review checks coordination and completeness, not design.

## Weekly report

Late from subs, late from the design team, long-lead items not yet released, and anything rejected twice.

## Mode notes

- **Solo**: keep it to the critical items: anything long-lead or affecting inspections.
- **Veteran**: exceptions report only.
- **Team**: explain one line per flag about why it matters in the field.
