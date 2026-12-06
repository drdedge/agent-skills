# Vault schema

The structure of the experience vault (default `00_Master/experience-vault.md`). Used by experience-vault to append and search, by cv-tailor and cover-letter-writer to find evidence, and by public-web-cv to decide what may be published.

## Contents
- Document layout
- Numbered sections
- Role and project structure
- Session blocks and precedence
- Publishability markers
- Skeleton for a new vault
- Capture-session template

## Document layout

```
# <Name>: experience vault           single H1
> Purpose and how to use              short blockquote preamble
---
## 1. ... ## 15.                      numbered base sections, in order
## Session: YYYY-MM-DD - <focus>      dated session blocks, appended at the end, oldest first
```

Headings may use a hyphen or an em dash as the separator. Match both when searching.

## Numbered sections

| # | Heading | Holds | Publish default |
|---|---|---|---|
| 1 | `## 1. Personal and contact` | Contact details, location, personal facts | **Never public** |
| 2 | `## 2. Career at a glance` | Dated list of roles | `publish_default` |
| 3 | `## 3. Career narrative` | Why each move happened | `publish_default` |
| 4 | `## 4. Roles` | One `### 4.N <Title> - <Organisation>` block per role, newest first | `publish_default` |
| 5 | `## 5. Projects` | One `### Project - <name> (<organisation>)` block per project | `publish_default` |
| 6 | `## 6. Skills and tools` | Skills by category | `publish_default` |
| 7 | `## 7. Education` | `### <Degree> - <Institution>` | `publish_default` |
| 8 | `## 8. Certifications and training` | List | `publish_default` |
| 9 | `## 9. Talks, publications, media` | List | `publish_default` |
| 10 | `## 10. Awards and recognition` | List | `publish_default` |
| 11 | `## 11. Interview stories` | `### Story - <title>` in situation, task, action, result form | `publish_default` |
| 12 | `## 12. References and relationships` | Referees and contacts | **Never public** |
| 13 | `## 13. Side projects` | Personal builds and interests | `publish_default` |
| 14 | `## 14. Things I do not want to do` | Preferences and deal-breakers | **Never public** |
| 15 | `## 15. Job-search log` | Search history | **Never public** |

Never-public sections cannot be made public by a tag. They hold contact details, referees, preferences and job-search activity.

## Role and project structure

In the numbered sections, every role and project uses three sub-sections:

```markdown
#### Overview (factual)
What it was, scope, technology, team, dates. No spin.

#### Impact / deliverable (factual)
What landed, the numbers, who used it, delivery stage, expected or realised.

#### CV wording
Prose the user is comfortable saying aloud.
```

**Which part to trust:** claims, numbers and delivery stages come from the two factual parts. CV wording supplies phrasing and emphasis only. If the wording states something the factual parts do not support, flag it rather than use it.

## Session blocks and precedence

New material is appended at the end as a dated block and stays there; it is not moved into the numbered sections.

```markdown
## Session: YYYY-MM-DD - <focus>

_Captured YYYY-MM-DD. <one line on what this session covered>._

### Additions to section N - <section name>
### Project - <name> (<organisation>)
### Clarification YYYY-MM-DD - <what it corrects>
### Discrepancies flagged, not resolved
### Open questions (YYYY-MM-DD)
### Answers to open questions (YYYY-MM-DD)
### Metric and delivery-stage register (YYYY-MM-DD)
```

**Precedence, in this order:**

1. A later session beats an earlier session, and any session beats the numbered sections, on the same fact.
2. Within a session, a Clarification or Answers block beats the text it answers.
3. A metric and delivery-stage register is the authority for numbers and stages as of its date. A figure marked expected, conditional, unconfirmed or excluded keeps that label.
4. An item under Discrepancies or Open questions with no later answer is unresolved. Do not use it as a claim; surface it.

## Publishability markers

Plain inline tags, so they survive any editor:

- **Item tag:** `[public]` or `[private]` at the end of a bullet, line or heading.
- **Section default:** a tag on a heading applies to everything beneath it until a lower heading or item has its own tag. `## 7. Education [public]` makes the whole section public.
- **Precedence:** item tag, then the nearest tagged heading above it, then `publish_default` (private unless the config says otherwise). If two sessions tag the same item differently, the later one wins.
- **Never-public sections** ignore `[public]`.
- **Public is not the same as safe.** A `[public]` item still passes public-web-cv's safety filter. The tag records that the user is willing to publish the fact; the filter decides how it may be worded.

Tags are added only with the user's say-so: in capture mode, or when public-web-cv asks about an untagged item. A confirmation outside capture is recorded as a dated session line: `- <item location>: confirmed [public], YYYY-MM-DD.`

## Skeleton for a new vault

```markdown
# <Name>: experience vault

> The source of truth for my CVs. Raw and specific. Later sessions win.

---

## 1. Personal and contact
## 2. Career at a glance
## 3. Career narrative
## 4. Roles
## 5. Projects
## 6. Skills and tools
## 7. Education
## 8. Certifications and training
## 9. Talks, publications, media
## 10. Awards and recognition
## 11. Interview stories
## 12. References and relationships
## 13. Side projects
## 14. Things I do not want to do
## 15. Job-search log
```

## Capture-session template

```markdown
## Session: YYYY-MM-DD - <focus>

_Captured YYYY-MM-DD. <scope of the interview>._

### Project - <name> (<organisation>) [private]

**Overview**
Factual: what, scope, technology, team, dates.

**Impact / deliverable**
Factual: what landed, numbers, users, delivery stage, expected or realised with basis.

**CV wording**
Prose the user is comfortable saying aloud.
```

Inside session blocks the three parts are bold labels rather than H4 headings. They map one-to-one onto the numbered-section sub-sections, and the same trust rule applies.
