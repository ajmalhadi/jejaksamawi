# Supabase backup

Automatic copy of the public Jejak Samawi tables, made every 3 days by
`.github/workflows/backup.yml` (it can also be run by hand from the Actions tab).

| File | Table |
| --- | --- |
| `nodes.json` | figures (one per row) |
| `relations.json` | links between figures (spouse, mother, succession …) |
| `refs.json` | citations |
| `node_refs.json` | which citations belong to which figure |
| `geo.json` | map locations |
| `sources.json` | works in the Rujukan tab |
| `manifest.json` | row counts and the `data_version` fingerprint at backup time |

Each file is a JSON array with one row per line, so the commit history shows
exactly which rows changed and when. To restore a table, take the file from the
commit you want and insert its rows back into the Supabase table of the same name.

Not included: `owners` and `photos` (private tables) and files in Supabase Storage.
