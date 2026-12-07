# Agent notes

- One folder per skill in `skills/<name>/`; the folder name equals the `name` in SKILL.md frontmatter.
- Keep SKILL.md under 500 lines; detail goes in `references/`, one level deep.
- Description: what it does in one clause, then when to use it. No `<` or `>`.
- Run `python3 scripts/validate.py` before committing. Bump `.claude-plugin/plugin.json` version and CHANGELOG.md on release.
