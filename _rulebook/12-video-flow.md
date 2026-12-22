# 12 · Video flow (owned by Rusydan)

How Rusydan and JS Agent (Video) make a video, step by step. **Rusydan may change this
file himself**, without waiting for Ajmal, whenever another way of working suits him
and his AI better.

## Changing this file

- The agent edits it **only when Rusydan asks for the change in the chat**. It may
  suggest improvements, but never makes them by itself.
- Commit straight to `main`, this file only, with a message that says what changed and
  why. To undo a change, revert its commit.
- This file covers **how the work is done**: steps and their order, script style,
  drafts, voice-over, review, batch size, hand-offs, how Rusydan works with his AI.
- It **cannot** change what other rulebook files set. If they conflict, the other file
  wins and the agent tells Rusydan. That includes:
  - what the agent may do without Ajmal, and how it writes to Supabase (`11-video-rusydan.md`)
  - sources, fact audit and map rules (`00-shared-rules.md`, `07-media.md`)
  - the content rules, such as no faces of prophets (`_media-kit/references/content-rules.md`)
  - ustaz review, and Ajmal posting the videos

## Video pipeline (one content item = one tracker row)
| # | Step | Owner | Output | Tracker status |
|---|---|---|---|---|
| 1 | Pick topic + series + format | Rusydan (from the tracker plan Ajmal sets) | tracker row | Idea |
| 2 | Research pack: facts, sources (al-Quran/hadis first), Arabic text, dates, places, khilaf, exclusions | Agent | short brief in chat | Research |
| 3 | Draft script → Doc in Drive `<series>/JS0XX - <title>`, linked in tracker *Script*; Rusydan edits the same Doc | Agent → **Rusydan** | edited script Doc | Script |
| 4 | Fact check of the script against the research pack; flag ustaz review if sensitive | Agent (+ ustaz if flagged) | ✅ / fixes | Fact check |
| 5 | Scene plan → **draft video** (estimated timing, no subtitles) | Agent | draft MP4 + numbered VO script | Visual |
| 6 | Record voice-over from the script Doc (≈1 s pause between lines, one file per video) | **Rusydan** | voice file | Voiceover |
| 7 | Sync to voice and add subtitles (`voice_timing.py` → `render.py --timing` → `mix.py`) | Agent | final MP4 | Editing |
| 8 | QA (stills, facts, brand, rules) + caption + hashtags → Doc in the same Drive item folder, linked in tracker *Caption (Claude)* | Agent | final files + caption | Review |
| 9 | Approve the final video and hand it to Ajmal with the caption; Ajmal uploads it to Drive (jejaksamawi account) and posts it | **Rusydan** → **Ajmal** | live URL | Scheduled → Published |
| 10 | Record metrics after 48 h / 7 days; note one learning | Rusydan (+ agent to analyse) | Performance sheet | — |

The caption comes with a Threads text version (`07-media.md`, "Threads version"). Audited new
facts go into Supabase before step 9 (`11-video-rusydan.md`, "Adding facts to the website").

## Batch rhythm (protects study time)
- One research session per **batch of 5–7 items** (one series), so facts are checked together.
- Rusydan edits and records the batch in one sitting; the agent renders the whole batch after.
- Keep a buffer of at least 5 finished items before the publish date of the first one.
- Seasonal series (e.g. Ramadan, starting about 8 Feb 2027) must be finished **before** the season starts.

## Hand-offs
- Agent → Rusydan (step 3): script as a Doc (link in the tracker) and in chat.
- Draft and voiced videos move in Rusydan's chat; only the final video, the
  script Doc and the caption Doc live in the Drive database (see `_media-kit/references/drive-database.md`).
- Agent → Rusydan (step 5): numbered final script with estimated timestamps (see `_media-kit/examples/video-voiceover-scripts.md`)
  plus a draft MP4 or stills so he can feel the pace while recording.
- Rusydan → Agent (step 7): voice file (m4a/mp3/wav), any changed wording. If he deviated from the
  script, update `scripts.py` lines to what he actually said (subtitles must match the voice).
- Agent → Rusydan (step 8): files via SendUserFile, caption text in the message, and a short report:
  what was made, sources, exclusions, anything needing his decision. In Bahasa Malaysia.
- Rusydan → Ajmal (step 9): the final MP4 and the caption. Ajmal posts and adds the Published URL.

## Recording tips for Rusydan (give him these with each script)
- Quiet room, phone about a hand-span from the mouth, calm and clear voice.
- Read line by line, pause ~1 second between lines. One file per video. Re-read a line if you stumble
  (just pause and say it again; tell the agent which line was repeated).
- Phone voice memo is fine (m4a). No music on the recording.
