# Repo standard v0.1

Rule IDs are stable; cite them in audits.

**Visibility.** Every repo is also `public` or `private`. For a `private` repo the reader is you, collaborators and coding agents, so these relax: TOP-04 (CTA row: only links that exist), TOP-07 (no badges needed), TOP-09, BODY-08 (Contributing optional), BODY-09 and STR-01 (LICENSE optional; state "Proprietary, all rights reserved" if none), STR-04/STR-05 (optional), HYG-02 (recommended, not required: ops details may stay but belong in `docs/release.md`, so the README can go public unchanged), META-*. Everything else still applies, including the hero capture: it documents the app for its own team and makes going public a non-event. Levels: **R** required, **r** recommended, **o** optional. Profile column: `F` fleet, `A` app, `FA` both. `[S]` = checked by `scripts/audit.py`; everything else is judgment.

## README: top of page (TOP)

| ID | Lvl | Prof | Rule |
|---|---|---|---|
| TOP-01 | R | FA | H1 or wordmark names the project exactly as the product is called. [S] |
| TOP-02 | R | FA | One-line pitch directly under the name: what it is and for whom, at most ~12 words, no hype words. Same text as the GitHub "About" description. |
| TOP-03 | R | FA | A real, clickable link to the live site / download / store within the first 15 lines. Plain-text URLs fail. [S] |
| TOP-04 | R | A | CTA row of 3-5 links (Try or Download · Docs · Changelog · Support), most important first and bold. |
| TOP-05 | R | FA | Hero image in the first screen (first ~40 source lines): a screenshot of the tool doing its job. Logo alone does not count. [S] |
| TOP-06 | r | A | Wordmark/logo as light/dark pair via `<picture>`, 100-300 px wide. |
| TOP-07 | R | FA | Badges: at most 4, each carries information (CI, release or store version, license, live status). No stars/forks/last-commit/language badges, no badge linking to `#`. [S] |
| TOP-08 | R | FA | Project status visible at the top when not stable: `> [!NOTE]` for beta, archived, region-limited, private beta. |
| TOP-09 | o | A | Store badges use official artwork at one height (40-56 px). Only for listings that exist. |

## README: body (BODY)

| ID | Lvl | Prof | Rule |
|---|---|---|---|
| BODY-01 | R | FA | Overview of 2-4 sentences: the problem, what the tool does, what makes it different. Reader benefit first. |
| BODY-02 | R | FA | Features: 3-8 bold-lead bullets (`- **Name** -- benefit`). App profile: the 2-4 signature features get an H3 + one image each. |
| BODY-03 | R | FA | Quick start / Running locally that works from a fresh clone of this repo alone. No monorepo paths or private make targets. [S partial] |
| BODY-04 | R | A | Install section: recommended path first, then a platform table (one column per OS) or `<details>` per platform. |
| BODY-05 | r | FA | Usage shows expected output or a result screenshot. Shortcuts with `<kbd>`. |
| BODY-06 | o | A | "When not to use it" or a dated comparison table, only if a known incumbent exists. |
| BODY-07 | r | FA | Architecture: key files only as a tree with inline `# comments`; diagram optional with its source committed. |
| BODY-08 | R | FA | Contributing in 1-3 lines with a link (CONTRIBUTING.md or inherited default). AGENTS.md linked if present. |
| BODY-09 | R | FA | License as one line naming the SPDX id and linking LICENSE. The LICENSE file must exist and match. [S] |
| BODY-10 | r | A | Privacy line + link for anything that ships to an app store or stores user data. |
| BODY-11 | o | FA | Footer: house line (e.g. "Part of X"). Sponsors and star history only at the very end. |

## README: hygiene (HYG)

| ID | Lvl | Prof | Rule |
|---|---|---|---|
| HYG-01 | R | FA | No fabricated facts: every badge, version, link, command, metric and image path resolves in the repo or online. [S for local paths] |
| HYG-02 | R | FA | No private operations: team IDs, deployment names, build numbers, TestFlight state, internal hosts, key file names. [S heuristics] |
| HYG-03 | R | FA | No typed counts or relative ages that go stale ("102 tools", "latest", "currently"). Dated lines are fine. [S heuristics] |
| HYG-04 | R | FA | Every image has alt text describing what it shows, never "screenshot" or "image". [S] |
| HYG-05 | r | FA | Length: fleet 40-150 lines, app 80-300 lines. Longer docs move to `docs/`. [S] |
| HYG-06 | R | FA | Relative links for in-repo files; all resolve. [S] |
| HYG-07 | R | FA | House voice rules if an overlay defines them (e.g. banned words, no em dashes). [S when overlay lists them] |
| HYG-08 | r | FA | Fenced code blocks have a language tag. [S] |

## Media (MED) -- details in media.md

| ID | Lvl | Prof | Rule |
|---|---|---|---|
| MED-01 | R | FA | Assets live in the repo: `.github/assets/` (preferred) or `docs/assets/`. No imgur, no unversioned hotlinks for things you must update. [S] |
| MED-02 | R | FA | Hero: still for GUI, 5-15 s GIF/WebP for terminal flows, `<video>` only for longer flows (does not autoplay). |
| MED-03 | r | FA | Size budget: hero <= 3 MB, screenshots <= 500 KB each. [S] |
| MED-04 | r | A | Light/dark pair when the app has both themes, via `<picture>`, never `#gh-dark-mode-only`. [S] |
| MED-05 | r | A | Captures are reproducible: the script (Playwright, simctl, fastlane snapshot, vhs tape) is committed next to the assets. |
| MED-06 | r | A | Mobile shots shown at height 300-400 in a row, clean status bar (9:41, full battery). |
| MED-07 | r | FA | Social preview 1280x640, under 1 MB, opaque background, uploaded in repo settings. |

## Structure (STR) -- trees in structure.md

| ID | Lvl | Prof | Rule |
|---|---|---|---|
| STR-01 | R | FA | Root has README.md, LICENSE, .gitignore. [S] |
| STR-02 | r | FA | AGENTS.md: how to run, test, deploy, conventions, "don't" list. CLAUDE.md, if present, starts with `@AGENTS.md`. [S] |
| STR-03 | R | A | CHANGELOG.md in Keep a Changelog format with SemVer, releases derived from it. [S] |
| STR-04 | R | A | SECURITY.md (own, not inherited) with a private reporting channel. [S] |
| STR-05 | r | A | CONTRIBUTING.md with real build and test steps for each platform. [S] |
| STR-06 | r | A | PRIVACY.md when shipped to a store. |
| STR-07 | r | FA | `.github/` holds workflows, issue forms, PR template; shared community files may come from the owner's `.github` repo. |
| STR-08 | R | FA | No secrets or signing keys in the tree (`*.p8`, `*.p12`, `.env`, `*.keystore`, `google-services.json` with keys). [S] |
| STR-09 | r | FA | `.editorconfig` present. [S] |
| STR-10 | r | FA | One purpose per folder; no stray scratch, backups or worktree copies at the root. |

## Repo metadata (META) -- cannot be set by files; list for the human

| ID | Lvl | Prof | Rule |
|---|---|---|---|
| META-01 | R | FA | Description equals the README pitch. |
| META-02 | R | FA | Homepage URL = live site or product page. |
| META-03 | r | FA | 3-8 topics. |
| META-04 | r | FA | Social preview uploaded (MED-07). |
| META-05 | o | FA | Unused tabs hidden (Wiki, Projects, Packages). |
