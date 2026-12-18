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

The Performance sheet is filled from the platforms (official APIs through GitHub
Actions once that is set up; until then, Ajmal's 48-hour and 7-day numbers). Read
the header row before using it; never type into the Dashboard sheet.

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

Once a week, before the week's first posting day. In Bahasa Malaysia, one
screen, in the format in `06-handoff-formats.md` ("Weekly impact report"):

- the 3 headline numbers (site visitors, total video views, follows) with change
  against the previous week
- best and weakest item of the week, with one reason each
- which site pages were visited from social links
- **at most 3 recommendations**, each one of: a topic, a format or a posting
  time, and what it should improve
- signals to watch (not yet enough data)

## Where the report goes

Impact sends the report to **Brain**. Brain passes the recommendations to Ajmal
with its own view. Ajmal decides; accepted changes go to Media (topics, format)
or to Research (which part of the data to complete first). Impact never changes
the plan itself.
