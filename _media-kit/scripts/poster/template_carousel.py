"""TEMPLATE for a new educational carousel (copy, rename, replace CONTENT).

python3 template_carousel.py <out_dir>
Output: <out_dir>/carousel-<SLUG>/<SLUG>-1.png ... -N.png

Slide pattern (proven in the Dec 2026 carousels):
 1 cover   : eyebrow pill + 2-line headline (line 2 lime) + one-sentence sub + "Leret →"
 2 context : headline + short paragraph + one stat/fact panel
 3 core    : the source card (Arabic + translation + source pill + reference)
 4 detail  : numbered rows OR legend panel OR chips
 5 CTA     : cta_slide() - jejaksamawi.my, Pautan di bio, @jejaksamawi

THE SAMPLE TEXT BELOW IS A PLACEHOLDER: verify every ayah, translation and reference
against the source before publishing (al-Quran/hadis first).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
SLUG = "contoh-puasa-umat-terdahulu"
N = 5
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW

# 1 cover ---------------------------------------------------------------
J.cover(SLUG, "Siri Ramadan", "Puasa umat", "terdahulu",
        "Puasa bukan amalan baharu. Al-Quran menyebut ia diwajibkan juga ke atas umat sebelum kita.",
        J.globe(820, 1180, 420, 0.5))

# 2 context ---------------------------------------------------------------
h, yb, _ = J.headline(400, "Satu ibadah,", "banyak tradisi")
p, yp = J.para(M, yb + 90, "Tradisi Yahudi dan Kristian juga mengenal puasa. "
               "Jejak Samawi memaparkan persamaan ini dengan menandakan sumbernya.", 40, J.TXT2, TW)
stat = J.panel(M, yp + 80, TW, 170) + J.text(M + 48, yp + 190, "3 tradisi", 64, J.LIME, "bold") \
    + J.text(M + 400, yp + 178, "satu akar samawi", 34, J.TXT2)
J.render(SLUG, 2, J.page(2, h + p + stat, J.network([(80, 1200), (300, 1120), (560, 1210), (900, 1100)], (3,))))

# 3 core: source card -------------------------------------------------------
h, yb, _ = J.headline(400, "Kata", "al-Quran")
top = yb + 80
ar, _, ah = J.arabic(W - M - 40, top + 60, "كُتِبَ عَلَيْكُمُ الصِّيَامُ كَمَا كُتِبَ عَلَى الَّذِينَ مِن قَبْلِكُمْ", 54, J.TXT, maxw=TW - 80)
tr, yt = J.para(M + 40, top + 60 + ah + 70, "“...diwajibkan ke atas kamu berpuasa sebagaimana "
                "diwajibkan ke atas orang-orang sebelum kamu...”", 36, J.TXT2, TW - 80)
sp, _, _ = J.source_pill(M + 40, yt + 50, "quran")
ref = J.text(M + 230, yt + 85, "QS al-Baqarah 2:183", 30, J.MUTED)
card = J.panel(M, top, TW, (yt + 150) - top)
J.render(SLUG, 3, J.page(3, h + card + ar + tr + sp + ref))

# 4 detail: numbered rows ---------------------------------------------------
h, yb, _ = J.headline(400, "Jejaknya dalam", "tradisi samawi")
rows, _ = J.num_rows(yb + 80, [
    ("Islam", "Ramadan: puasa wajib sebulan (al-Quran)."),
    ("Yahudi", "Yom Kippur: hari puasa (Imamat 16, Bible - rujukan sokongan)."),
    ("Kristian", "Puasa 40 hari (Matius 4:2, Bible - rujukan sokongan)."),
])
J.render(SLUG, 4, J.page(4, h + rows))

# 5 CTA ---------------------------------------------------------------
J.cta_slide(SLUG, "Terokai jejak", "para nabi", J.globe(900, 1250, 380, 0.45))
print("done ->", os.path.join(OUT, f"carousel-{SLUG}"))
