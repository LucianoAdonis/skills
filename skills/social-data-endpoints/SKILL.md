---
name: social-data-endpoints
description: Choose and call the right endpoint to read public data from Reddit, Hacker News, Bluesky, Mastodon, YouTube or X, with auth, limits, terms and fallbacks. Use when a task needs public posts, comments, scores or feeds from a social platform, when writing or fixing a fetcher, debugging a 403 or 429, or replacing an endpoint that stopped working.
license: MIT
metadata:
  author: LucianoAdonis
  version: "0.1.0"
  checked: "2026-12-11"
---

# Social data endpoints

Use this when a task needs public posts, comments, scores or feeds from a social platform: picking a source, writing a fetcher, debugging a 403/429, or replacing an endpoint that stopped working.

Facts below were checked on **2026-12-11**. These platforms change access rules often (Reddit changed four times in 2026). Before building on any row, run one web search for "<platform> API changes <current month/year>" and confirm the row still holds. If it changed, tell the user and follow the newer fact.

## 1. Per-platform table

| Platform | Best free route | Auth | Limits | Still works? | Fallbacks | Terms to respect |
|---|---|---|---|---|---|---|
| **Reddit (live)** | Official Data API, `https://oauth.reddit.com/...` (for example `GET /api/info?id=t3_a,t3_b` reads up to 100 posts per call) | OAuth app-only token from `POST https://www.reddit.com/api/v1/access_token` with `grant_type=client_credentials`. Needs approval. | 100 queries/min per client ID, averaged over 10 min. Watch `X-Ratelimit-Remaining/Reset/Used`. | **Closing.** New access requests stopped 2026-10-31. Unregistered apps lose access from 2027-01-12. All remaining public API access ends March 2027. Replacement is Devvit (apps running inside Reddit), not an external read API. | Arctic Shift (below). Paid data licensing. | User-Agent must be `<platform>:<app id>:<version> (by /u/<name>)`. Delete content removed on Reddit; Reddit recommends purging within 48 h. AI training needs a separate license. |
| **Reddit `.json`** (`/r/x/new.json`, `old.reddit.com/...json`) | None | n/a | n/a | **Dead.** Returns 403 since about 2026-05-30. | Arctic Shift | Do not try to bypass with browser cookies, rotating proxies or spoofed User-Agents. |
| **Reddit RSS** (`/r/x/.rss`, `search.rss`) | None | n/a | n/a | **Dead.** Reddit ended RSS support on 2026-11-13. | Arctic Shift | Same as above. |
| **Reddit (archive)** | Arctic Shift, `https://arctic-shift.photon-reddit.com/api/`: `posts/search`, `posts/ids`, `comments/search`, `comments/ids` | None | Dynamic, no published number; about 2 req/s is fine. 429 comes with `X-RateLimit-Reset` / `X-RateLimit-Reset-At`. `limit` 1 to 100, or `limit=auto` (100 to 1,000). | Yes, volunteer-run, no SLA. Status page: status.arctic-shift.photon-reddit.com. New posts appear within seconds; **scores and comment counts read 0/1 for about 36 h**; comments can lag 1 to 2 days. Monthly `.zst` dumps for bulk. | PullPush (`api.pullpush.io`, volunteer, goes offline to reindex). Monthly dumps. | It is a copy of Reddit: still link to the original post as the primary source and honour deletions. Its own upstream depends on Reddit, so plan for it to degrade after March 2027. |
| **Hacker News** | Algolia: `https://hn.algolia.com/api/v1/search`, `search_by_date`, `items/{id}`, `users/{name}` | None | 10,000 req/hour per IP. Max 1,000 hits per query (paginate by `numericFilters=created_at_i<…` windows). | Yes | Official Firebase API `https://hacker-news.firebaseio.com/v0/` (`item/{id}.json`, `newstories.json`, `maxitem.json`), no documented limit, one item per call. | Free and open. Be polite, cache. |
| **Bluesky** | Public AppView `https://public.api.bsky.app/xrpc/` (`app.bsky.feed.getAuthorFeed`, `getPostThread`, `getPosts`, `app.bsky.actor.getProfile`, `app.bsky.feed.searchPosts`) | None for reads | About 3,000 req / 5 min per IP (third-party figure). 429 has a retry header. | Yes. **`searchPosts` has returned 403 unauthenticated at times to shed load**; if it does, authenticate (app password, `createSession`) and call your PDS or `api.bsky.app`. | Jetstream (JSON firehose over WebSocket) for real-time; the raw relay firehose; Bluesky data is in the open AT Protocol, so you can read a user's PDS directly. | Respect deletes and labels. Posts are public by design, but don't build profiles of private individuals. |
| **Mastodon** (per instance) | `GET /api/v1/timelines/tag/:hashtag`, `/api/v1/timelines/public`, `/api/v1/accounts/:id/statuses`. `limit` max 40, paginate with `max_id` / `min_id`. | None by default. An instance can disable public previews (`timelines_access-*` settings, 4.5+), then you need an app token with `read:statuses` and get 401 without it. | 300 req / 5 min per IP and per account. Headers `X-RateLimit-Limit/Remaining/Reset`. | Yes | RSS: `https://<instance>/tags/<tag>.rss` and `https://<instance>/@<user>.rss`. Query several large instances; a tag timeline only shows what that instance has seen. | Each instance has its own rules; some forbid scraping or AI use. Honour `#nobot` / `noindex` in profiles. |
| **YouTube** | Data API v3 `https://www.googleapis.com/youtube/v3/` (`videos.list`, `channels.list`, `playlistItems.list`, `commentThreads.list`, `search.list`) | API key (no OAuth for public reads) | 10,000 units/day per project, reset at midnight Pacific. Most reads cost 1 unit. Google's quota page now lists `search.list` at 1 unit with its own default cap of 100 calls/day. | Yes | Channel RSS `https://www.youtube.com/feeds/videos.xml?channel_id=UC…` (latest 15 videos, no key). For a channel's full upload list use `playlistItems.list` on its uploads playlist (`UU…`), not `search.list`. | YouTube API Services Terms: refresh or delete stored data within 30 days; no scraping of watch pages. |
| **X** | Pay-per-use API v2 `https://api.x.com/2/` | Bearer token from a paid developer account | No free tier. $0.005 per post read, $0.010 per user read, $0.001 per owned read. Cap 3M post reads/month, then Enterprise. Same resource is billed once per UTC day. | Yes, paid only | Third-party scraping vendors (ToS risk). Nitter-style mirrors are mostly gone. Often the honest answer is "skip X or budget for it". | X Developer Agreement forbids scraping outside the API and restricts AI training. |

