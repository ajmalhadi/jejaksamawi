# Idea bank: formats, hooks, design upgrades

The Dec 2026 pieces were about the **website** (feature tours). From here most content is
**educational**: the site is the source and the CTA, not the subject. Every idea below still needs a
research pack and a source check before it is produced. Offer 2–3 options; Ajmal picks.

## Series (formats that fit Jejak Samawi)
| Series | Concept | Best format | Builds on |
|---|---|---|---|
| **Generasi Nabi** | one era: the prophet(s), the lineage link, and what the world looked like then | video 60–80 s (+ carousel) | `tree`, `globe`, `ex_era` |
| **Pada Masa Yang Sama** | one prophet's era vs. other civilisations at the same time | video, split map | `globe` with several pins |
| **Siapa Dia?** | one figure: Arabic name, nasab, place, one source, one surprising fact | 30–45 s video or 4-slide carousel | card + `ex_ayah` |
| **Jejak Laluan** | a journey drawn on the map (hijrah Ibrahim a.s., Musa a.s. to Madyan, hijrah Nabi ﷺ) | video | `globe` + animated `curve` path |
| **Serumpun** | one word in Arabic / Hebrew / Aramaic side by side | 15–25 s video, very shareable | word cards |
| **Tiga Kitab, Satu Kisah** | how al-Quran, Taurat (versi Yahudi) and Bible tell one story; al-Quran as muhaimin | carousel | source pills, legend colours |
| **Salah Faham Biasa** | myth-buster ("Bukan kisah nabi sahaja" was the first) | carousel + video | myth-buster pattern |
| **Di Sinilah…** | one place from the database (`geo` table) and who lived or died there | 20–30 s video, daily-able | `ex_place` |
| **Sungai Bangsa / Evolusi Bahasa shorts** | one people or one language family's story in 30 s, no lists of current data | video | `lanes`, `forest` |
| **Siri Ramadan** (8 Feb – 9 Mar 2027, expected) | fasting in the samawi traditions; women in the Quran and sirah; the last ten nights and the revealed books | daily, finish before Ramadan | `ex_ayah`, `ex_era` |

## Hooks that fit the brand (first 2 seconds)
- A question the viewer can't answer yet: "Siapa nenek moyang bangsa Arab?"
- A contrast: "Satu nama, tiga kitab."
- A place: "Di bumi inilah…" + map zoom.
- A number from the source (never the site's current counts): "40 malam…" (QS al-A'raf 7:142).
- "Ramai sangka…" (myth-buster opening).
Keep it on screen as text too; many people watch muted.

## Design upgrades to try (keep the brand, raise the craft)
- **Kinetic type cover**: headline words drop in one by one (`ex_hook`), lime on the key word.
- **Source-first frames**: show the ayah card before the explanation, so it reads as evidence.
- **Map moments**: every place mentioned gets a globe turn + pin; tint the modern country.
- **Lineage path glow**: run a lime pulse along the tree path from figure A to figure B.
- **Consistent series badge**: eyebrow pill with series name + episode no. ("Generasi Nabi · 3").
- **Carousel continuity**: a line or path that flows across slide edges so swiping feels connected.
- **Cover = thumbnail**: make slide 1 / video frame 1 readable at 30% size (big words, one visual).
- **End-card variety**: rotate CTA lines ("Terokai salasilah penuh…", "Cari tokoh ini di…").
- **Before/after for khilaf**: two columns, each with its source pill, no verdict.
- **Arabic calligraphy moment**: one big Amiri word (name or key term) as the hero of a slide.
- Optional later: real artefact photos from openly licensed museum collections (check the licence;
  never people/prophet imagery).

## Data-driven ideas (Supabase `gukykienfnnuimflrzha`, read-only for content)
- `geo` + `nodes`: places with the most figures; "who lived here" lists for Di Sinilah.
- `relations`: longest sourced nasab chains; surprising cousin links between dynasties.
- `peoples` / `people_links`: a people's split/merge story for one short.
- `languages` / `lang_contacts`: words that crossed families (e.g. into Malay) for Serumpun.
Always re-check the cited source of any row before using it; don't quote live counts.

## Captions
Hook line → 2–3 short paragraphs (what, source, why it matters) → CTA → hashtags.
Add the main reference in the caption when the post makes a sourced claim.
