# Roadmap: the advent calendar

Twelve skills, one every other day, 1–23 December 2026. Each one opens with its own release (0.1, 0.2, 0.3 …). After Christmas we tidy up and release 1.0.

Every skill here has to pass four tests:
1. **Platform-independent, EventMobi-aware:** works from websites, files, photos, exports or notes; produces docs, messages or files. No event platform required, but when the EventMobi MCP connector is available the skill uses it.
2. **Recurring:** solves something that comes up again and again in real event work.
3. **Real judgement:** Claude adds thinking, not just API calls.
4. **Beats a plain prompt:** the skill carries structure, rules or code that an AI would not get right unprompted. Plain copywriting does not count.

## Calendar

| Day | Release | Skill | What it does |
|---|---|---|---|
| 1 | 0.1 | `event-fact-sheet` | One fact sheet for your event: venue, times, menus, contacts, look and feel. Other skills read it. |
| 3 | 0.2 | 🎁 | Opens on 3 December |
| 5 | 0.3 | 🎁 | Opens on 5 December |
| 7 | 0.4 | 🎁 | Opens on 7 December |
| 9 | 0.5 | 🎁 | Opens on 9 December |
| 11 | 0.6 | 🎁 | Opens on 11 December |
| 13 | 0.7 | 🎁 | Opens on 13 December |
| 15 | 0.8 | 🎁 | Opens on 15 December |
| 17 | 0.9 | 🎁 | Opens on 17 December |
| 19 | 0.10 | 🎁 | Opens on 19 December |
| 21 | 0.11 | 🎁 | Opens on 21 December |
| 23 | 0.12 | 🎁 | Opens on 23 December |
| After Christmas | 1.0 | | All skills reviewed, overlaps merged, bundles tidied. |

## Design rules

- **Skills don't call each other.** If `event-fact-sheet.md` (or a visual identity file) exists in the conversation or project, a skill uses it; otherwise it asks a few quick questions itself.
- **EventMobi when connected, never required.** If the EventMobi MCP tools are available, a skill reads the event, sessions, speakers and other data from there instead of asking, and asks before writing anything back. Without them, the same skill works from the fact sheet, files and a few questions.
- **Work per event in a Project.** Keep the fact sheet in the event's Project so every skill picks it up.
- **House rules** (in every `SKILL.md`, see `template/`): confirm the event first, list manual steps up front, verify writes, give a paste-ready fallback.
- **No real client data.** Examples use invented events, people and companies.

## Out of scope for this repo

Skills that only work with a specific platform's API (check-in rescue, app staff setup, schedule sync, sign-up builders, stream ops) and client-specific skills belong in a separate private repo.
