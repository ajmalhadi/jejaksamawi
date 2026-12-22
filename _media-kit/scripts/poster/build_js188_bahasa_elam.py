"""JS188 carousel "Bahasa Elam: satu lagi bahasa tanpa keluarga" (Kisah Bahasa 3, 17 Jan 2027).

python3 build_js188_bahasa_elam.py <out_dir>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SLUG, N = "js188-bahasa-elam", 10
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF"
PW = TW - 16


def two_lines(a, b):
    for ln in (a, b):
        if J.tw(ln, 26) > TW + 4:
            print("WARNING source line too wide:", ln)
    return J.text(M, H - M - 18, a, 26, MU) + J.text(M, H - M + 20, b, 26, MU)


# 1 cover -----------------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bahasa: Elam", "Bahasa istana", "raja Parsi",
              "Raja Darius memahat kisahnya dalam bahasa Elam dahulu, barulah Parsi.",
              "xerxes_jar", "Balang Raja Xerxes", cutout=False, op=0.72, size=140, credit="486–466 SM")

# 2 isolate -----------------------------------------------------------------------
h, yb, _ = J.headline(340, "Dua serumpun,", "satu bersendirian", size=112)
p, yp = J.para(M, yb + 76, "Bandingkan tiga perkataan ini.", 36, T2, PW)
top, rh = yp + 38, 104
b = J.panel(M, top, TW, 100 + rh * 3 + 6)
cs = (M + 48, M + 262, M + 460, M + 700)
for x, s, c in zip(cs, ("Maksud", "Arab", "Akkadia", "Elam"), (MU, T2, T2, LI)):
    b += J.text(x, top + 62, s, 30, c, "bold")
b += f'<line x1="{M + 40}" y1="{top + 88}" x2="{M + TW - 40}" y2="{top + 88}" stroke="{MU}" stroke-width="2" opacity="0.6"/>'
for i, r in enumerate((("langit", "samā’", "shamū", "kik"), ("nama", "ism", "shumu", "hish"), ("saudara", "akh", "ahu", "igi"))):
    y = top + 160 + i * rh
    b += J.text(cs[0], y, r[0], 34, T2)
    for x, w, c in zip(cs[1:], r[1:], (T, T, LI)):
        b += J.text(x, y, w, 46, c, "bold")
p2, yp = J.para(M, top + 106 + rh * 3 + 62, "Arab dan Akkadia berkongsi rumpun Semitik. Elam tidak. Sarjana menggelarnya bahasa isolat.",
                36, T, PW, weight="bold")
J.check_fit(2, yp, "x")
J.render(SLUG, 2, J.page(2, h + p + b + p2 + two_lines("Sumber: Klein Dictionary: shamayim, shem, ach;", "Grillot-Susini, Encyclopaedia Iranica, “Elam v”")))

# 3 search for relatives ------------------------------------------------------------
h, yb, _ = J.headline(345, "Dicari keluarganya,", "belum ditemui", size=112)
r, yr = J.num_rows(yb + 54, [
    ("Cadangan paling dikenali", "McAlpin mengaitkannya dengan rumpun Dravida, termasuk bahasa Tamil."),
    ("Mengapa belum muktamad", "Hubungan itu belum dapat dipastikan dan belum memberi hasil yang kukuh."),
    ("Kedudukan hari ini", "Belum ada bahasa lain yang terbukti sekerabat dengannya."),
], size=37, sub_size=31)
p, yp = J.para(M, yr + 64, "Itulah maksud bahasa isolat.", 35, T, PW, weight="bold")
J.check_fit(3, yp, "x")
J.render(SLUG, 3, J.page(3, h + r + p + two_lines("Sumber: Stolper, Elamite Sources;", "Windfuhr, Encyclopaedia Iranica, “Iran vii (3)”")))

# 4 word building -----------------------------------------------------------------------
KEY = "elam_plaque"
h, yb, _ = J.headline(340, "Tukar hujungnya,", "tukar maknanya", size=112)
top = yb + 46
ph = J.photo_card(KEY, M, top, 300, 340, (0.05, 0.0, 0.95, 1.0))
px, pw = M + 324, TW - 324
b = J.panel(px, top, pw, 340)
for i, (a, z, m) in enumerate((("sunki", "-r", "raja (dia)"), ("sunki", "-k", "aku, raja"), ("sunki", "-me", "jawatan raja"))):
    y = top + 90 + i * 98
    b += J.text(px + 40, y, a, 52, T, "bold") + J.text(px + 40 + J.tw(a, 52, "bold"), y, z, 52, LI, "bold")
    b += J.text(px + 306, y - 2, m, 36, T2)
p, yp = J.para(M, top + 340 + 66, "Akhiran disusun di belakang kata dasar. Hujung berbeza, maksud pun berbeza.", 35, T, PW, weight="bold")
p1, yp = J.para(M, yp + 62, "Plak dari Chogha Zanbil ini memuatkan nama Raja Untash-Napirisha dalam tulisan paku Elam.", 34, T2, PW)
b += p1
J.check_fit(4, yp, KEY)
J.render(SLUG, 4, J.page(4, h + ph + b + p + J.sources("Windfuhr, Iranica, “Iran vii (3)”; The Met, objek 324680", KEY)))

# 5 three scripts ---------------------------------------------------------------------------
h, yb, _ = J.headline(345, "Tiga tulisan", "di bumi Elam", size=120)
r, yr = J.num_rows(yb + 54, [
    ("Proto-Elam", "Sekitar 3300–2900 SM. Belum dibaca sepenuhnya; bahasanya belum pasti."),
    ("Linear Elam", "Dari sekitar 2300 hingga 1880 SM. Bacaan hampir lengkap diterbitkan pada 2022."),
    ("Tulisan paku", "Diambil daripada tulisan Akkadia sekitar 2300 SM, digunakan hingga abad ke-4 SM."),
], size=40, sub_size=32)
yp, p = yr - 16, ""
J.check_fit(5, yp, "x")
J.render(SLUG, 5, J.page(5, h + r + p + two_lines("Sumber: Kelley, Proto-Elamite (Cambridge); Iranica, “Iran vii (3)”;", "Desset et al., ANE Today (ASOR, 2022)")))

# 6 decipherment --------------------------------------------------------------------------------
h, yb, _ = J.headline(345, "Nama raja", "menjadi kunci", size=120)
r, yr = J.num_rows(yb + 54, [
    ("1903: ditemui", "Penggali Perancis menemuinya di Susa."),
    ("Bekas perak menjadi petunjuk", "Nama raja seperti Shilhaha dipadankan antara Linear Elam dengan tulisan paku."),
    ("2022: bacaan diterbitkan", "Pasukan François Desset menyatakan 72 tanda, atau lebih 96%, sudah dibaca."),
], size=37, sub_size=31)
p, yp = J.para(M, yr + 64, "Ketika itu, sesetengah sarjana masih berhati-hati.", 35, T, PW, weight="bold")
J.check_fit(6, yp, "x")
J.render(SLUG, 6, J.page(6, h + r + p + two_lines("Sumber: Desset et al., ANE Today (ASOR, 2022);", "Smithsonian Magazine (2022)")))

# 7 Bisotun ------------------------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Dipahat dahulu", "daripada Parsi", size=116)
p, yp = J.para(M, yb + 74, "Di tebing Bisotun, Raja Darius I memahat kisah kemenangannya dalam tiga bahasa. Urutannya:", 35, T2, PW)
top = yp + 38
cw = (TW - 48) / 3
b = ""
for i, (n, a, d, c) in enumerate((("1", "Elam", "323 baris", LI), ("2", "Babylon", "112 baris", T), ("3", "Parsi Kuno", "414 baris", T))):
    x = M + i * (cw + 24)
    b += J.panel(x, top, cw, 236) + J.text(x + cw / 2, top + 92, n, 76, c, "bold", "middle")
    b += J.text(x + cw / 2, top + 150, a, 36, c, "bold", "middle") + J.text(x + cw / 2, top + 196, d, 28, T2, "normal", "middle")
p1, yp = J.para(M, top + 236 + 62, "Kemudian seorang lagi musuh yang tewas, Skunkha, perlu ditambah pada ukiran. "
                "Teks Elam yang asal ditinggalkan dan disalin semula di sebelah lain.", 34, T2, PW)
p2, yp = J.para(M, yp + 60, "Ketika itu, tulisan Parsi Kuno belum wujud.", 35, T, PW, weight="bold")
J.check_fit(7, yp)
J.render(SLUG, 7, J.page(7, h + p + b + p1 + p2 + J.sources("Encyclopaedia Iranica, “Bisotun iii”")))

# 8 Xerxes jar ------------------------------------------------------------------------------------------
KEY = "xerxes_jar"
h, yb, _ = J.headline(340, "Satu nama,", "empat bahasa", size=120)
top = yb + 46
ph = J.photo_card(KEY, M, top, 430, 520, (0.17, 0.12, 0.83, 0.92))
b = J.panel(M + 454, top, TW - 454, 520)
bx = M + 494
for i, (a, d, c) in enumerate((("Parsi Kuno", "tulisan paku", T), ("Elam", "tulisan paku", LI),
                               ("Babylon", "tulisan paku", T), ("Mesir", "hieroglif", T))):
    y = top + 80 + i * 118
    b += J.text(bx, y, a, 40, c, "bold") + J.text(bx, y + 42, d, 28, T2)
p, yp = J.para(M, top + 520 + 62, "Balang batu ini bertulis “Xerxes, Raja Agung”. Bahasa Elam masih ada di sebelah bahasa raja.", 35, T, PW, weight="bold")
J.check_fit(8, yp, KEY)
J.render(SLUG, 8, J.page(8, h + ph + b + p + J.sources("The Met, objek 543949", KEY)))

# 9 Khuzi ---------------------------------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Mungkin masih didengar", "pada zaman Islam", size=112)
p, yp = J.para(M, yb + 74, "Teks Elam terakhir berasal dari abad ke-4 SM. Lebih seribu tahun kemudian, al-Istakhri menulis tentang penduduk Khuzistan:", 34, T2, PW)
top = yp + 40
q, yq = J.para(M + 44, top + 128, "Mereka bertutur bahasa Parsi dan Arab, tetapi ada satu lagi bahasa, Khuzi: bukan Ibrani, bukan Suryani, bukan Parsi.",
               38, T, TW - 88, weight="bold")
b = J.panel(M, top, TW, yq + 46 - top) + J.text(M + 44, top + 66, "al-Istakhri, abad ke-10 M (maksud)", 28, LI, "bold") + q
p1, yp = J.para(M, yq + 46 + 62, "Kevin van Bladel (2021) menyokong pandangan bahawa inilah jejak terakhir bahasa Elam. Iranica hanya menyebutnya sebagai kemungkinan.",
                34, T2, PW)
J.check_fit(9, yp, "x")
J.render(SLUG, 9, J.page(9, h + p + b + p1 + two_lines("Sumber: van Bladel, JRAS 31(3), hlm. 447–462;", "Windfuhr, Encyclopaedia Iranica, “Iran vii (3)”")))

# 10 CTA -----------------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bahasa Elam", J.globe(900, 1250, 380, 0.45))
