# Reading the sources

The planner drops in whatever they have. Read all of it before asking anything: every question
you don't need to ask is time saved for them.

## The event website (minimum)

Fetch the start page, then the pages that hold facts. Typical names: About, Practical info,
Venue / Location, Getting there / Travel, Agenda / Programme, Speakers, FAQ, Hotel /
Accommodation, Contact, Imprint / Legal notice (the organiser's exact company name).

Take: event name and edition, dates, city and venue, format, audience, language, agenda link,
headline speakers and sessions, hotel block, hashtag, the organiser.

**Visual identity from the website**, when no guidelines are given:
- Logo: the image in the site header (prefer an SVG or a large PNG; note its URL). The favicon is
  a last resort.
- Colours: the colours actually used on buttons, headings, links and coloured sections, and the
  ones that occur most often. Ignore theme and plugin defaults such as `--wp--preset--color--…` or
  `--swiper-theme-color`: they come with the website template, not the brand. Take two to five,
  not every colour on the page.
- Fonts: `font-family` on headings and body text, and any Google Fonts / Adobe Fonts link.
- If you can't read the CSS, say so and mark the colours `[TO CONFIRM]` instead of guessing from
  how the page looks.

Marketing pages lag behind: a website saying "doors 9:00" loses against a later email from the
venue saying "doors 8:30". Event pages are often taken down after the event, and event apps
usually need a log-in: then the website mostly gives you the organiser's brand, and the working
document has to carry the facts.

## Working document, master doc, production schedule

Often the richest source by far: team roles, rooms, timings, catering numbers, contacts, logistics.
- Take the facts the sheet needs; leave the detailed timeline, task lists and team briefings to
  the run of show. *Key times* stays a skeleton (see `fact-sheet-format.md`).
- Working documents carry what never goes in: log-ins, card details, spending limits, signatory
  rules, private numbers. Skip them.
- Look for internal contradictions (two different opening hours for the same desk, a date that
  doesn't fit the event) and typos in dates ("24 July" in an October event). Flag them as
  `[TO CONFIRM: A or B?]`; don't fix them silently.
- Team members often appear by first name only. Use them as written; don't guess surnames.

## Design guidelines / brand book

The best source for *Visual identity*. Brand books are long and mostly mood pages: look for the
sections on logo, colour, typography, tone of voice, imagery and video, emails and print.
- **Colours**: keep the ranking the guidelines give (primary, secondary) and the use of each.
  Convert RGB/CMYK/Pantone to hex and note "converted from CMYK". Check the values against each
  other and against the swatch (and the website): guidelines do contain mistakes, such as RGB
  values that don't match the hex code next to them. Use the consistent value and say in the
  sheet which one you used and why.
- **Fonts**: the brand fonts with their weights per use, and the free alternative the guidelines
  name for when the brand font isn't available (often a Google Font). The one-page website uses
  that alternative.
- **Logo**: the versions (primary, secondary, boxed…) and the colour rules ("black or white
  only"). Rules are not files: list the files you actually have (URL or file name) and mark
  missing versions `[TO CONFIRM]`. Never redraw or retype a logo from a PDF.
- **Tone of voice, imagery, video rules**: short, in the guidelines' own terms. Other skills (print,
  video, photo) read these.
- **Examples in the guidelines** (badges, social posts) show style, not rules. Some put white text
  on light colours that would fail a readability check; don't copy that into the page.
- **Contacts in the guidelines** (brand or website managers) are not event contacts. Don't take
  them into the sheet.

If the event has its own sub-brand next to the company brand, the event's wins; note both.

## Emails

- Read them oldest to newest; the newest confirmed statement wins.
- Take decisions and confirmations ("confirmed", "booked", "final", "agreed"), not proposals still
  under discussion. Open proposals can go under *Open points*.
- Contacts: role, name, company and work email from signatures. Work mobiles only for the on-site
  lead and the main on-site contacts of key suppliers. Never prices, quotes or contract values.
- A forwarded thread can contain several events or editions: check dates and names before you take
  a fact.

## Meeting notes and call transcripts

Spoken words are not decisions. Take what was clearly agreed ("so we go with…", "confirmed",
"let's fix that"), with the meeting date as the source. Ideas, maybes and to-dos become *Open
points* only if they affect a fact on the sheet ("venue to confirm second breakout room").

## Agenda, venue info pack, floor plans

- Agenda: headline items and the overall day structure only; link the full agenda.
- Venue info pack: rooms and capacities, load-in, access, Wi-Fi, parking, accessibility, emergency
  information. This is usually more reliable than the venue's website.

## EventMobi (when its tools are available)

Use the EventMobi MCP connector for the facts it holds, instead of asking:
1. See which EventMobi tools you have. Event data is read with a read tool such as
   `read_event_data` (a `type` such as `sessions`, the `event_id`, and `filters`).
2. Find the event: by the name or code the user gives, or by the website's event name. If several
   events match (editions, test events), ask which one; that is one of your five questions.
3. Take: event name, dates, time zone, venue/locations, the sessions that are headline items
   (keynotes, plenaries, social events), speakers and roles for those, and the event app's name.
4. Keep searches narrow (one or two distinctive words); including people or roles in a broad
   search returns very large results.
5. If a call fails, wait about a minute and retry, up to three times. Then carry on without
   EventMobi and say so.

EventMobi is usually the most current source for the programme and rooms; the website for the
marketing story. If dates or venue differ between the two, ask.

The fact sheet skill only reads from EventMobi. It does not write back.

## Public facts you can look up

Before spending a question on it, look up what is public on its official source: the venue's
street address, getting there, parking and accessibility on the venue's own website; the
emergency number of the country. Add the page to *Sources*. Don't use review or booking sites, and
don't look up anything about people.

## When sources disagree

1. Binding beats informal: signed contract or written confirmation > email > website > meeting
   notes.
2. Newer beats older within the same kind of source.
3. Specific beats general ("Room 2.14, 40 seats" beats "a breakout room").
4. If none of these decides it, keep both: `[TO CONFIRM: A or B?]`, list it under *Open points*,
   and consider it for your questions.

Record what you changed and why in the change log.

## The five questions

Ask only what the sources didn't answer, in one message, at most five, most important first. One
topic per question; short and easy to answer. Never pack several questions into one numbered item
to get around the limit. Say the user can skip any: skipped items stay `[TO CONFIRM]`.

Priority, highest first:
1. Dates, doors, start and end times
2. Venue name and address; which rooms are used
3. On-site lead (name, mobile) and the main client contact
4. Expected attendees and format (in person / hybrid / virtual)
5. Visual identity: logo file and colours, if the website and guidelines didn't give them
6. Catering times and dietary handling
7. Wi-Fi details
8. Load-in and build-up times
9. Anything else under *Open points*

Example (English sources, website only):

> I've drafted the fact sheet from the website. Five things it doesn't say (skip any you don't
> know yet):
> 1. When do doors open on both days, and when does the venue need to be empty on Friday?
> 2. Who is the on-site lead, and what's their mobile?
> 3. Which rooms at the venue are you using besides the main hall?
> 4. How many attendees do you expect?
> 5. Can you send the logo file? The website only has a small PNG.
