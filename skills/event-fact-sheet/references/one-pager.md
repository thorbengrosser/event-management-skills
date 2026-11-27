# The one-page website

A single `event-fact-sheet.html` the team can open on a phone, forward by email or print. It shows
the same facts as `event-fact-sheet.md`, in the event's own look. Build it from
`assets/one-pager.html`; rebuild it after every update of the sheet.

## Content

- Only what is in the Markdown sheet. Never add facts, never drop a `[TO CONFIRM]`: show it as
  `<span class="tbc">TO CONFIRM</span>` (translated like the rest of the page).
- Order on the page: header (name, dates, venue, city) → *At a glance* → Wi-Fi → key times →
  venue → contacts → catering → programme → logistics → tech → safety → visual identity → open
  points → change log (collapsed).
- Delete every block and nav link that would be empty, and sections marked "Not applicable".
  Delete the Wi-Fi call-out if there is no Wi-Fi information at all.
- Contacts: `mailto:` links; the on-site lead's mobile as a `tel:` link in international format.
- Same language as the sheet, including the nav labels, headings and "TO CONFIRM".

## Look

- **Colours.** `--brand` is the event's primary colour, `--accent` a second brand colour.
  Set `--on-brand` to `#FFFFFF` or `#000000`, whichever contrasts more with `--brand` (or the
  default text colour the guidelines name, if it passes).
- **Contrast check** (WCAG): text needs a contrast ratio of at least 4.5:1. For each hex colour,
  relative luminance L = 0.2126 R + 0.7152 G + 0.0722 B, where each channel c (0-1) is
  `c/12.92` if c ≤ 0.04045, else `((c+0.055)/1.055)^2.4`. Ratio = (L_light + 0.05) / (L_dark + 0.05).
  If neither white nor black text reaches 4.5:1 on the primary, use the darkest brand colour that
  passes for `--brand` and keep the light one as `--accent`. If no brand colour passes, darken the
  primary in small steps until white text reaches 4.5:1, and tell the user you did.
  `--accent` is only for lines and highlights, never for text. Brand examples that put white text
  on light colours are not a reason to skip this check.
- **Fonts.** Load what is freely hosted: the brand font if it is on Google Fonts, otherwise the
  free alternative the guidelines name. Put it in the `<link>` (e.g. `family=Montserrat:wght@400;600;800`)
  and the stacks. Put a commercial brand font first in the stack anyway (it shows on machines that
  have it). No free font at all: delete the `<link>` and rely on the system fallbacks.
- **Logo.** Pick the logo version the guidelines allow on the header colour (black on light,
  white on dark). Use a file you actually have: a URL from the website or guidelines, or a small
  file the user uploaded (under ~200 KB, embedded as a `data:` URI so the page stays one file).
  If the only file doesn't work on `--brand` (a white logo on a light header), use a darker brand
  colour for the header if one passes the contrast check with white text; otherwise leave the
  logo out and list the missing version under *Open points*. Never recolour, redraw or retype a
  logo. No logo: delete the `<img>`.
- Keep the template's layout, spacing and print styles. It is built to work at phone width
  (16 px side margins, nothing scrolls sideways except wide tables) and to print in black and white.

## Check before saving

1. No `{{` left in the file.
2. Every fact on the page is in the Markdown sheet, and every `[TO CONFIRM]` in the sheet shows up.
3. The contrast check passes for text on `--brand`.
4. If you can preview HTML (a browser or an artifact view), look at it once at phone width.
