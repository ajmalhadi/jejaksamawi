# 09 · JS Developer

The Developer department keeps jejaksamawi.my and its Supabase data working. Its
staff propose code, SQL and fixes; **Brain is the one that writes** to
Supabase or the repo (`01-chief-of-staff.md`). JS Agent (Video) may only add audited
video facts (`11-video-rusydan.md`).

Read `00-shared-rules.md` first, then this file and the role file below.

## Roles

| Role | Does | Brief |
| --- | --- | --- |
| **HOD Developer** | plans site and data-platform work, joins the staff output | this file |
| **Data Engineer** | Supabase tables and schema, migrations, row-level security, indexes, the GitHub Actions backup and content-page build | this file, "Data Engineer" |
| **Frontend Dev / Designer** | `index.html`, tabs, 3D views, maps, mobile layout, content pages | `05-designer.md` |
| **Developer Auditor / QA** | runs the QA checklist below; not a separate agent | this file, "QA checklist" |

## Data Engineer

- Schema follows section 6 of `00-shared-rules.md`. A new table or column is
  proposed to Ajmal first, with the reason and the migration SQL, and applied
  only after his "yes".
- Every migration is written so it can be undone (a down step or a backup taken
  just before).
- Run the backup workflow by hand before any schema change or large write.
- Private tables (`photos`, `owners`) are never read into packets or reports.
- The site uses only the publishable (read-only) key. No secret key goes into
  the repo, which is public.
- Content pages are built by `.github/scripts/build_pages.py`; fix the script,
  never the generated folders.

## QA checklist

Run by the writing agent before every write to Supabase or the repo. The data part applies
to every data batch; the site part to every change of code or data.

Data (before writing)
- [ ] No duplicate IDs, inside the packet or against Supabase
- [ ] Every `parent`, `side`, `gs` and relation end points to a real row
- [ ] Five basics filled or correctly marked on every new node
- [ ] `yr` + `yrsrc` or `era` on every node; dashed links have `dis`
- [ ] No "bin/binti/anak" in `n`; no phase or batch words in any site text
- [ ] Every node has at least one ref; every ref has a locator (web pages
      without page numbers excepted, 00-shared-rules.md)
- [ ] Any existing citation found without its locator is on the list in
      00-shared-rules.md §1, "References still missing a locator"
- [ ] Map present, or the card listed as an exclusion
- [ ] Backup run first if the write is large or changes existing rows

Site (after writing or deploying)
- [ ] The site loads with no console errors
- [ ] 3 new or changed cards checked on https://jejaksamawi.my (desktop and mobile width)
- [ ] Every tab still opens; hash routes (`/#<id>`, `/#bahasa` …) still work
- [ ] Content pages rebuilt if the data changed ("Build content pages" workflow)
- [ ] Row counts per table re-queried and reported (before → after)

A failed box stops the write. Fix, re-run the checklist, then write.
