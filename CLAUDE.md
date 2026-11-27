# event-management-skills: notes for Claude

This repo is a library of independent Agent Skills for event planners.

- One skill = one folder in `skills/<kebab-name>/` with `SKILL.md` + `LICENSE.md`. Never share files between skills or reference paths outside the skill folder.
- Create new skills with `scripts/new-skill.sh <name>`; don't hand-copy the template.
- Frontmatter `name` must equal the folder name. `description` (max 1024 chars) states what the skill does and when to trigger it, using planners' vocabulary (English and German terms welcome).
- Keep `SKILL.md` lean; put detail in `references/` and say in SKILL.md when to read each file.
- After adding a skill, also update `.claude-plugin/marketplace.json` and the README table.
- Run `python scripts/validate.py` before committing.
- Keep the "House rules" section from the template in every skill. Skills never call each other; they use `event-fact-sheet.md` if present, otherwise ask.
- Every skill is EventMobi-aware: it uses the EventMobi MCP connector when it is available and works fully without it.
- The advent schedule and scope rules are in `ROADMAP.md`. No real client names or data anywhere in this public repo.
- Licensing: content is CC BY-SA 4.0, code in `scripts/` is GPL-3.0-or-later. Put an SPDX header in new code files.
