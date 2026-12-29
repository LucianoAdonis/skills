# Skills

Agent skills I use across my projects. Each skill is a folder under `skills/` in the [Agent Skills](https://agentskills.io/specification) format, so it works in Claude Code and any agent that reads `SKILL.md`.

| Skill | What it does |
|---|---|
| [`repo-standard`](skills/repo-standard/SKILL.md) | Writes, rewrites or audits a README and repo layout against a two-profile standard: a lean `fleet` profile for small tools and a showcase `app` profile with screenshots. 50 rules with IDs, templates, a capture guide and a zero-dependency audit script. |
| [`social-data-endpoints`](skills/social-data-endpoints/SKILL.md) | Picks and calls the right endpoint for public posts, comments and scores from Reddit, Hacker News, Bluesky, Mastodon, YouTube and X: auth, rate limits, what still works, fallbacks and terms, plus fetcher patterns and a fix-it table for 403s and 429s. Facts dated, with a check-before-use step. |
| [`unvibe-ui`](skills/unvibe-ui/SKILL.md) | Fixes pages that look vibe coded: cuts intros, captions and disclaimers that repeat the data, re-lays sections to use the free space, and gives thin calculators a real default and useful figures. Includes a browser script that finds over-explained sections and unused width. |

## Install

**Any agent, with [skills](https://github.com/vercel-labs/skills):**

```bash
npx skills add LucianoAdonis/skills --skill repo-standard
npx skills add LucianoAdonis/skills --skill social-data-endpoints
npx skills add LucianoAdonis/skills --skill unvibe-ui
```

**Claude Code plugin:**

```text
/plugin marketplace add LucianoAdonis/skills
/plugin install repo-standard@lucianoadonis-skills
/plugin install social-data-endpoints@lucianoadonis-skills
/plugin install unvibe-ui@lucianoadonis-skills
```

**By hand:** copy a skill folder such as `skills/repo-standard/` into `~/.claude/skills/` or your project's `.claude/skills/`.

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
