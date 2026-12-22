# Production workflow

**Videos:** Claude writes the script and the caption as Google Docs; Rusydan edits the script Doc directly and records
the voice-over from it. Claude does research, checking, visuals, sync, captions and tracker updates.
Rusydan runs videos from script to upload with his own agent (`_rulebook/11-video-rusydan.md`); in the video steps,
"Claude" means that agent.
**Carousels:** Ajmal and Claude only (see "Carousel pipeline"). Nothing is posted by Claude.

## Video pipeline (one content item = one tracker row)
| # | Step | Owner | Output | Tracker status |
|---|---|---|---|---|
| 1 | Pick topic + series + format | Rusydan (from the tracker plan Ajmal sets) | tracker row | Idea |
| 2 | Research pack: facts, sources (al-Quran/hadis first), Arabic text, dates, places, khilaf, exclusions | Claude | short brief in chat | Research |
| 3 | Draft script → Doc in Drive `<series>/JS0XX - <title>`, linked in tracker *Script*; Rusydan edits the same Doc | Claude → **Rusydan** | edited script Doc | Script |
| 4 | Fact check of the script against the research pack; flag ustaz review if sensitive | Claude (+ ustaz if flagged) | ✅ / fixes | Fact check |
| 5 | Scene plan → **draft video** (estimated timing, no subtitles) | Claude | draft MP4 + numbered VO script | Visual |
| 6 | Record voice-over from the script Doc (≈1 s pause between lines, one file per video) | **Rusydan** | voice file | Voiceover |
| 7 | Sync to voice and add subtitles (`voice_timing.py` → `render.py --timing` → `mix.py`) | Claude | final MP4 | Editing |
| 8 | QA (stills, facts, brand, rules) + caption + hashtags → Doc in the same Drive item folder, linked in tracker *Caption (Claude)* | Claude | final files + caption | Review |
| 9 | Approve, upload the files to Drive (jejaksamawi account) → Claude links them; schedule, post | **Rusydan** (+ Claude links) | live URL | Scheduled → Published |
| 10 | Record metrics after 48 h / 7 days; note one learning | Rusydan (+ Claude to analyse) | Performance sheet | — |

**Every item, video or carousel, also gets a Threads text version** in the same job (rules: `_rulebook/07-media.md`,
"Threads version"). It needs only the script, not the video. Draft it with the caption; re-check it against the final script before posting.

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

## Batch rhythm (protects study time)
- One research session per **batch of 5–7 items** (one series), so facts are checked together.
- Rusydan edits and records the batch in one sitting; Claude renders the whole batch after.
- Keep a buffer of at least 5 finished items before the publish date of the first one.
- Seasonal series (e.g. Ramadan, starting about 8 Feb 2027) must be finished **before** the season starts.

## Hand-offs
- Claude → Rusydan (step 3): script as a Doc (link in the tracker) and in chat.
- Draft and voiced videos move in Rusydan's chat; only the final video, the
  script Doc and the caption Doc live in the Drive database (see `drive-database.md`).
- Claude → Rusydan (step 5): numbered final script with estimated timestamps (see `examples/video-voiceover-scripts.md`)
  plus a draft MP4 or stills so he can feel the pace while recording.
- Rusydan → Claude (step 7): voice file (m4a/mp3/wav), any changed wording. If he deviated from the
  script, update `scripts.py` lines to what he actually said (subtitles must match the voice).
- Claude → Rusydan (step 8): files via SendUserFile, caption text in the message, and a short report:
  what was made, sources, exclusions, anything needing his decision. In Bahasa Malaysia.

## File naming
- Carousel: `carousel-<slug>/<slug>-<n>.png` + `caption.txt`
- Video: `jejak-samawi-<key>.mp4`, key = `<NN>-<slug>` (e.g. `14-generasi-1`), caption `caption-<key>.txt`
- Use the tracker Content ID in the slug when there is one (e.g. `js014-generasi-1`).
- In Drive, use the names in `drive-database.md` (`JS0XX_video.mp4` for the final video only, `JS0XX Kapsyen - <title>`, …).

## Recording tips for Rusydan (give him these with each script)
- Quiet room, phone about a hand-span from the mouth, calm and clear voice.
- Read line by line, pause ~1 second between lines. One file per video. Re-read a line if you stumble
  (just pause and say it again; tell Claude which line was repeated).
- Phone voice memo is fine (m4a). No music on the recording.
