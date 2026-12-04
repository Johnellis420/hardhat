---
name: start-here
description: Sets up Hardhat for a construction company or person. Asks who the user is (solo owner-operator, veteran PM/estimator/owner, or team member), captures company standards (markups, labor rates, tools, templates, state, contract forms), and saves a company profile every other Hardhat skill reads. Use when the user says "set up hardhat", "start here", "get started", "configure this for my company", "change my markups", or when another Hardhat skill finds no company profile.
---

# Start Here: Company Profile Setup

Every Hardhat skill works better with a company profile. This skill creates and maintains it.

## Steps

1. **Look for an existing profile.** Search the working folder and any connected folders for `hardhat-profile.md`. If found, summarize it in five lines or fewer and ask what to change. Skip to step 4.

2. **Ask the user's role** (AskUserQuestion, single choice):
   - **Solo / small owner-operator**: running the whole business, often one to five people
   - **Veteran**: experienced PM, estimator, superintendent, or owner who wants speed
   - **Team member**: APM, project engineer, coordinator, field engineer, assistant super, or new hire inside a larger company

   Read `references/modes.md` and apply the matching mode for the rest of the session.

3. **Capture company standards** in at most two rounds of AskUserQuestion (four questions per round max). Accept free text. Cover:
   - Company name, what they build (tenant improvement, ground-up commercial, multifamily, residential remodel, specialty trade, public work), and what they do NOT take
   - State(s) and cities they work in (drives licensing, tax, lien law, prevailing wage)
   - Typical project size, duration, and how many run at once
   - Tools: estimating/accounting (Sage, QuickBooks, Foundation, Procore, Buildertrend), scheduling (MS Project, P6, spreadsheet), document storage, email
   - Contract forms (AIA A101/A201, ConsensusDocs, owner paper, their own)
   - Money standards: OH&P on base bid, change-order markup on self-performed and on sub work, bond %, insurance %, contingency, retainage withheld from subs and by owners
   - Self-perform labor rates (burdened), if any
   - Existing templates/logs they must keep using
   - Report branding: company colors (hex if known) and the logo file location

4. **Write `hardhat-profile.md`** to the working folder (or the user's chosen project folder) using the template below. Record only what the user said. Leave anything unknown as `not set`.

5. **Suggest a first move** from the table in `references/modes.md` (three skills that fit their role), in one short paragraph.

## Rules

- Never fill markups, rates, or durations with "industry averages" silently. If the user asks what is typical, give a range, label it "typical range, verify against your own history", and record only the number the user confirms.
- If the user's company already has a log or template (RFI log, CO log, minutes format), record its location. Every skill must use the company's format over Hardhat's default.
- Update the profile whenever the user corrects a standard in any later skill; tell them in one line that the profile changed.

## Profile template

```markdown
# Hardhat Company Profile
Updated: YYYY-MM-DD

## Who
- Mode: solo | veteran | team
- User role/title:
- Company:
- Builds: 
- Does not take: 
- Markets (state/cities):

## Typical work
- Project size: 
- Duration: 
- Concurrent projects: 

## Tools
- Estimating/accounting: 
- Scheduling: 
- PM platform / doc storage: 
- Email/calendar: 

## Contracts and money
- Owner contract form: 
- Subcontract form: 
- OH&P on base bid: 
- CO markup, self-performed: 
- CO markup, subcontracted: 
- Bond: 
- Insurance: 
- Contingency: 
- Retainage (owner holds / we hold on subs): 
- Burdened labor rates: 

## Branding
- Colors: 
- Logo file: 

## Company templates and logs (use these first)
- RFI log: 
- CO log: 
- Submittal log: 
- Minutes format: 
- Other: 

## Notes
```
