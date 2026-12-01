# Event management skills for AI assistants

Ready-made skills that make your AI assistant better at event work: conferences, trade shows, corporate events, meetups.
No coding needed. You download a file, upload it to your assistant once, and from then on it knows how to do the job.

**Works with Claude, ChatGPT, Kimi** and every other AI tool that supports skills. The skills use the open [Agent Skills](https://agentskills.io) format, so the same download works everywhere.

🇩🇪 *Deutsche Kurzanleitung: [weiter unten](#kurzanleitung-auf-deutsch).*

🎄 **Advent calendar:** a new skill every other day from 1 to 23 December 2026. See the [roadmap](ROADMAP.md).

## What is a skill?

Think of a skill as a recipe card you hand to your AI assistant. It explains, step by step, how an experienced event planner would do a particular task: what to ask, what to check, what the result should look like.
Once you've added a skill, the assistant picks it up by itself whenever your request fits. You don't have to call it by name.

## Skills available now

| Skill | What it does | Download |
|---|---|---|
| **Event fact sheet** | Give it your event website plus any emails, notes or brand guidelines you have. You get one tidy fact sheet (dates, times, venue, rooms, Wi-Fi, contacts, catering, programme) and a one-page website in your event's colours. It asks at most five questions and keeps the sheet up to date when you send new information. | [event-fact-sheet.zip](https://github.com/thorbengrosser/event-management-skills/releases/latest/download/event-fact-sheet.zip) |

More skills open in the coming days.

## Install a skill

**First, for every tool: download the skill.**
Click the `.zip` link in the table above. Keep the file as it is, **don't unzip it**.
*Mac tip:* if your Mac unzipped it into a folder automatically, right-click that folder and choose **Compress** to get the `.zip` back.

Then follow the steps for the assistant you use:

| Assistant | Jump to |
|---|---|
| Claude (website, desktop app) | [Install in Claude](#install-in-claude) |
| ChatGPT | [Install in ChatGPT](#install-in-chatgpt) |
| Kimi | [Install in Kimi](#install-in-kimi) |
| Claude Code, Codex, Kimi Code and other tools | [Other tools](#other-tools) |

### Install in Claude

Skills work on every Claude plan, including the free one.

1. **Allow Claude to work with files (one time only).** Open [claude.ai/settings/capabilities](https://claude.ai/settings/capabilities) and switch on **Code execution and file creation** (in newer layouts it's called **Create and edit files**).
2. **Upload the skill.** Open [claude.ai/customize/skills](https://claude.ai/customize/skills) (in the menu: **Customize → Skills**), click **+**, then **+ Create skill**, then **Upload a skill**, and choose the `.zip` file.
3. **Check that the switch** next to the skill is **on**.

*On a company account (Team or Enterprise)?* Your admin may need to allow skills first. Send them this page.

### Install in ChatGPT

1. In ChatGPT, open **Skills**.
2. Select **Create**, then **Upload from your computer**, and choose the `.zip` file.
3. ChatGPT checks the file briefly; after that the skill is ready.

*On a work account?* Your workspace admin has to allow members to upload skill files.

### Install in Kimi

- **Kimi Work (desktop app):** upload the `.zip` file in the app's skills section.
- **Kimi Code:** unzip the file and put the `event-fact-sheet` folder into `~/.kimi-code/skills/`.

### Other tools

Any tool that supports Agent Skills can use these. Usually you either upload the `.zip`, or unzip it and copy the skill folder (for example `event-fact-sheet/`) into the tool's skills folder. Check your tool's help pages for where that is.

**Claude Code:** add the whole collection as a plugin marketplace:
```
/plugin marketplace add thorbengrosser/event-management-skills
/plugin install event-planning@event-management-skills
```

## Use it

Start a new chat and just ask, for example:

> Here's the website of our summit: https://example.com/summit. Make a fact sheet.

The assistant recognises the job and follows the skill. Add more material any time ("here's the email the venue just sent") and it updates the sheet.

**Tip:** create a **Project** for each event (Claude, ChatGPT and Kimi all have them) and save the fact sheet there. Every chat in that project, and every other skill from this collection, can then use it.

## Updating to a newer version

When a new release comes out, delete the old skill in your assistant's skills settings, download the new `.zip` from the table above and upload it again. The download links always point to the newest version.

## Questions

**Do I need EventMobi or any other event software?**
No. Every skill works with what you give it: websites, files, emails, notes, photos. If you use EventMobi and have its connector in your assistant, the skills read your event data from there instead of asking you. They ask before changing anything in EventMobi.

**Does the skill send my data anywhere?**
No. A skill is only a set of instructions plus a few templates. Your assistant works with your material in your own account, the same as in any other chat.

**It doesn't seem to do anything.**
Make sure the skill is switched on, then start a *new* chat. Saying what you want in plain words, like "make a fact sheet", helps the assistant spot the skill. In Claude, also check that file creation is allowed.

**The upload fails.**
Upload the `.zip` exactly as you downloaded it, not an unzipped folder and not a file from inside it.

**Which assistant works best?**
The skills are written and tested with Claude first. Other assistants follow the same instructions, but results can differ a little. If something goes wrong in your tool, please tell us.

**Something is wrong or missing.**
[Open an issue](https://github.com/thorbengrosser/event-management-skills/issues) and describe what happened, including which assistant you used. Please leave out real client data.

## For technical users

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

Diese Sammlung bringt deinem KI-Assistenten bei, typische Aufgaben aus dem Eventmanagement so zu erledigen, wie es erfahrene Eventplaner tun. Programmieren musst du dafür nicht.
**Funktioniert mit Claude, ChatGPT, Kimi** und allen anderen KI-Tools, die Skills unterstützen.

1. **Skill herunterladen:** Klick oben in der Tabelle auf den `.zip`-Link. Die Datei **nicht entpacken**. (Hat dein Mac sie automatisch entpackt: Rechtsklick auf den Ordner → **Komprimieren**.)
2. **Hochladen:**
   - **Claude:** Erst unter [claude.ai/settings/capabilities](https://claude.ai/settings/capabilities) **Code execution and file creation** (bzw. **Create and edit files**) einschalten. Dann [claude.ai/customize/skills](https://claude.ai/customize/skills) öffnen → **+** → **+ Create skill** → **Upload a skill** → `.zip` auswählen.
   - **ChatGPT:** **Skills** öffnen → **Create** → **Upload from your computer** → `.zip` auswählen.
   - **Kimi:** In Kimi Work (Desktop-App) die `.zip` bei den Skills hochladen. In Kimi Code den entpackten Ordner nach `~/.kimi-code/skills/` kopieren.
   - Bei Firmenkonten muss das eventuell dein Admin freigeben.
3. **Loslegen:** Neuen Chat starten und einfach schreiben, z. B. „Hier ist die Website unserer Konferenz: … Mach mir ein Factsheet." Der Assistent erkennt die Aufgabe und nutzt den Skill. Neue Infos (Mails, Notizen) kannst du jederzeit nachreichen.

**Tipp:** Leg pro Veranstaltung ein **Projekt** an und speichere das Factsheet dort. Dann können alle Chats und alle weiteren Skills darauf zugreifen.
**EventMobi?** Nicht nötig. Ist der EventMobi-Connector verbunden, holen sich die Skills die Eventdaten von dort.
**Update:** Alten Skill löschen, neue `.zip` herunterladen und hochladen.

🎄 Bis zum 23. Dezember kommt jeden zweiten Tag ein neuer Skill dazu.

## Licence

- Skill content (`SKILL.md`, `references/`, `assets/`, docs): [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0)
- Code (`scripts/` folders inside skills, repo tooling): [GPL-3.0-or-later](LICENSE-GPL-3.0)

In short: use the skills for anything, including paid client work. If you share a changed version, share it under the same licence. Details in [LICENSING.md](LICENSING.md).
