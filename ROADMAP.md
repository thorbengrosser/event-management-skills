# Roadmap: the advent calendar

One new skill per day, 1–24 December 2026. After Christmas we consolidate: merge overlaps, tidy bundles in `marketplace.json`, cut a v1.0 release.

Every skill here passed three tests:
1. **Platform-independent:** works from files, photos, exports or notes; produces docs, messages or files. No specific event platform required.
2. **Recurring:** came up repeatedly in real event work.
3. **Real judgement:** Claude adds thinking, not just API calls.

## Schedule

| Day | Skill | Phase | What it does |
|---|---|---|---|
| 1 | `event-fact-sheet` | Before | Confirms which event, then holds the facts: venue, times, menus, contacts, visual identity. Other skills read it if present. |
| 2 | `run-of-show` | Before | Minute-by-minute run of show / Ablaufplan. |
| 3 | `site-visit-capture` | Before | "I'm at the venue": what to clarify now, discrepancies with earlier emails, confirmation email. |
| 4 | `event-comms-drafter` | Before | Know-before-you-go, vendor confirmations, thank-yous, drafted from the fact sheet. |
| 5 | `staff-shift-plan` | Before | Names, shifts, doors → master table and printable cards; quick reprints after changes. |
| 6 | `event-kit-checklist` | Before | Packing list: devices, batteries, weights, connectivity, fees. |
| 7 | `event-print-collateral` | Before | Menu cards, signage, maps, thermal labels (with printer rules built in). |
| 8 | `attendee-list-reconcile` | On site | Diff two attendee lists (export vs door list vs client sheet), dedupe, fix, flag. |
| 9 | `paper-survey-digitizer` | After | Scanned feedback forms → spreadsheet by session. |
| 10 | `post-event-debrief` | After | Running notes and transcripts → debrief doc and follow-up list. |
| 11 | `feedback-presenter` | After | Feedback data → presentable summary. |
| 12 | `event-intro-animation` | Any | Branded opener and title animations. |
| 13 | `event-video-edit` | After | Cutting and assembling event footage. |
| 14–24 | _open_ | | Pick from the candidates below or new ideas. |

## Candidates for days 14–24

On-site ideas, not yet scheduled:

| Skill | What it does |
|---|---|
| `seating-plan` | Guest list + constraints (VIPs, couples, keep-apart, dietary) → table plan and place cards; re-solves on day-of drop-outs. Solver script. |
| `mc-cue-cards` | Run of show + speaker bios → moderator cards with intros, transitions, timing cues; rebuilt in seconds after a speaker swap. |
| `door-flow-calculator` | Attendees, desks, seconds per check-in → queue time, staff needed, when to open doors. Small script. |
| `photographer-shot-list` | Run of show + must-have people → timed shot list for photo/video crew. Pairs with the video skills. |
| `crew-morning-brief` | Last night's notes + today's run of show → two-minute crew stand-up: changes, risks, who does what. Also covers shift handover notes. |

## Design rules

- **Skills don't call each other.** If `event-fact-sheet.md` (or a visual identity file) exists in the conversation or project, a skill uses it; otherwise it asks a few quick questions itself.
- **Work per event in a Project.** Keep the fact sheet in the event's Project so every skill picks it up.
- **House rules** (in every `SKILL.md`, see `template/`): confirm the event first, list manual steps up front, verify writes, give a paste-ready fallback.
- **No real client data.** Examples use invented events, people and companies.

## Out of scope for this repo

Skills that depend on a specific platform's API (check-in rescue, app staff setup, schedule sync, sign-up builders, stream ops) and client-specific skills belong in a separate private repo.
