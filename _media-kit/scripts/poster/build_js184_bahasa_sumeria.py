"""JS184 carousel "Bahasa Sumeria: bahasa tanpa saudara" (Kisah Bahasa 1, 3 Jan 2027).

python3 build_js184_bahasa_sumeria.py <out_dir>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SLUG, N = "js184-bahasa-sumeria", 9
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF"
PW = TW - 16

# 1 cover -----------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bahasa: Sumeria", "Bahasa tanpa", "saudara",
              "Berhenti dituturkan kira-kira 4,000 tahun lalu, tetapi jejaknya sampai ke bahasa Arab.",
              "ushumgal_stele", "Prasasti Ushumgal", cutout=False, op=0.64, size=160,
              credit="Sumeria, c. 2900–2700 SM")

# 2 isolate -----------------------------------------------------------------
h, yb, _ = J.headline(350, "Tiga bersaudara,", "satu bersendirian", size=112)
p, yp = J.para(M, yb + 80, "Perhatikan perkataan “rumah” dalam empat bahasa ini.", 36, T2, PW)
top, rh = yp + 40, 92
b = J.panel(M, top, TW, rh * 4 + 40)
for i, (lang, w, c) in enumerate((("Akkadia", "bitu", T), ("Ibrani", "bayit", T), ("Arab", "bayt", T), ("Sumeria", "e", LI))):
    y = top + 78 + i * rh
    if i == 3:
        b += f'<line x1="{M + 40}" y1="{y - 60}" x2="{M + TW - 40}" y2="{y - 60}" stroke="{MU}" stroke-width="2" stroke-dasharray="8 8"/>'
        y += 8
    b += J.text(M + 48, y, lang, 36, T2 if i < 3 else LI, "bold") + J.text(M + 330, y, w, 48, c, "bold")
    if i in (1, 3):
        b += J.text(M + TW - 44, y, "rumpun Semitik" if i == 1 else "tiada kerabat diketahui", 30, BL if i == 1 else LI, "normal", "end")
p2, yp = J.para(M, top + rh * 4 + 40 + 62, "Sarjana memanggilnya bahasa isolat: belum ada bahasa lain yang terbukti "
                "berkerabat dengannya.", 36, T, PW, weight="bold")
J.check_fit(2, yp)
J.render(SLUG, 2, J.page(2, h + p + b + p2 + J.sources("ETCSL, Sumerian language; Klein Dictionary, “bayit”")))

# 3 word building --------------------------------------------------------------
KEY = "gudea_cone"
h, yb, _ = J.headline(340, "Kata yang", "dicantumkan", size=120)
top = yb + 46
ph = J.photo_card(KEY, M, top, TW, 262, (0.02, 0.20, 0.98, 0.68))
p, yp = J.para(M, top + 320, "Kebanyakan kata nama baharu Sumeria dibina dengan mencantumkan perkataan.", 36, T2, PW)
top = yp + 34
b = ""
for i, (a, am, c, cm, r, rm) in enumerate((("dub", "tablet", "sar", "menulis", "dub-sar", "jurutulis"),
                                           ("e", "rumah", "gal", "besar", "e-gal", "istana"))):
    y = top + i * 136
    b += J.panel(M, y, TW, 124)
    for x, w, m, col in ((M + 110, a, am, T), (M + 340, c, cm, T), (M + 660, r, rm, LI)):
        b += J.text(x, y + 60, w, 46, col, "bold", "middle") + J.text(x, y + 100, m, 28, T2, "normal", "middle")
    b += J.text(M + 225, y + 66, "+", 44, MU, "bold", "middle") + J.text(M + 490, y + 66, "=", 44, MU, "bold", "middle")
J.check_fit(3, top + 136 + 124, KEY)
J.render(SLUG, 3, J.page(3, h + ph + p + b + J.sources("ETCSL, Sumerian language; Klein Dictionary, “hekhal”", KEY)))

# 4 bilingual list ------------------------------------------------------------------
KEY = "sumer_vocab"
h, yb, _ = J.headline(350, "Kamus dua", "bahasa", size=120)
top, pw, phh = yb + 50, 380, 430
ph = J.photo_card(KEY, M, top, pw, phh, (0.10, 0.14, 0.88, 0.86))
bx, bw = M + pw + 24, TW - pw - 24
b = J.panel(bx, top, bw, phh)
b += J.text(bx + 40, top + 72, "Isi tablet ini", 32, LI, "bold")
q1, y1 = J.para(bx + 40, top + 134, "Senarai makanan dan minuman", 34, T, bw - 70, weight="bold")
q2, y2 = J.para(bx + 40, y1 + 66, "Mula-mula: perkataan Sumeria", 29, T2, bw - 70)
q3, y3 = J.para(bx + 40, y2 + 56, "Diikuti: terjemahan Akkadia", 29, T2, bw - 70)
p, yp = J.para(M, top + phh + 66, "Senarai yang memberi padanan Akkadia seperti ini turut membantu sarjana hari ini "
               "memahami bahasa Sumeria.", 36, T, PW, weight="bold")
J.check_fit(4, yp, KEY)
J.render(SLUG, 4, J.page(4, h + ph + b + q1 + q2 + q3 + p + J.sources("The Met, no. objek 321992; ETCSL, Sumerian language", KEY)))

# 5 school -------------------------------------------------------------------------------
KEY = "sumer_school"
h, yb, _ = J.headline(340, "Hilang di mulut,", "hidup di tablet", size=112)
p, yp = J.para(M, yb + 78, "Selepas tidak lagi dituturkan, bahasa Sumeria masih ditulis oleh jurutulis terpelajar.", 36, T2, PW)
top, s = yp + 42, 340
ph = J.photo_card(KEY, M, top, s, s, (0.06, 0.10, 0.94, 0.90))
b = J.panel(M + s + 24, top, TW - s - 24, s)
q, yq = J.para(M + s + 64, top + 84, "“Jurutulis apakah yang tidak tahu bahasa Sumeria?”", 42, LI, TW - s - 104, weight="bold")
b += q + J.text(M + s + 64, top + s - 44, "Peribahasa Sumeria", 30, T2)
p2, yp = J.para(M, top + s + 64, "Pada tablet latihan seperti ini, guru menulis pada satu sisi. Pelajar menyalinnya pada sisi sebelah.", 36, T2, PW)
J.check_fit(5, yp, KEY)
J.render(SLUG, 5, J.page(5, h + p + ph + b + p2 + J.sources("ETCSL 6.1.02, peribahasa 2.47; The Met 321878, 321910", KEY)))

# 6 last use -----------------------------------------------------------------------------------
KEY = "sumer_balag"
h, yb, _ = J.headline(340, "Dua ribu tahun", "tanpa penutur", size=116)
top = yb + 46
ph = J.photo_card(KEY, M, top, TW, 270, (0.24, 0.16, 0.80, 0.84))
p, yp = J.para(M, top + 330, "Tablet ini memuatkan ratapan keagamaan dalam bahasa Sumeria, dengan terjemahan Akkadia "
               "pada banyak barisnya.", 36, T2, PW)
top = yp + 38
b = J.panel(M, top, TW, 210)
xs = (M + 160, M + TW / 2, M + TW - 160)
b += f'<line x1="{xs[0]}" y1="{top + 86}" x2="{xs[2]}" y2="{top + 86}" stroke="{MU}" stroke-width="3" stroke-dasharray="10 8"/>'
for x, a, d, c in zip(xs, ("± 2000 SM", "abad ke-2–1 SM", "abad ke-1 M"), ("pertuturan berakhir", "tablet ini ditulis", "sumber terakhir"), (T, T, LI)):
    b += f'<circle cx="{x}" cy="{top + 86}" r="13" fill="{c}"/>'
    b += J.text(x, top + 54, a, 31, c, "bold", "middle") + J.text(x, top + 140, d, 27, T2, "normal", "middle")
b += J.text(W / 2, top + 186, "Tarikh pertuturan berakhir masih anggaran.", 26, MU, "normal", "middle")
J.check_fit(6, top + 210 - 16, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + b + J.sources("The Met, no. objek 321910; ETCSL, Sumerian language", KEY)))

# 7 rediscovery ------------------------------------------------------------------------------------
h, yb, _ = J.headline(360, "Dilupakan, lalu", "diragui wujud", size=116)
r, yr = J.num_rows(yb + 60, [
    ("1869: diberi nama", "Jules Oppert mencadangkan nama “Sumeria” untuk bahasa yang mula-mula ditulis dengan tulisan paku."),
    ("Dibantah", "Sarjana Joseph Halévy enggan menerima bahawa bahasa Sumeria benar-benar wujud."),
    ("Mulai 1877: terbukti", "Penemuan di Tello, selatan Iraq, mengesahkan pandangan Oppert."),
], size=36, sub_size=30)
J.check_fit(7, yr)
J.render(SLUG, 7, J.page(7, h + r + J.sources("Collège de France, buku kecil pameran Oppert (2025)")))

# 8 e-gal to haykal -----------------------------------------------------------------------------------
h, yb, _ = J.headline(350, "Dari e-gal", "ke haykal", size=128)
p, yp = J.para(M, yb + 72, "Kata “rumah besar” mengembara dari satu bahasa ke bahasa lain.", 34, T2, PW)
top, rh = yp + 36, 106
steps = [("Sumeria", "e-gal", "rumah besar, istana"), ("Akkadia", "ekallu", "istana"),
         ("Ibrani dan Aram", "hekhal, hekhla", "istana, rumah ibadat"), ("Arab", "haykal", "rumah ibadat")]
b = J.panel(M, top, TW, rh * 4 + 30)
for i, (lang, w, m) in enumerate(steps):
    y = top + 62 + i * rh
    if i < 3:
        b += f'<line x1="{M + 54}" y1="{y}" x2="{M + 54}" y2="{y + rh}" stroke="{MU}" stroke-width="3" opacity="0.6"/>'
    b += f'<circle cx="{M + 54}" cy="{y}" r="13" fill="{LI if i == 3 else T}"/>'
    b += J.text(M + 98, y - 2, lang, 30, T2, "bold") + J.text(M + 98, y + 40, m, 28, MU)
    b += J.text(M + TW - 44, y + 18, w, 48, LI if i == 3 else T, "bold", "end")
end = top + rh * 4 + 30
p2, yp = J.para(M, end + 54, "Laluan ini ialah rekonstruksi sarjana. Kata Arabnya kemungkinan besar dipinjam melalui bahasa Aram.", 31, T2, PW)
J.check_fit(8, yp)
J.render(SLUG, 8, J.page(8, h + p + b + p2 + J.sources("Klein Dictionary, “hekhal”; Kogan & Krebernik, Akkadian Lexicon")))

# 9 CTA -------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bahasa Sumeria", J.globe(900, 1250, 380, 0.45))
