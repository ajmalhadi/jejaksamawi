# Story-video template (Generasi Nabi and other story videos)

Approved by Ajmal on 17 Dec 2026 with JS014 "Matlamat Jejak Samawi" ("aku suka style mcm ni").
Use this for **every Generasi Nabi episode** and any other story or educational video.
Worked example: `scripts/video/scenes_js014.py` + the `js014-matlamat` entry in `scripts.py`.
Stills: `assets/gallery/video-js014-matlamat.jpg`.

## What makes this style
- **Grounded, not cosmic.** Real 19th-century photographs of the actual places (Nile, Giza, Sinai…)
  and real early Qur'an manuscripts, as photo cards with a slow zoom. Drawn scenes (globe, era bar,
  tree, abstract well / hills) fill the moments that no photo can show.
- **Evidence on screen.** Every claim gets a source chip coloured by the website legend
  (`quran` lime, `hadis`/`sirah` green, `riwayat`/`bible` violet, `legenda` amber). Key verses
  appear as an **ayah card**: shaped Arabic fragment + BM translation + chip + "Terjemahan: Tafsir
  Pimpinan ar-Rahman".
- **Human emotion through type.** Kinetic headline for the hook, turning points and closer
  (`big_words`, last line lime); 2x2 emotion tiles (`word_grid`); short lime words that land one by one.
- **No subtitles in the draft** (`"subs": False`). After the voice-over, Claude adds them (`"subs": True`, `"stage_dy": 0` to make room for the subtitle box),
  matching what was actually said; check on stills that they cover nothing. Stage moved down
  90 px (`"stage_dy": 90`). Keep y > 1600 empty for TikTok/Reels UI.
- **No faces or figures** of prophets or of people in prophet scenes. Pick photos without people
  (registry field `people: false`). Prophets appear only as lime name nodes ("Yusuf a.s.").

## Episode shape (Generasi Nabi)
3–5 min per part (about 400–650 words, 25–40 lines). Told as a story with ups and downs and one
climax, not a fact list. Interleave the era: which peoples, languages, kingdoms and places were
around the prophet, and links to other civilisations, so the prophet reads as part of human history.
Show the human side and the lesson.

| Babak | Purpose | Scene blocks |
|---|---|---|
| 1 Hook | a strange fact or a moment of tension, at most 12 words (`hook-guide.md`) | `big_words` (or a photo card + one line) |
| 2 Zaman & tempat | where and when; who else was there | `place_card`, `mini_globe_card`, `era_bar` |
| 3 Bangsa & bahasa | peoples and languages of the time | chips / `lanes()` / `forest()` tiles |
| 4 Kisah naik | the story builds | photo cards, `quote_card`, drawn scenes |
| 5 KLIMAKS | the turning point; slow, with (jeda) | `big_words`, `ayah_card` |
| 6 Sisi manusia & pengajaran | emotion and lesson | `word_grid`, `ayah_card` |
| 7 Sambungan | link to the next prophet / part | `era_bar`, tree path |
| CTA | "Terokai … di jejaksamawi.my. Pautan di bio." | `cta` |

Title card: `("Generasi Nabi", "Zaman N: <tajuk>")`, pill `"Generasi Nabi"`, art = a faint manuscript
photo (see `art_js014`).

## Script format (Doc in Drive, linked in tracker: Script)
```
SKRIP DRAF (Claude, <tarikh>) · anggaran X min Y s. Nada …; jeda ~1 s antara baris.

[Babak 1 · …]
1. [0:00] …
2. [0:04] … (jeda)
…
[Rujukan untuk paparan skrin]
Baris 4: QS …; Baris 15: Sahih al-Bukhari …
```
`(jeda)` = about 2 s of silence; `est_dur()` adds 1.2 s for it and it is stripped from any subtitle.
In `scripts.py` one line = one scene: `("scene_fn", "spoken text (jeda)")`.

## Sources and checking (before the draft goes to Rusydan)
- Arabic text: `curl https://api.alquran.cloud/v1/ayah/<s>:<a>/quran-simple`; BM translation:
  `…/ms.basmeih` (Tafsir Pimpinan ar-Rahman). Quote only a short fragment on screen; ellipses mark cuts.
- Hadis: check the number and wording on sunnah.com; say "hadis sahih" only for Bukhari/Muslim or a
  graded-sahih narration. Names not in the hadis (e.g. Hajar in Bukhari 3364) are not put in its mouth.
- Riwayat, Isra'iliyyat and Bible details go on violet chips and are labelled as such.
- Mark Ustaz Review = Y for every prophet episode.

## Photos
1. `python3 scripts/video/find_photos.py search "Frith Jerusalem" "Nile" "Qur'an folio"`
2. Read the candidate images; reject any with people in a prophet scene, or that would mislead
   about where a story happened (e.g. a random well is "sebuah perigi lama", never "perigi Yusuf").
3. `python3 scripts/video/find_photos.py add <key> <met_id> "<BM credit>"` → `assets/photos/photos.json`.
4. `photo_card(c, "<key>", …)` prints the credit automatically. Only The Met Open Access (CC0) is
   wired in; anything else needs its licence checked and recorded in `photos.json` first.

## Render
```
export JS_VIDEO_OUT=<work dir>
python3 render.py <key> --preview mid     # one still per scene; Read them
python3 render.py <key> && python3 mix.py <key>              # draft (music only)
python3 voice_timing.py voice.m4a <key> timing.json && python3 render.py <key> --timing timing.json && python3 mix.py <key> voice.m4a
```
A 2.5-min video renders in about 2.5 min here. Send: draft MP4, numbered VO script with the draft's
timestamps (from `build/<key>/timeline.json`), caption. Update the tracker row (Script and Caption
as Doc links per `drive-database.md`, Main Sources, Visual = Y, Claude Review with photo credits).
