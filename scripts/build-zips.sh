#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Package every skill as dist/<skill-name>.zip with both full licence texts included.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
dist="$root/dist"
rm -rf "$dist" && mkdir -p "$dist"
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT

count=0
for dir in "$root"/skills/*/; do
  [[ -f "$dir/SKILL.md" ]] || continue
  name="$(basename "$dir")"
  cp -R "$dir" "$stage/$name"
  cp "$root/LICENSE-CC-BY-SA-4.0" "$root/LICENSE-GPL-3.0" "$stage/$name/"
  find "$stage/$name" -name '.gitkeep' -delete
  (cd "$stage" && zip -qr "$dist/$name.zip" "$name")
  echo "built dist/$name.zip"
  count=$((count + 1))
done
echo "$count skill(s) packaged"
