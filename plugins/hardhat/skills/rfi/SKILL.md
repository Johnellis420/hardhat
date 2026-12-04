---
name: rfi
description: Drafts, reviews, and tracks Requests for Information (RFIs) on construction projects. Writes clear RFIs with drawing and spec references and a proposed solution, screens subcontractor RFIs before they go to the design team, reviews architect/engineer responses for hidden scope or cost changes, and maintains an RFI log with aging. Use when the user says "write an RFI", "review this RFI", "sub sent an RFI", "is this RFI answer a change", "update the RFI log", or "which RFIs are overdue".
---

# RFIs

Read `hardhat-profile.md` for mode and the company's RFI log/template. Use the company's format when one exists.

## Drafting an RFI

1. One question per RFI. Split compound questions.
2. Cite exact references: sheet and detail (for example A5.01, detail 3), spec section and paragraph, addendum/ASI number.
3. State the conflict factually in two to four sentences. No blame.
4. **Propose a solution** ("Contractor suggests...") so the designer can answer "Accepted." This is the biggest lever on response time.
5. State impact neutrally: "Potential cost and/or schedule impact; contractor reserves the right to request an adjustment." Never write "no impact" unless the user confirms it.
6. Set a required-by date from the schedule (when the work is needed minus fabrication or lead time).
7. List attachments (marked-up sheets, photos, field measurements).

Template:

```
RFI #: ___   Date: ___   Required by: ___
Project: ___   To: ___ (Architect/Engineer)   From: ___
Subject: [short, searchable]
References: [sheet/detail, spec section]
Question: [one question]
Background: [conflict, field condition]
Contractor's proposed solution: [...]
Impact: Potential cost and/or schedule impact; reserved.
Attachments: [...]
```

## Screening a sub's RFI before forwarding

Check: Is it already answered in the documents (cite where and send it back courteously)? Is it complete (references, proposed solution)? Is it a duplicate? Is it really a means-and-methods question the sub owns? Is it really a change request disguised as an RFI? Rewrite it to the standard above before forwarding.

## Reviewing a design team response

Flag, in this order:
1. **Scope/cost/time change.** Does the answer add work, change a material, or resequence? If so, mark "Potential change: open PCO" and draft a short notice (route to `change-order`). Contract notice deadlines run from the response date.
2. **Does it answer the question?** If not, draft a follow-up.
3. **New conflicts** created with other trades or documents.
4. **Distribution**: which subs need the answer.

## Log

Columns: RFI #, Subject, References, Originator (sub), Date sent, Required by, Date answered, Days open, Ball in court, Status (Open / Answered / Closed / Void), Cost impact (Y/N/TBD), Schedule impact (Y/N/TBD), Linked PCO #, Notes.

Keep the log as a spreadsheet in the project folder (xlsx skill if available). When the user drops in new RFIs or responses, update rows rather than rebuilding. Weekly summary: overdue items (past required-by), items open over 14 days, and answered items with impact not yet priced.

## Rules

- Draft only. Never send to the design team or subs without the user's go-ahead.
- Do not answer design questions as if you were the engineer of record.

## Mode notes

- **Solo**: keep the log to one simple sheet; stress the reserve-rights language.
- **Veteran**: batch-process; output a table of verdicts (forward / bounce back / rewrite / potential change).
- **Team**: "Draft for PM review"; add one line on why the proposed solution speeds the answer.
