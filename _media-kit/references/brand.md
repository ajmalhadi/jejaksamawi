# Brand: "Lime Malam" (exact tokens from the website code)

## Colour tokens
| Token | Hex | Use |
|---|---|---|
| BG | `#141A22` | page background |
| HERO | `#1C2430` | grid lines, hero areas |
| SURF | `#1E2633` | panels / cards |
| SURF2 | `#273142` | boxes inside panels, tree nodes |
| LINE | `#2E3949` | borders, globe lines |
| TXT | `#F1F3EE` | headline line 1, main text |
| TXT2 | `#C9D1DC` | body text |
| MUTED | `#9BA7B6` | footnotes, references |
| LIME | `#DCEB94` | accent: headline line 2, CTA buttons, one keyword per slide |
| ONLIME | `#17200C` | text on lime |

Extra palette used sparingly for data illustrations (lanes, families):
`#A5DDAF` green · `#C9B8F5` violet · `#F1BC62` amber · `#F5A9CB` pink · `#F38C75` orange ·
`#9CC8FF` blue · `#6FD3C1` teal.

## Source legend (same as the website; use it consistently)
| Source | Colour | Line |
|---|---|---|
| Disebut dalam al-Quran | lime `#DCEB94` | solid |
| Hadis, sirah, rekod sejarah | green `#A5DDAF` | solid |
| Riwayat, kitab nasab, Bible | violet `#C9B8F5` | dashed |
| Legenda, hikayat | amber `#F1BC62` | dotted |
| Sambungan tidak pasti | muted | dashed |
| Nabi | solid lime box | — |

## Type
- **Plus Jakarta Sans** for everything (bold headlines, regular body).
- **Lora** (italic) only as a scholarly accent (quotes, a source line).
- **Amiri** for Arabic (always drawn with `jslib.arabic()` so it is shaped correctly).
- Fonts are bundled in `assets/fonts/` (SIL OFL).

## Layout: posters (1080×1350, 4:5)
- Margin `M = 96`. Text width `TW = 888`.
- Background: BG + thin HERO grid (90 px step).
- **Chrome on every slide**: logo (official JS icon, `assets/logo/icon-512.png`, 92 px) top-left at
  (96, 90); counter pill `n/TOTAL` top-right.
- Headline: two lines, line 1 TXT, line 2 LIME, bold. Body cover 190 px; inner slides about 124–136 px;
  baseline of line 1 at y ≈ 400 on inner slides (keeps clear of the logo). Auto-shrinks to fit.
- **New carousels use the photo look** (22 Dec 2026): semi-transparent photo cover and photo cards; see
  `poster-guide.md`, "Standard carousel look". The cover line below is the older, photo-free version.
- Cover: eyebrow pill (outline lime) → big headline → one-sentence sub (42 px TXT2) → lime "Leret →" button bottom-left.
- Final slide (`cta_slide`): headline + lime "jejaksamawi.my" button + "Pautan di bio" +
  "Ikuti @jejaksamawi di Instagram & TikTok." + muted footer line.
- Decoration (low opacity, never behind body text): globe outline, node-and-line network,
  mini genealogy tree, flowing lanes, neuron branches.
- Panels: SURF fill, LINE border 2 px, radius 28.

## Layout: video (1080×1920, 9:16, 30 fps)
- Header: logo + "Jejak Samawi" (top-left) + feature pill top-right + lime progress bar under it.
- Animated grid background with soft lime/purple glows.
- Subtitles burnt in: dark rounded box (`#0E131A` 88%), 42 px bold, centred, bottom edge y ≈ 1520
  (stays above TikTok/Reels UI).
- Title card first (no header), CTA card last (logo, "Terokai sendiri", lime site button, "Pautan di bio").
- Motion: ease-out cubic entrances (0.35–0.45 s), 26 px rise, 3D-ish buttons with press animation and a pointer.

## Other sizes
- Threads cover 4:5 1080×1350 (`build_threads_cover.py`); Threads profile banner 3000×1000 (`build_threads_banner.py`).
- IG story 1080×1920: use the poster engine with `J.setup(size=(1080, 1920))`; keep key text between y 250–1600.