## 2. Decision guide

1. **Do you need historical or bulk data?**
   - Reddit: Arctic Shift `posts/search` with `after`/`before` windows, or the monthly dumps for anything over a few thousand rows.
   - HN: Algolia with time windows.
   - Bluesky: backfill from `getAuthorFeed` per account or read the repo from the PDS.
   - YouTube: `playlistItems.list` on the uploads playlist.
2. **Do you need live counts (score, comments, likes)?**
   - Reddit: only the OAuth API is current, and it is closing to new users. Arctic Shift scores are frozen near the first 36 h after posting. Store `observedAt` with every count and label it as an archive observation, not a live figure.
   - The other platforms return live counts from their normal read endpoints.
3. **Do you need new posts as they appear?** Prefer a push stream (Bluesky Jetstream, Mastodon streaming) or a cheap feed (Mastodon RSS, YouTube RSS, HN `newstories.json`). Poll an API only when no feed exists, and poll on a schedule, not in a tight loop.
4. **Is the route free?** If only a paid route exists (X, Reddit commercial), stop and ask the user before spending money or signing a contract.
5. **Is there an official route that works?** Use it over any mirror. Use a community archive when the official route is closed or doesn't cover the need, and say so in the output.
6. **Never** use these as fallbacks: spoofed browser User-Agents, logged-in cookie scraping, residential proxy rotation, CAPTCHA solving, or ignoring `robots.txt`. They break terms and fail without warning. If everything legitimate is closed, report that rather than work around it.

