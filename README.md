# Agent skills

Agent skills I have written for Claude Code: plain folders of instructions, references and small scripts that an agent loads when a task calls for them.

## Skills

| Skill | What it does | Status |
|---|---|---|
| [road-defect-analysis](skills/road-defect-analysis/) | Runs a survey over a folder of road photos: lists frames, has each assessed, groups repeat sightings and drafts FixMyStreet reports for a person to review. | Works on photos. Video input and submission are not included. |
| [road-frame-analysis](skills/road-frame-analysis/) | Assesses one road photo for potholes and surface damage and writes a validated JSON finding with a severity grade. | Works |
| [road-defect-consolidation](skills/road-defect-consolidation/) | Decides whether consecutive flagged frames show one defect or several, so each is reported once. | Works |
| [professional-writing-styles](skills/professional-writing-styles/) | Drafts, restyles and humanises professional finance writing (investor letters, DDQ answers, decision papers, procedures, emails) for its reader, without inventing facts. | Works |
| [linkedin-feed-writing](skills/linkedin-feed-writing/) | Drafts and edits LinkedIn posts from your own ideas and evidence, with calibrated claims and clear attribution. Never publishes. | Works |

The two writing skills work alone; installed together, the LinkedIn skill also uses the professional writing skill's house style and public-content checks.

The three road-defect skills are designed to be installed together. The write-up is at [dave-edgeley.uk](https://dave-edgeley.uk/#projects/potholes). Photo assessment and report preparation are implemented. Dashcam video and submission through FixMyStreet are planned. Nothing is submitted automatically: the output is a shortlist of drafts for a person to check.

## Install

1. Copy a skill folder from `skills/` into `~/.claude/skills/` (all projects) or into a project's `.claude/skills/` folder.
2. Start Claude Code and ask for the task, or invoke the skill by name, for example `/road-defect-analysis`.

```bash
cp -r skills/road-defect-analysis skills/road-frame-analysis skills/road-defect-consolidation ~/.claude/skills/
```

Each skill is a `SKILL.md` with YAML frontmatter, plus optional `references/` and `scripts/`. Paths inside a skill are relative to its folder, and scripts use the Python standard library unless their docstring says otherwise. The instructions avoid tool-specific calls where they can, so they adapt to other agent tools such as OpenCode with little change: point the tool's agent or command definitions at the same `SKILL.md` files.

## Try it without a model

`examples/road-defect-analysis/` holds a small synthetic survey (blank placeholder images, invented coordinates in the North Sea, hand-written findings) so you can run the deterministic scripts end to end. See its README.

## Tests

```bash
python3 -m unittest discover -s tests
```

The tests check every skill's frontmatter and local references, and run the road-defect scripts on the synthetic survey.

## Design principles

- **A person decides.** Skills prepare drafts and shortlists. Anything that leaves the machine, such as a report to a council, is checked and sent by a person.
- **Scripts count; models look.** Listing files, grouping, de-duplication, sorting and arithmetic are done by deterministic scripts. The model is used only where judgement is needed, and its output is validated against a schema.
- **Ask before the expensive step.** Workflows show what they are about to do and how many items it covers before spending time or money.
- **Fail visibly.** A missing or invalid result is counted and flagged, not silently dropped.

## Licence

MIT. See [LICENSE](LICENSE).
