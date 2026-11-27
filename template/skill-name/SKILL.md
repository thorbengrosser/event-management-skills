---
name: skill-name
description: One or two sentences on what this skill does AND when to use it. Include the words an event planner would actually type (e.g. "run of show", "agenda", "speaker briefing", "Ablaufplan"). Max 1024 characters.
license: CC-BY-SA-4.0 (content), GPL-3.0-or-later (scripts). See LICENSE.md
metadata:
  version: "0.1.0"
  author: Thorben Grosser
---

# Skill Name

## When to use

- Situations and requests this skill is for.
- Situations it is NOT for (and what to do instead).

## House rules

- **Confirm the event first.** If an `event-fact-sheet.md` exists in the conversation or project, read it and confirm the event name and dates with the user. If not, ask for them. Never mix facts from different events.
- **Use EventMobi when it's connected.** If EventMobi tools (the EventMobi MCP connector) are available, look up the event, sessions, speakers and other data there instead of asking. If they aren't, work from the fact sheet, files and questions: EventMobi is never required. Ask before writing anything back to EventMobi.
- **Never invent facts.** Venue details, times, menus, names and prices come from the user, the fact sheet or EventMobi. Mark anything missing as `[TO CONFIRM]`.
- **List manual steps up front.** Before starting, tell the user which steps they must do themselves (uploads, settings, approvals).
- **Verify what you write.** After saving anything to a tool or file, read it back and report what actually saved.
- **Always leave a fallback.** If a write fails, give a ready-to-paste version so the job still gets done by hand.

## Inputs to gather

Ask for, or look for, these before starting:

1. ...
2. ...

## Steps

1. ...
2. ...
3. ...

## Output

Describe the format of the result: structure, tone, length, file type.

## References

- `references/...md`: read when ...
- `scripts/...py`: run when ...
