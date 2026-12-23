# 00 · Shared rules (every agent reads this first)

Jejak Samawi is a civilization model centred on Islam: the prophetic lineage of
the three Abrahamic (samawi) traditions, the dynasties and peoples that followed,
their languages, places and dates, from Adam to the present day.
The public site is https://jejaksamawi.my (repo `ajmalhadi/jejaksamawi`), and it
reads all data live from the Supabase project `jejaksamawi`.

The owner is **Ajmal**. Co-developer: **Rusydan**,
who produces the videos with his own agent (`11-video-rusydan.md`). Every rule below was set by
Ajmal. When a rule here conflicts with a task brief, the rule wins unless the
brief says Ajmal changed it.

---

## 1. Sources and accuracy

1. **Islam is the centre.** The main sources are the Quran and hadith. The Bible,
   Torah, Talmud and historical records are supplementary references.
2. **Never cite Wikipedia.** It can be used as a lead to find a real source, never
   as the source itself.
3. **Never answer from memory.** Every fact (name, parent, spouse, date, place,
   nation, language) is checked against a reliable source before it goes in.
4. **If it cannot be verified, it is an exclusion.** List it under *Exclusions*
   with the reason. Do not guess and do not fill the gap with a plausible value.
5. **Disagreement between sources is recorded, not resolved silently.** Give the
   main view on the card and the other views in `notes`, each with its source.
6. Dynasties: Bosworth, *The New Islamic Dynasties*, is the master checklist.

Acceptable source types match the `sources.category` values:
`primer`, `klasik_islam`, `sejarah_kuno`, `ensiklopedia` (scholarly ones such as
EI², EIr, Britannica; never Wikipedia), `akademik`, `lokasi_arkeologi`, `lain`.

### Reference format (set by Ajmal, 18 Dec 2026)

One format for every citation on the site (Pokok Induk, Evolusi Bahasa,
Jadual Bangsa and the Rujukan tab):

**Pengarang, Tajuk, Penerbit/Jurnal, lokator**

- Each field is stored separately: author, title and publisher/journal in
  `sources`, the locator in the citation row. One citation = one source + one
  locator. Never bundle several sources in one citation with ";".
- **Publisher/journal only when known** (journals, encyclopaedias, online
  editions such as OpenITI or Shamela). Leave it empty otherwise; never name an
  edition that was not actually consulted.
- **Web pages and entries without page numbers have no locator** (set by Ajmal,
  22 Dec 2026): a web page, museum page, online encyclopaedia entry or similar
  source whose own title already names the place is complete with the locator left
  empty. Journal articles and book chapters take their page range; books take
  volume and page, or the entry heading. Never invent a locator to fill the field.
- A citation holds the source and locator only. Facts and explanations go in the
  card's notes, not after a ":" in the citation.
- References **stay on every card**, tokoh and bahasa. The Rujukan tab lists all
  sources centrally, and for each source the cards that cite it, with their
  locators.
- The Evolusi Bahasa tab has no separate reference panel under the branch list;
  its sources are listed in the Rujukan tab.
- Scripture is written short: `QS <surah> <ayat>` (Quran, source 28) and the book
  and verse alone (Bible, source 32). The year is kept in `sources.year` and shown
  only in the Rujukan tab, not in the card citation.
- The stored `citation` text is generated from the fields by `cite_text()` in
  `.github/scripts/build_pages.py`; regenerate it from there after changing a
  source or locator, never edit the text by hand.

### References still missing a locator (set by Ajmal, 23 Dec 2026)

A citation that names its source but not the exact place in it (page, volume,
entry or inscription number) goes **straight into the Google Sheet
"Jejak Samawi - Senarai Rujukan Perlu Dicari"**, tab `Semakan`, in the same
session it is found. No need to ask first. Ajmal works through the list at his
own pace.
Sheet id: `1thVPjxOv0gkjeNDbMKW3Lyo7U81j3rw-l9DZOAp3h9k`.

- **What goes in:** a citation already on the site without its locator, or a work
  that must be opened in print before a fact can be used. Web pages and entries
  that need no locator (above) do not go in.
- **One row per work.** Look for the title and for its citation id in `ID rujukan`
  first. If the work is there, update its row; otherwise add a row at the bottom
  with the next number.
- **Fill in:** `No.`, `Buku`, `Penulis`, `Kad` (number of cards affected),
  `ID rujukan` (`#<refs id>`, the citation row, not the `sources` id; several are
  separated by commas), `Yang perlu dicari` (chapter, entry or names to look up),
  `Tarikh masuk`, and `Kemajuan` = `Belum`. Leave the library and shop columns
  empty if they have not been checked; `–` means checked and not found.
- **Listing is not verification.** The audit rules do not change: a new fact that
  cannot be checked is still an exclusion, even when its book is on the list.
- **When Ajmal brings back the page:** check that it supports the claim, write the
  locator to the citation row (QA checklist, `09-developer.md`), then set
  `Kemajuan` to `Selesai`. One citation row is often shared by many cards: cards
  that rest on different pages each need a citation row with their own locator.
  If the page says something different or nothing, report it to Ajmal before
  changing the card.
