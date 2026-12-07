# House overlay: Neorgon

Load this when the repo is a Neorgon project (a `*.neorgon.com` tool, a neorgon.org app, or under `energon-a-secas`).

## Profiles in Neorgon
- `fleet` = every public tool on `*.neorgon.com` (GitHub Pages, public repo, listed in the hub).
- `app` = standalone products: native apps (iOS, Android, watchOS), neorgon.org apps (for example Ruche), and named standalone tools (Anvil, Ember/Tomoshibi). One home repo per product family carries the showcase; sibling repos link to it.
- Native app repos are mostly private: audit them with `--private`. Keep the showcase top (pitch, hero capture, features) so each can go public without a rewrite.
- Ember and Anvil are standalone apps in their own repos outside the monorepo (Ember lives on another machine); apply the `app` profile when they are in reach.
- Internal/infra repos (proxy, CDN, auth client) get a short internal README, not a public one. Redirect stubs keep a 10-line README that names the destination.

## Voice (from VOICE.md)
- No em or en dashes; use `--` in feature bullets, periods or commas elsewhere.
- Banned words: powerful, seamless, leverages, robust, utilize.
- Active verbs first. Plain, direct, slightly wry; no jokes on clinical or security tools.
- No typed catalog counts or relative ages. Status words: New, Soon, Open test, Archived.
- Build numbers, TestFlight, console names, team IDs stay out of public READMEs.

## Fleet specifics
- Badge block: Live site + License only (drop the HTML/CSS/JS/Claude badges that link to `#`). A CI badge only if a workflow exists.
- Hero: start from the repo's `og-preview.jpg` if no real screenshot exists, then replace with a 1440x900 capture of the tool in use.
- `**Live:**` must be a Markdown link.
- Running locally: `python3 -m http.server <port>` or `npx serve`, from this repo alone. The monorepo `make serve P=` line belongs in the monorepo CLAUDE.md.
- Footer: `<sub>Part of <a href="https://neorgon.com/">Neorgon</a></sub>`.

## App specifics
- Footer: `<sub>Made by <a href="https://neorgon.org/">Neorgon</a></sub>` for neorgon.org apps.
- Store badges only for live listings; otherwise a status note ("Open test" with the TestFlight public link if one exists, never build numbers).
- Link the product page on apps.neorgon.com or neorgon.org in the CTA row.

## Audit overlay file
`house-neorgon.json` next to this file feeds `scripts/audit.py --overlay`.
