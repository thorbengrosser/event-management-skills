---
name: event-fact-sheet
description: Builds and keeps up to date the event fact sheet, the one place for an event's facts (dates, key times, venue and rooms, Wi-Fi, contacts, catering, programme overview, visual identity), as event-fact-sheet.md plus a one-page website in the event's own look. Starts from the event website and whatever else the planner drops in (working document or master doc, design guidelines, brand book, emails, meeting notes, transcripts, agenda) or the EventMobi connector, asks at most five questions, and keeps a change log when new information arrives. Use it when a planner says "make a fact sheet", "event brief", "event overview", "sum up the key facts", "Eckdaten", "Factsheet", "Event-Steckbrief", "Veranstaltungsinfos zusammenfassen", shares an event website or a pile of event emails to condense, or sends a new email or note and wants the fact sheet updated. Other event skills read event-fact-sheet.md, so build it first when work on a new event starts.
license: CC-BY-SA-4.0 (content), GPL-3.0-or-later (scripts). See LICENSE.md
metadata:
  version: "0.1.0"
  author: Thorben Grosser
---

# Event fact sheet

## When to use

- Starting work on an event: "here's the website, make a fact sheet", "pull together everything we know about the summit".
- Updating it: "the venue just sent this", "here are the notes from today's client call".
- Not for writing the run of show, attendee communication or a budget. If the user asks for those, build or update the fact sheet only if they want it, then hand back.

## House rules

- **Confirm the event first.** If an `event-fact-sheet.md` exists in the conversation or project, read it and confirm the event name and dates with the user. If not, ask for them. Never mix facts from different events.
- **Use EventMobi when it's connected.** If EventMobi tools (the EventMobi MCP connector) are available, look up the event, sessions, speakers and other data there instead of asking. If they aren't, work from the fact sheet, files and questions: EventMobi is never required. Ask before writing anything back to EventMobi.
- **Never invent facts.** Venue details, times, menus, names and prices come from the user, the fact sheet or EventMobi. Mark anything missing as `[TO CONFIRM]`.
- **List manual steps up front.** Before starting, tell the user which steps they must do themselves (uploads, settings, approvals).
- **Verify what you write.** After saving anything to a tool or file, read it back and report what actually saved.
- **Always leave a fallback.** If a write fails, give a ready-to-paste version so the job still gets done by hand.

## What never goes in

The sheet gets shared with the whole team and read by other AI tools. Leave out:
- budget, prices paid, fees and contract values
- attendee lists or any individual attendee's details
- private phone numbers. Work mobiles are fine for the on-site lead and the main on-site contacts of key suppliers (venue, DMC, AV, catering); switchboard and hotline numbers too
- passwords and log-ins, except the guest Wi-Fi that attendees are given anyway
- contact details from documents that aren't about this event (brand guidelines, old events, unrelated email threads): contacts come from the event's own sources

If a source contains these, skip them silently; don't quote them back in chat either.

## Language

Write the sheet and the page in English, unless the sources are mostly in another language: then use that language throughout, headings included. Keep names, room names and quoted menu items as the source writes them.

## Steps: new fact sheet

1. **Collect sources.** The event website is the minimum. Ask for it if you don't have it, and invite more in the same message: a working document or master doc, design guidelines or brand book, emails, meeting notes or call transcripts, the agenda, the venue's info pack. Say that more input means fewer questions. If EventMobi tools are available, find the event there (see `references/sources.md`).
2. **Read everything** following `references/sources.md`: what to take from each kind of source, and what to do when two sources disagree.
3. **Draft the sheet** in the format of `references/fact-sheet-format.md`. Keep its headings and order exactly: other skills and other AI tools rely on them. Fill what the sources say; write `[TO CONFIRM]` for the rest.
4. **Ask at most five questions**, in one message, about the gaps that matter most (priority list in `references/sources.md`). First look up public facts yourself on their official source, such as the venue's address on the venue's own website. Offer to skip: anything unanswered stays `[TO CONFIRM]` and is listed under *Open points*.
5. **Finish the sheet** with the answers and the first change-log entry (`Created from: <sources>`).
6. **Build the one-page website** following `references/one-pager.md`, starting from `assets/one-pager.html`.
7. **Save and check.** Save `event-fact-sheet.md` and `event-fact-sheet.html` where the user works (the project folder, or as files to download). Read both back. Then do *Project memory* below.
8. **Report** in a few lines: what's covered, how many open points remain, and an invitation to send new emails, notes or changes at any time to keep the sheet current.

## Steps: updating a fact sheet

1. Read the existing `event-fact-sheet.md` and confirm the event (house rule 1).
2. Read the new material the same way as above. Compare fact by fact with the sheet.
3. Apply what changed. When the new source clearly replaces an older fact (a later email, a confirmed booking), update it. When it's unclear which is right, keep both visible as `[TO CONFIRM: A or B?]` and ask (still at most five questions).
4. Add one change-log entry: date, what changed (old → new for times, places and names), and the source. Resolved `[TO CONFIRM]` items count as changes.
5. Rebuild the one-page website from the updated sheet, save both files, read them back, and refresh the project memory.
6. Tell the user what changed in a short list, then invite them to send the next update.

## Project memory

When the skill runs inside the event's own project and that project has memory, save a short note there so every later chat knows about the event: event name, dates, city and venue, where the full sheet lives, and the date of the last update. Not the whole sheet. Never write event facts into a project that is about something else (a code repository, another event, a general workspace).
- If you have a memory tool, save the note with it.
- In a coding agent (Claude Code and similar), ask first, then add or update a short "Event facts" section in the project's instructions file (`CLAUDE.md`, `AGENTS.md`) that points to `event-fact-sheet.md`.
- If neither exists, tell the user to add `event-fact-sheet.md` to the project's files or knowledge, so other chats and skills can read it.
Say what you saved and where.

## Output

- `event-fact-sheet.md`: Markdown in the fixed format, with *Open points* and a *Change log* at the end.
- `event-fact-sheet.html`: one self-contained page in the event's own colours, logo and fonts, easy to read on a phone and printable.

## References

- `references/sources.md`: read in steps 1-4 (and for updates): how to read websites, design guidelines, emails, notes and EventMobi; conflicts; which questions to ask first.
- `references/fact-sheet-format.md`: read in step 3: the exact Markdown format, section by section.
- `references/one-pager.md` and `assets/one-pager.html`: read in step 6: how to turn the sheet into the one-page website.
