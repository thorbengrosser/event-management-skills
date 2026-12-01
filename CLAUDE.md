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
- The full advent schedule is in `ROADMAP.private.md` (gitignored, local only; never commit it or copy upcoming skill names into tracked files). `ROADMAP.md` is the public teaser: reveal a skill there only in its own release. No real client names or data anywhere in this public repo.
- Releases: one skill per release, 0.1.0, 0.2.0 … until 1.0.0 after Christmas. Add a `## <version>` section to `CHANGELOG.md`, bump `metadata.version` in `marketplace.json`, then tag `v<version>` on `main`; the release workflow builds the zips and uses the changelog section as release notes.
- Licensing: content is CC BY-SA 4.0, code in `scripts/` is GPL-3.0-or-later. Put an SPDX header in new code files.
