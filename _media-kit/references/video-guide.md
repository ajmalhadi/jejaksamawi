# Short videos (MP4, 1080×1920, 30 fps)

Engine: `scripts/video/` (cairo frames → ffmpeg H.264). Motion graphics, never screen recordings.
Run `bash scripts/setup.sh` once. Work in an output folder (`JS_VIDEO_OUT`, default: current dir);
`build/`, `music/`, `final/`, `preview/` are created there.

Story videos (Generasi Nabi): follow `story-video-template.md`; per-video keys in `VIDEOS`:
`"subs": False` for the draft (`True` for the final, after the voice-over) and `"stage_dy": 90` (`0` once subtitles are on). Lines may contain `(jeda)` for a longer pause.

## Structure
| File | Role |
|---|---|
| `scripts.py` | `VIDEOS[key]`: title, pill, optional `art`, and `lines` = list of `(scene_id, spoken text)` |
| `scenes.py` | scenes of the 5 feature videos + common `s_title`, `s_cta`, `heading`, `appear` |
| `scenes_n.py` | scenes of video 06 |
| `scenes_story.py` | **story template** blocks: `photo_card`, `ayah_card`, `quote_card`, `src_chip`, `big_words`, `word_grid`, `place_card`, `era_bar`, `counter`, `arabic` |
| `scenes_js014.py` | worked example of the story template (JS014) |
| `find_photos.py` | search / register CC0 photos (The Met Open Access) |
| `scenes_example.py` | **educational** scenes: `ex_hook`, `ex_ayah` (Arabic source card), `ex_place` (globe + pin), `ex_era` (timeline) |
| `scenes_*.py` | any new file you add is auto-loaded (keep each series in its own file) |
| `kit.py` | tokens, easing (`eo`, `eio`, `back`, `win`), `text`, `para`, `panel`, `chip`, `callout`, `button3d`, `pointer`, `node`, `search_bar`, `slider`, `checkbox`, `logo`, `glow`, `line`, `curve`, `pin`... |
| `worlds.py` | `globe` (countries, heat, highlight), `geo_xy`, `pin`, `tree` (Pokok Induk), `lanes` (Sungai Bangsa), `forest` (Evolusi Bahasa 3D) |
| `render.py` | timeline + frame drawing + parallel encode; `--preview t1,t2` stills; `--timing file.json` |
| `voice_timing.py` | finds each line in Rusydan's recording → timing JSON |
| `mix.py` | adds generated music (and Rusydan's voice, with ducking) → `final/` |
| `music.py` | licence-free ambient music generator (seeded per video) |

Frame layout: header (logo, "Jejak Samawi", pill, progress bar) above y 260; stage 260–1380;
subtitle box ends at y ≈ 1520; keep y > 1600 empty (TikTok/Reels UI).

## New video, step by step
1. Add an entry to `VIDEOS` in `scripts.py` (copy the `99-contoh` block). One line = one scene =
   one idea, 8–20 words. 8–13 lines → 45–85 s.
2. Write scene functions `f(c, t, D)` in `scenes_<series>.py`. Reuse `heading()`, `appear()`, kit and
   worlds components. Each scene animates in within ~0.5 s and stays readable for the whole line.
3. Previews: `python3 render.py <key> --preview mid` (one still per scene) → look at them with Read.
4. Draft (estimated timing): `python3 render.py <key>` then `python3 mix.py <key>` (music only).
   Send Rusydan the draft + numbered VO script (`python3 scripts.py` prints estimated durations).
5. With his voice: `python3 voice_timing.py voice.m4a <key> timing.json` (prints each line's time;
   check they line up), then `python3 render.py <key> --timing timing.json` and
   `python3 mix.py <key> voice.m4a` (voice loudness-normalised, music ducked under the voice).
6. QA 4–6 stills from the final file (`ffmpeg -ss T -i final.mp4 -frames:v 1 x.png`), then send.

Speed: a 50-second video renders in about 1 minute here (4 workers). Render once; check stills first.

## voice_timing tips
- Needs about as many pauses as lines. If it finds too few chunks: `--noise -40` or `--min-gap 0.35`.
  If lines are split mid-sentence it merges the shortest gaps automatically.
- If Rusydan repeated a line, cut the bad take first (`ffmpeg -ss/-to`), or ask him which line.
- Subtitles show the text in `scripts.py`: make it match what he actually said.

## Scene ideas beyond UI demos
- Source card: Arabic ayah/hadis + BM translation + source chip + reference (`ex_ayah`).
- Place: globe turns to the place, pin drops, country tint (`ex_place`). Palestine rule applies.
- Era / timeline bar with prophets and empires (`ex_era`), "Pada masa ini…" split screen.
- Lineage path: `tree()` with a highlighted path from one prophet to another.
- Peoples: `lanes()` showing a people splitting/merging; languages: `forest()`.
- Word family (Serumpun): Arabic / Hebrew / Aramaic word cards sliding into one row.
- Never draw faces or figures of prophets; use places, artefacts, type, maps and abstract shapes.
