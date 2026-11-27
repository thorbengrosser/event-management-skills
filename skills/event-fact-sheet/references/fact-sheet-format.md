# The fact sheet format

Other skills (run of show, print collateral, video edit…) and other AI tools read this file, so
the structure is fixed:

- Keep every `##` heading below, in this order, with these exact English names, even when a
  section is thin. If the sheet is written in another language, translate the headings but keep
  the order. A section that doesn't apply gets one line: `Not applicable (in-person only)`.
- Rows and bullets inside a section can be dropped when they don't apply, or added when the event
  has something the template doesn't (a second venue, an awards night).
- Unknown values: `[TO CONFIRM]`. Two conflicting values: `[TO CONFIRM: 18:00 or 18:30?]`. Every
  `[TO CONFIRM]` also appears under *Open points*.
- Dates with the weekday (`Thu 4 March 2027`); dates in the change log and sources as `2027-03-04`.
  Times in 24-hour format unless the sources use am/pm throughout. Always give the time zone once,
  in *At a glance*.
- Facts, not prose. Short rows a crew member can scan on a phone.
- Nothing from the "What never goes in" list in `SKILL.md`.

## Template

```markdown
# <Event name and edition>: fact sheet

> <One sentence: what the event is and who it is for.>
> Last updated: <YYYY-MM-DD> · Sources: <short list, e.g. website, brand guidelines v2, 6 emails up to 2027-02-10, EventMobi>

## At a glance

| | |
|---|---|
| Dates | <Thu 4 – Fri 5 March 2027> |
| Time zone | <CET (UTC+1)> |
| Location | <Venue, City, Country> |
| Format | <In person / hybrid / virtual> |
| Expected attendees | <number and who: ~450 customers and partners> |
| Language | <English; German sessions in Room 2> |
| Organiser | <client company>, run by <agency, if any> |
| Website | <URL> |
| Event app | <EventMobi app name / other / none> |

## Key times

### <Thu 4 March 2027>

| Time | What | Where |
|---|---|---|
| <07:00> | <Build-up starts (Aufbau)> | <Hall B> |
| <08:30> | <Registration and doors open> | <Foyer> |
| <09:30> | <Opening keynote> | <Main stage> |
| <18:00> | <End of day 1> | |

<!-- one ### block per day, including build-up and teardown (Abbau) days -->

## Venue

**<Venue name>**, <street, postcode city>, <map link>

- Getting there: <public transport, nearest station or airport>
- Parking: <where, how many spaces, EV charging>
- Access and load-in: <delivery address, dock, time windows, lift size, height limits>
- Accessibility: <step-free access, lifts, accessible toilets, hearing loop>
- Wi-Fi: <network> / <guest password> (<notes: bandwidth, dedicated line for streaming>)

### Rooms

| Room | Used for | Capacity | Set-up | Notes |
|---|---|---|---|---|
| <Hall B> | <Plenary> | <500> | <theatre> | <stage 8 x 4 m> |

<!-- several venues: repeat "**<Venue name>** …" and "### Rooms" for each -->

## Programme

<Two or three lines: tracks, themes, headline speakers, social programme.>
Full agenda: <URL or "EventMobi">.

| When | Session | Where | Speakers |
|---|---|---|---|
| <Thu 09:30> | <Opening keynote> | <Main stage> | <Name, Company> |

<!-- headline items only (keynotes, plenaries, evening events). The full agenda lives elsewhere. -->

## People and contacts

| Role | Name | Company | Email | Mobile |
|---|---|---|---|---|
| <On-site lead> | <Name> | <Company> | <email> | <mobile> |
| <Client contact> | <Name> | <Company> | <email> | |
| <Venue event manager> | <Name> | <Venue> | <email> | |
| <AV supplier> | <Name> | <Company> | <email> | |
| <Catering> | <Name> | <Company> | <email> | |

<!-- Mobile: work numbers of the on-site lead and the key suppliers' on-site contacts only.
     Switchboard and hotline numbers may go in Notes or Safety. -->

## Catering

| When | What | Where | Notes |
|---|---|---|---|
| <Thu 10:30> | <Coffee break> | <Foyer> | |
| <Thu 12:30> | <Lunch buffet> | <Restaurant> | <menu as written by the caterer> |

- Dietary: <what is offered (vegetarian, vegan, gluten-free…), how special requests reach the caterer, deadline>

## Visual identity

- Logo: <file names or URLs; light and dark versions>
- Colours:

  | Name | Hex | Use |
  |---|---|---|
  | <Blue (primary)> | <#0B3D91> | <headlines, buttons> |
  | <Amber (secondary)> | <#FFB000> | <highlights> |

- Fonts: <headings> / <body> (<weights per use>); free alternative: <font named in the guidelines, or none>
- Text colour: <default text colour from the guidelines, e.g. black>
- Tone of voice: <e.g. friendly, informal "du", no jargon>
- Imagery and rules: <photo style, logo clear space, don'ts>
- Hashtag and handles: <#hashtag, @handle>

## Logistics

- Registration and badges: <where, opening times, badge pick-up, ID needed>
- Cloakroom: <where, staffed or not>
- Transfers and shuttles: <from where, times>
- Accommodation: <hotel block name, booking link, cut-off date; no prices>
- Dress code: <…>
- Other: <sustainability rules, photo consent, lost and found…>

## Tech and AV

- AV supplier and set-up: <stage, screens, mics, confidence monitor>
- Presentations: <format, deadline, where to upload, who to send to>
- Streaming and recording: <yes/no, platform, which sessions>
- Event app and registration system: <names>
- Interpretation: <languages, booths, headsets>

## Safety and security

- Emergency number: <local number, e.g. 112>
- Venue security / control room: <how to reach>
- First aid: <where>
- Assembly point: <where>
- Security company and briefing: <…>

## Open points

- [ ] <Section>: <what is missing or unclear>

## Sources

1. <Website, URL> (read <YYYY-MM-DD>)
2. <Brand guidelines, file name, version>
3. <Email from <role>, <YYYY-MM-DD>, subject "<…>">
4. <EventMobi event <name> (read <YYYY-MM-DD>)>

## Change log

| Date | Change | Source |
|---|---|---|
| <YYYY-MM-DD> | Created from: <sources> | |
| <YYYY-MM-DD> | <Doors 08:30 → 08:00; Wi-Fi password added> | <Email from venue, YYYY-MM-DD> |
```

