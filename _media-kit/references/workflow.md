# Production workflow

Claude writes the script and the caption as Google Docs; Rusydan edits the script Doc directly and records
the voice-over from it. Claude does research, checking, visuals, sync, captions and tracker updates.
Nothing is posted by Claude.

## Pipeline (one content item = one tracker row)
| # | Step | Owner | Output | Tracker status |
|---|---|---|---|---|
| 1 | Pick topic + series + format | Ajmal | tracker row | Idea |
| 2 | Research pack: facts, sources (al-Quran/hadis first), Arabic text, dates, places, khilaf, exclusions | Claude | short brief in chat | Research |
| 3 | Draft script (video) or slide copy (carousel) → Doc in Drive `01 Skrip/<series>`, linked in tracker *Script*; Rusydan edits the same Doc | Claude → **Rusydan** | edited script Doc | Script |
| 4 | Fact check of the script against the research pack; flag ustaz review if sensitive | Claude (+ ustaz if flagged) | ✅ / fixes | Fact check |
| 5 | Scene plan / slide plan → **draft visuals** (estimated timing for video) | Claude | PNG set or draft MP4 + numbered VO script | Visual |
| 6 | Record voice-over from the script Doc (≈1 s pause between lines, one file per video) | **Rusydan** | voice file | Voiceover |
| 7 | Sync to voice (`voice_timing.py` → `render.py --timing` → `mix.py`) | Claude | final MP4 | Editing |
| 8 | QA (stills, facts, brand, rules) + caption + hashtags → Doc in Drive `02 Kapsyen/<series>`, linked in tracker *Caption (Claude)* | Claude | final files + caption | Review |
| 9 | Approve, upload the files to Drive (jejaksamawi account) → Claude links them; schedule, post | Ajmal (+ Claude links) | live URL | Scheduled → Published |
| 10 | Record metrics after 48 h / 7 days; note one learning | Ajmal (+ Claude to analyse) | Performance sheet | — |

Carousels skip steps 6–7. A carousel and a video on the same topic share steps 2–4 (one research
pack, two formats); post the carousel on IG and the video on TikTok/Reels on the same day.

## Batch rhythm (protects study time)
- One research session per **batch of 5–7 items** (one series), so facts are checked together.
- Ajmal writes and records the batch in one sitting; Claude renders the whole batch after.
- Keep a buffer of at least 5 finished items before the publish date of the first one.
- Seasonal series (e.g. Ramadan, starting about 8 Feb 2027) must be finished **before** the season starts.

## Hand-offs
- Claude → Ajmal/Rusydan (step 3): script as a Doc (link in the tracker) and in chat.
- Draft and voiced videos move in the chat and Telegram (Ajmal ↔ Rusydan); only the final video, the
  script Doc and the caption Doc live in the Drive database (see `drive-database.md`).
- Claude → Ajmal (step 5): numbered final script with estimated timestamps (see `examples/video-voiceover-scripts.md`)
  plus a draft MP4 or stills so he can feel the pace while recording.
- Ajmal → Claude (step 7): voice file (m4a/mp3/wav), any changed wording. If he deviated from the
  script, update `scripts.py` lines to what he actually said (subtitles must match the voice).
- Claude → Ajmal (step 8): files via SendUserFile, caption text in the message, and a short report:
  what was made, sources, exclusions, anything needing his decision. In Bahasa Malaysia.

## File naming
- Carousel: `carousel-<slug>/<slug>-<n>.png` + `caption.txt`
- Video: `jejak-samawi-<key>.mp4`, key = `<NN>-<slug>` (e.g. `14-generasi-1`), caption `caption-<key>.txt`
- Use the tracker Content ID in the slug when there is one (e.g. `js014-generasi-1`).
- In Drive, use the names in `drive-database.md` (`JS0XX_video.mp4` for the final video only, `JS0XX Kapsyen - <title>`, …).

## Recording tips for Ajmal (give him these with each script)
- Quiet room, phone about a hand-span from the mouth, calm and clear voice.
- Read line by line, pause ~1 second between lines. One file per video. Re-read a line if you stumble
  (just pause and say it again; tell Claude which line was repeated).
- Phone voice memo is fine (m4a). No music on the recording.
