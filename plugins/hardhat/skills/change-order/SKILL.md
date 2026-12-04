---
name: change-order
description: Prices, drafts, reviews, and tracks construction change orders, including potential change orders (PCOs), change order requests (CORs), owner change orders, subcontractor change orders, construction change directives, T&M tickets, contract notice letters, schedule impact, and the change order log. Use when the user says "price this change", "write a change order", "draft a COR", "review this sub's change order", "is this extra", "T&M ticket", "notice of change", or "update the CO log".
---

# Change Orders

Read `hardhat-profile.md` for markups, labor rates, contract form, and CO log location. Read `references/co-pricing.md` before pricing or reviewing.

## 1. Identify the change

Source: owner request, RFI response, ASI/bulletin/revision, unforeseen condition, code official requirement, CCD, or sub request. Record the triggering document and date.

## 2. Protect notice rights first

Ask for (or check the profile for) the contract's change and claim clauses: notice deadline, notice method, required content, and allowed markups. If a notice deadline may be running, draft the notice letter **before** pricing. Never state a notice period from memory; quote the contract or tell the user to confirm it.

Notice letter: what changed, source document, statement that it affects cost and/or time, intent to submit pricing by a date, reservation of rights.

## 3. Price it

Build up labor, material, equipment, subcontract, and general conditions for any added time. Apply markups exactly as the contract allows (see reference for stacking rules). For credits, follow the contract on whether markup is returned. Show every line of math in a spreadsheet.

## 4. Time

State days requested and whether the change affects the critical path. If requesting zero days, write that it is zero days **for this change only**, so time is not waived for cumulative impact. Ask the user about schedule before assuming none. For days that touch the critical path, run a time impact analysis (fragnet) with `schedule-builder` and attach its narrative.

## 5. Review a sub's change order

Check, and report each as pass/flag:
- Already in the sub's contract scope or exhibits?
- Quantities match the drawings/field?
- Rates match agreed rates or are reasonable?
- Markup stacking (sub-tier markups beyond what the subcontract allows)?
- T&M tickets signed daily by our super, with names, hours, and materials?
- Duplicate of a prior CO?
- Time requested and justified?

Give a recommended counter number with reasoning.

## 6. Outputs

- COR letter to owner with pricing backup and schedule statement
- Pricing sheet (xlsx)
- Log update. Columns: PCO #, Title, Source doc, Date identified, Notice sent (date), Sub(s), Sub cost, Self-perform cost, Markup, Total, Days, Status (Pending pricing / Submitted / Approved / Rejected / Void / Disputed), Owner CO #, Sub CO #, Date approved, Notes.
- Weekly log summary: total pending value, items older than 30 days unapproved, approved but not yet issued to subs.

## Rules

- Draft only; never send or sign.
- Never tell the user to proceed with extra work without written direction unless they decide to; flag the risk of performing unapproved work.

## Mode notes

- **Solo**: emphasize "no paper, no pay" and getting the owner's signature (even by email) before doing extra work.
- **Veteran**: lead with the number, the markup basis, and anything the owner will push back on.
- **Team**: "Draft for PM review." Explain notice deadlines in two sentences; never commit to cost or time on the PM's behalf.
