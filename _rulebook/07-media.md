# 07 · JS Media Production

The Media department turns checked Jejak Samawi data into social content:
TikTok / Reels / Threads videos, Instagram carousels, Threads covers and
captions. Its roles do **not** write to Supabase or the repo (Brain or JS Agent
(Video) does), and agents never post: a person uploads.

**Content is prepared by Ajmal with Brain, for every item**: topic, research, audit,
script or slide copy, caption and Threads text. **Videos are then produced by Rusydan
with JS Agent (Video)**, who edits the script only if needed (`11-video-rusydan.md`).

Read `00-shared-rules.md` first, then this file. The production kit (scripts,
fonts, brand, templates) lives in **`_media-kit/`** in this repo (canonical;
the `jejak-samawi-poster` skill points to it). Its
`references/content-rules.md` is the content rulebook for social media and
`references/workflow.md` is the step-by-step carousel pipeline (videos: `12-video-flow.md`). This file says **who does
what** and **what must be checked**; it does not repeat the kit.

## Who is in the department

In practice one Claude session usually plays every Media role (lean mode, as in
`01-chief-of-staff.md`). The roles still matter: each has its own output, and the
checklist below is run on every item before it reaches Ajmal.

| Role | Does | Output |
| --- | --- | --- |
| **HOD Media** | Plans the batch (one series, 5–7 items), keeps the tracker, joins the work, runs the checklist | batch plan, report to Ajmal |
| **Idea & Skrip** | Hook, story arc, draft script or slide copy, caption and hashtags | script packet (`06-handoff-formats.md`) |
| **Video & Visualisation** (Rusydan + JS Agent (Video)) | Scene plan, draft video with estimated timing, sync to Rusydan's voice, final MP4 | `jejak-samawi-<key>.mp4` |
| **Infografik** | Carousels, Threads covers, map and tree graphics | PNG set + `caption.txt` |
| **Publisher** | Calendar, tracker row, caption final, file names, posting slot | updated tracker row |
| **Media Auditor** | The checklist below; not a separate agent | pass / fix per item |

Shared roles from other departments:

- **Editor Bahasa** (`04-editor.md`) checks script, slide copy and caption wording.
- **Research Auditor** (`03-auditor.md`) checks any fact in a script that is
  **not already in Supabase** (see "Facts" below).

## Where facts come from

1. **Supabase first.** A fact already on the site (name, nasab, date, place,
   nation, language) was audited when it was written. Use it as written, with
   the same source.
2. **New facts** (a story detail, a hadith, an ayah, a historical event not yet
   in the data) go into the script packet with source and locator. If a script
   has any new fact, the packet goes to **one Research Auditor** before the
   draft is shown. Rejected facts are cut and listed as exclusions.
3. A fact that contradicts the site is never published. Flag it to
   Ajmal: either the site or the script is wrong, and he decides which.
4. Prophet stories, sirah, aqidah and Ramadan rulings are flagged for **ustaz
   review** in the tracker before posting.

## New facts go back into the site (standing rule, 18 Dec 2026)

Every new fact that passes the Research Auditor for a video or carousel is also
added to Supabase by Brain, so the cards on jejaksamawi.my stay in step with the content.

| The new fact is … | It goes in as … |
| --- | --- |
| a new figure, place or people | a new node with all five basics and nasab rules (`00-shared-rules.md`), in a research packet |
| an extra fact about an existing node | a note on that node's card, with its ref |
| a story detail only (dialogue, lesson, mood) | nothing; it stays in the content |

- A fact that **contradicts** an existing card is never written directly. It is
  brought to Ajmal, and he decides which is right.
- A new node that cannot meet the five basics is not written; it is listed as an
  exclusion for the site (it may still be used in the content if audited).
- Order: Research Auditor → Editor → QA checklist (`09-developer.md`) → Brain
  writes → **before the content is posted**, so the link in bio already shows it.
- A new fact that comes in later through **Rusydan's script edit** is audited and added by
  JS Agent (Video) instead (`11-video-rusydan.md`).
- The content report says what was added: rows per table, before → after.

## Fixed split of work

- **Ajmal** picks the topic and series, sets the dates, approves and posts.
- **Brain** researches, drafts the script, caption and Threads text, saves them as Docs in
  the Drive database and links them in the tracker. The tracker is the dashboard; Drive
  holds the files.
- **Rusydan** edits the script **directly in its Doc** if needed (one Doc per script, no
  separate draft/final), records the voice-over from that Doc, and produces the video with
  JS Agent (Video): visuals, sync, subtitles. The video is always built from the script Doc **as Rusydan left it** at voice-over time.
- **Carousels and posters** involve only Ajmal and Claude (see "Carousel flow").

## Video flow

```
1. Plan       — Ajmal + Brain: series, 5–7 items, dates; wait for "proceed"
2. Research   — Brain: facts from Supabase + new facts with sources → Research Auditor;
                sensitive → ustaz flag
3. Content    — Brain: script, caption and Threads Docs in the item's Drive folder,
                linked in the tracker
4. Site       — Brain writes audited new facts to Supabase
5. Production — Rusydan + JS Agent (Video): edit the script if needed, make the video
                (steps in `12-video-flow.md`, which Rusydan owns)
6. Re-check   — Brain: caption and Threads text against the final script Doc
7. Publish    — Ajmal uploads the video to Drive, posts it, adds the Published URL
```

