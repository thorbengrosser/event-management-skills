# Roadmap: the advent calendar

Twelve skills, one every other day, 1–23 December 2026. Twelve good skills beat twenty-four half-finished ones: the day in between goes into design, evals and testing. After Christmas we consolidate: merge overlaps, tidy bundles in `marketplace.json`, cut a v1.0 release.

Every skill here passed four tests:
1. **Platform-independent, EventMobi-aware:** works from websites, files, photos, exports or notes; produces docs, messages or files. No event platform required, but when the EventMobi MCP connector is available the skill uses it.
2. **Recurring:** came up repeatedly in real event work.
3. **Real judgement:** Claude adds thinking, not just API calls.
4. **Beats a plain prompt:** the skill carries structure, rules or code that an LLM would not get right unprompted. Plain copywriting does not count.

## Schedule

| Day | Skill | Phase | What it does | Status |
|---|---|---|---|---|
| 1 | `event-fact-sheet` | Before | Confirms which event, then holds the facts: venue, times, menus, contacts, visual identity. A plain Markdown file with a stable structure, so other skills and other LLMs can read it. | Ready |
| 3 | `run-of-show` | Before | Minute-by-minute run of show / Ablaufplan. | Needs design: the output format decides whether this is worth having. |
| 5 | `site-visit-capture` | Before | "I'm at the venue": what to clarify now, discrepancies with earlier emails, confirmation email. | Needs design: define inputs (photos, voice notes, plans) and outputs. |
| 7 | `staff-shift-plan` | Before | Names, roles, shifts, positions → master table and printable cards; quick reprints after changes. | Needs design: all crew roles, not just check-in staff. |
| 9 | `event-print-collateral` | Before | Signage, Wi-Fi password sheets, menu cards, maps, thermal labels (with printer rules built in). | Needs design: settle the full list of printables. |
| 11 | `seating-plan` | Before | Guest list + constraints (VIPs, couples, keep-apart, dietary) → table plan and place cards; re-solves on day-of drop-outs. Solver script. | Needs design |
| 13 | `photographer-shot-list` | Before | Run of show + must-have people → timed shot list for photo/video crew. | Needs design |
| 15 | `crew-morning-brief` | On site | Last night's notes + today's run of show → two-minute crew stand-up: changes, risks, who does what. Also covers shift handover notes. | Ready |
| 17 | `paper-survey-digitizer` | After | Scanned feedback forms → spreadsheet by session. | Ready |
| 19 | `post-event-debrief` | After | Running notes and transcripts → debrief doc and follow-up list. | Ready |
| 21 | `event-intro-animation` | Any | Branded opener and title animations. | Ready |
| 23 | `event-video-edit` | After | Cutting and assembling event footage. | Ready |

## Considered and dropped

So we don't propose them again:

| Skill | Why not |
|---|---|
| `event-comms-drafter` | Copywriting. LLMs already do this well without a skill. |
| `attendee-list-reconcile` | A plain prompt does the job. |
| `event-kit-checklist` | No clear point beyond a generic list. |
| `feedback-presenter` | Dull; mostly covered by `paper-survey-digitizer` and `post-event-debrief`. |
| `mc-cue-cards` | Too thin. |
| `door-flow-calculator` | Too much for now. Could come back later. |

## Design rules

- **Skills don't call each other.** If `event-fact-sheet.md` (or a visual identity file) exists in the conversation or project, a skill uses it; otherwise it asks a few quick questions itself.
- **EventMobi when connected, never required.** If the EventMobi MCP tools are available, a skill reads the event, sessions, speakers and other data from there instead of asking, and asks before writing anything back. Without them, the same skill works from the fact sheet, files and a few questions.
- **Work per event in a Project.** Keep the fact sheet in the event's Project so every skill picks it up.
- **House rules** (in every `SKILL.md`, see `template/`): confirm the event first, list manual steps up front, verify writes, give a paste-ready fallback.
- **No real client data.** Examples use invented events, people and companies.

## Out of scope for this repo

Skills that only work with a specific platform's API (check-in rescue, app staff setup, schedule sync, sign-up builders, stream ops) and client-specific skills belong in a separate private repo.
