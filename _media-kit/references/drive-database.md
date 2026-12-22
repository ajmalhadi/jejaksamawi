# Drive database (content files) — standing workflow since 18 Dec 2026

The **Content Tracker** (Google Sheets) is the dashboard. **Google Drive** holds the
files. A tracker cell never holds a long script or caption: it holds a short link.

## Owner and access

- Root folder **"Jejak Samawi Database"** is owned by `jejaksamawi@gmail.com`:
  `1GX2bZEpsy-sra7_iOTloHrWiY7Q_k6Ij`
  (https://drive.google.com/drive/folders/1GX2bZEpsy-sra7_iOTloHrWiY7Q_k6Ij).
- Ajmal's working account `ajmalhadi03@gmail.com` (the one the Claude Google
  connectors use) is an Editor. Rusydan is added as Editor for voice-over.
- On a personal Google account, a file belongs to whoever **creates or uploads** it
  and uses that account's storage. Docs that Claude creates are owned by
  `ajmalhadi03` (small, fine). **Videos must be uploaded from the Drive app signed
  in as `jejaksamawi`**, so they use the jejaksamawi storage.
- The Drive connector cannot rename or move items that it did not create. Ajmal
  does those by hand.

## Folder map: series › content item (since 22 Dec 2026)

One folder per content item, inside its series folder. Everything needed to post an
item is in that one folder: script, caption, Threads text, and the images or final video.
There are no folders by format any more.

```
Jejak Samawi Database
├ Jejak Samawi Content Tracker
├ Perkenalan
│  └ JS014 - Matlamat Jejak Samawi
│      JS014 Skrip - …  ·  JS014 Kapsyen - …  ·  JS014 Threads - …  ·  JS014_video.mp4
└ Kisah Bangsa
   └ JS183 - Bangsa Sumeria
       JS183_poster_1.png …  ·  JS183 Kapsyen - …  ·  JS183 Threads - …
```

| Series folder | ID (use as `parentId` for a new item folder) |
| --- | --- |
| Perkenalan | `15OTjvHj63ZEOjqrrxVmp7FmYBaYe-ZR7` |
| Generasi Nabi | `12pDqt1O0Cy9gts27YeOSi_awKIF-ZbE9` |
| Siri Ramadan | `1XJhqEXcNnfF8FcCWes0PpWFMzSfMG1mC` |
| Sejarah Yahudi | `19utCa596bjTDE8l8_gcOvCehN1GtEYUK` |
| Sejarah Kristian | `1zmfzSnqpDnfTbiTMgPuba5glMYdVI12I` |
| Sejarah Islam | `1mflRDPeXpi5WCFQzOuf5nMlPXmVEx6lS` |
| Edisi Khas | `1dQRsrpQ9UC-tMUiQmRIBPsf__4GdffqP` |
| Kisah Bangsa (carousel) | `1w3uuWjYMkJ_eu6LZM4VjzBQDRkR4r4t-` |
| Kisah Bahasa (carousel) | `1ZQQpl3H_ElUMKNTgGoE8MT3mwFjwrfdO` |
| Hari Istimewa (carousel) | `11Ib0c9hnZPJ3sqJ7yOx5gSdUCAk2ceY4` |

**Item folder:** `JS0XX - <short title>`, made only when the first file of that item is
ready (no empty folders). Before creating one, search the series folder for the Content
ID (`parentId = '<series ID>' and title contains 'JS0XX'`) and reuse it if it exists.
Some early folders are named with the ID only (e.g. `JS001`); they are the right ones.

Only **final** videos go into Drive. Draft and voice-over versions never do (see
"Video hand-off" below). A **new series** gets one folder under the root, with the same
spelling as the tracker's *Series* column, and a new row in this table.

## File names

- Script: `JS0XX Skrip - <Working Title>` (Google Doc; one per script, Rusydan edits it in place)
- Caption: `JS0XX Kapsyen - <Working Title>` (Google Doc)
- Threads text: `JS0XX Threads - <Working Title>` (Google Doc)
- Poster/carousel: `JS0XX_poster_<n>.png`
- Video (final only): `JS0XX_video.mp4`

In titles, write `1/2` as `bhg 1-2` and drop `:`, `'` and other punctuation.

## Tracker columns (Content Planner)

| Column | Holds |
| --- | --- |
| Script (Doc) | `=HYPERLINK("https://docs.google.com/document/d/<id>/edit","📄 Skrip")` — the one script Doc; there is no separate final column |
| Caption (Claude) | `=HYPERLINK("…/document/d/<id>/edit","💬 Kapsyen")` |
| Poster | link to the PNG (or to the carousel's set) — label `🖼 Poster` |
| Video | link to the final MP4 — label `▶ Tonton` |
| Threads (Doc) | `=HYPERLINK("…/document/d/<id>/edit","🧵 Threads")` |
| Asset / File | legacy note of local file names; drop once every link is in |

Read the header row (row 4) before writing: columns may move. Never insert a column
before *Publish Date* (W): `tools/content-tracker/Performance.gs` reads A–W by position.

## Claude's steps for each piece

1. Write the script / caption text to a local UTF-8 file in the working folder.
2. Create the Doc with the Drive connector: `create_file` with `title`,
   `contentMimeType: text/plain`, `parentId` = the item's folder (`JS0XX - …`, see above), and
   `base64Content` = the file reference `sha256:<hash>:<absolute path>` (it is
   converted to a Google Doc; the text does not pass through the conversation).
3. Write the `HYPERLINK` formula into the row with the Sheets connector
   (`update_formulas`), not plain text.
4. A changed script goes into the **same Doc** (Docs connector), so its version
   history keeps the old text. Do not make a second Doc for a new version. Once
   Rusydan has edited it (Status Voiceover or later), Claude only reads it unless
   asked; before building a video, re-read it and build from what it says now.
5. Videos: Claude delivers the file to Rusydan (SendUserFile); he passes it to Ajmal, who uploads it from
   the jejaksamawi account to the item's folder; Claude then adds the link to the tracker.
6. Carousels and posters: Claude shows the PNGs and caption in the chat. **Only after
   Ajmal says "proceed"**, Claude creates the item's folder (e.g. `JS287 - Tahun Baru`)
   in its series folder, uploads each PNG into it with `create_file`
   (`contentMimeType: image/png`, **`disableConversionToGoogleType: true`**, otherwise Drive turns
   the PNG into an empty Google Doc; `base64Content` = the file reference), saves the caption and Threads Docs
   in the same folder and links them. The *Poster* cell links to that folder. There is
   no script Doc. These PNGs are owned by `ajmalhadi03` (small, fine). If an upload
   fails, send the files and ask Ajmal to upload them.

## Video hand-off (drafts stay out of Drive)

Rusydan runs video production with his own agent (`_rulebook/11-video-rusydan.md`); "Claude"
here means that agent.

1. Claude renders the draft video and sends it **in Rusydan's chat** for review.
   Nothing goes to Drive yet.
2. Rusydan records the voice-over from the script Doc and attaches it in the
   session for sync and subtitles.
3. Claude delivers the finished video in the chat. Rusydan passes it to
   Ajmal, who uploads **only this final video** to the item's folder from the jejaksamawi account, and Brain
   adds the link to the tracker's *Video* column.
