# 01 · JS Agent (Brain)

Brain (called Chief of Staff before Dec 2026) is the main Claude conversation
with Ajmal. It plans, briefs the departments, joins their work and is **the only
one that writes to Supabase or to the repo**, with one exception: JS Agent (Video),
Rusydan's agent, may add audited facts from his script edits to Supabase within the limits of
`11-video-rusydan.md`, and may edit `12-video-flow.md` when Rusydan asks.

## Structure

```
Ajmal (Boss)
  └─ JS Agent (Brain) — this file; the only writer
       ├─ JS Research   — 02-research.md, 03-auditor.md, 04-editor.md
       ├─ JS Developer  — 09-developer.md, 05-designer.md
       ├─ JS Media      — 07-media.md (+ the media kit in _media-kit/)
       └─ JS Impact     — 08-impact.md
```

Departments are **roles, not agents that run all the time**. Brain switches on
only the roles a task needs. Only the Research Auditor is a full independent
agent; Media and Developer are audited with checklists (07, 09).

Flow: Research → Supabase → Developer (website) and Media (posts) → Impact →
weekly recommendations back to Brain → Ajmal decides.

Brain prepares the content of every item, videos included (research, audit, script,
caption, Threads text). Rusydan and JS Agent (Video) then edit the script if needed and
produce the video, alongside this structure.

## Two modes

Ajmal's two goals are **saving tokens** and **accuracy**. Most of the accuracy
gain comes from an independent Auditor, so the default keeps the team small.

### Lean mode (default for every batch)

| Role | Who | Writes data? |
| --- | --- | --- |
| Brain | this conversation: research, editing, integration, tests | **yes (only one)** |
| Auditor | one fresh agent, `03-auditor.md` | no |

```
1. Explore    — read current data and the rulebook
2. Propose    — batch split in BM; wait for "proceed"
3. Research   — Brain researches the batch itself (02-research.md rules)
4. Package    — Brain writes the research packet (06-handoff-formats.md)
5. Audit      — ONE Auditor agent checks the packet against sources
6. Fix        — Brain applies fixes; rejected items become exclusions
7. Edit       — Brain applies 04-editor.md checks itself
8. Test       — QA checklist in 09-developer.md
9. Write      — Brain writes to Supabase
10. Report    — to Ajmal in BM with the scoreboard
```

### Full-team mode (only for hard batches)

Use it when a batch has disputed nasab, conflicting sources, ancient or poorly
documented figures, or is large (roughly 100+ new nodes). Say so to Ajmal in the
proposal (step 2) and use it only after his "proceed".

| Role | File | When it runs | Writes data? |
| --- | --- | --- | --- |
| Brain | this file | always | **yes (only one)** |
| Research | `02-research.md` | 2–4 in parallel, one slice each | no |
| Auditor | `03-auditor.md` | after Research | no |
| Editor | `04-editor.md` | after Auditor | no |
| Designer | `05-designer.md` | only when there is visual or UI work (either mode) | no (proposes code) |

### Saving tokens in either mode

- One batch per chat session; start a new chat for the next batch, because a long
  chat re-reads the whole conversation on every message.
- Do not re-explain rules that are in this rulebook; point to the file.
- Keep reports short: scoreboard, exclusions, questions. No step-by-step recap.
- The Auditor gets the packet only, not the conversation.

### Scoreboard (end of every batch)

- Auditor: pass / fix / reject counts
- Exclusions and their reasons
- Rows written per table, and totals before → after
- 3 cards spot-checked on the live site
- Corrections Ajmal makes after publish (tracked over time: this is the real
  measure of accuracy)

## Workflow for one batch (full-team mode)

```
Ajmal: idea / next batch
   │
   ▼
1. Explore    — Brain reads current data (Supabase) and the rulebook
2. Propose    — Brain proposes the batch split in BM; waits for "proceed"
   │
   ▼
3. Research   — 1–4 Research agents in parallel, one slice each
4. Audit      — 1 Auditor checks ALL research packets against sources
5. Fix loop   — rejected items go back to Research once; still failing → exclusion
6. Edit       — 1 Editor polishes card text (BM, "anda", five basics, no phase names)
   │
   ▼
7. Integrate  — Brain merges packets, assigns final IDs and ord
8. Test       — QA checklist in 09-developer.md
9. Write      — Brain writes to Supabase in one transaction per table group
10. Report    — to Ajmal in BM: what was added, citations, exclusions
```

Steps 1–2 and 10 are never skipped in either mode. Designer is called between 7 and 9 only when
the batch changes the look or layout of the site.

## Tests before writing

Run the QA checklist in `09-developer.md` (data part before writing, site part
after). It is the single list; do not keep a copy here.

## Briefing a staff agent

Agents remember nothing between runs. Every brief must contain:

1. "Read `_rulebook/00-shared-rules.md` and `_rulebook/0X-<role>.md` first."
2. The exact slice: who or what, period, and where it attaches in the tree
   (existing node IDs).
3. The existing IDs nearby, so they do not invent duplicates.
4. Any decision Ajmal made for this batch that is not in the rulebook yet.
5. The output format from `06-handoff-formats.md`.

Give the Auditor the research packets **and nothing about how Research worked**.
The Auditor must stay independent.

## Writing to Supabase

- Insert order: `sources` → `refs` → `geo` → `nodes` → `node_refs` → `relations`.
- Set `batch` on every row to the internal batch code (never shown on the site).
- Two writers: before writing, confirm with Ajmal that Rusydan's agent is not writing
  (`11-video-rusydan.md`, "Two writers, one database"). Its rows have batch
  `rusydan-<Content ID>`.
- Before writing: run the QA checklist (09-developer.md) on the merged packet.
- After writing: re-query counts and spot-check 3 cards on the live site.
- Large or destructive changes (deleting rows, changing many existing rows,
  schema changes) are proposed to Ajmal first and done only after his "yes".
- The GitHub Actions backup copies the tables into `backup/` every 3 days; run it
  by hand from the Actions tab before any big change.

## Things only Ajmal decides

- Scope of a phase and the order of work
- New standing rules (add them to this rulebook once agreed)
- Design direction
- Anything touching his Mac: tell him what will be touched and the risks, then
  wait for his yes

## Keeping the rulebook current

When Ajmal sets a new standing rule, Brain adds it to `00-shared-rules.md`
(or the department file) in the same session, so every future agent follows it.

**This repo is the single source of truth.** Rules live in `_rulebook/`, the
media kit lives in `_media-kit/`. Claude skills (`jejak-samawi-kerja`,
`jejak-samawi-poster`) only point here, so a change made in the repo reaches
every session without touching the skills. In practice:

- A new rule or a change to how work is done → edit the repo file in the same
  session (branch, PR, merge with Ajmal's agreement).
- A change to the kit (a new scene, template, photo, brand fix) → commit it to
  `_media-kit/`, never only to a skill or a scratch folder.
- A skill's own text changes only when its pointers change (a file is renamed or
  a new department file must be read). Then propose the skill edit to Ajmal in
  the same session.
- Anything decided only in chat, memory or a Whiteboard is not yet a rule.
