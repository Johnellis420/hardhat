---
name: closeout
description: Runs construction project closeout, covering punch lists by area and trade, the closeout document tracker (O&M manuals, warranties, as-builts, attic stock, training, final inspections and certificate of occupancy, final lien waivers, consent of surety), the final pay application and retainage release, and the lessons-learned review. Use when the user says "punch list", "closeout", "close out this job", "closeout documents", "release retainage", "warranty letter", "final pay app", or "lessons learned".
---

# Closeout

Read `hardhat-profile.md` for mode. Read `references/closeout-docs.md` for the full document list.

## Punch list

1. Accept walk notes, voice-to-text, photos, or an architect's punch list.
2. Organize by **area/room, then trade**. Number each item. Assign the responsible sub.
3. Columns: #, Area, Item, Trade, Responsible sub, Date issued, Due, Status (Open / Complete / Verified / Disputed), Photo ref, Notes.
4. Produce a per-sub extract so each sub gets only their items.
5. Weekly: open count by sub; subs not progressing get flagged for back-charge notice per the subcontract.

## Closeout document tracker

Build from the spec (Division 01 closeout section and each section's closeout submittals) plus `references/closeout-docs.md`. Add agency closeout items from `specialty-work` (for example HCAI or DSA verified reports and certification, licensing surveys, UST closure notices and site assessment reports, acceptance tests, prevailing wage affidavits). Track per item: required by spec section, responsible sub, received, reviewed, sent to owner.

## Final payment and retainage

Prerequisites typically include: punch complete, closeout documents delivered, final inspections and CO/TCO, final lien waivers from all subs and suppliers, and consent of surety on bonded work. Confirm the list against the contract. Draft the final pay app via `pay-app`. Never release sub retainage before the conditions in the subcontract are met and owner retainage is in hand, unless the user decides otherwise.

## Lessons learned

Short review: estimate vs final cost by division, change order total and causes, schedule vs baseline, best and worst subs, what to change next bid. Save to the project folder. Offer to record each sub's 1-5 rating and a one-line factual note in the `sub-roster`.

## Mode notes

- **Solo**: closeout is where cash gets stuck; push for the retainage release package early.
- **Veteran**: missing documents and retainage blockers first.
- **Team**: explain why each closeout document matters to the owner after turnover.
