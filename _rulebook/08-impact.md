# 08 · JS Impact & Analysis

The Impact department reads how the website and the social accounts are doing
and turns it into a short weekly recommendation for Brain. It reads data only:
it does **not** write to Supabase, the repo or the social accounts.

Read `00-shared-rules.md` first, then this file.

## Roles

| Role | Looks at | Data source |
| --- | --- | --- |
| **HOD Impact** | joins both analyses, writes the weekly report | the two below |
| **Website analyst** | visitors, top pages and cards, where visitors came from, devices | GoatCounter (`jejaksamawi.goatcounter.com`) |
| **Social analyst** | views, watch time / completion, likes, shares, saves, comments, follows, profile → site clicks | *Performance* sheet of the Content Tracker (TikTok, Instagram, Threads) |

### How the numbers arrive (automatic since 18 Dec 2026)

```
Platforms (IG, Threads, TikTok) + GoatCounter
   │  GitHub Action "Social stats sync", daily 23:47 MYT (.github/scripts/social_sync.py)
   ▼
Supabase (private): social_posts, social_daily, site_daily, site_refs
   │  read-only function public.perf_export(token), daily 07:00 MYT
   ▼
Content Tracker → Performance sheet (Apps Script: tools/content-tracker/Performance.gs)
```

- `social_daily` is a running total per post per day; the 48h and 7d columns are
  the first snapshot taken 48 h / 7 days after posting (within a short window).
  If there was no snapshot then, the cell is blank: report it as missing.
- `_account` rows in `social_daily` hold follower totals per platform.
- `site_daily` = GoatCounter visitors per page per day; `site_refs` = visitors per
  referrer per day (use it for "site pages visited from social links").
- In the Performance sheet Ajmal only types the Content ID (when *Padanan* is not
  "Disahkan") and *Key Learning*. A "Cadangan" match is a guess by publish date
  and format: treat it as unconfirmed. Never type into the Dashboard sheet.
- Secrets the Action needs (GitHub repo settings): `IG_ACCESS_TOKEN`,
  `THREADS_ACCESS_TOKEN`, `TIKTOK_CLIENT_SECRET`, `SB_SECRET_KEY`,
  `GOATCOUNTER_TOKEN`, `META_APP_ID`, `META_APP_SECRET`. Instagram and Threads
  tokens renew themselves; the newest copy lives in `social_tokens` (the GitHub
  secret is only the first token). The sheet token lives in `private.sheet_tokens` and in the
  Apps Script's Script Properties (`PERF_TOKEN`), never in the repo.
- **TikTok runs on the sandbox app** (client key `sbawwa4gp4xrhw6e3b`). TikTok
  refused production approval on 18 Dec 2026 because the app is internal use
  only, so the sandbox is the standing setup, not a temporary one. The account
  was linked through https://jejaksamawi.my/tiktok/ (Edge Function
  `tiktok-connect`, source in `supabase/functions/`); tokens live in
  `social_tokens`. The sync refreshes the access token on every run, but the
  **refresh token itself expires on 16 Jun 2027**: before then, delete the
  `tiktok` row in `social_tokens` and reconnect at /tiktok/ with the Jejak
  Samawi account. If the TikTok sync line in the Action log fails, check this
  first.

## Rules for reading the numbers

1. **Compare like with like**: a video against the median of its own series and
   format, not against the best post ever.
2. **No conclusion from fewer than 3 posts.** Below that, report it as a
   signal to watch, not a finding.
3. Say which window the numbers cover (e.g. "7 hari selepas posting") and when
   they were read.
4. One unusual post (a spike or a flop) is named, but it does not change the
   plan on its own.
5. Aggregates only. No names or profiles of individual followers or commenters
   in any report.
6. Do not guess numbers that are missing; mark them as missing.

## The weekly report

Every Sunday evening (scheduled task, before Monday's posting), covering the 7 days
to Sunday. In Bahasa Malaysia, one
screen, in the format in `06-handoff-formats.md` ("Weekly impact report"):

- the 3 headline numbers (site visitors, total video views, follows) with change
  against the previous week
- best and weakest item of the week, with one reason each
- which site pages were visited from social links
- **at most 3 recommendations**, each one of: a topic, a format or a posting
  time, and what it should improve
- signals to watch (not yet enough data)

## Where the report goes

1. One row in the **Laporan** sheet of the Content Tracker (columns match the
   format in `06-handoff-formats.md`).
2. The same one-screen summary by e-mail to **jejaksamawi@gmail.com**.

The recommendations are for Ajmal to decide (Brain adds its own view when he
brings the report into a session). Accepted changes go to Media (topics, format)
or to Research (which part of the data to complete first). Impact never changes
the plan itself.
