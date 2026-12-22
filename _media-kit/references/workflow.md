# Production workflow

**Videos:** Brain prepares the content (`_rulebook/07-media.md`, "Video flow"), then Rusydan produces the video
(`_rulebook/12-video-flow.md`, which he owns and may change).
**Carousels:** Ajmal and Claude only (see "Carousel pipeline"). Nothing is posted by Claude.

## Carousel pipeline (Ajmal + Claude only, since 22 Dec 2026)
| # | Step | Owner | Tracker status |
|---|---|---|---|
| 1 | Name the item | Ajmal | Idea |
| 2 | Research pack + audit of new facts; flag ustaz review if sensitive | Claude | (unchanged) |
| 3 | Slide copy, caption, PNGs, QA → shown in the chat with sources and exclusions | Claude | (unchanged) |
| 4 | Changes, or "proceed" | Ajmal | (unchanged) |
| 5 | Save PNGs, caption and Threads Docs together in `<series>/JS0XX - <title>`; link them; tick the steps; audited new facts → Supabase | Claude | Scheduled |
| 6 | Post, add the Published URL | Ajmal | Published |

No script Doc, no Rusydan, no voice-over (tick `-`). Nothing is written to Drive, the tracker or
Supabase before "proceed".

A carousel and a video on the same topic share one research pack; post the carousel on IG and the video on TikTok/Reels on the same day.

## File naming
- Carousel: `carousel-<slug>/<slug>-<n>.png` + `caption.txt`
- Video: `jejak-samawi-<key>.mp4`, key = `<NN>-<slug>` (e.g. `14-generasi-1`), caption `caption-<key>.txt`
- Use the tracker Content ID in the slug when there is one (e.g. `js014-generasi-1`).
- In Drive, use the names in `drive-database.md` (`JS0XX_video.mp4` for the final video only, `JS0XX Kapsyen - <title>`, …).
