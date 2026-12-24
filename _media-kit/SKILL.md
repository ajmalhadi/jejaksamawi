---
name: "jejak-samawi-poster"
description: "Use when Ajmal asks for any Jejak Samawi social content (poster, IG carousel, Threads cover, TikTok/Reels video, caption or voice-over script). Built in Claude with the bundled kit; never Canva."
---

# Jejak Samawi content kit

Everything for @jejaksamawi social content is made **inside Claude** with the bundled
Python kit: posters/carousels as PNG (SVG → cairosvg) and short videos as MP4 (cairo →
ffmpeg). **Do not use Canva** for any part of it (Ajmal's decision, 17 Dec 2026).

The Duet work of 15–17 Dec 2026 (6 carousels, Threads cover, 6 videos) is the approved
baseline. Match its look, then make each new piece *better*: use `references/ideas.md`
for fresh formats, hooks and design upgrades. The baseline is a floor, not a ceiling.

## Who does what (fixed)
**Carousels/posters are Ajmal + Claude only** (since 22 Dec 2026): draft PNGs + caption in the chat → Ajmal says
"proceed" → Claude saves both to Drive and links the tracker. No script Doc, no Rusydan. See "Carousel pipeline" in
`references/workflow.md`. **Videos** are split since 22 Dec 2026 (`_rulebook/07-media.md`, "Video flow"):
- **Ajmal's Claude (Brain)**: research and fact-check (sources first), **drafts the script**, **writes the caption, hashtags
  and Threads text**, and **saves them as Google Docs in the Drive database, linked from the tracker**.
- **Rusydan + his agent (JS Agent (Video))**: **edits the script directly in its Google Doc if needed** (one Doc per script, no
  separate draft/final), records the voice-over, builds visuals, syncs the video, adds subtitles and runs QA. The Doc as he left it is what goes into the video and subtitles.
- **Rusydan** also approves the final video. **Ajmal** sets the series and dates, approves carousels, and posts everything.
- Agents never post anything; a person uploads.

## Content tracker (Google Sheets, single source of truth)
"Jejak Samawi Content Tracker", id `1oLUmo_H5GPbFHnUEral-2g6L7eEbwqUXfnwDOZeWDC4` (Google Sheets connector).
Sheets: Dashboard (formulas only, never type there), Content Planner (one row per item), Editorial Calendar
and Performance (linked), Workflow, Lists. Read the header row 4 of Content Planner before writing: the
columns used here are Hook, **Script (Doc)**, **Caption (Claude)**,
Main Sources, Ustaz Review, Status, the Y/N step ticks (Script, Fact Check, Visual, Voice-over, Final),
Poster, Video, Asset / File, Claude Review, Suggestion.

**Tracker = dashboard, Drive = files (since 18 Dec 2026).** Scripts and captions are never typed into
tracker cells. Each one is a Google Doc in the "Jejak Samawi Database" Drive folder, in the item's own folder
(`<series>/JS0XX - <title>`, series names as in the tracker), and the cell holds a short
`=HYPERLINK(...,"📄 Skrip")` / `"💬 Kapsyen"` link. Posters, the Threads text and the final
video go in the **same item folder**, with links in their columns. **Only final videos go to Drive**: drafts are
sent in the chat for review and kept outside Drive. Folder IDs, file
names and the exact steps are in **`references/drive-database.md`**: read it before writing anything.
Short fields (Hook, Main Sources, Status, ticks, Claude Review) stay as text in the row.
Once Rusydan has edited a script Doc (Status Voiceover or later), do not change it unless asked; never
overwrite Published URL. Always re-read the Doc before building the video and build from what it says now.

## Start every job
0. Attach the repo `ajmalhadi/jejaksamawi` (`add_repo`, access `push`) and read `_rulebook/07-media.md`: Media roles, the Media checklist, and the standing rule that every new fact passing the Research Auditor is added to Supabase **before posting**, by Brain (a new fact from Rusydan's script edit: by JS Agent (Video)) (new figure → node with five basics; extra fact → note on the existing card; story detail → not added; contradiction → ask Ajmal). Report rows added (before → after).
1. Read `references/content-rules.md` (non-negotiable rules), `references/brand.md` and `references/drive-database.md`.
2. Run setup once per session: `bash scripts/setup.sh` (installs deps, registers bundled fonts).
3. Look at the matching gallery sheet in `assets/gallery/` so the output matches the approved look.
4. Follow `references/workflow.md` (carousels) or `_rulebook/12-video-flow.md` (videos) for the step order and the tracker status to report.

## Pick the format
| Ask | Build with | Guide |
|---|---|---|
| IG carousel / poster (1080×1350) | `scripts/poster/jslib.py` (copy `template_carousel.py`: the standard photo look for every carousel) | `references/poster-guide.md` |
| Threads cover 4:5 / profile banner 3000×1000 | `build_threads_cover.py`, `build_threads_banner.py` | poster-guide |
| TikTok / Reels / Threads video (1080×1920) | `scripts/video/` (`scripts.py` + scenes → `render.py` → `mix.py`) | `references/video-guide.md` |
| **Story video: Generasi Nabi and any story/educational video** | `scripts/video/scenes_story.py` (copy `scenes_js014.py`), photos via `find_photos.py` | **`references/story-video-template.md`** |
| **Threads text version (every item)** | short text from the script, ≤ 500 characters per post | `_rulebook/07-media.md`, "Threads version" |
| Hook (3 options per item) | seven hook types | **`references/hook-guide.md`** |
| Caption, hashtags | `examples/captions/` as models | `references/ideas.md` |
| New idea / series / design upgrade | — | `references/ideas.md` |

## Story-video template (default for Generasi Nabi)
Ajmal approved the JS014 look on 17 Dec 2026 and made it the template for the Generasi Nabi series:
real public-domain photos of the places and early Qur'an manuscripts as photo cards (credit on screen),
ayah cards with shaped Arabic + BM translation + source chip, kinetic type for hook/climax/closer,
**no subtitles in the draft** (added after the voice-over), no faces or figures. Read `references/story-video-template.md` before any
Generasi Nabi episode and build from `scenes_story.py`.

## Video with Rusydan's voice (core loop)
1. Brain writes the **script** as numbered lines (one line ≈ one scene; feature videos 8–13 lines / 45–85 s, story videos per the template), saves it as a Doc in the
   Drive database and links it in the tracker (Script), with the caption and Threads Docs likewise (format: `examples/video-voiceover-scripts.md`).
2. Rusydan edits the script **in the same Doc** if needed and records. From here the work is his agent's. Re-read the Doc and put its lines in `scripts.py`.
3. Render a **draft** with estimated timing so he can see it while recording (optional).
4. When his recording arrives: `python3 voice_timing.py voice.m4a <key> timing.json` →
   `python3 render.py <key> --timing timing.json` → `python3 mix.py <key> voice.m4a`.
   The final has subtitles (`"subs": True`, `"stage_dy": 0`) that match what was actually said.
5. QA stills (subtitles cover nothing), then send the MP4.

## Always before delivering
- Open every PNG / 4–6 video stills with Read and check: logo top-left, counter pill, nothing overlapping,
  headline line 2 lime, text inside safe zones, Arabic shaped correctly, source pills correct.
- Re-read every fact against its source; list anything unverified as an exclusion in the report.
- Send files with SendUserFile (carousel PNGs + caption.txt, or MP4 + caption). Report in Bahasa Malaysia.
- Update the tracker row: links to the Script (videos) and Caption Docs, Poster (carousels: Claude uploads after
  "proceed"), Video (once Ajmal has uploaded it to Drive), Main Sources, Status and step ticks.

## Files
- `references/` brand, content rules, workflow, Drive database (folder IDs + linking), poster guide, video guide, idea bank
- `scripts/poster/` jslib engine, template, the 5 Duet builders (reproduce the baseline exactly)
- `scripts/video/` render engine (kit, scenes, worlds, music, render, mix, voice_timing)
- `assets/` fonts (Plus Jakarta Sans, Lora, Amiri; OFL), logo, world borders, gallery of approved work,
  `photos/` (CC0 photos + `photos.json` registry with credits)
- `examples/` captions of every baseline piece, voice-over scripts with timing