- JS Agent (Video) without access to the sheet puts the same details in its report
  for Ajmal to pass to Brain.

## 2. Every card has five basics

**Nama, Bangsa, Bahasa, Peta, Tarikh.**

| Basic | Column(s) | Rule |
| --- | --- | --- |
| Nama | `n` (+ `ar` Arabic, `alt` other names) | Own name only. Never "bin X", "binti X" or "anak X" in `n`. |
| Bangsa | `bangsa` | Nation or people, sourced. |
| Bahasa | `bahasa` | Language, sourced. A truly unknown language is marked as unknown *according to the source*. |
| Peta | `gs` → `geo`, `geonote` | See section 4. |
| Tarikh | `yr` + `yrsrc`, or `era` | Every node needs one of the two. |

Special cases:
- **Pre-flood figures**: "no nation/language in sources", and the map is excluded.
- **Legends**: nation and language follow the society that created the legend.
- **No sourced date**: a generation-based estimate is allowed, and `yrsrc` must say
  it is an estimate and how it was worked out.
- **Year/period goes on the card** (`yr`, `yrsrc`), never in the tree box label.

## 3. Nasab and family

1. **Every sourced name gets its own node.** Never collapse a long chain into one
   group node.
2. **Every figure has their own nasab. Every spouse has her or his own nasab** and
   is connected to it, not just attached to the husband or wife. Both connect down
   to their children and relatives.
3. **Depth limit for each figure:**
   - parents and siblings
   - spouses, with full nasab
   - children
   - children's spouses, with nasab where sourced
   - grandchildren only if they are notable figures themselves
4. Prophets and messengers of all three samawi traditions are each connected to
   their proper nasab. Where no nasab exists yet, the full chain is built from
   authentic references.
5. "Important figures" in a dynasty = family, viziers, generals and scholars,
   each with nasab where an authentic source exists.
6. Rulers are linked in order with `succeed`. A rival claimant (e.g. Ibn
   az-Zubair) is marked as rival and kept outside the main `succeed` chain.

## 4. Maps

Pick the first option that the sources support:

1. **Specific site pin** when sourced (Pleiades, UNESCO or CDLI coordinates).
2. **Group or capital pin**, with a `geonote` explaining it.
3. **Modern country highlighted only.**
4. **No map**, and the card is listed as an exclusion.

Political rule: **Baitulmaqdis is Palestine, and the territory of Israel is shown
and named as Palestine.**

Every new card is added *with* its map, in the same style as existing cards.
Language cards (Evolusi Bahasa) always include "Peta kawasan bahasa": specific-site
pins where sourced, otherwise Glottolog countries plus a reference point; group
cards combine the maps of their languages.

## 5. Text on the website

1. The site speaks **to its users**, formally, with **"anda"**. Never "kau"/"aku"
   and never chat-style wording between Ajmal and Claude.
2. **Never mention phases or batches** (Fasa 2, 2c-iii, IE-i …) anywhere on the
   site: not in descriptions, cards or notes. Phases exist only between Ajmal and
   Claude. (The `batch` column is internal and is fine.)
3. Card and site text is in Bahasa Malaysia. Code, comments, variable names,
   column names and file content in the repo are in English.

## 6. Data model (Supabase, schema `public`)

| Table | Holds |
| --- | --- |
| `nodes` | one row per figure, people, dynasty or group |
| `relations` | links between nodes |
| `refs` | one citation (source + locator) |
| `node_refs` | which refs belong to which node (`pos` = order) |
| `sources` | the works listed in Rujukan |
| `geo` | shared map locations (`pins` JSON), referenced by `nodes.gs` |
| `languages`, `lang_refs`, `lang_contacts`, `lang_traditions` | Evolusi Bahasa |
| `people_regions`, `people_groups`, `peoples`, `people_phases`, `people_links`, `people_refs` | Sungai Bangsa (Jadual Bangsa): world region → group → people lane, its name/language stages, links between peoples, and each people's citations (`people_refs`: one source + locator per row, `pos` = order; the old `peoples.sources` text column was dropped on 20 Dec 2026) |
| `photos`, `owners` | private; agents do not touch them |

`nodes.src` (badge on the card):

| Code | Meaning |
| --- | --- |
| `q` | Named in the Quran |
| `h` | Hadith / sirah / historical record |
| `t` | Narration / nasab books / Bible |
| `l` | Legend / hikayat |
| `p` | Prehistory / archaeology, no name in sources |
| `b` | Nation (not nasab) |

Other node rules: `parent` is the tree parent; `mum = 1` means the parent is the
mother; `side` attaches a node beside another instead of under it; a dashed
(uncertain) link needs `dis` explaining why.

`relations.type`: `parent`, `mother`, `father`, `spouse`, `marry`, `succeed`,
`blink`, `mythparent`, `roworder`.

`lang_contacts.types`: `script`, `loan`, `shift`, `translation`.

**IDs** are lowercase ASCII slugs, unique, never reused (e.g. `harun_rasyid`).
Check the existing table before proposing one.

## 7. Report language

Reports to Ajmal are in **Bahasa Malaysia**, with citations and a list of
exclusions. Internal hand-offs between agents may be in English.
