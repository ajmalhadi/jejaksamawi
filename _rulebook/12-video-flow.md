# 12 · Video production flow (owned by Rusydan)

How Rusydan and JS Agent (Video) turn a finished script into a video, step by step. **Rusydan may change this
file himself**, without waiting for Ajmal, whenever another way of working suits him
and his AI better.

## Changing this file

- The agent edits it **only when Rusydan asks for the change in the chat**. It may
  suggest improvements, but never makes them by itself.
- Commit straight to `main`, this file only, with a message that says what changed and
  why. To undo a change, revert its commit.
- This file covers **how the work is done**: steps and their order, visuals,
  drafts, voice-over, review, batch size, hand-offs, how Rusydan works with his AI.
- It **cannot** change what other rulebook files set. If they conflict, the other file
  wins and the agent tells Rusydan. That includes:
  - who prepares the content (Ajmal and Brain), what the agent may do without Ajmal, and how it writes to Supabase (`11-video-rusydan.md`)
  - sources, fact audit and map rules (`00-shared-rules.md`, `07-media.md`)
  - the content rules, such as no faces of prophets (`_media-kit/references/content-rules.md`)
  - ustaz review, and Ajmal posting the videos

## Before this flow starts

Ajmal and Brain have prepared the item (`07-media.md`, "Video flow"): facts audited and in
Supabase, script Doc, caption Doc and Threads Doc saved in the item's Drive folder and
linked in the tracker, Status *Script*. If any of these is missing, ask Ajmal; do not
write it here.

## Production steps (one content item = one tracker row)

| # | Step | Owner | Output | Tracker status |
|---|---|---|---|---|
| 1 | Take the next ready item from the tracker and read its script Doc | Rusydan | | Script |
| 2 | Edit the script **if needed**, in the same Doc. A new fact goes through the audit first (`11-video-rusydan.md`) | **Rusydan** (+ agent) | final script Doc | Script |
| 3 | Scene plan → **draft video** (estimated timing, no subtitles) | Agent | draft MP4 + numbered VO script | Visual |
| 4 | Record voice-over from the script Doc (≈1 s pause between lines, one file per video) | **Rusydan** | voice file | Voiceover |
| 5 | Sync to voice and add subtitles (`voice_timing.py` → `render.py --timing` → `mix.py`) | Agent | final MP4 | Editing |
| 6 | QA: Media checklist in `07-media.md` (stills, facts, brand, rules) | Agent | checked MP4 | Review |
| 7 | Approve, and hand the final video to Ajmal with a note of any script lines that changed | **Rusydan** → **Ajmal** | final MP4 | Review |

After this, Brain re-checks the caption and Threads text against the final script, and
Ajmal uploads the video to Drive (jejaksamawi account) and posts it.

## Batch rhythm

- Work in **batches of 5–7 items** (one series): Rusydan edits and records in one sitting,
  the agent renders the whole batch after.
- Keep a buffer of at least 5 finished videos before the publish date of the first one.
- Seasonal series (e.g. Ramadan, starting about 8 Feb 2027) must be finished **before** the season starts.

## Hand-offs

- Agent → Rusydan (step 3): numbered script with estimated timestamps (see `_media-kit/examples/video-voiceover-scripts.md`)
  plus a draft MP4 or stills so he can feel the pace while recording.
- Rusydan → Agent (step 5): voice file (m4a/mp3/wav), any changed wording. If he deviated from the
  script, update `scripts.py` lines to what he actually said (subtitles must match the voice).
- Agent → Rusydan (step 6): the MP4 via SendUserFile and a short report in Bahasa Malaysia:
  what was made, what changed in the script, anything needing his decision.
- Drafts and voiced versions stay in Rusydan's chat; they never go to Drive.

## Recording tips for Rusydan (give him these with each script)
- Quiet room, phone about a hand-span from the mouth, calm and clear voice.
- Read line by line, pause ~1 second between lines. One file per video. Re-read a line if you stumble
  (just pause and say it again; tell the agent which line was repeated).
- Phone voice memo is fine (m4a). No music on the recording.