## Notes per section

- **At a glance**: the eight facts people ask most. If only one thing is filled in correctly, it
  should be this table.
- **Key times**: the skeleton of each day, not a run of show. Build-up and teardown, doors,
  programme blocks, breaks, end, the last moment the venue must be empty, plus the few moments the
  crew must not miss (call times, sign-offs, deadlines). Room and set-up changes (theatre →
  banquet) go here too. Aim for about 15 rows per day at most; a working document's detailed
  timeline, task lists and team positions belong in the run of show.
- **Venue**: Wi-Fi is the most asked question on site; put it in even when it's only "network
  name known, password `[TO CONFIRM]`".
- **Programme**: link to the full agenda instead of copying it. The fact sheet goes stale if it
  duplicates a programme that changes daily.
- **People and contacts**: by role, so the sheet stays useful when people change. Names as the
  person writes them. Work emails only. Leads and key supplier contacts, not the whole team roster.
- **Visual identity**: hex codes (convert RGB or CMYK from guidelines and say so), with the
  guidelines' ranking (primary, secondary) in the name. If the source values contradicted each
  other, say which one you used. Other skills use this section for print and video, so exact
  values beat descriptions like "dark blue".
- **Sources**: everything you read, so anyone can check a fact.
- **Change log**: newest entry at the bottom. One line per update, not per fact.
