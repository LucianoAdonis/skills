# Media and captures

## What to capture
- The tool doing its main job with realistic (never private) data. One frame should answer "what is this".
- App profile: hero + one image per signature feature (2-4). Each image gets a heading or caption.

## Formats
| Need | Format | Notes |
|---|---|---|
| GUI / web tool | PNG or WebP still | `width="100%"` or 720-900 px |
| Terminal flow | GIF/WebP, 5-15 s | vhs tape committed as source |
| Long flow (>15 s) | MP4 via `<video>` | click-to-play on GitHub, not shown on npm |
| Mobile | 3-4 portrait shots in a row | `height="400"` each |

## Light / dark
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-dark.png">
  <img alt="One sentence on what the user is doing" src=".github/assets/hero-light.png" width="100%">
</picture>
```
Always keep the `<img>` fallback. GitHub strips `style=`; use `align`/`width` attributes.

## Naming
`.github/assets/logo-{light,dark}.svg`, `hero-{light,dark}.png`, `feature-<slug>.png`, `demo-<slug>.gif`, sources in `.github/assets/src/`.

## Making captures (reproducible)
- **Web:** Playwright `page.screenshot({ path, fullPage: false })` at 1440x900 with `colorScheme: 'light'` and `'dark'`; commit `capture.mjs`.
- **iOS simulator:** `xcrun simctl status_bar booted override --time 9:41 --batteryLevel 100 --cellularBars 4`, `xcrun simctl ui booted appearance dark`, `xcrun simctl io booted screenshot hero-dark.png`. For many locales/devices: fastlane snapshot + frameit.
- **Android:** System UI demo mode, `adb exec-out screencap -p > hero.png`, or fastlane screengrab. Reuse Play listing shots when they exist.
- **Terminal:** vhs (`Set Width 1200`, `Set Height 600`, `Set FontSize 28`), optionally vhs-action in CI.
- **macOS screen:** Kap or Gifski for GIF.

## Budget and hygiene
- Hero <= 3 MB, stills <= 500 KB (pngquant/oxipng, gifsicle -O3 --lossy, cwebp).
- Alt text says what is shown ("Timeline with a memo composer and three recent memos"), never "screenshot".
- Re-capture when the UI changes visibly or at each major release; keep file names stable.
- Social preview: 1280x640, <1 MB, opaque; can reuse an existing OG image.
