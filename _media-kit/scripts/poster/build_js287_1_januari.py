"""JS287 carousel "Kenapa 1 Januari?": the piece the photo-carousel template comes from (22 Dec 2026).

python3 build_js287_1_januari.py <out_dir>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SLUG, N = "js287-1-januari", 8
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, AM = J.TXT, J.TXT2, J.MUTED, J.LIME, J.AMBER


def cell(x, y, s, label, kind="day"):
    """One calendar cell: day | hit (lime) | gone (amber dashed) | dim."""
    fill, stroke, col, dash = {
        "day": (J.SURF2, J.LINE, T, ""),
        "dim": (J.SURF, J.LINE, MU, ""),
        "hit": (LI, LI, J.ONLIME, ""),
        "gone": ("none", AM, AM, ' stroke-dasharray="7 7"'),
    }[kind]
    o = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="16" fill="{fill}" stroke="{stroke}" stroke-width="2.5"{dash}/>'
    return o + J.text(x + s / 2, y + s / 2 + s * 0.14, label, s * 0.38, col, "bold", "middle")


# 1 cover -----------------------------------------------------------------
J.cover_photo(SLUG, "Hari Istimewa: Tahun Baru", "Kenapa", "1 Januari?",
              "Kisah pemberontakan, kalendar tersasar dan sepuluh hari yang dibuang.",
              "caesar_bust", "Patung Julius Caesar")

# 2 Rome ------------------------------------------------------------------
h, yb, _ = J.headline(340, "Bermula dengan", "pemberontakan", size=108)
top = yb + 50
ph = J.photo_card("rome_forum", M, top, TW, 290, (0.02, 0.0, 0.93, 1))
p, yp = J.para(M, top + 352, "Di Rom, tahun dikenali dengan nama dua konsul. "
               "Dahulu mereka mula bertugas pada 15 Mac.", 34, T2, TW)
p2, yp = J.para(M, yp + 62, "Menurut ringkasan karya Livy, tarikh itu diubah kerana pemberontakan "
                "di Hispania, di Semenanjung Iberia.", 34, T2, TW)
top = yp + 30
b = J.panel(M, top, TW, 96)
b += J.text(M + 48, top + 66, "15 Mac", 44, T, "bold") + J.text(M + 244, top + 66, "→", 44, MU, "bold")
b += J.text(M + 330, top + 66, "1 Januari", 44, LI, "bold") + J.text(M + TW - 48, top + 63, "mulai 153 SM", 32, T2, "normal", "end")
J.render(SLUG, 2, J.page(2, h + ph + p + p2 + b + J.sources("Livy, Periochae 47.13-14; Encyclopaedia Romana", "rome_forum")))

# 3 Caesar ----------------------------------------------------------------
h, yb, _ = J.headline(350, "Tahun paling", "panjang di Rom", size=112)
p, yp = J.para(M, yb + 84, "Kalendar Rom sudah tersasar daripada musim. Julius Caesar "
               "menambah bulan pada tahun 46 SM untuk membetulkannya.", 36, T2, TW)
top, rh = yp + 46, 320
ph = J.photo_card("caesar_aureus", M, top, rh, rh, (0.22, 0.25, 0.75, 0.82))
b = J.panel(M + rh + 24, top, TW - rh - 24, rh)
b += J.text(M + rh + 68, top + 150, "445 hari", 100, LI, "bold")
b += J.text(M + rh + 68, top + 216, "panjang tahun 46 SM,", 32, T2) + J.text(M + rh + 68, top + 260, "sebelum kalendar baharu", 32, T2)
p2, _ = J.para(M, top + rh + 66, "Kalendar Julius bermula 1 Januari 45 SM: 365 hari, "
               "dengan sehari tambahan setiap empat tahun.", 36, T2, TW)
J.render(SLUG, 3, J.page(3, h + p + ph + b + p2 + J.sources("Suetonius, Divus Julius 40; Censorinus, De Die Natali 20.8", "caesar_aureus")))

# 4 drift -----------------------------------------------------------------
h, yb, _ = J.headline(350, "Silap 11 minit,", "tersasar 10 hari", size=112)
p, yp = J.para(M, yb + 84, "Tahun Julius lebih panjang kira-kira 11 minit setahun daripada tahun suria. "
               "Selepas berabad-abad, ekuinoks musim bunga berganjak lebih awal.", 36, T2, TW - 20)
top, rh, pw = yp + 46, 340, 270
ph = J.photo_card("celestial_globe", M, top, pw, rh, (0.10, 0.17, 0.90, 0.92))
bx, bw = M + pw + 24, TW - pw - 24
b = J.panel(bx, top, bw, rh)
x1, x2, y = bx + 115, bx + bw - 115, top + 185
b += J.text(bx + bw / 2, top + 62, "Ekuinoks musim bunga", 30, T2, "bold", "middle")
b += f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{MU}" stroke-width="3" stroke-dasharray="10 8"/>'
b += f'<circle cx="{x1}" cy="{y}" r="14" fill="{T}"/><circle cx="{x2}" cy="{y}" r="14" fill="{LI}"/>'
for x, d, yr, c in ((x1, "21 Mac", "325 M", T), (x2, "11 Mac", "1582 M", LI)):
    b += J.text(x, y - 40, d, 44, c, "bold", "middle") + J.text(x, y + 66, yr, 32, T2, "normal", "middle")
p2, _ = J.para(M, top + rh + 64, "Bagi Gereja, ini masalah besar: tarikh Easter dikira berdasarkan ekuinoks itu.", 36, T, TW, weight="bold")
J.render(SLUG, 4, J.page(4, h + p + ph + b + p2 + J.sources("Gahtan, EBSCO; Wolfe, Encyclopedia Virginia", "celestial_globe")))

# 5 climax ----------------------------------------------------------------
h, yb, _ = J.headline(340, "Tidur 4 Oktober,", "bangun 15 Oktober", size=108)
top = yb + 46
b = J.panel(M, top, TW, 430)
b += J.text(M + 40, top + 60, "Oktober 1582", 34, T, "bold")
cs, cg = 100, 18
x0 = M + (TW - 7 * cs - 6 * cg) / 2
for i, (wd, d) in enumerate(zip(("Isn", "Sel", "Rab", "Kha", "Jum", "Sab", "Ahd"), (1, 2, 3, 4, 15, 16, 17))):
    b += J.text(x0 + i * (cs + cg) + cs / 2, top + 112, wd, 26, MU, "normal", "middle")
    b += cell(x0 + i * (cs + cg), top + 128, cs, str(d), "hit" if d in (4, 15) else "day")
b += J.text(M + 40, top + 288, "Dibuang daripada kalendar:", 28, AM, "bold")
gs, gg = 70, 12
for i, d in enumerate(range(5, 15)):
    b += cell(M + 40 + i * (gs + gg), top + 316, gs, str(d), "gone")
top += 454
ph = J.photo_card("gregory13_medal", M, top, 250, 250, (0.06, 0.0, 0.95, 0.80))
p, _ = J.para(M + 286, top + 52, "24 Februari 1582: Paus Gregory XIII mengarahkan sepuluh hari dibuang. "
              "Sepanyol, Portugal dan Poland antara yang terawal.", 34, T2, TW - 296)
J.render(SLUG, 5, J.page(5, h + b + ph + p + J.sources("Inter gravissimas (1582); Encyclopedia Virginia", "gregory13_medal")))

# 6 who chose 1 January ----------------------------------------------------
h, yb, _ = J.headline(370, "1 Januari ialah", "warisan Rom", size=110)
p, yp = J.para(M, yb + 76, "Teks bula 1582 tidak menyebut 1 Januari sebagai awal tahun, walaupun "
               "sesetengah rujukan mengaitkannya dengan Paus Gregory XIII.", 36, T2, TW)
r, yr = J.num_rows(yp + 42, [
    ("Abad Pertengahan", "25 Mac, Krismas atau Easter; di Venice, 1 Mac."),
    ("Sebelum 1582", "Kebanyakan negara Katolik sudah guna 1 Januari."),
    ("England, 1752", "Tahun rasmi: dari 25 Mac ke 1 Januari."),
], size=34, sub_size=28)
J.render(SLUG, 6, J.page(6, h + p + r + J.sources("Encyclopedia Virginia; Catholic Encyclopedia; Medievalists.net")))

# 7 today -----------------------------------------------------------------
h, yb, _ = J.headline(350, "Matahari, bulan", "dan kiraan masa", size=112)
top = yb + 56
ar, _, ah = J.arabic(W - M - 44, top + 44, "لِتَعْلَمُوا عَدَدَ السِّنِينَ وَالْحِسَابَ", 76, T, maxw=TW - 88)
tr, yt = J.para(M + 44, top + 44 + ah + 66, "“...supaya kamu dapat mengetahui bilangan tahun dan kiraan masa...”", 36, T2, TW - 88)
sp, sw, _ = J.source_pill(M + 44, yt + 36, "quran")
ref = J.text(M + 44 + sw + 24, yt + 70, "QS Yunus 10:5", 30, MU)
card = J.panel(M, top, TW, yt + 122 - top)
top = yt + 146
ph = J.photo_card("astrolabe_zaman", M, top, 290, 1200 - top, (0.14, 0.12, 0.88, 0.96))
p, _ = J.para(M + 330, top + 62, "Kalendar Gregory mengikut matahari. Kalendar Hijrah mengikut bulan.", 38, T2, TW - 340)
J.render(SLUG, 7, J.page(7, h + card + ar + tr + sp + ref + ph + p + J.sources("al-Quran; terjemahan Abdullah Basmeih", "astrolabe_zaman")))

# 8 CTA -------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai sejarah", "di sebalik tarikh", J.globe(900, 1250, 380, 0.45))
