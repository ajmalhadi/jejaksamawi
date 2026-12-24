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
screen (plus the hook analysis), in the format in `06-handoff-formats.md` ("Weekly impact report"):

- the 3 headline numbers (site visitors, total video views, follows) with change
  against the previous week
- best and weakest item of the week, with one reason each
- which site pages were visited from social links
- **at most 3 recommendations**, each one of: a topic, a format or a posting
  time, and what it should improve
- signals to watch (not yet enough data)
- **hook analysis** (next section)

## Hook analysis (every week, set by Ajmal 24 Dec 2026)

Goal: find out which hooks work, which do not, and what to do in the coming videos.
Hook types and rules: `_media-kit/references/hook-guide.md`. The type of each item is in the
Content Planner column **Jenis Hook** (AG), the text in **Hook** (J). `pra-peraturan` = made before
the hook rules; use it only as the baseline.

1. **Log every video posted in the 7 days**: Content ID, hook, type, and per platform the views at
   48 h, engagement rate, and for Instagram Reels the average watch time
   (`social_daily.extra.ig_reels_avg_watch_time`, in milliseconds). TikTok gives no watch time or 3-second retention
   through the API: list it as missing unless Ajmal supplies it from TikTok Studio.
   A TikTok post with `extra.duration` = 0 is a photo post, not a video.
2. **Compare each video** with the median of the earlier posts of its own series, platform and
   format (48 h against 48 h). Too young for a 48 h number → wait for next week's report. No earlier
   posts in the series → use the `pra-peraturan` median and say so.
3. **Verdict per hook type**, cumulative over all weeks, per platform:

   | Verdict | When |
   | --- | --- |
   | Berkesan | 3 or more videos, and the type's median is at least 25% above the comparison median |
   | Kurang berkesan | 3 or more videos, and at least 25% below |
   | Setara | 3 or more videos, in between |
   | Isyarat awal | fewer than 3 videos: say which way it leans, no verdict |

   Topic, posting time and length also move views. If one of them explains the result
   better than the hook, say so.
4. **At most 2 hook suggestions for videos due in the next 14 days**, naming the Content ID, the
   present hook, the suggested hook (within the hook guide) and the number behind it. Do not suggest a
   change for an item whose Status is Voiceover or later. Suggestions only: Ajmal decides, Brain writes.
5. After 15–20 videos with a recorded type, add one ranking of all types so far.

If no video was posted or none is old enough, write that in one line and stop there.

## Where the report goes

1. One row in the **Laporan** sheet of the Content Tracker (columns match the
   format in `06-handoff-formats.md`). Hook analysis goes in column **P, Analisis hook**: the
   week's videos, the verdict per type, then the suggestions.
2. The same one-screen summary by e-mail to **jejaksamawi@gmail.com**.

The recommendations are for Ajmal to decide (Brain adds its own view when he
brings the report into a session). Accepted changes go to Media (topics, format)
or to Research (which part of the data to complete first). Impact never changes
the plan itself.
