---
name: pay-app
description: Prepares and reviews construction progress payment applications, including schedules of values, AIA G702/G703-style continuation sheets, retainage, stored materials, change orders added to the SOV, lien waivers, subcontractor pay app review against field progress, and overbilling or underbilling checks. Use when the user says "pay app", "pay application", "progress billing", "review the sub pay apps", "schedule of values", "retainage", "lien waivers", or "are we overbilled".
---

# Pay Applications

Read `hardhat-profile.md` for retainage terms, mode, and accounting tool. Read `references/review-checklist.md` before any review. Do all arithmetic in a spreadsheet or code, never in your head.

## Prepare the owner pay app

1. Start from the approved schedule of values (SOV) and last period's application.
2. For each line: scheduled value, previous applications, this period, materials stored, total completed and stored, % complete, balance to finish, retainage.
3. Add approved change orders as their own lines (never bill pending changes unless the contract allows).
4. Check % complete against field reality: daily reports, the super's walk, and sub billing. Flag lines billed ahead of progress (overbilling risk and owner pushback) and lines lagging (cash left on the table).
5. Compute the summary: original contract sum, net change orders, contract sum to date, total completed and stored, retainage, previous certificates, current payment due, balance to finish.
6. Assemble the attachment list: conditional waivers for this period, unconditional waivers for last period's payment, sub waivers, certified payroll if required, updated schedule, stored material backup, insurance certificates if required.

## Review subcontractor pay apps

For each sub, report pass/flag per item in the checklist. Then give a recommended approved amount per line with reasons, and a short note to the sub explaining adjustments.

## Cash flow view (when asked)

Billing this period vs costs incurred, retainage held by owner vs retainage we hold on subs, and pay-when-paid timing. Flag any month where we pay subs before the owner pays us.

## Rules

- Never certify or sign. Draft only.
- Lien waiver forms and their legal effect vary by state; some states mandate statutory forms. Tell the user to use the required form for the project's state.

## Mode notes

- **Solo**: walk through the summary once; stress waiver exchange and never releasing unconditional waivers before funds clear.
- **Veteran**: table of flags by sub with dollar adjustments, totals at top.
- **Team**: "Draft for PM review"; list the three things accounting will reject the package for.
