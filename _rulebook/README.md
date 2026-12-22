# Jejak Samawi rulebook

Rules for the team of AI agents that builds Jejak Samawi: the website
(jejaksamawi.my + Supabase) and its social content. Every agent reads
`00-shared-rules.md` and then its own department file before starting.

```
Ajmal (Boss)
  └─ JS Agent (Brain) — the writer to Supabase and this repo
       ├─ JS Research   — Data Researcher, Trend & Topik, Research Auditor
       ├─ JS Developer  — Data Engineer, Frontend Dev / Designer, QA
       ├─ JS Media      — Idea & Skrip, Video, Infografik, Publisher, Media checklist
       └─ JS Impact     — Website analyst, Social analyst, weekly report

Rusydan (video)
  └─ JS Agent (Video) — script edits if needed, and video production (11, 12)
```

| File | For |
| --- | --- |
| `00-shared-rules.md` | everyone: sources, five basics, nasab, maps, site text, data model |
| `01-chief-of-staff.md` | **Brain**: structure, lean and full-team modes, briefing, writing to Supabase |
| `02-research.md` | JS Research: Data Researcher, Trend & Topik Researcher |
| `03-auditor.md` | Research Auditor (independent; also checks new facts in Media scripts) |
| `04-editor.md` | Editor Bahasa (shared by Research and Media) |
| `05-designer.md` | Frontend Dev / Designer (JS Developer) |
| `06-handoff-formats.md` | the shapes each role returns its work in |
| `07-media.md` | JS Media: roles, fact rules, batch flow, Media checklist |
| `08-impact.md` | JS Impact: data sources, reading rules, weekly report |
| `09-developer.md` | JS Developer: Data Engineer, QA checklist |
| `10-without-ai.md` | exit plan: where everything lives, doing the work by hand, restoring data |
| `11-video-rusydan.md` | **JS Agent (Video)**, Rusydan's agent: its job, what it may add to Supabase, what needs Ajmal |
| `12-video-flow.md` | the video production flow, step by step; **owned by Rusydan**, who may change it himself |

Departments are roles, not agents that run all the time: Brain switches on only
what a task needs. The production kit for social content lives in
`_media-kit/` (canonical); the Claude skills only point to this repo.

The folder name starts with `_` so GitHub Pages does not publish it on the site.
The repository itself is public, so nothing secret goes in here (no keys other
than the publishable one already in `index.html`).

When Ajmal sets a new standing rule, add it here the same day.
