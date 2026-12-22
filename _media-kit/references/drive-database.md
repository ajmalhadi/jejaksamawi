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

| Series | 01 Skrip | 02 Kapsyen | 03 Poster | 04 Video |
| --- | --- | --- | --- | --- |
| *(stage folder)* | `1TfyN2VxOi-O_gCFv8XY0dj6xr0YqYvYw` | `1bFoN02B86qbT9Ai6IeQVChFNmAsK37sJ` | `1NVZExrTNGSbqPuJbbKgNCDF1bVauIhy9` | `1J8DRLlZB2Lm9kMhBxERx-XlzvpV659Q1` |
| Perkenalan | `1AD5Hwl81H10wbe2tkqhWlnKL730iiaxd` | `1LUtisgERIVgvKe3Y8N_VPV4A63AQaHdk` | `15OTjvHj63ZEOjqrrxVmp7FmYBaYe-ZR7` | `1oKApH8VPqlZvZAbbGSZaz3fBNwKm7c4A` |
| Generasi Nabi | `19nH6k58ux1-w69PJZg4DaxO9AiyhkPJg` | `16g5ZL6R0Ay3w-VbKcI88NciWJRn7bEeX` | `12pDqt1O0Cy9gts27YeOSi_awKIF-ZbE9` | `14dTmstgtUJBnFPQYS6Ti3eY7IHLH-T6I` |
| Siri Ramadan | `1XtY4Cz5RJ50zWhiTkdfA3GOb9-rMpAM8` | `1vIV0euWA0RXHy5tNz6i4O03Rmo8Y0wPj` | `1XJhqEXcNnfF8FcCWes0PpWFMzSfMG1mC` | `1mEMadL1oZkuxT95CbrFHHxJIAi-s5IJI` |
| Sejarah Yahudi | `1b6wgV7WXbfwpH5S35nU4K60LlZMtWNLR` | `1RCmAM91MEq2SWfsNvAN2oQQs1EO9HGYy` | `19utCa596bjTDE8l8_gcOvCehN1GtEYUK` | `1AdM4_Xp3dzvf-nQ2GLmcsuKEP74po9zi` |
| Sejarah Kristian | `1ch9K8PEjIKjznEJPu0CPN2dhwBbc8HKX` | `1GOg9OXeYrSqJZVfzPsMm-BvxV_RmXeQs` | `1zmfzSnqpDnfTbiTMgPuba5glMYdVI12I` | `1vluFzWb5GBK8twwVpC9zOHserkhLItbV` |
| Sejarah Islam | `1o7b7H9AF8yHXtM-MXoRcGh2-5Bw267MY` | `1FKedv5yNHTAJg-wcaXJhmiv-uq_K1emM` | `1mflRDPeXpi5WCFQzOuf5nMlPXmVEx6lS` | `1-4aeAmU8L12ChCs4penJGqEAfqNxo8YU` |
| Edisi Khas | `10n4xu2gfBp3uAPWliBfyhNGwPmRpBgvE` | `1mISE4KSGWizBb7MzLFsmIUBtTepLHWkU` | `1dQRsrpQ9UC-tMUiQmRIBPsf__4GdffqP` | `1i_mmanAFyMzB0oZjhD3-btm5_bjTSWSP` |
| Kisah Bangsa (carousel) | – | `1NMUut36zsU1ik8OGvNTvKKdMrH3Nh7Ns` | `1w3uuWjYMkJ_eu6LZM4VjzBQDRkR4r4t-` | – |
| Kisah Bahasa (carousel) | – | `1_2HavQAZaGvqZbd4punEcOEjuEZyjEKA` | `1ZQQpl3H_ElUMKNTgGoE8MT3mwFjwrfdO` | – |
| Hari Istimewa (carousel) | – | `1ii9RBWW9dc0OhVBH2Hi4VLG-GgEVV_LP` | `11Ib0c9hnZPJ3sqJ7yOx5gSdUCAk2ceY4` | – |

Only **final** videos go into Drive. Draft and voice-over versions never do (see
"Video hand-off" below). A **new series** gets a
folder with the series name (same spelling as the tracker's *Series* column) and a
new row in this table. Video series get one in all four stage folders; carousel-only
series only in `02 Kapsyen` and `03 Poster`.

## File names

- Script: `JS0XX Skrip - <Working Title>` (Google Doc; one per script, Rusydan edits it in place)
- Caption: `JS0XX Kapsyen - <Working Title>` (Google Doc)
- Threads text: `JS0XX Threads - <Working Title>` (Google Doc, in the same `02 Kapsyen` series folder as the caption)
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
   `contentMimeType: text/plain`, `parentId` = the series folder above, and
   `base64Content` = the file reference `sha256:<hash>:<absolute path>` (it is
   converted to a Google Doc; the text does not pass through the conversation).
3. Write the `HYPERLINK` formula into the row with the Sheets connector
   (`update_formulas`), not plain text.
4. A changed script goes into the **same Doc** (Docs connector), so its version
   history keeps the old text. Do not make a second Doc for a new version. Once
   Rusydan has edited it (Status Voiceover or later), Claude only reads it unless
   asked; before building a video, re-read it and build from what it says now.
5. Videos: Claude delivers the file to Ajmal (SendUserFile); Ajmal uploads it from
   the jejaksamawi account to the right folder; Claude then adds the link to the tracker.
6. Carousels and posters: Claude shows the PNGs and caption in the chat. **Only after
   Ajmal says "proceed"**, Claude creates a folder named with the Content ID (e.g. `JS287`)
   in the series folder of `03 Poster`, uploads each PNG into it with `create_file`
   (`contentMimeType: image/png`, **`disableConversionToGoogleType: true`**, otherwise Drive turns
   the PNG into an empty Google Doc; `base64Content` = the file reference), saves the caption Doc
   and links both. The *Poster* cell links to that folder. There is
   no script Doc. These PNGs are owned by `ajmalhadi03` (small, fine). If an upload
   fails, send the files and ask Ajmal to upload them.

## Video hand-off (drafts stay out of Drive)

1. Claude renders the draft video and sends it **in the chat** (SendUserFile)
   for Ajmal to review. Nothing goes to Drive yet.
2. Ajmal approves, saves it on his phone and passes it to Rusydan (Telegram).
3. Rusydan records the voice-over from the script Doc and sends the voiced
   video back; Ajmal attaches it in a Claude session for sync and subtitles.
4. Claude delivers the finished video in the chat. Ajmal uploads **only this
   final video** to `04 Video/<series>` from the jejaksamawi account, and Claude
   adds the link to the tracker's *Video* column.
