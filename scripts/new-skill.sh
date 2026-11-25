#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Create a new skill from the template: scripts/new-skill.sh run-of-show
set -euo pipefail

name="${1:-}"
if [[ ! "$name" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]]; then
  echo "usage: $0 <skill-name>   (kebab-case, e.g. run-of-show)" >&2
  exit 1
fi

root="$(cd "$(dirname "$0")/.." && pwd)"
dest="$root/skills/$name"
if [[ -e "$dest" ]]; then
  echo "skills/$name already exists" >&2
  exit 1
fi

cp -R "$root/template/skill-name" "$dest"
sed -i.bak "s/skill-name/$name/g" "$dest/SKILL.md" "$dest/evals/evals.json"
rm -f "$dest"/SKILL.md.bak "$dest"/evals/evals.json.bak
echo "Created skills/$name"
echo "Next: edit SKILL.md, then add it to a bundle in .claude-plugin/marketplace.json"
