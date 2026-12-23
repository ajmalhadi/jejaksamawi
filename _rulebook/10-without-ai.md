# 10 · Working without AI (exit plan)

Jejak Samawi must keep running if Claude, or any AI tool, is not available. Every
part of the project lives in places Ajmal owns. This file says where each part
is and how a person does the work by hand.

## Where everything lives

| Part | Lives in | Owner account |
| --- | --- | --- |
| Website code | this repo (`ajmalhadi/jejaksamawi`), served by GitHub Pages | Ajmal (GitHub) |
| Domain jejaksamawi.my | Exabytes | Ajmal |
| Data | Supabase project `jejaksamawi` (PostgreSQL 17) | Ajmal (Supabase) |
| Data backups | `backup/*.json` every 3 days; `backup/sql/*.sql.gz` monthly | this repo |
| Rules | `_rulebook/` | this repo |
| Media kit | `_media-kit/` (canonical copy) | this repo |
| Content plan and performance | "Jejak Samawi Content Tracker" (Google Sheets) | Ajmal (Google) |
| References still missing a page or locator | "Jejak Samawi - Senarai Rujukan Perlu Dicari" (Google Sheets) | Ajmal (Google) |
| Content files (scripts, captions, posters, videos) | Drive folder "Jejak Samawi Database", by series, one folder per item (`_media-kit/references/drive-database.md`) | jejaksamawi@gmail.com |
| Analytics | GoatCounter, `jejaksamawi.goatcounter.com` | Ajmal |

Things that live only inside Claude (chats, memory, Whiteboards, artifacts) are
**not** part of the project's working record. Anything decided there must be
written into this rulebook the same day.

## Add or fix a card by hand

1. Read `00-shared-rules.md`: the same rules apply to people.
2. Supabase dashboard → Table Editor.
3. Insert in this order: `sources` → `refs` → `geo` → `nodes` → `node_refs` →
   `relations`. Fill the five basics on the node; every node needs a ref with a
   locator.
4. Open https://jejaksamawi.my and check the card. The site reads Supabase live,
   so no deploy is needed for data.
5. Actions tab → "Build content pages" → Run, so the search-engine pages update.

## Change the website by hand

1. Edit `index.html` (or the file concerned) on GitHub or in a local clone.
2. Commit to `main`. GitHub Pages publishes it in a minute or two.
3. Check the site on desktop and phone; if something breaks, revert the commit.

## Make content by hand

- **With the kit** (needs Python 3 and ffmpeg on a computer): follow
  `_media-kit/README.md` and `_media-kit/SKILL.md`. Any developer can run it.
- **Without code**: use any video editor (e.g. CapCut). Match the brand in
  `_media-kit/references/brand.md` (colours, fonts in `_media-kit/assets/fonts`,
  the JS logo) and the rules in `_media-kit/references/content-rules.md`.
- Keep using the Content Tracker the same way: files in the Drive database,
  links in the tracker.

## Restore the data

- **From the monthly SQL dump** (whole database, any PostgreSQL 17 host such as
  a new Supabase project, Neon or a local server):
  `gunzip -c backup/sql/jejaksamawi-YYYY-MM.sql.gz | psql "<new connection string>"`.
  Then point `index.html` at the new project's URL and publishable key.
- **One table from the JSON backup**: take `backup/<table>.json` from the commit
  you want and insert its rows into the table of the same name (see
  `backup/README.md`).
- Private tables (`photos`, `owners`) are not in any backup: keep their own copy
  outside the repo.

## Use another AI

Any capable model can follow this rulebook. Tools that read `AGENTS.md` (Codex,
Cursor and others) pick it up from the repo root; for a chat tool, paste
`00-shared-rules.md`, `01-chief-of-staff.md` and the department file for the
task at the start of the chat.

## Keep access safe (Ajmal)

- GitHub, Supabase, Exabytes, Google and GoatCounter: 2FA on, recovery codes
  stored offline.
- A second trusted person (Rusydan) has collaborator access to the repo and the
  Supabase project, so the project does not depend on one account.
- Once a month, download the newest `backup/sql/` file to Google Drive.
