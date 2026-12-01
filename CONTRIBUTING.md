# Contributing

Thanks for helping event planners work better with AI.

## Adding a skill

1. `scripts/new-skill.sh <skill-name>` (kebab-case, e.g. `run-of-show`)
2. Write `skills/<skill-name>/SKILL.md`. Keep it short and move long material into `references/`.
3. Add realistic trigger and non-trigger prompts to `evals/evals.json`.
4. Add the skill to a bundle in `.claude-plugin/marketplace.json` and to the table in `README.md`.
5. `python scripts/validate.py` must pass.

## Releasing (maintainer)

1. Add a `## <version> · <title>` section at the top of `CHANGELOG.md`'s entries (e.g. `## 0.2.0 · Day 3: …`).
2. Bump `metadata.version` in `.claude-plugin/marketplace.json`.
3. Commit to `main`, then `git tag v<version>` and `git push origin v<version>`.
4. The release workflow validates, builds one `.zip` per skill and publishes them with the changelog section as release notes.

## Rules

- **Self-contained:** a skill may only reference files inside its own folder. If two skills need the same material, copy it.
- **Descriptions decide triggering:** say what the skill does *and* when to use it, in the words planners actually use.
- **No secrets, no personal data** in examples. Use invented events, people and companies.

## Licensing of contributions

By submitting a contribution you agree that it is licensed under this repository's licences
(CC BY-SA 4.0 for content, GPL-3.0-or-later for code; see [LICENSING.md](LICENSING.md)),
and you confirm you have the right to submit it.
