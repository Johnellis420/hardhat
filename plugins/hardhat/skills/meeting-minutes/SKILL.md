---
name: meeting-minutes
description: Turns rough notes, transcripts, or voice-to-text from construction meetings into clean minutes, covering OAC (owner-architect-contractor) meetings, subcontractor coordination, preconstruction, pre-installation, and internal project meetings. Carries open items forward with numbered action items, owners, and due dates, and flags commitments that affect cost or schedule. Use when the user says "write the minutes", "OAC minutes", "clean up my meeting notes", "sub meeting notes", "turn this transcript into minutes", or "what's still open from last meeting".
---

# Meeting Minutes

Read `hardhat-profile.md` for mode and the company's minutes format. Ask for the previous meeting's minutes if this is a recurring meeting; open items carry forward.

## Structure

1. **Header**: project, meeting type and number, date/time, location or call, author, next meeting.
2. **Attendees**: name, company, role; note absent invitees.
3. **Old business**: every open item from last minutes keeps its number (for example 3.04 = meeting 3, item 4). Update status; close only when the notes say it closed.
4. **New business** grouped by topic: safety, schedule, RFIs, submittals, changes, procurement, quality, owner items, design items, site logistics.
5. **Decisions made**: who decided, what.
6. **Action items table**: #, Item, Responsible (person and company), Due date, Status.
7. **Closing statement** using the company's standard, or: "These minutes reflect the author's understanding. Notify the author in writing within [X] business days of any corrections; otherwise they stand as recorded." Ask the user for X if not in the profile.

## Rules

- Record what was said and decided. Never invent attendees, dates, or commitments. Mark unclear items "TBD, confirm with [name]".
- Neutral, factual tone. No blame language.
- When anyone directs added work, accepts a delay, or changes a material, add "Potential change, see PCO ___" and list it for `change-order`.
- When an RFI or submittal is discussed, use its log number.
- Output as a document (docx or the company's format) plus the action items as a table the user can paste into email.

## Mode notes

- **Solo**: short format; action items first.
- **Veteran**: match house format exactly; surface items that hurt cost or time at the top.
- **Team**: "Draft for PM review"; note any item where the attribution was unclear in the notes.