## 3. How to write the fetcher

These come from Playtrace's Reddit and Arctic Shift code (`worker/src/reddit-access.mjs`, `worker/src/ingestion.mjs`), which has run in production:

- **Identify yourself.** Send a descriptive `User-Agent` with a contact URL, e.g. `Playtrace/1.0 (+https://playtrace.neorgon.com)`. Reddit requires its own format above.
- **Bound every request.** Set a timeout (15 to 20 s), `redirect: 'manual'` so a redirect can't send you to another host, and cap the body you read (Playtrace caps Reddit responses at 2 MiB).
- **Read rate-limit headers on every response**, not just on 429. Stop early when `remaining < 1`.
- **On 429, honour the longest of** `Retry-After` (seconds or HTTP date), `X-RateLimit-Reset` (seconds) and `X-RateLimit-Reset-At` (epoch ms), with a floor of 60 s. With no header, wait an hour. Only treat reset headers as a required wait when the status is 429; they appear on normal errors too.
- **Share the cooldown.** Persist the "retry after" deadline per provider (Playtrace keeps `editorial_cooldown.<provider>` in its database and merges with `MAX`) so parallel jobs all respect one pause.
- **Retry narrowly.** Retry timeouts and network errors with exponential backoff (1 s, 2 s, 4 s; at most 3 tries, at most a few seconds in-request). Arctic Shift reports some upstream timeouts as HTTP 422 with `{"error":"Timeout. Maybe slow down a bit"}`; retry that exact shape only. Don't retry malformed-query errors or invalid JSON.
- **Budget requests per run.** Fix a ceiling per scheduled job (Playtrace's weekly score refresh uses at most 8 HTTP calls of 100 IDs each, token request included) and no hidden retries.
- **Batch by ID** wherever the API allows it (Reddit `api/info`, Arctic Shift `posts/ids`, Bluesky `getPosts` up to 25 URIs, YouTube `videos.list` up to 50 IDs).
- **Prefer adaptive page sizes** (`limit=auto` on Arctic Shift) on sparse time windows, and detect a stalled cursor (a full page with no newer timestamp) instead of looping.
- **Validate before storing.** Check IDs with a strict pattern (Reddit: `^[a-z0-9]{5,12}$`), drop `[deleted]`/`[removed]` text, NSFW, stickied and removed posts, and decode HTML entities in titles and URLs.
- **A row missing from an archive is not a deletion.** Mark it unknown; only clear stored text when the source itself says deleted or removed.
- **A new observation should not overwrite a better one.** Keep the newer `observedAt` and never replace a good value with a missing one.
- **Secrets** go in the platform's secret store (e.g. `wrangler secret`), never in code or the browser.

## 4. When something breaks

| Symptom | Likely cause | Do this |
|---|---|---|
| 403 on Reddit `.json` or `.rss` | Closed in 2026 | Switch to Arctic Shift. Don't add headers or proxies. |
| 401/403 from Reddit OAuth | App not approved or registered | Check the Jan 2027 / Mar 2027 cutoffs. Fall back to the archive. |
| 403 on Bluesky `searchPosts` | Load shedding on the public AppView | Retry later, or authenticate and call through your PDS. |
| 401 on a Mastodon timeline | Instance disabled public previews | Register an app on that instance, or use its RSS, or pick another instance. |
| `quotaExceeded` on YouTube | Daily units spent | Wait for midnight Pacific; move polling to RSS; replace `search.list` with `playlistItems.list`. |
| 402/403 on X | No credits or wrong tier | Ask the user before buying credits. |
| Scores stuck at 1 on Arctic Shift | Archived in the first ~36 h | Refresh later, or label as early observation. |
| Same request works locally, fails from CI or a Worker | Datacenter IP blocked or rate-limited | Use the official authenticated route; don't proxy around it. |

## 5. Output rules

- Always keep a link to the original post as the primary source, even when the data came from an archive.
- Say which route the data came from and when it was observed.
- Note any platform that was skipped for cost or terms, so the gap is visible.
