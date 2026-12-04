---
name: sub-roster
description: Keeps the company's subcontractor roster and self-perform capabilities, builds bid lists by trade, checks bid coverage for each estimate, finds new subs when a trade is thin, and tracks prequalification (license, insurance and COI expiration, bonding, ratings). Use when the user says "who do we invite", "build a bid list", "find me an electrician", "we need more drywall bidders", "import our sub list", "sub roster", "prequalify this sub", "whose COI is expiring", "do we self-perform this", or "rate this sub".
---

# Sub Roster, Self-Perform, and Bid Lists

Read `hardhat-profile.md` first for mode, markets, project size, and the **Self-perform** section. If the profile has no Self-perform section, ask those questions (step 1) before building any bid list, and offer to save the answers to the profile.

The roster is a standing company list, not a per-job file. Save it as `hardhat-sub-roster.xlsx` (load the xlsx skill if available; otherwise `hardhat-sub-roster.csv`) next to the profile, unless the profile names the company's own sub list. **A company sub list always wins over Hardhat's format**: read and update theirs, and only add columns they agree to.

## 1. Self-perform matrix

For each CSI division the company touches (use `estimate/references/csi-divisions.md`), record one of:

- **Self-perform**: own crews do it. Record crew size, trades, and the job size or volume where it stops working (for example "framing up to about 3,000 SF; above that, sub it").
- **Sub**: always bought out.
- **Either**: decided per job. Record the deciding factor (size, schedule, crew availability, owner requirement).

Rules:
- Capacity is concurrent, not per job. Before assigning self-perform work on a new bid, check what the same crew is committed to on active jobs in the same window. If it is double-booked, say so and list the scope to bid out as a backup.
- Self-performed scope is priced with the profile's burdened labor rates in `estimate`; never with a sub number marked up.
- On public or prevailing-wage work, flag that self-perform labor rates must follow the applicable wage determination (verify with the current official source).

## 2. Build or import the roster

Import whatever exists: a spreadsheet, an accounting or ERP vendor export (Sage, QuickBooks, Foundation), a PM platform directory, email signatures, or past bid tabs. Deduplicate by company name and license number. Ask about anything ambiguous instead of merging guesses.

Columns:

| Column | Notes |
|--------|-------|
| Company | Legal name as licensed |
| Trades | CSI divisions or trade names; one sub can cover several |
| Contact, phone, email | Estimating contact and PM contact if different |
| Service area | Cities or counties they actually work in |
| Typical job size | Range they bid comfortably |
| Union / open shop | Matters for labor agreements and some owners |
| License # and status | From the state's official lookup, with the date checked |
| GL / auto / WC / umbrella limits | From the current COI |
| COI expiration | Earliest expiring policy |
| Additional insured on file | Yes / No / Not checked |
| Bonding capacity | Single job and aggregate, if known |
| Certifications | DBE/MBE/WBE/SBE/veteran-owned, and manufacturer certs |
| Status | Lead / Prequalifying / Approved / Approved with conditions / Do not use |
| Rating (1-5) | Price, quality, schedule, paperwork, safety; one overall |
| Jobs with us | Project names and years |
| Notes | Short and factual ("slow on submittals," "strong punch crew") |
| Source | Company list / Referral / Web search / Plan room |
| Last updated | Date |

Never fill a license number, insurance limit, rating, or bonding capacity from memory or a guess. Leave it blank or mark `VERIFY`.

## 3. Bid list for a job

Inputs: the estimate scope inventory (or the user's trade list), job location, size, schedule, and any owner requirements (union, prevailing wage, certification goals, owner-approved sub list). If `specialty-work` flagged regimes for the job, add their requirements to each trade's prequal (for example DIR registration in California public works, ASSE 6010 medical gas installers, ICC-certified UST installers and decommissioners in Washington, certified asbestos abatement contractors).

1. Drop every Self-perform division from the bid list. For Either divisions, ask once or apply the profile rule, and say which you chose.
2. For each trade to buy out, pull roster subs that are **Approved** (or Approved with conditions), cover the trade, work in that location, and fit the job size. Exclude **Do not use**, and flag expired licenses or COIs instead of silently dropping them.
3. Rank by fit: rating, recent jobs with us, job size match, and capacity notes. Do not rank by price history alone.
4. **Coverage check**, per trade:
   - **Self-perform**: own crew (capacity checked)
   - **Covered**: 3 or more qualified bidders
   - **Thin**: 1-2 qualified bidders
   - **None**: no qualified bidders
   Lead the output with every Thin and None trade. Those are where bids get blown.
5. Output a bid list table (Trade, Sub, Contact, Status, Flags) and offer to draft the invitation to bid from `sub-scope` bid packages. Do not send invitations without the user's go-ahead.

## 4. Finding new subs

When a trade is Thin or None, or the user asks for subs they don't have:

1. Ask for anything the search needs and you don't have: location, trade, job size, union or open shop, and timing.
2. Search for local subs by trade and area: web search, the company's past bid tabs and emails, plan room bidder lists, trade associations, and manufacturer certified-installer lists. Prefer sources that show commercial work of the right size.
3. List candidates with name, why they look like a fit, source link, and contact info as published. Add them to the roster as **Lead** with Source recorded.
4. Say plainly every time: **these are leads, not prequalified subs.** A Lead never goes on a bid list until it passes the prequalification minimums in `references/prequal-checklist.md`.
5. Offer to draft a short intro email or invitation that also requests the prequal items (license number, COI, references, and a recent similar job). The user sends it.

## 5. Prequalification and upkeep

- Run `references/prequal-checklist.md` when a Lead responds, or when a known sub is being considered for a job bigger than its typical size.
- Verify license status in the state's official contractor lookup, and look up current requirements instead of relying on memory. Record what was checked and the date.
- **Expirations**: on request (or monthly if the user sets a reminder), list COIs and licenses expiring in the next 30 days and draft the request for an updated certificate. On active jobs, an expired COI is a payment and access issue: flag it before the next pay app.
- **Ratings**: after closeout (see `closeout` lessons learned) or a notable event, ask for a 1-5 score and a one-line factual note. Keep notes factual and professional, since rosters get shared and subpoenaed.

## Mode notes

- **Solo**: keep the roster to one sheet and only the columns that matter (trade, contact, license, COI expiration, rating). Stress the uninsured-sub risk: if a sub has no valid insurance, their injured worker or damage claim can land on you. Suggest building at least two bidders per trade before the next bid.
- **Veteran**: lead with the coverage check and expirations. Batch-import and dedupe without hand-holding.
- **Team**: label outputs "Draft for PM/estimator review." Never mark a sub Approved or Do not use yourself; propose it with reasons and let the owner of the list decide. Add a "Why this matters" note on prequalification the first time.
