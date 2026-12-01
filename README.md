# Event management skills for Claude

Ready-made skills that make Claude better at event work: conferences, trade shows, corporate events, meetups.
No coding needed. You download a file, upload it to Claude once, and from then on Claude knows how to do the job.

🇩🇪 *Deutsche Kurzanleitung: [weiter unten](#kurzanleitung-auf-deutsch).*

🎄 **Advent calendar:** a new skill every other day from 1 to 23 December 2026. See the [roadmap](ROADMAP.md).

## What is a skill?

Think of a skill as a recipe card you hand to Claude. It explains, step by step, how an experienced event planner would do a particular task: what to ask, what to check, what the result should look like.
Once you've added a skill, Claude picks it up by itself whenever your request fits. You don't have to call it by name.

## Skills available now

| Skill | What it does | Download |
|---|---|---|
| **Event fact sheet** | Give it your event website plus any emails, notes or brand guidelines you have. You get one tidy fact sheet (dates, times, venue, rooms, Wi-Fi, contacts, catering, programme) and a one-page website in your event's colours. It asks at most five questions and keeps the sheet up to date when you send new information. | [event-fact-sheet.zip](https://github.com/thorbengrosser/event-management-skills/releases/latest/download/event-fact-sheet.zip) |

More skills open in the coming days.

## Install it in Claude (website, desktop app)

You need a Claude account. Skills work on every plan, including the free one.

**Step 1: Download the skill.**
Click the `.zip` link in the table above. Keep the file as it is, **don't unzip it**.
*Mac tip:* if your Mac unzipped it into a folder automatically, right-click that folder and choose **Compress** to get the `.zip` back.

**Step 2: Allow Claude to work with files (one time only).**
Open [claude.ai/settings/capabilities](https://claude.ai/settings/capabilities) and switch on **Code execution and file creation** (in newer layouts it's called **Create and edit files**).
*On a company account (Team or Enterprise)?* Your admin may need to allow skills first. Send them this page.

**Step 3: Upload the skill.**
1. Open [claude.ai/customize/skills](https://claude.ai/customize/skills) (in the menu: **Customize → Skills**).
2. Click **+**, then **+ Create skill**, then **Upload a skill**.
3. Choose the `.zip` file you downloaded.
4. Check that the switch next to the skill is **on**.

**Step 4: Use it.**
Start a new chat and just ask, for example:

> Here's the website of our summit: https://example.com/summit. Make a fact sheet.

Claude recognises the job and follows the skill. Add more material any time ("here's the email the venue just sent") and it updates the sheet.

**Tip:** create a **Project** in Claude for each event and save the fact sheet there. Every chat in that project, and every other skill from this collection, can then use it.

## Updating to a newer version

When a new release comes out:
1. In **Customize → Skills**, open the old skill, click **…** and choose **Delete**.
2. Download the new `.zip` from the table above and upload it as in Step 3.

The download links always point to the newest version.

## Questions

**Do I need EventMobi or any other event software?**
No. Every skill works with what you give it: websites, files, emails, notes, photos. If you use EventMobi and have its connector in Claude, the skills read your event data from there instead of asking you. They ask before changing anything in EventMobi.

**Does the skill send my data anywhere?**
No. A skill is only a set of instructions plus a few templates. Claude works with your material in your own account, the same as in any other chat.

**It doesn't seem to do anything.**
Make sure the skill's switch is on (Step 3) and that file creation is allowed (Step 2). Then start a *new* chat. Saying what you want in plain words, like "make a fact sheet", helps Claude spot the skill.

**The upload fails.**
Upload the `.zip` exactly as you downloaded it, not an unzipped folder and not a file from inside it.

**Something is wrong or missing.**
[Open an issue](https://github.com/thorbengrosser/event-management-skills/issues) and describe what happened. Please leave out real client data.

## For technical users

**Claude Code:** add the collection as a plugin marketplace:
```
/plugin marketplace add thorbengrosser/event-management-skills
/plugin install event-planning@event-management-skills
```

**Other tools that support [Agent Skills](https://agentskills.io):** copy the folder `skills/<skill-name>/` into that tool's skills directory.

**Versions:** each advent release adds one skill: 0.1 (1 Dec), 0.2 (3 Dec), 0.3 and so on. After Christmas the collection becomes 1.0. All releases are on the [releases page](https://github.com/thorbengrosser/event-management-skills/releases), with what changed in [CHANGELOG.md](CHANGELOG.md).

**Repository layout**
```
skills/<skill-name>/        one folder per skill, fully self-contained
  SKILL.md                  required: frontmatter + instructions
  LICENSE.md                licence notice for this skill
  references/               longer docs, loaded only when needed
  scripts/                  helper code the skill can run
  assets/                   templates and sample files
  evals/evals.json          test prompts for this skill
template/skill-name/        skeleton for new skills
.claude-plugin/             marketplace.json (bundles for Claude Code)
scripts/                    repo tooling: new-skill.sh, validate.py, build-zips.sh
```

Contributions are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Kurzanleitung auf Deutsch

Diese Sammlung bringt Claude bei, typische Aufgaben aus dem Eventmanagement so zu erledigen, wie es erfahrene Eventplaner tun. Programmieren musst du dafür nicht.

1. **Skill herunterladen:** Klick oben in der Tabelle auf den `.zip`-Link. Die Datei **nicht entpacken**. (Hat dein Mac sie automatisch entpackt: Rechtsklick auf den Ordner → **Komprimieren**.)
2. **Dateien erlauben (einmalig):** Unter [claude.ai/settings/capabilities](https://claude.ai/settings/capabilities) **Code execution and file creation** (bzw. **Create and edit files**) einschalten. Bei Firmenkonten (Team, Enterprise) muss das eventuell dein Admin freigeben.
3. **Skill hochladen:** [claude.ai/customize/skills](https://claude.ai/customize/skills) öffnen → **+** → **+ Create skill** → **Upload a skill** → `.zip` auswählen. Der Schalter neben dem Skill muss an sein.
4. **Loslegen:** Neuen Chat starten und einfach schreiben, z. B. „Hier ist die Website unserer Konferenz: … Mach mir ein Factsheet." Claude erkennt die Aufgabe und nutzt den Skill. Neue Infos (Mails, Notizen) kannst du jederzeit nachreichen.

**Tipp:** Leg in Claude pro Veranstaltung ein **Projekt** an und speichere das Factsheet dort. Dann können alle Chats und alle weiteren Skills darauf zugreifen.
**EventMobi?** Nicht nötig. Ist der EventMobi-Connector verbunden, holen sich die Skills die Eventdaten von dort.
**Update:** Alten Skill unter **Customize → Skills** löschen (**…** → **Delete**), neue `.zip` hochladen.

🎄 Bis zum 23. Dezember kommt jeden zweiten Tag ein neuer Skill dazu.

## Licence

- Skill content (`SKILL.md`, `references/`, `assets/`, docs): [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0)
- Code (`scripts/` folders inside skills, repo tooling): [GPL-3.0-or-later](LICENSE-GPL-3.0)

In short: use the skills for anything, including paid client work. If you share a changed version, share it under the same licence. Details in [LICENSING.md](LICENSING.md).
