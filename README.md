# event-management-skills

A library of [Agent Skills](https://agentskills.io) for event planners: conferences, trade shows, corporate events, meetups.
Every skill is self-contained and can be used on its own in Claude (claude.ai, Claude Code, the API) or in any other tool that supports Agent Skills.

## Skills

| Skill | What it does |
|---|---|
| [`event-fact-sheet`](skills/event-fact-sheet/SKILL.md) | Turns the event website, design guidelines, emails and notes (or EventMobi) into one fact sheet: `event-fact-sheet.md` plus a one-page website in the event's look. Asks at most five questions, keeps a change log. Other skills read it. |

## Installing

**claude.ai / Claude desktop & mobile**
Download the skill's `.zip` from the [latest release](../../releases/latest), then upload it under *Settings → Capabilities → Skills*.

**Claude Code**
```
/plugin marketplace add thorbengrosser/event-management-skills
/plugin install event-planning@event-management-skills
```
Bundles: `event-planning` (before the event).

**Any Agent Skills-compatible tool**
Copy the folder `skills/<skill-name>/` into that tool's skills directory.

## Repository layout

```
skills/<skill-name>/        one folder per skill, fully self-contained
  SKILL.md                  required: frontmatter + instructions
  LICENSE.md                licence notice for this skill
  references/               longer docs, loaded only when needed
  scripts/                  helper code the skill can run
  assets/                   templates and sample files
  evals/evals.json          test prompts for this skill
template/skill-name/        skeleton for new skills
.claude-plugin/             marketplace.json (bundles for Claude Code)
scripts/                    repo tooling: new-skill.sh, validate.py
```

## Licence

- Skill content (`SKILL.md`, `references/`, `assets/`, docs): [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0)
- Code (`scripts/` folders inside skills, repo tooling): [GPL-3.0-or-later](LICENSE-GPL-3.0)

See [LICENSING.md](LICENSING.md) for details. Contributions are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).
