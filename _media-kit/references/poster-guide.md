# Posters and carousels (PNG)

Engine: `scripts/poster/jslib.py` (SVG strings → PNG with cairosvg). Fonts and logo come from
`assets/`. Run `bash scripts/setup.sh` once per session first.

## Make a new carousel
0. **Photos first.** The photo look below is the standard for every carousel. Pick one cover photo and 2–5
   photos for the slides: `python3 scripts/video/find_photos.py search "..."`, look at the image, then
   `add <key> <met_id> "<credit in BM>"`, and set `people` in `photos.json`.
1. `cp scripts/poster/template_carousel.py work/build_<slug>.py`, point its `sys.path` line at
   `scripts/poster`, and edit SLUG, N, the photo keys and the text. Fix every `WARNING` it prints.
2. `python3 work/build_<slug>.py out/` → `out/carousel-<slug>/<slug>-1..N.png`
3. Look at every PNG (Read tool), fix overlaps, re-run. Write `caption.txt` next to the PNGs.
4. Send all PNGs + caption with SendUserFile.

## Standard carousel look (set by Ajmal, 22 Dec 2026; from JS287)
Applies to **every new carousel**, all series. Full example: `scripts/poster/build_js287_1_januari.py`;
look: `assets/gallery/poster-carousel-js287-template.jpg`.
- **Cover**: one semi-transparent photo that melts into the dark background (`cover_photo`), text low so the
  face or subject stays clear, credit bottom right.
- **Content slides**: a photo card (`photo_card`) wherever a picture helps the story. The picture must belong
  to the story (same person, place, period or object). Slides that are already full stay without one.
- **Every photo is credited on its own slide** (`sources(src, key)`), and its licence is recorded in `photos.json`.
- The credit says only what the museum record says. Do not call an object a portrait of someone unless the record does.
- **Prophets and Companions: never a portrait or figure.** Use a place, manuscript or object with
  `cutout=False`. See `content-rules.md`, Depiction.
- **Final slide names the exact topic** (set by Ajmal, 22 Dec 2026): "Terokai kisah" / "bangsa Sumeria", not a generic
  "bangsa manusia". The caption CTA uses the same wording. Applies to every carousel.
- No suitable licensed photo? Use `cover()` and the drawn decorations (`template_carousel_basic.py`).

## Reproduce / adapt the approved baseline
| Script | Makes |
|---|---|
| `build_intro_carousel.py <out>` | 5-slide introduction |
| `build_feature_carousels.py <base>` | Pokok Induk (6), Peta Induk, Sungai Bangsa, Evolusi Bahasa (5 each) |
| `build_not_only_prophets.py <base>` | "Bukan kisah nabi sahaja" (6) |
| `build_threads_cover.py <out>` / `build_threads_banner.py <out>` | Threads 4:5 cover / 3000×1000 banner |
These reproduce the Duet PNGs pixel-for-pixel; copy a block from them when a new piece needs the same layout.

## jslib API (all return SVG strings)
| Function | Use |
|---|---|
| `setup(out_dir, total, size)` | output folder, slide count, canvas size (default 1080×1350) |
| `page(n, body, deco)` | full slide: background, grid, deco, logo + `n/TOTAL` pill, body |
| `render(slug, n, svg)` / `save_png(svg, path)` | write PNG |
| `cover(slug, eyebrow, l1, l2, sub, deco)` | standard cover slide (renders itself as slide 1) |
| `cta_slide(slug, l1, l2, deco)` | standard final slide (renders itself as slide TOTAL) |
| `headline(y, l1, l2, size=136)` → `(svg, y_bottom, size)` | two-line headline, line 2 lime, auto-fit |
| `para(x, y, text, size, color, maxw)` → `(svg, y_last)` | wrapped paragraph |
| `text(...)`, `rich(x, y, [(s, color, weight)], size)` | single line / mixed styling |
| `pill(x, y, label, size, outline, fill, tcolor)` → `(svg, w, h)` | pills, buttons ("Leret →", site button) |
| `panel(x, y, w, h)` | dark rounded card |
| `num_rows(top, [(title, desc)])` → `(svg, y_bottom)` | numbered steps in one panel |
| `source_pill(x, y, kind)` | quran / hadis / riwayat / legenda / nabi pill in legend colours |
| `arabic(x, y, text, size, anchor="end")` → `(svg, w, h)` | correctly shaped Arabic (Amiri via PIL+raqm) |
| `photo_card(key, x, y, w, h, box)` | rounded photo card; `box` = crop in fractions |
| `photo_ghost(key, x, y, h, op, cutout)` | semi-transparent photo in brand tones |
| `cover_photo(slug, eyebrow, l1, l2, sub, key, name, ...)` | standard photo cover (renders itself as slide 1) |
| `sources(src, key)` | bottom "Sumber" line, plus "Gambar" credit when a photo is used |
| `check_fit(n, y_bottom, key)` | warns when content would touch the source lines |
| `globe`, `network`, `tree_deco`, `river_deco`, `neuron_deco`, `grid` | decorations |

Notes
- Never put Arabic through `text()`: cairosvg cannot join Arabic letters. Use `arabic()`.
  The single sign ﷺ is fine in `text()` (handled automatically).
- Inner-slide headline baseline at y ≈ 400; cover headline is placed by `cover()`.
- Keep body ≥ 34 px and footnotes ≥ 26 px so text stays readable on a phone.
- Use one lime accent per slide (headline line 2 or the CTA button); don't add more lime.
- Decorations sit at low opacity and never under body text.

## Slide patterns that worked (Dec 2026)
- **Feature tour** (6): cover → what is it (+ "5,000+" stat panel) → how one item looks (mock card) →
  legend → how to use (numbered rows) → CTA.
- **Myth-buster** (6): "Salah faham biasa" eyebrow → the real centre → chips of what else is inside →
  how legends are marked → legend panel → CTA.
- **Intro** (5): name → what → 4 feature tiles → sources + legend → CTA.

## Caption format (see `examples/captions/`)
Line 1 = hook (the slide-1 headline as a sentence). 2–3 short paragraphs. Fixed stat line if useful.
CTA "Terokai … di jejaksamawi.my. Pautan di bio." Hashtags last: `#JejakSamawi` + 3–5.
