---
name: estimate
description: Builds and checks construction estimates and bids, including scope inventory by CSI division, quantity and cost breakdowns, general conditions, markups, alternates, allowances, qualifications and exclusions, proposal letters, and subcontractor bid leveling. Use when the user says "estimate this job", "build a bid", "price this TI", "level these sub bids", "check my estimate", "what am I missing", "general conditions", "bid form", or "write the proposal".
---

# Estimate and Bid

Read `hardhat-profile.md` first (markups, rates, mode). If missing, proceed and offer `start-here` once.

## 1. Gather inputs

Collect what exists: drawings, specs, scope narrative, site walk notes and photos, sub/vendor quotes, bid form, bid due date, delivery method (hard bid lump sum, negotiated, GMP, cost-plus, T&M), and the owner's contract form. Ask only for what is missing and needed.

## 2. Scope inventory

Walk every CSI MasterFormat division in `references/csi-divisions.md`. For each, mark: **In scope / By owner / By landlord / NIC / Unclear**. Every "Unclear" becomes a question for a pre-bid RFI or a qualification in the proposal. For each In-scope division, mark Self-perform or Sub from the profile's Self-perform section (check crew capacity for Either), then run the `sub-roster` coverage check and put every Thin or None trade at the top of the Questions tab with a plan (find bidders, self-perform, or carry a plug marked VERIFY). Then run the TI and commercial miss list in `references/markup-and-checks.md`. If the job touches healthcare, schools, public money or prevailing wage, tanks or fuel, hazardous materials, or any specialty system, run `specialty-work` and carry its cost and schedule items as their own lines.

## 3. Build the cost

- **Direct cost by division.** Self-performed work: quantity x unit x burdened labor rate + material + equipment. Subcontracted work: the leveled number (step 4), not the low number.
- **General conditions** (time-based): supervision, PM/PE share, temp facilities and utilities, dumpsters, protection, cleanup, small tools, permits and plan review fees, testing and special inspections, travel, and parking. Duration must match the schedule.
- **Below the line**: contingency, OH&P, bond, insurance, and state/local taxes. Use profile numbers. Tax treatment of construction varies by state; flag it to verify.
- **Alternates and allowances** priced separately and clearly labeled.

Never present an invented unit price or quote as fact. If a number is missing, insert a placeholder marked `VERIFY` with the basis (for example "typical range, confirm with sub").

## 4. Level sub bids

Build a matrix: rows are scope items, columns are bidders. Mark included/excluded/unclear per bidder. Add plugs to bring each bid to the same scope, and show base, plugs, and adjusted total. Flag any bid more than about 20% below the median as a probable scope miss and list what to confirm on a scope review call. Recommend a bidder with reasons (scope completeness, adjusted price, schedule, capacity, history), not just price.

## 5. Sanity checks

Run the checks in `references/markup-and-checks.md`: cost per SF against the user's history, GC weeks vs schedule, every spec section has a home, long-lead items, escalation, after-hours work, and math tie-outs.

## 6. Output

- **Spreadsheet** (load the xlsx skill if available) with tabs: Summary, Divisions, General Conditions, Sub Leveling, Alternates & Allowances, Qualifications & Exclusions, Questions. Use live formulas, not hardcoded totals.
- **Proposal letter**: price, basis of bid (drawing and spec list with dates), inclusions, exclusions, clarifications, alternates, allowances, schedule assumption, validity period, and payment terms.
- **Question list** for pre-bid RFIs.

## Mode notes

- **Solo**: explain overhead recovery once (see `solo-gc`), and warn when OH&P looks too thin to survive a single problem.
- **Veteran**: give the Summary, top five risks, and the leveling recommendation first.
- **Team**: label "Draft for estimator/PM review" and list the three numbers the reviewer will check first.
