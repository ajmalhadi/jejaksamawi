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

## Folder map (IDs are stable; use them as `parentId`)

| Folder | Perkenalan | Generasi Nabi | Siri Ramadan |
| --- | --- | --- | --- |
| 01 Skrip `1TfyN2VxOi-O_gCFv8XY0dj6xr0YqYvYw` | `1AD5Hwl81H10wbe2tkqhWlnKL730iiaxd` | `19nH6k58ux1-w69PJZg4DaxO9AiyhkPJg` | `1XtY4Cz5RJ50zWhiTkdfA3GOb9-rMpAM8` |
| 02 Kapsyen `1bFoN02B86qbT9Ai6IeQVChFNmAsK37sJ` | `1LUtisgERIVgvKe3Y8N_VPV4A63AQaHdk` | `16g5ZL6R0Ay3w-VbKcI88NciWJRn7bEeX` | `1vIV0euWA0RXHy5tNz6i4O03Rmo8Y0wPj` |
| 03 Poster `1NVZExrTNGSbqPuJbbKgNCDF1bVauIhy9` | `15OTjvHj63ZEOjqrrxVmp7FmYBaYe-ZR7` | `12pDqt1O0Cy9gts27YeOSi_awKIF-ZbE9` | `1XJhqEXcNnfF8FcCWes0PpWFMzSfMG1mC` |
| 04 Video (final videos only) `1J8DRLlZB2Lm9kMhBxERx-XlzvpV659Q1` | `1oKApH8VPqlZvZAbbGSZaz3fBNwKm7c4A` | `14dTmstgtUJBnFPQYS6Ti3eY7IHLH-T6I` | `1mEMadL1oZkuxT95CbrFHHxJIAi-s5IJI` |

Only **final** videos go into Drive. Draft and voice-over versions never do (see
"Video hand-off" below). A **new series** gets a
folder with the series name inside every one of these four parents (same spelling
as the tracker's *Series* column), and a new row in this table.

## File names

- Script: `JS0XX Skrip - <Working Title>` (Google Doc; one per script, Rusydan edits it in place)
- Caption: `JS0XX Kapsyen - <Working Title>` (Google Doc)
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
| Asset / File | legacy note of local file names; drop once every link is in |

Read the header row (row 4) before writing: columns may move.

## Claude's steps for each piece

1. Write the script / caption text to a local UTF-8 file in the working folder.
2. Create the Doc with the Drive connector: `create_file` with `title`,
   `contentMimeType: text/plain`, `parentId` = the series folder above, and
   `base64Content` = the file reference `sha256:<hash>:<absolute path>` (it is
   converted to a Google Doc; the text does not pass through the conversation).
3. Write the `HYPERLINK` formula into the row with the Sheets connector
   (`update_formulas`), not plain text.
4. A changed script goes into the **same Doc** (Docs connector), so its version
   history keeps the old text. Do not make a second Doc for a new version. Once
   Rusydan has edited it (Status Voiceover or later), Claude only reads it unless
   asked; before building a video, re-read it and build from what it says now.
5. Videos and posters: Claude delivers the file to Ajmal (SendUserFile); Ajmal
   uploads it from the jejaksamawi account to the right folder; Claude then adds
   the link to the tracker.

## Video hand-off (drafts stay out of Drive)

1. Claude renders the draft video and sends it **in the chat** (SendUserFile)
   for Ajmal to review. Nothing goes to Drive yet.
2. Ajmal approves, saves it on his phone and passes it to Rusydan (Telegram).
3. Rusydan records the voice-over from the script Doc and sends the voiced
   video back; Ajmal attaches it in a Claude session for subtitles/sync.
4. Claude delivers the finished video in the chat. Ajmal uploads **only this
   final video** to `04 Video/<series>` from the jejaksamawi account, and Claude
   adds the link to the tracker's *Video* column.
