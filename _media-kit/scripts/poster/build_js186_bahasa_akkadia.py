"""JS186 carousel "Bahasa Akkadia: kisah banjir di atas tanah liat" (Kisah Bahasa 2, 10 Jan 2027).

python3 build_js186_bahasa_akkadia.py <out_dir>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SLUG, N = "js186-bahasa-akkadia", 10
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF"
PW = TW - 16

# 1 cover -----------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bahasa: Akkadia", "Banjir di atas", "tanah liat",
              "Kisah banjir besar turut ditulis dalam bahasa Akkadia, lebih 3,600 tahun lalu.",
              "flood_cast", "Tablet Banjir", x=30, y=130, h=760, op=0.95, size=136,
              credit="Rekonstruksi moden, abad ke-19")

# 2 Semitic cognates --------------------------------------------------------
h, yb, _ = J.headline(330, "Bunyinya seperti", "pernah didengar", size=112)
p, yp = J.para(M, yb + 80, "Bahasa Akkadia dan Arab serumpun: Semitik.", 36, T2, PW)
top, rh = yp + 40, 96
b = J.panel(M, top, TW, rh * 5 + 10)
c1, c2, c3 = M + 48, M + 350, M + 640
for x, s, c in ((c1, "Maksud", MU), (c2, "Akkadia", LI), (c3, "Arab", BL)):
    b += J.text(x, top + 62, s, 30, c, "bold")
b += f'<line x1="{M + 40}" y1="{top + 88}" x2="{M + TW - 40}" y2="{top + 88}" stroke="{MU}" stroke-width="2" opacity="0.6"/>'
for i, (m, a, r) in enumerate((("lidah", "lishānu", "lisān"), ("hari", "ūmu", "yaum"),
                               ("langit", "shamū", "samā’"), ("anjing", "kalbu", "kalb"))):
    y = top + 158 + i * rh
    b += J.text(c1, y, m, 36, T2) + J.text(c2, y, a, 46, T, "bold") + J.text(c3, y, r, 46, T, "bold")
p2, yp = J.para(M, top + rh * 5 + 76, "Akkadia: bahasa Semitik pertama yang ada rekod bertulis, mungkin sejak 2500 SM.", 36, T, PW, weight="bold")
J.check_fit(2, yp)
J.render(SLUG, 2, J.page(2, h + p + b + p2 + J.sources("Klein Dictionary; UC Berkeley Library, Akkadian (2020)")))

# 3 Amarna ------------------------------------------------------------------
KEY = "amarna_assur"
h, yb, _ = J.headline(340, "Bahasa surat", "raja-raja", size=124)
top, pw, phh = yb + 40, 400, 490
ph = J.photo_card(KEY, M, top, pw, phh, (0.19, 0.17, 0.81, 0.82))
bx, bw = M + pw + 24, TW - pw - 24
b = J.panel(bx, top, bw, phh)
y = top + 70
for lab, val in (("Daripada", "Ashur-uballit, raja Assyria"), ("Kepada", "Raja Mesir, kemungkinan besar Akhenaten"),
                 ("Bahasa", "Akkadia, dialek Assyria")):
    b += J.text(bx + 40, y, lab, 28, LI, "bold")
    q, y = J.para(bx + 40, y + 46, val, 34, T, bw - 70, weight="bold", lh=1.3)
    b += q
    y += 66
p, yp = J.para(M, top + phh + 64, "Surat ini ditemui di Amarna, Mesir. Pada abad ke-14 SM, bahasa Akkadia menjadi "
               "bahasa perantara antara kerajaan.", 36, T2, PW)
J.check_fit(3, yp, KEY)
J.render(SLUG, 3, J.page(3, h + ph + b + p + J.sources("The Met, no. objek 544695; The Met, The Amarna Letters", KEY)))

# 4 Morgan tablet -------------------------------------------------------------
h, yb, _ = J.headline(320, "Disalin seorang", "jurutulis junior", size=112)
p, yp = J.para(M, yb + 76, "Atrahasis diberi amaran tentang banjir, lalu disuruh membina bahtera.", 36, T2, PW)
r, yr = J.num_rows(yp + 46, [
    ("Bila", "Zaman Raja Ammi-saduqa, c. 1646–1626 SM."),
    ("Di mana", "Kota Sippar, di tebing timur Sungai Furat."),
    ("Siapa", "Ku-Aya, mengikut bacaan The Morgan Library."),
], size=34, sub_size=30)
p2, yp = J.para(M, yr + 58, "Menurut The Morgan Library, inilah salinan terawal kisah banjir dalam bahasa Akkadia yang diketahui.",
                34, T, PW, weight="bold")
J.check_fit(4, yp)
J.render(SLUG, 4, J.page(4, h + p + r + p2 + J.sources("The Morgan Library & Museum, MLC 1889")))

# 5 Atra-hasis at the Met ---------------------------------------------------------
KEY = "atrahasis_tablet"
h, yb, _ = J.headline(340, "Seribu tahun", "kemudian", size=120)
top, s = yb + 46, 420
ph = J.photo_card(KEY, M, top, s, s, (0.20, 0.20, 0.78, 0.80))
b = J.panel(M + s + 24, top, TW - s - 24, s)
bx, bw = M + s + 64, TW - s - 104
b += J.text(bx, top + 70, "Bahagian depan", 28, LI, "bold")
q, y = J.para(bx, top + 114, "Dewa-dewa mahu memusnahkan manusia kerana bising.", 32, T, bw, lh=1.35)
b += q + J.text(bx, y + 62, "Bahagian belakang", 28, LI, "bold")
q, y = J.para(bx, y + 106, "Mereka berjanji tidak akan menghantar banjir lagi.", 32, T, bw, lh=1.35)
b += q
p, yp = J.para(M, top + s + 64, "Serpihan ini dari abad ke-7 hingga ke-6 SM. Kira-kira seribu tahun berlalu, kisah itu masih disalin.", 36, T2, PW)
p2, yp = J.para(M, yp + 64, "Kandungannya ialah kepercayaan Mesopotamia purba tentang banyak dewa, bukan ajaran samawi.", 34, T, PW, weight="bold")
J.check_fit(5, yp, KEY)
J.render(SLUG, 5, J.page(5, h + ph + b + p + p2 + J.sources("The Met, no. objek 321999", KEY)))

# 6 Gilgamesh XI ---------------------------------------------------------------------
KEY = "flood_cast"
h, yb, _ = J.headline(340, "Tiga burung", "dilepaskan", size=120)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 230, (0.12, 0.10, 0.90, 0.60))
p, yp = J.para(M, top + 290, "Dalam Tablet XI Epik Gilgamesh, Uta-napishti menceritakan banjir yang dilaluinya. "
               "Bahteranya tersangkut di Gunung Nimush.", 34, T2, PW)
top = yp + 36
cw, chh = (TW - 48) / 3, 250
r = ""
for i, (n, d, c) in enumerate((("Merpati", ("Pulang semula,", "tiada tempat", "hinggap"), T),
                               ("Layang-layang", ("Pulang semula,", "tiada tempat", "hinggap"), T),
                               ("Gagak", ("Tidak kembali,", "air sudah", "mula surut"), LI))):
    x = M + i * (cw + 24)
    r += J.panel(x, top, cw, chh) + J.text(x + cw / 2, top + 72, n, 33, c, "bold", "middle")
    for k, ln in enumerate(d):
        r += J.text(x + cw / 2, top + 126 + k * 42, ln, 29, T2, "normal", "middle")
J.check_fit(6, top + chh - 16, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + r + J.sources("Epik Gilgamesh XI, terj. George (SOAS); British Museum K.3375", KEY)))

# 7 George Smith -----------------------------------------------------------------------
h, yb, _ = J.headline(360, "Dibaca semula", "pada 1872", size=124)
r, yr = J.num_rows(yb + 60, [
    ("Perpustakaan Nineveh", "Tablet Banjir abad ke-7 SM ini tersimpan dalam koleksi Raja Ashurbanipal dari Assyria."),
    ("Pembaca yang belajar sendiri", "Ketika bekerja sebagai pengukir wang kertas, George Smith mengkaji tablet di British Museum pada waktu rehat."),
    ("Penemuan yang menggemparkan", "Pada 1872, beliau mengenal pasti kisah banjir yang mirip dengan Kitab Kejadian."),
], size=36, sub_size=30)
J.check_fit(7, yr)
J.render(SLUG, 7, J.page(7, h + r + J.sources("British Museum K.3375; The Met, no. objek 891674")))

# 8 comparison ----------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Mirip,", "tetapi tidak sama", size=108)
top = yb + 40
cols = [M + 170, M + 400, M + 640]
hs = [84, 112, 112, 146]
b = J.panel(M, top, TW, 96 + sum(hs))
for x, s, c in zip(cols, ("Al-Quran", "Kejadian", "Gilgamesh"), (LI, BL, T)):
    b += J.text(x, top + 60, s, 29, c, "bold")
rows = [("Tokoh", "Nabi Nuh a.s.", "Nuh", "Uta-napishti"),
        ("Sebab", "Kaumnya zalim", "Bumi rosak, penuh kekerasan", "Keputusan dewa-dewa"),
        ("Berlabuh", "Al-Judi", "Pergunungan Ararat", "Gunung Nimush"),
        ("Burung", "Tidak disebut", "Gagak, merpati", "Merpati, layang-layang, gagak")]
for i, (lab, *vals) in enumerate(rows):
    y = top + 88 + sum(hs[:i])
    b += f'<line x1="{M + 28}" y1="{y}" x2="{M + TW - 28}" y2="{y}" stroke="{MU}" stroke-width="2" opacity="0.4"/>'
    b += J.text(M + 30, y + 52, lab, 27, MU, "bold")
    for x, v, w in zip(cols, vals, (224, 232, TW - 640 - 20)):
        q, _ = J.para(x, y + 52, v, 28, T, w, lh=1.3)
        b += q
end = top + 96 + sum(hs)
p, yp = J.para(M, end + 54, "Bagi umat Islam, kisah Nabi Nuh a.s. bersumberkan wahyu. Cerita yang mirip "
               "tidak membuktikan tokohnya sama.", 34, T, PW, weight="bold")
J.check_fit(8, yp, "flood_cast")
src = J.text(M, H - M - 18, "Sumber: QS Hud 11:44; QS al-‘Ankabut 29:14; Kejadian 6:11–13, 8:4–12;", 26, MU)
src += J.text(M, H - M + 20, "Epik Gilgamesh XI, terj. George (SOAS); British Museum K.3375", 26, MU)
J.render(SLUG, 8, J.page(8, h + b + p + src))

# 9 end of the language --------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Lenyap di lidah,", "kekal di tablet", size=112)
top = yb + 60
b = J.panel(M, top, TW, 250)
xs = (M + 164, M + TW / 2, M + TW - 150)
b += f'<line x1="{xs[0]}" y1="{top + 112}" x2="{xs[2]}" y2="{top + 112}" stroke="{MU}" stroke-width="3" stroke-dasharray="10 8"/>'
for x, a, d, c in zip(xs, ("mungkin 2500 SM", "abad ke-7 SM", "abad ke-1 M"),
                      (("rekod", "terawal"), ("diganti beransur-", "ansur oleh Aram"), ("teks", "terakhir")), (T, T, LI)):
    b += f'<circle cx="{x}" cy="{top + 112}" r="13" fill="{c}"/>' + J.text(x, top + 74, a, 30, c, "bold", "middle")
    b += J.text(x, top + 166, d[0], 27, T2, "normal", "middle") + J.text(x, top + 202, d[1], 27, T2, "normal", "middle")
top += 250 + 34
big = J.panel(M, top, TW, 300)
for x, n, l in ((M + TW / 6, "90", "tahun disiapkan"), (M + TW / 2 - 20, "21", "jilid"), (M + TW * 5 / 6 - 20, "28,000", "perkataan")):
    big += J.text(x, top + 156, n, 76, T, "bold", "middle") + J.text(x, top + 204, l, 30, T2, "normal", "middle")
big += J.text(W / 2, top + 64, "Kamus Akkadia Universiti Chicago, 1921–2011", 31, LI, "bold", "middle")
big += J.text(W / 2, top + 264, "Asalnya dinamakan sempena Assyria, satu dialek Akkadia.", 26, MU, "normal", "middle")
p, yp = J.para(M, top + 300 + 62, "Penuturnya tiada, tetapi tabletnya masih dibaca.", 36, T, PW, weight="bold")
J.check_fit(9, yp)
J.render(SLUG, 9, J.page(9, h + b + big + p + J.sources("UC Berkeley Library (2020); University of Chicago News (2011)")))

# 10 CTA -------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bahasa Akkadia", J.globe(900, 1250, 380, 0.45))
