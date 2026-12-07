<!-- Keep only sections the repo can fill truthfully. Delete every comment before shipping. -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/logo-dark.svg">
    <img alt="{{Name}}" src=".github/assets/logo-light.svg" width="200">
  </picture>
</p>

<h3 align="center">{{Pitch: what it is and for whom, <= 12 words}}</h3>

<p align="center">
  <a href="{{download-or-try-url}}"><b>{{Download | Try it}}</b></a> ·
  <a href="#features">Features</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="{{support-url}}">Support</a>
</p>

<p align="center">
  <!-- 0-4 badges, real ones only -->
  <a href="{{ci-url}}"><img alt="CI status" src="{{ci-badge}}"></a>
  <a href="{{release-url}}"><img alt="Latest release" src="{{release-badge}}"></a>
  <a href="LICENSE"><img alt="License: {{SPDX}}" src="{{license-badge}}"></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-dark.png">
    <img alt="{{What the user is doing, one sentence}}" src=".github/assets/hero-light.png" width="100%">
  </picture>
</p>

<!-- Mobile: store badges at one height, only for live listings
<p align="center"><a href="{{app-store-url}}"><img alt="Download on the App Store" src=".github/assets/badge-app-store.svg" height="48"></a></p>
-->

{{2-4 sentences: the problem, what it does, why it is different.}}

> [!NOTE]
> {{Status, only if not stable: beta, iOS 18+, region, private test.}}

## Features

### {{Signature feature}}
<img alt="{{what it shows}}" src=".github/assets/feature-{{slug}}.png" width="720">

{{One or two sentences.}}

### {{Signature feature}}
<img alt="{{what it shows}}" src=".github/assets/feature-{{slug}}.png" width="720">

{{One or two sentences.}}

**Also:**
- **{{Feature}}** -- {{benefit}}
- **{{Feature}}** -- {{benefit}}

## Install

**Recommended:** {{store link or one-liner}}

| {{iOS}} | {{Android}} | {{macOS}} | {{Web}} |
|---|---|---|---|
| [App Store]({{}}) | [Google Play]({{}}) | [Download]({{}}) | [Open]({{}}) |

<details>
<summary>Build from source</summary>

```bash
{{exact commands that work from a fresh clone}}
```

Requirements: {{Xcode 26+, iOS 18+ | JDK 21 | Node 22}}
</details>

## Quick start

{{Shortest path to the first useful result, with expected output or a screenshot.}}

## How it compares

<!-- Optional: only with a known incumbent. Include "When not to use {{Name}}". -->

## Privacy

{{One line: what data stays on device, what leaves, link to PRIVACY.md.}}

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Coding agents: [AGENTS.md](AGENTS.md).

## Security

Report vulnerabilities through [SECURITY.md](SECURITY.md).

## License

[{{SPDX}}](LICENSE) © {{year}} {{holder}}
