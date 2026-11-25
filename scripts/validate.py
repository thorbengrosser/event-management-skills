#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Validate every skill in skills/ and the marketplace manifest.

Checks:
- each skills/<name>/ has SKILL.md with YAML frontmatter
- frontmatter `name` matches the folder name, is kebab-case, <= 64 chars
- `description` exists and is <= 1024 chars
- each skill has a LICENSE.md
- no skill reaches outside its own folder via ../ paths
- marketplace.json is valid and only references existing skill folders
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def parse_frontmatter(text: str) -> dict[str, str]:
    """Minimal parser for top-level `key: value` pairs (no PyYAML needed)."""
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    fields: dict[str, str] = {}
    current = None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line[0] not in " \t" and ":" in line:
            key, _, value = line.partition(":")
            current = key.strip()
            fields[current] = value.strip()
        elif current and line.startswith((" ", "\t")):
            fields[current] = (fields[current] + " " + line.strip()).strip()
    for key, value in fields.items():
        if value.startswith((">", "|")):
            value = value[1:].lstrip("-+").strip()
        fields[key] = value.strip("\"'")
    return fields


def check_skill(folder: Path) -> None:
    rel = folder.relative_to(ROOT)
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        err(f"{rel}: missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    if not fm:
        err(f"{rel}/SKILL.md: missing or malformed frontmatter")
        return
    name = fm.get("name", "")
    if name != folder.name:
        err(f"{rel}/SKILL.md: name '{name}' does not match folder '{folder.name}'")
    if not NAME_RE.match(name) or len(name) > 64:
        err(f"{rel}/SKILL.md: name must be kebab-case and at most 64 characters")
    desc = fm.get("description", "")
    if not desc:
        err(f"{rel}/SKILL.md: missing description")
    elif len(desc) > 1024:
        err(f"{rel}/SKILL.md: description is {len(desc)} chars (max 1024)")
    if not (folder / "LICENSE.md").is_file():
        err(f"{rel}: missing LICENSE.md (copy it from template/skill-name/)")
    for f in folder.rglob("*"):
        if f.is_file() and f.suffix in {".md", ".py", ".sh", ".js", ".ts", ".json"}:
            if "../" in f.read_text(encoding="utf-8", errors="ignore"):
                err(f"{f.relative_to(ROOT)}: contains '../' - skills must be self-contained")


def check_marketplace(skill_names: set[str]) -> None:
    path = ROOT / ".claude-plugin" / "marketplace.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        err(f"marketplace.json: {e}")
        return
    listed: set[str] = set()
    for plugin in data.get("plugins", []):
        pname = plugin.get("name", "<unnamed>")
        for s in plugin.get("skills", []):
            folder = Path(s).name
            listed.add(folder)
            if folder not in skill_names:
                err(f"marketplace.json: plugin '{pname}' lists unknown skill '{s}'")
    for missing in sorted(skill_names - listed):
        print(f"note: skill '{missing}' is not in any marketplace bundle yet")


def main() -> int:
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir()) if SKILLS.is_dir() else []
    for folder in folders:
        check_skill(folder)
    check_marketplace({f.name for f in folders})
    if errors:
        print("\n".join(f"error: {e}" for e in errors))
        return 1
    print(f"OK: {len(folders)} skill(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
