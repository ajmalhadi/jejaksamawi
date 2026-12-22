"""STANDARD TEMPLATE for every new carousel (set by Ajmal, 22 Dec 2026; look taken from JS287).

python3 template_carousel.py <out_dir>  ->  <out_dir>/carousel-<SLUG>/<SLUG>-1.png ... -N.png

The look: a semi-transparent portrait or place melted into the cover, and photo cards on the
slides where a picture helps the story. Copy this file, edit SLUG, N, photos and text, and keep,
drop, repeat or reorder the slide patterns to fit the story:
  1 cover_photo      photo behind the title
  2 wide photo       place or manuscript + two short paragraphs + before/after bar
  3 photo + number   object + one big number
  4 panel + photo    data panel, then a small photo beside the text
  5 numbered rows    no photo (a full slide does not need one)
  6 ayah card        Arabic + translation + source, with a photo beside the closing thought
  7 cta_slide        always last

Photos: python3 ../video/find_photos.py search "..." / add <key> <met_id> "<credit in BM>"
Never use a portrait or figure of a prophet or a Companion: use a place, manuscript or object with
cutout=False (see references/content-rules.md, Depiction).

ALL [BRACKETED] TEXT AND THE PHOTOS BELOW ARE PLACEHOLDERS. Watch the output for WARNING lines.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
SLUG, N = "templat", 7
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI = J.TXT, J.TXT2, J.MUTED, J.LIME
PW = TW - 16   # paragraph width: rendered text runs slightly wider than measured

# 1 cover -----------------------------------------------------------------
# Portrait bust on a plain backdrop: cutout=True. Place / manuscript: cutout=False, op about 0.6.
J.cover_photo(SLUG, "[Siri: Tajuk]", "[Soalan]", "[pendek?]",
              "[Satu ayat yang membuat pembaca mahu meleret. Paling panjang dua baris.]",
              "caesar_bust", "[Nama tokoh atau tempat]")

# 2 wide photo --------------------------------------------------------------
KEY = "rome_forum"
h, yb, _ = J.headline(340, "[Latar zaman]", "[dan tempat]", size=108)
top = yb + 50
ph = J.photo_card(KEY, M, top, TW, 290, (0.02, 0, 0.93, 1))
p, yp = J.para(M, top + 352, "[Bila dan di mana kisah ini berlaku. Dua baris sudah memadai untuk slaid ini.]", 34, T2, PW)
p2, yp = J.para(M, yp + 62, "[Apa yang berubah, dan menurut sumber mana. Dua baris lagi di sini.]", 34, T2, PW)
top = yp + 30
b = J.panel(M, top, TW, 96)
b += J.text(M + 48, top + 66, "[Dahulu]", 44, T, "bold") + J.text(M + 290, top + 66, "→", 44, MU, "bold")
b += J.text(M + 370, top + 66, "[Kini]", 44, LI, "bold") + J.text(M + TW - 48, top + 63, "[tahun]", 32, T2, "normal", "end")
J.check_fit(2, top + 96, KEY)
J.render(SLUG, 2, J.page(2, h + ph + p + p2 + b + J.sources("[Pengarang, Tajuk, lokator]", KEY)))

# 3 photo + number ------------------------------------------------------------
KEY = "caesar_aureus"
h, yb, _ = J.headline(350, "[Satu fakta]", "[mengejutkan]", size=112)
p, yp = J.para(M, yb + 84, "[Penerangan ringkas, dua hingga tiga baris, sebelum nombor besar dipaparkan.]", 36, T2, PW)
top, s = yp + 46, 320
ph = J.photo_card(KEY, M, top, s, s, (0.22, 0.25, 0.75, 0.82))
b = J.panel(M + s + 24, top, TW - s - 24, s)
b += J.text(M + s + 68, top + 150, "[Nombor]", 96, LI, "bold")
b += J.text(M + s + 68, top + 216, "[maksud nombor itu,", 32, T2) + J.text(M + s + 68, top + 260, "dalam dua baris]", 32, T2)
p2, yp = J.para(M, top + s + 66, "[Kesannya kepada kisah. Dua baris.]", 36, T2, PW)
J.check_fit(3, yp, KEY)
J.render(SLUG, 3, J.page(3, h + p + ph + b + p2 + J.sources("[Pengarang, Tajuk, lokator]", KEY)))

# 4 data panel + small photo ----------------------------------------------------
KEY = "gregory13_medal"
h, yb, _ = J.headline(340, "[Klimaks]", "[kisah ini]", size=108)
top = yb + 46
b = J.panel(M, top, TW, 430)
b += J.text(M + 40, top + 62, "[Garis masa, jadual atau kalendar di sini]", 34, T, "bold")
y, x1, x2 = top + 240, M + 150, M + TW - 150
b += f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{MU}" stroke-width="3" stroke-dasharray="10 8"/>'
for x, a, z, c in ((x1, "[Mula]", "[tahun]", T), (x2, "[Akhir]", "[tahun]", LI)):
    b += f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>'
    b += J.text(x, y - 40, a, 44, c, "bold", "middle") + J.text(x, y + 66, z, 32, T2, "normal", "middle")
top += 454
ph = J.photo_card(KEY, M, top, 250, 250, (0.06, 0, 0.95, 0.80))
p, yp = J.para(M + 286, top + 52, "[Apa yang berlaku, siapa yang terlibat dan bila. Paling panjang empat baris di sebelah gambar.]", 34, T2, TW - 296)
J.check_fit(4, max(yp, top + 250) - 16, KEY)
J.render(SLUG, 4, J.page(4, h + b + ph + p + J.sources("[Pengarang, Tajuk, lokator]", KEY)))

# 5 numbered rows ---------------------------------------------------------------
h, yb, _ = J.headline(370, "[Pandangan]", "[berbeza]", size=110)
p, yp = J.para(M, yb + 76, "[Jika sumber berbeza pendapat, nyatakan di sini tanpa memihak.]", 36, T2, PW)
r, yr = J.num_rows(yp + 42, [("[Perkara pertama]", "[Satu baris penerangan.]"),
                             ("[Perkara kedua]", "[Satu baris penerangan.]"),
                             ("[Perkara ketiga]", "[Satu baris penerangan.]")], size=34, sub_size=28)
J.check_fit(5, yr)
J.render(SLUG, 5, J.page(5, h + p + r + J.sources("[Sumber 1]; [Sumber 2]")))

# 6 ayah card + photo --------------------------------------------------------------
KEY = "astrolabe_zaman"
h, yb, _ = J.headline(350, "[Kaitan dengan]", "[hari ini]", size=112)
top = yb + 56
# Audited fragment from JS287, kept so the Arabic layout can be checked. Replace it.
ar, _, ah = J.arabic(W - M - 44, top + 44, "لِتَعْلَمُوا عَدَدَ السِّنِينَ وَالْحِسَابَ", 76, T, maxw=TW - 88)
tr, yt = J.para(M + 44, top + 44 + ah + 66, "“...supaya kamu dapat mengetahui bilangan tahun dan kiraan masa...”", 36, T2, TW - 88)
sp, sw, _ = J.source_pill(M + 44, yt + 36, "quran")
ref = J.text(M + 44 + sw + 24, yt + 70, "QS Yunus 10:5", 30, MU)
card = J.panel(M, top, TW, yt + 122 - top)
top = yt + 146
ph = J.photo_card(KEY, M, top, 290, 1200 - top, (0.14, 0.12, 0.88, 0.96))
p, yp = J.para(M + 330, top + 62, "[Penutup: apa yang pembaca patut bawa pulang.]", 38, T2, TW - 340)
J.check_fit(6, yp, KEY)
J.render(SLUG, 6, J.page(6, h + card + ar + tr + sp + ref + ph + p + J.sources("al-Quran; terjemahan Abdullah Basmeih", KEY)))

# 7 CTA -------------------------------------------------------------------
# Name the exact topic of this carousel, e.g. "Terokai kisah" / "bangsa Sumeria"; never a generic line.
J.cta_slide(SLUG, "Terokai kisah", "[bangsa / bahasa / topik ini]", J.globe(900, 1250, 380, 0.45))
print("done ->", os.path.join(OUT, f"carousel-{SLUG}"))
