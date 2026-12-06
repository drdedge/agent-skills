# Audience brief and output formats

Templates for the four files public-web-cv writes to `<master>/web/`. Placeholders are in `<angle brackets>`; none may remain in the output. Site values come from the `public_site` block in `career-kit.config.md`.

## Contents
- Audience brief
- cv.md
- llms.txt
- person.jsonld
- decisions.md

## Audience brief

Used in place of a job description. It does not change between runs.

> **Who reads it:** recruiters, peers and AI agents visiting the site.
> **What they want:** a quick, clear picture of the person's current role, the range of their work, and projects they can open and look at.
> **What it is not:** an application. No target employer, no keyword mirroring, no pitch, no request for work.
> **Tone:** neutral and plain. Facts and outcomes, lightly told. One voice throughout.

Favour breadth, and projects a reader can actually open, over depth on one theme.

## cv.md

One page of plain Markdown. No HTML, tables, images or front matter.

```markdown
# <name, plus post_nominals if the user uses them publicly>

<Headline: current title and field in one line>

<Summary: exactly two sentences. What they do now; the range behind it.>

## Experience

### <Title>, <Organisation>
<Mon YYYY> - <Mon YYYY | present> · <City, Country>

- <Outcome bullet: what was built or changed, for whom, with the result>

## Selected projects

- **[<Project name>](<project_link_prefix><id> or repository URL)**: <one line a first-time reader understands>

## Education

- <Degree>, <Institution> (<YYYY>)

## Skills

- **<Group>**: <skill>, <skill>

## Links

- Website: <public_site.url>
- <Profile name>: <profile URL>
- Contact: via <first profile name> | <approved alias>

Last updated: <YYYY-MM-DD>
```

Rules:

- Experience headings are exactly `### <Title>, <Organisation>`, followed by a line with dates and location separated by ` · `.
- A promotion can be its own entry or a bullet: "Promoted to <title> in <Mon YYYY>."
- Titles and dates match the master CV and the latest vault session exactly.
- Project links use the site prefix or a repository URL. Never invent either.

## llms.txt

The llmstxt.org format: an H1, a blockquote summary, optional short paragraphs, then `##` sections of link lists `- [name](url): notes`. A section called `## Optional` holds links an agent may skip.

```markdown
# <same H1 as cv.md>

> <One or two sentences reusing the cv.md summary wording.>

## CV

- [CV](<public_site.cv_url>): full CV as one Markdown page

## Projects

- [<Project name>](<url>): <same one-liner as cv.md>

## Profiles

- [<Profile name>](<profile URL>)

## Optional

- [Website](<public_site.url>)
```

Every link, name, title, number and date in llms.txt must also appear in cv.md.

## person.jsonld

A schema.org `Person`, pretty-printed UTF-8 JSON, with values copied from cv.md.

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "<cv.md H1 without post-nominals>",
  "url": "<public_site.url>",
  "jobTitle": "<current title exactly as in cv.md>",
  "alumniOf": [{ "@type": "CollegeOrUniversity", "name": "<institution as in cv.md>" }],
  "knowsAbout": ["<skill or field listed in cv.md>"],
  "sameAs": ["<each profile URL>"]
}
```

- Add `"worksFor": { "@type": "Organization", "name": "<organisation as in cv.md>" }` only if the user approved it this run.
- Never include `email`, `telephone`, `address`, `birthDate`, `nationality` or anything salary-like.
- `knowsAbout`: 5 to 12 entries, each a phrase that appears in cv.md.

## decisions.md

A private record of what was left out or changed, and why. **Never published.** Write it so it is harmless if it leaks: describe excluded items by vault location and a generic label, never by the confidential name.

```markdown
# Public web CV: decisions

_PRIVATE. Not for the site. Generated <YYYY-MM-DD>. Previous version archived to <archive>/web/<date>/, or "first run"._

## Inputs
- Latest vault session used: <YYYY-MM-DD>
- Master CV last modified: <YYYY-MM-DD>
- Items confirmed public this run: <N>
- worksFor: approved / not approved
- Contact line: via profile / alias supplied
- Voice: first person / third person

## Excluded
| Vault location | Generic description | Reason |
|---|---|---|

## Softened or generalised
| Vault location | Was (generic) | Now | Reason |
|---|---|---|---|

## Untagged items left private
- <location>: <generic description>

## Checks
- check_web_cv.py: <OK / N errors fixed / warnings>
- Manual review: <done>
```
