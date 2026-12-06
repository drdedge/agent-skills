---
name: application-tracker
description: Keeps one Markdown table of every job application in _tracker.md, with a fixed status vocabulary, next actions and deadlines, and flags overdue follow-ups. Use when the user wants to log an application, update a status (heard back, interview booked, rejected, offer, withdrew), list what is outstanding or review past outcomes, and after cv-tailor or cover-letter-writer creates an application. Do not use to write CVs or letters, to analyse a job description, or as a source for anything public; public-web-cv must never read the tracker.
---

# Application tracker

One Markdown file, two tables, manual updates. A memory aid, not an automation: no scraping, no email or calendar integration.

## Configuration

Read `career-kit.config.md` at the root of the career folder for the applications folder (default `01_Applications/`) and employers not to name. The tracker is `<applications>/_tracker.md`.

## Format

```markdown
# Application tracker

_Last updated YYYY-MM-DD._

## Active

| Applied | Company | Role | Status | Next action | Deadline | Folder |
|---|---|---|---|---|---|---|
| 2026-11-12 | Northwind Analytics | Senior Data Engineer | Applied | Wait for response | - | 2026-11_northwind-analytics_senior-data-engineer |
| - (prepared 2026-11-03) | Software company (name withheld) | Data Platform Lead | Drafted | Review CV | - | 2026-11_software-company-confidential_data-platform-lead |

## Closed

| Applied | Company | Role | Status | Outcome | Folder |
|---|---|---|---|---|---|
| 2026-09-02 | Fabrikam Logistics | Analytics Engineer | Rejected | After first interview | 2026-09_fabrikam-logistics_analytics-engineer |
```

- **Applied** is the submission date, or `- (prepared YYYY-MM-DD)` if not yet sent.
- **Folder** is the application folder name.
- **Employers not to name:** the Company cell gives a generic description and "(name withheld)".

## Status vocabulary (fixed)

The Status cell holds exactly one of these. Detail goes in Next action or Outcome, never in Status.

**Active:**

| Status | Meaning |
|---|---|
| `Drafted` | Prepared, not sent |
| `Applied` | Submitted, no response yet |
| `Acknowledged` | Receipt confirmed |
| `Recruiter screen` | Talking to a recruiter before the employer |
| `Phone screen booked` | First call with the employer scheduled |
| `Phone screen complete` | First call done, awaiting next step |
| `Assessment` | Take-home, case study or test set or in progress |
| `Interview round N` | N is a number: `Interview round 1`, `Interview round 2` |
| `Final stage` | Final interview or panel |
| `Offer pending` | Offer signalled, not received |
| `Offer received` | Formal offer in hand |
| `On hold` | Paused by either side, still live |

**Closed:**

| Status | Meaning |
|---|---|
| `Rejected` | By the employer |
| `Withdrew` | By the candidate |
| `Ghosted` | No response 60 or more days after the last contact |
| `Offer accepted` | |
| `Offer declined` | |

### Normalising other values

1. Map obvious synonyms: "Interviewing" becomes `Interview round N` (N from `notes.md`, else ask); "Take-home" or "Case study" becomes `Assessment`; "Sent" or "Submitted" becomes `Applied`; "Draft" or "Not sent" becomes `Drafted`; "No reply" after 60 days becomes `Ghosted`. Move extra words to Next action or Outcome.
2. If nothing fits, check the folder's `notes.md` for the latest dated status. Use `Applied` if it was sent, otherwise `Drafted`, and put `Confirm status (was: "<original>")` in Next action.
3. List every change (old to new) and write only after the user confirms. The tracker is their record.

## Workflow

**Add an application:** create the tracker if missing; add an Active row with the date (or prepared date), company, role, a status from the list (usually `Drafted` or `Applied`), one short next action, any deadline and the folder name; update "Last updated".

**Update a status:** find the row; set Status, Next action and Deadline; normalise any other non-standard cells you notice and report them; move the row to Closed with an Outcome when the status is a closed one; append a dated line to the folder's `notes.md`, for example:

```
## Status update 2026-11-20
Moved to "Interview round 2". Recruiter confirmed Tuesday 2pm with the head of data.
```

**List outstanding:** show the Active table and highlight overdue next actions, deadlines within three days, and applications over 14 days old with no response (suggest a polite follow-up).

**Review outcomes:** show Closed rows from the last 90 days grouped by outcome. Point out a pattern only if the data clearly supports it.

## Rules

- **Never delete rows.** Closed rows stay.
- **Every row points to its folder.**
- **One source of truth.** Headline status lives here; detail lives in `notes.md`.
- **Private.** The tracker and application folders never feed anything public.
