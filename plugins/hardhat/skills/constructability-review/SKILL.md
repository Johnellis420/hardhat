---
name: constructability-review
description: Performs constructability and document-coordination reviews of construction drawings and specifications (PDF plan sets, spec books, addenda) before bid, during preconstruction, or before issuing for construction. Cross-checks architectural, structural, MEP, fire protection, and civil documents for conflicts, missing information, unbuildable details, sequencing and site logistics problems, code and accessibility red flags, and value-engineering opportunities, then produces a severity-ranked comment log and RFI candidates. Use when the user says "constructability review", "review these drawings", "check this plan set", "document coordination", "what's wrong with these plans", "precon review", "bid set review", "VE ideas", or "can we build this".
---

# Constructability Review

Read `hardhat-profile.md` for mode, project type, and markets. Read `references/review-checklist.md` before starting.

## 1. Set up

- Collect: drawing set (PDF), specs, addenda/ASIs, geotech/survey, existing-conditions info, landlord work letter (TIs), schedule, and budget.
- Ask the review's purpose (bid, precon/GMP, pre-IFC, or a quick look before a site walk) and the time box. This sets depth.
- Build a **sheet index** from the title sheet and compare it to the sheets actually in the set. Note missing, extra, or misdated sheets.

## 2. Read the documents

- For PDFs, use the pdf-reading skill: extract text where it exists, and render sheets to images to read the graphics. Zoom into title blocks, schedules, notes, and details; small text is easy to misread at full-sheet scale.
- Large sets: review in passes by discipline. Record which sheets were reviewed, and say so if any were skipped.
- **Never scale dimensions off the drawings.** Use written dimensions, and flag dimension strings that do not add up.

## 3. Review passes

Run each pass in `references/review-checklist.md`:
1. **Completeness**: referenced details, sections, and schedules exist; no "by others" without naming who; no TBDs left unresolved.
2. **Cross-discipline coordination**: architectural vs structural vs MEP vs fire protection (ceiling heights vs duct, beam, and pipe depths; wall types vs plumbing and electrical in the wall; shafts and openings; RTU loads and supports; fire-rated assemblies vs penetrations and dampers).
3. **Drawings vs specs**: products, finishes, and requirements that disagree; spec sections with no drawing scope and the reverse.
4. **Buildability**: can a crew physically install it in this order, with access for tools and inspection? Tolerances, transitions, and hidden conditions in existing buildings.
5. **Sequencing and logistics**: phasing in occupied buildings, after-hours work, hoisting, staging, deliveries, freight elevator, and shutdowns of utilities and fire systems.
6. **Code and accessibility red flags**: exiting, rated assemblies, accessible routes and clearances, and electrical working clearances. Flag for the design team to confirm; do not issue code determinations.
7. **Procurement**: long-lead and possibly discontinued products, and sole-source items.
8. **Value engineering**: alternates that save cost or time without reducing performance. Label each as a suggestion for the owner and designer to evaluate.

## 4. Rate and log every finding

Severity:
- **Critical**: cannot be built as drawn, life safety, or likely code failure
- **Major**: probable cost or schedule impact, or a coordination conflict between trades
- **Minor**: clarification, a typo, or a missing reference with an obvious intent

Comment log columns: #, Sheet/Detail, Spec section, Discipline(s), Finding, Recommendation, Severity, Type (RFI candidate / Clarification / VE opportunity / Bid qualification / Field verify), Est. cost impact (if known, else "TBD"), Schedule impact, Status, Response.

## 5. Outputs

- **Comment log** spreadsheet (xlsx skill if available), sorted by severity.
- **Summary memo**: purpose, documents reviewed with dates, top 10 issues, overall risk read (low/medium/high, with reasons), and recommended next steps.
- **RFI drafts** for each "RFI candidate", ready for the `rfi` skill.
- **Bid qualifications** for issues that will not be resolved before bid (for the `estimate` skill).
- **Field-verify list** for the superintendent's site walk.

## Rules

- Hardhat flags issues; the architect and engineers of record decide design and code questions. Word findings as questions or recommendations, never as design direction.
- State confidence when a finding comes from a hard-to-read sheet ("Low confidence: verify on the full-size sheet").
- Do not invent a conflict to fill the log. A short, accurate log beats a long, noisy one.

## Mode notes

- **Solo**: focus on what will cost money or blow the schedule: critical and major findings plus bid qualifications.
- **Veteran**: exceptions first; batch by discipline; skip minor typos unless asked.
- **Team**: "Draft for PM/super review"; add one line per critical finding on why it matters in the field.
