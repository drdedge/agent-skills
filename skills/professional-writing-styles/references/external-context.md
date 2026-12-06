# External context

How to read firm, fund, investor and deal facts. This skill stores none. Facts live outside it, in material the user supplies or in governed sources, and are read at drafting time.

## Where facts come from, in order
1. Material in the current conversation: pasted text, attached files, the user's own statements.
2. Reference files the user points to: project files, a shared fact pack, a SharePoint or Drive folder.
3. Approved sources reachable through connectors, such as an approved answer library, a research hub or a reporting system, read with the user's own permissions.

If none of these holds a fact the draft needs, use `[[TBC: what is needed]]`. Do not fill gaps from general knowledge about your firm, from earlier drafts or from unrelated conversations.

## Before drafting
1. Identify the entity (firm, fund, vehicle or share class), the audience and the as-of period.
2. Read only the files relevant to that entity, audience and period. Do not open other investors' files.
3. Check that every figure you will use matches the entity and period. Do not mix firm AUM with fund NAV, or current performance with a historical snapshot.

## Treating what you read
- A fact's status decides how you may use it:

| Status | Use |
|---|---|
| Sourced or user-confirmed | Use, citing source and as-of date where the medium allows |
| Unverified | Use only with a placeholder or flag in Items for review |
| Superseded | Do not use for current statements; keep for historical description |
| Illustrative | Never present as fact |

- A fact's use classification decides where it may appear:

| Classification | External drafts | Internal drafts |
|---|---|---|
| Public, or approved for external use | Yes | Yes |
| Internal-only | No, unless the user confirms approval | Yes |
| Specific audience | Only for that audience | Yes |
| Unknown | Treat as internal-only and flag | Yes |

- Use approved wording verbatim where the source supplies it.
- Prior communications and earlier drafts are context, not proof. Check them against current facts.
- When sources conflict materially, do not choose silently. State the conflict or ask.
- If material may be non-public (private-side borrower data, unannounced deals), follow section 6 of `regulated-content.md`.

## Never write back
Do not create or edit fact files, investor files or preference files as a side effect of drafting. If the user wants a fact recorded, tell them which external file or system should hold it and give them the record in the format below to paste in.

## Recommended format for external fact files
For anyone maintaining a fact pack the skill will read. One file per topic (identity, strategy, performance, team, operations), one per fund or project, and one per investor, each listed in an index file.

Each fact record:

| Field | Content |
|---|---|
| ID | Stable identifier, e.g. PERF-FUNDA-2026Q2-NETIRR |
| Claim or value | The fact, with units |
| Entity and scope | Firm, fund, strategy, share class or investor |
| Source | Document and page or section, or user statement and date |
| As-of date | Date the fact is true at |
| Status | Sourced, user-confirmed, unverified, superseded or illustrative |
| Use | Public, approved for external use, internal-only, specific audience or unknown |
| Approved wording | Exact wording, only where actually approved |
| Basis | For figures: gross or net, currency, period, method, benchmark |
| Notes | Exceptions, qualifications, owner |

Investor and project files reference fact IDs rather than copying numbers, so each figure lives in one place.