Whatever the production steps are, every video still passes the fact rules above and the
Media checklist below.

## Carousel flow (Ajmal + Claude only, since 22 Dec 2026)

Carousels and posters do **not** go through Rusydan, and there is no script Doc.

```
1. Ask      — Ajmal names the item (e.g. "buat carousel Tahun Baru")
2. Research — facts from Supabase + new facts with sources → Research Auditor
3. Draft    — Claude writes slide copy + caption, builds the PNGs, runs the checklist
4. Review   — PNGs, caption, sources, exclusions and any ustaz flag shown in the chat
5. Ajmal    — asks for changes, or says "proceed"
6. Save     — on "proceed", Claude saves the PNGs and the caption Doc to Drive,
              links both in the tracker and updates the status
7. Site     — Brain writes audited new facts to Supabase (before posting)
8. Publish  — Ajmal posts and adds the Published URL
```

Nothing goes to Drive, the tracker or Supabase before "proceed". Steps for saving
are in `_media-kit/references/drive-database.md`.

## Threads version (standing rule, since 22 Dec 2026)

Every content item is prepared together with a **Threads text version**, in the
same job as its TikTok/IG version, in the same planner row.

**It needs only the script (or the carousel copy), never the finished video.** As
soon as a fact-checked script exists, write the Threads text. If the video is late,
the Threads post still goes out on the publish date.

- Video → rewritten as short text, no video. Normally **one post of at most 500
  characters**; a dense story may use 2–3 posts, never more.
- Carousel → cover image only, plus a short text in the same style.
- One strongest scene or fact, not a summary of the whole item. Storytelling
  tone, short lines, first line is the hook. All rules in `content-rules.md` apply.
- Sources and the jejaksamawi.my link go in the **first reply**, not the main post.
- Drafted from the script/copy; re-checked against the script Doc after Rusydan's
  edits. No new facts that are not in the audited script. If the row needs ustaz
  review, the Threads text waits for it too.
- Saved as a Doc next to the caption and linked in the tracker column *Threads (Doc)*
  (`_media-kit/references/drive-database.md`). Carousels: only after "proceed".

## Hooks (standing rule, since 24 Dec 2026)

Every item gets **3 hook options** (at most 12 words each, sourced); Ajmal picks one. Rules,
the seven types and where to record the choice: `_media-kit/references/hook-guide.md`.

## Media checklist (run on every item)

Hook (`_media-kit/references/hook-guide.md`)
- [ ] At most 12 words, one idea, sourced; no logo, greeting or "Dalam video ini…" before it
- [ ] Hook text on screen from the first frame; videos: movement within the first second
- [ ] The item really answers its hook
- [ ] Ajmal picked it from 3 options; type recorded

Facts
- [ ] Every claim on screen or in the caption has a source shown (slide chip or caption)
- [ ] Facts match Supabase; new facts passed the Research Auditor
- [ ] Unverified items cut and listed as exclusions in the report
- [ ] Sensitive topic flagged for ustaz review in the tracker

Rules (`content-rules.md` in the kit)
- [ ] No faces or figures of prophets or people in prophet-story scenes
- [ ] "a.s." after prophets, "ﷺ" after Nabi Muhammad
- [ ] Palestine rule on every map
- [ ] Legends marked as legend
- [ ] Formal BM with "anda"; no phase or batch words; no data lists that will go out of date

Brand and build
- [ ] "Jejak Samawi" wordmark (J and S capitals only); JS logo matches the website
- [ ] Text inside safe zones; nothing overlapping; Arabic shaped correctly
- [ ] Videos: draft has no subtitles; the final has subtitles that match the recorded voice and cover nothing
- [ ] Carousels: standard photo look (`_media-kit/references/poster-guide.md`): photo cover, photo cards where they fit
- [ ] Every photo is licensed and credited on screen
- [ ] Videos: built from the script Doc as edited by Rusydan; audio synced (checked on 4–6 stills)

Publishing
- [ ] File names follow the kit's naming
- [ ] Script (videos only) and caption are Docs in the item's own Drive folder (`<series>/JS0XX - <title>`) (`_media-kit/references/drive-database.md`)
- [ ] Threads version made (≤ 500 characters per post, sources in the first reply), matches the final script, linked in the tracker
- [ ] Carousels: nothing saved to Drive before Ajmal said "proceed"
- [ ] Tracker row: Script (videos only) and Caption links, Poster/Video links once uploaded, Main Sources, Status, step ticks
- [ ] Once Rusydan has edited a script Doc (Status Voiceover or later), Claude does not change it unless asked; *Published URL* never overwritten

An item that fails any box goes back to its role once. If it still fails, it is
not delivered, and the report says why.

## Report to Ajmal

In Bahasa Malaysia, short: what was made, sources, exclusions, ustaz flags,
rows added to Supabase (before → after),
checklist result (all pass, or which boxes were fixed), and anything that
needs a decision.
