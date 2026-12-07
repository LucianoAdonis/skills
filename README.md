# Skills

Agent skills I use across my projects. Each skill is a folder under `skills/` in the [Agent Skills](https://agentskills.io/specification) format, so it works in Claude Code and any agent that reads `SKILL.md`.

| Skill | What it does |
|---|---|
| [`repo-standard`](skills/repo-standard/SKILL.md) | Writes, rewrites or audits a README and repo layout against a two-profile standard: a lean `fleet` profile for small tools and a showcase `app` profile with screenshots. 50 rules with IDs, templates, a capture guide and a zero-dependency audit script. |

## Install

**Any agent, with [skills](https://github.com/vercel-labs/skills):**

```bash
npx skills add LucianoAdonis/skills --skill repo-standard
```

**Claude Code plugin:**

```text
/plugin marketplace add LucianoAdonis/skills
/plugin install repo-standard@lucianoadonis-skills
```

**By hand:** copy `skills/repo-standard/` into `~/.claude/skills/` or your project's `.claude/skills/`.

## Try it

```bash
python3 skills/repo-standard/scripts/audit.py path/to/repo --profile fleet --md
```

Then ask your agent: "audit this README" or "rewrite the README for this app with screenshots".

## Validate

```bash
python3 scripts/validate.py
```

## License

[MIT](LICENSE) © 2026 LucianoAdonis
