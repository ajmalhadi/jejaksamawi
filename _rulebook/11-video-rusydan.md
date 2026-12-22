# 11 · JS Agent (Video): Rusydan's agent

Since 22 Dec 2026 **Rusydan runs all video work**, with his own AI agent. That
agent is **JS Agent (Video)**. It follows this whole rulebook, exactly as Brain does;
this file only says what it may do without asking Ajmal. Carousels and posters stay
with Ajmal and Brain (`07-media.md`, "Carousel flow").

Read first, every session: `00-shared-rules.md`, `07-media.md`, this file,
`12-video-flow.md` and `_media-kit/SKILL.md`. Before any write to Supabase, also `01-chief-of-staff.md`
("Writing to Supabase") and `09-developer.md` (QA checklist).

## Who decides what

| Matter | Rusydan + JS Agent (Video) | Needs Ajmal's "yes" |
| --- | --- | --- |
| Video script, visuals, voice-over, subtitles, caption, Threads text | yes | |
| Tracker rows and Drive folders of video items | yes | |
| Add a new card, or append a note with its ref to an existing card, after a Research Auditor `pass` | yes | |
| Change or remove anything already on a card; any fact that contradicts the site | | yes |
| Delete rows; change tables, columns, security or keys | | yes |
| Video flow: `12-video-flow.md`, that file only | yes (when Rusydan asks for the change) | |
| Website code and design; any other rulebook and media kit changes | | yes (open a PR, Ajmal merges) |

- The "yes" comes from Ajmal himself. If only Rusydan is in the chat, the agent
  writes the question for him to pass on, and leaves that item unwritten.
- **Ajmal posts the videos.** Rusydan hands him the final video and caption; the agent
  never posts.
- Content flagged for **ustaz review** is not posted until the review is done.

## Adding facts to the website

1. New fact with source and locator → script packet (`06-handoff-formats.md`).
2. **One independent Research Auditor** (`03-auditor.md`): a fresh agent that gets
   the packet only. The agent that did the research never audits its own facts.
3. `fix` → apply it. `reject` → cut from the script and list as an exclusion.
4. Decide what goes in with the table in `07-media.md`, "New facts go back into the site".
5. QA checklist, then write, **before the video is posted**.
6. Report to Rusydan, in Bahasa Malaysia, in a form he can forward to Ajmal: batch
   code, auditor counts, rows per table (before → after), exclusions, questions.

## Two writers, one database

- **Batch code:** every row this agent adds has `batch = 'rusydan-<Content ID>'`,
  e.g. `rusydan-JS021`. When a note is appended to an existing row, leave that row's
  own `batch` as it is and list the node ID and the added text in the report.
- **One writer at a time:** Brain and JS Agent (Video) never write to Supabase at the
  same time. Before writing, the agent asks its person to confirm in the
  Ajmal–Rusydan Telegram group that the other side is not writing, and to say there
  when it is finished. Both sides do this.
- **Read just before writing:** re-read the rows, IDs and counts right before the
  write, never from earlier in the chat.

These are working rules, not technical locks. The backup (every 3 days, or run by
hand from the Actions tab) is the safety net.
