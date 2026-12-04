# Hardhat: a construction office in a box for Claude

Hardhat gives Claude the working knowledge of a general contractor's project team. It drafts, reviews, and tracks the paperwork that eats a builder's week, and it adapts to who is using it:

- **Solo owner-operators** get finished, ready-to-send documents plus the business side: pricing for profit, cash flow, invoices, and lien rights.
- **Veterans** get speed and a second set of eyes: batch reviews, exceptions first, math shown.
- **Team members** get drafts ready for their PM's review, a short explanation of why it matters, and coaching to grow.

## Skills

| Skill | What it does |
|-------|--------------|
| `start-here` | Sets your role and company standards (markups, rates, tools, templates) in a profile every skill reads |
| `estimate` | Scope inventory by CSI division, cost build-up, general conditions, sub bid leveling, and the proposal letter |
| `site-walk` | Walk prep sheets and checklists (pre-bid, existing conditions, progress, owner, safety, QA/QC), then a finished report with captioned photos, measurements, risks, and action items |
| `constructability-review` | Cross-discipline plan and spec review: conflicts, missing info, buildability, sequencing, code red flags, and VE ideas, ranked by severity with RFI drafts |
| `rfi` | Writes RFIs that get answered fast, screens sub RFIs, catches scope changes hidden in responses, and keeps the RFI log |
| `change-order` | Notice letters, pricing with correct markups, sub CO review, T&M tickets, and the CO log |
| `submittal-log` | Builds the register from the specs, reviews submittals against them, and tracks long-lead items |
| `pay-app` | Owner pay apps (G702/G703 style), sub pay app review, retainage, waivers, and overbilling checks |
| `meeting-minutes` | OAC and sub meeting minutes from rough notes with carried-forward action items |
| `daily-report` | Field dailies from quick notes, plus weekly rollups |
| `schedule-builder` | Superintendent-style master schedules: reads drawings and specs, gives specialty equipment its own tracks, assigns trades and subs, builds logic-driven CPM, opens in MS Project, with critical path, float, manpower loading, logistics plan, weekly updates, recovery schedules, and time impact analysis |
| `lookahead` | 2–3 week lookaheads with constraint checks against RFIs, submittals, and inspections |
| `specialty-work` | Spots regulated and specialty work (HCAI/OSHPD healthcare, DSA schools, prevailing wage, USTs and fuel systems, asbestos and hazmat, fire protection, labs, cleanrooms, imaging) and lays out what each changes in cost, schedule, inspection, subs, and closeout, using current official sources |
| `sub-roster` | Self-perform vs sub matrix, the company sub roster, bid lists with a coverage check, finding new subs when a trade is thin, and prequal and COI tracking |
| `sub-scope` | Subcontract scopes, a trade gap matrix, and the buyout log |
| `closeout` | Punch lists, closeout document tracking, retainage release, and lessons learned |
| `solo-gc` | Back office for small shops: pricing, proposals, invoicing, collections, cash flow, licensing, and liens |
| `jobsite-coach` | Plain-language explanations of documents and terms, escalation emails, and career growth plans |

## Getting started

1. Install the plugin. In Claude Code: `/plugin install hardhat --marketplace johnellis420/hardhat`. In the Claude app: add the `hardhat.plugin` file.
2. Run `/hardhat:start-here` and answer a few questions about your role and company.
3. Try a skill on a real document: "Review this sub's pay app," "Write an RFI about this ceiling height conflict," or "Turn my notes into OAC minutes."

Your company profile is saved as `hardhat-profile.md` in your working folder. Edit it anytime, or tell Claude to change a standard.

## Works with your tools

Hardhat is tool-agnostic. It writes spreadsheets and documents you can import into Sage, QuickBooks, Procore, MS Project, or whatever your company runs, and it uses your company's own log formats when you point it at them. See `CONNECTORS.md` for optional connections.

## Guardrails built in

- Drafts only: nothing is sent, signed, or certified without you.
- No invented prices, deadlines, or legal rules. Missing numbers are marked VERIFY, and state-specific lien and licensing rules are looked up from current sources.
- Notice-of-change and reservation-of-rights language is protected by default.
- It is not a lawyer, CPA, or engineer of record, and says so when it matters.
