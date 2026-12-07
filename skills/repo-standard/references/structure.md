# Repository structure profiles

Legend: [R] required · [r] recommended · [o] optional. Shared community files (CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT, issue forms, PR template, FUNDING) may be inherited from the owner's public `.github` repo. LICENSE and CODEOWNERS never inherit.

## fleet (small public tool)
```
tool/
├── README.md            [R]
├── LICENSE              [R]
├── .gitignore           [R]
├── index.html           [R] or src/ -> build output; prefer no build step
├── css/ js/ img/        [r] served files
├── AGENTS.md            [r] <= 60 lines: run, preview, deploy, conventions, don'ts
├── CLAUDE.md            [o] first line `@AGENTS.md`
├── .editorconfig        [r]
├── CHANGELOG.md         [o] skip for continuously deployed tools
├── docs/                [o] architecture.svg + its source, longer notes
└── .github/
    ├── assets/          [r] hero.png (can start from og-preview), other captures
    ├── workflows/       [r] deploy / pages, links check (lychee) [o]
    └── dependabot.yml   [o] github-actions only
```

## app (standalone product)
```
app/
├── README.md            [R] showcase
├── LICENSE              [R]
├── CHANGELOG.md         [R] Keep a Changelog 1.1.0 + SemVer
├── SECURITY.md          [R]
├── CONTRIBUTING.md      [r] per-platform build + test
├── PRIVACY.md           [r] store apps; also the store privacy URL
├── AGENTS.md            [R] build/test per platform, architecture map, release steps, gotchas
├── CLAUDE.md            [o] `@AGENTS.md`
├── docs/                [r] tutorials/ how-to/ reference/ explanation/ (Diataxis), only what exists
├── <platform folders>   see stacks below
├── fastlane/            [o] metadata + screenshots, shared with the README
└── .github/
    ├── assets/          [R] logo-{light,dark}, hero-{light,dark}, feature-*, src/ capture scripts
    ├── ISSUE_TEMPLATE/  [r] bug.yml, feature.yml, config.yml
    ├── pull_request_template.md [o]
    ├── CODEOWNERS       [o]
    ├── dependabot.yml   [r]
    └── workflows/       [r] ci.yml, release.yml
```

## Stacks
- **SwiftUI/Xcode:** `App.xcodeproj` (buildable folders), `App/` (Sources by feature), `AppTests/`, `AppUITests/` (also drives snapshot captures), `Config/*.xcconfig` (no secrets; `Secrets.xcconfig` gitignored with a `.example`), watch/widget targets as sibling folders.
- **Android/Gradle:** `app/`, `gradle/libs.versions.toml`, `settings.gradle.kts`, `fastlane/metadata/android/<locale>/` (F-Droid compatible), keystores never committed.
- **Static site:** `index.html`, `css/ js/ img/`, `CNAME` if Pages, `robots.txt`, `sitemap.xml`.
- **Cloudflare Worker:** `wrangler.jsonc`, `src/`, `public/` (static assets), `.dev.vars.example`.
- **Node/TS service or agent:** `src/`, `test/`, `package.json` scripts `dev/test/build`, `.env.example`, `Dockerfile` if self-hostable.

## Multi-repo families
A product with several repos (site + iOS + Android + service) picks one **home repo** whose README is the showcase; the others use the fleet or a short "part of X" README that links home. Worktree copies and pre-split repos are archived with a one-line pointer, not maintained.
