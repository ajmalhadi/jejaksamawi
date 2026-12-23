"""JS194 carousel "Arab Utara Purba: suara di atas batu padang pasir" (Kisah Bahasa 6, 7 Feb 2027).

python3 build_js194_arab_utara_purba.py <out_dir> <geo_dir>
geo_dir: Natural Earth 10m files (public domain): coast.json, lakes.json, see build_js189_kanaan.py.
Letters: Noto Sans Old North Arabian (OFL), drawn as paths, right to left. They are the Unicode reference
shapes; the shapes on the rocks differ from script to script, so the slides say so.
Site coordinates: Pleiades 814739 (Tayma), 814671 (Dedan/al-'Ula); Supabase geo 459 (Dumat al-Jandal).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
GEO = sys.argv[2] if len(sys.argv) > 2 else "."
SLUG, N = "js194-arab-utara-purba", 11
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL, AM = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF", "#F1BC62"
PW = TW - 16

FONT = TTFont(os.path.join(J.ASSETS, "fonts", "NotoSansOldNorthArabian-Regular.ttf"))
GS, CMAP, UPM = FONT.getGlyphSet(), FONT.getBestCmap(), FONT["head"].unitsPerEm
# transliteration -> code point (Unicode chart U10A80): H = h with dot, D = dh, A = alef, s = s1
U = dict(zip("h l H m q w s2 r b t s k n x S s3 f A E d2 g d G T z D y th Z".split(), range(0x10A80, 0x10A9D)))


def ona(x, y, letters, size, color=T, anchor="start", gap=0.16, op=1.0):
    """Draw letters (keys of U, reading order; '_' = small space) right to left, baseline y. Returns (svg, width)."""
    sc, cx, parts = size / UPM, 0.0, []
    for k in reversed(letters):
        if k == "_":
            cx += size * 0.3
            continue
        g = GS[CMAP[U[k]]]
        pen = SVGPathPen(GS)
        g.draw(pen)
        parts.append((cx, pen.getCommands()))
        cx += g.width * sc + size * gap
    w = cx - size * gap
    x0 = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
    return "".join(f'<path transform="translate({x0 + dx:.1f},{y:.1f}) scale({sc:.5f},{-sc:.5f})" d="{d}" fill="{color}" opacity="{op}"/>'
                   for dx, d in parts), w


def two_lines(a, b):
    for ln in (a, b):
        if J.tw(ln, 26) > TW + 4:
            print("WARNING source line too wide:", ln)
    return J.text(M, H - M - 18, a, 26, MU) + J.text(M, H - M + 20, b, 26, MU)


def region_map(x, y, w, h, lon0, lon1, lat0, lat1):
    """Coast and main lakes only: no modern borders and no modern country names."""
    kx, ky = w / (lon1 - lon0), h / (lat1 - lat0)
    P = lambda lo, la: (x + (lo - lon0) * kx, y + (lat1 - la) * ky)
    s = f'<defs><clipPath id="mp"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath></defs><g clip-path="url(#mp)">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#101A26"/>'
    for name, col in (("coast.json", J.SURF2), ("lakes.json", "#101A26")):
        for f in json.load(open(os.path.join(GEO, name)))["features"]:
            g = f["geometry"]
            for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
                r = poly[0]
                if any(lon0 - 1 < p[0] < lon1 + 1 and lat0 - 1 < p[1] < lat1 + 1 for p in r):
                    q = [(min(max(p[0], lon0 - 3), lon1 + 3), min(max(p[1], lat0 - 3), lat1 + 3)) for p in r]
                    s += '<path d="M' + "L".join("%.1f,%.1f" % P(*p) for p in q) + f'Z" fill="{col}"/>'
    return s, P


# 1 cover ---------------------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bahasa: Arab Utara Purba", "Suara di atas", "batu gurun",
              "Seorang pengembara purba mendoakan sesiapa yang membaca tulisannya.",
              "jabal_ikmah", "Jabal Ikmah, al-‘Ula", op=1.0, size=160, cutout=False, credit="J. Rashad, 2023")

# 2 the inscription ---------------------------------------------------------------------
h, yb, _ = J.headline(330, "Doa untuk anda", "yang membaca", size=116)
top = yb + 46
s1, _ = ona(M + TW - 44, top + 104, "w H y y l D".split(), 74, LI, "end")
s2, _ = ona(M + TW - 44, top + 206, "q r A h k t b".split(), 74, LI, "end")
b = J.panel(M, top, TW, 330) + s1 + s2
b += J.text(M + 44, top + 288, "w ḥyy l-ḏ qr’ h-ktb", 34, T2)
p, yp = J.para(M, top + 330 + 66, "“Semoga panjang umur sesiapa yang membaca tulisan ini.”", 42, T, PW, weight="bold")
p1, yp = J.para(M, yp + 66, "Penulisnya sedang berduka atas dua orang, Mġny dan Ṣ‘d. Dia turut memohon agar "
                "sesiapa yang memadam tulisannya menjadi buta.", 35, T2, PW)
J.check_fit(2, yp, "x")
J.render(SLUG, 2, J.page(2, h + b + p + p1 + two_lines("Sumber: OCIANA, RSIS 126 (tulisan Safa, selatan Syria)", "Bentuk huruf: carta Unicode; bentuk pada batu berbeza")))

# 3 words ----------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Bunyinya dekat", "dengan Arab", size=116)
top, rh = yb + 40, 98
b = J.panel(M, top, TW, 96 + rh * 5)
cs = (M + 44, M + 250, M + 440, M + 575)
for x, s_, c in zip(cs, ("Maksud", "Tulisan", "Ejaan", "Arab al-Quran"), (MU, LI, LI, T2)):
    b += J.text(x, top + 60, s_, 29, c, "bold")
b += f'<line x1="{M + 40}" y1="{top + 84}" x2="{M + TW - 40}" y2="{top + 84}" stroke="{MU}" stroke-width="2" opacity="0.6"/>'
for i, (m, ks, la, ar, qs) in enumerate((("baca", "q r A", "qr’", "iqra’", "96:1"), ("tulisan", "k t b", "ktb", "kitāb", "2:2"), ("anak lelaki", "b n", "bn", "ibn", "19:34"),
                                     ("unta", "A b l", "’bl", "ibil", "88:17"), ("tahun", "s n t", "snt", "sanah", "22:47"))):
    y = top + 154 + i * rh
    b += J.text(cs[0], y, m, 34, T2) + ona(cs[1], y, ks.split(), 50, LI)[0]
    b += J.text(cs[2], y, la, 42, LI, "bold") + J.text(cs[3], y, ar, 42, T, "bold") + J.text(M + TW - 40, y, "QS " + qs, 26, MU, "normal", "end")
p, yp = J.para(M, top + 96 + rh * 5 + 58, "Tulisan Safa ada 28 huruf, semuanya konsonan. Tiada jarak antara kata.", 34, T, PW, weight="bold")
J.check_fit(3, yp, "x")
J.render(SLUG, 3, J.page(3, h + b + p + two_lines("Sumber: OCIANA, Safaitic; RSIS 126, AMAD 1, MSSH 12; al-Quran", "Bentuk huruf: carta Unicode; bentuk pada batu berbeza")))

# 4 who and why ---------------------------------------------------------------------------------
KEY = "azraq_camels"
h, yb, _ = J.headline(325, "Ditulis sambil", "menjaga unta", size=116)
top = yb + 42
ph = J.photo_card(KEY, M, top, TW, 330, (0.0, 0.33, 1.0, 1.0))
p, yp = J.para(M, top + 330 + 56, "Bagi pengembara gurun, hanya batu yang percuma dan banyak untuk ditulis.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Menurut Macdonald, mereka lama bersendirian menjaga haiwan dan mengawasi musuh. Mengukir batu mengisi masa itu.", 35, T2, PW)
p2, yp = J.para(M, yp + 60, "Lebih 36,000 inskripsi Safa sudah direkodkan.", 36, LI, PW, weight="bold")
J.check_fit(4, yp, KEY)
J.render(SLUG, 4, J.page(4, h + ph + p + p1 + p2 + J.sources("Macdonald, History from graffiti (CBRL); OCIANA; AMAD 1", KEY)))

# 5 map --------------------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Satu nama,", "banyak tulisan", size=116)
top, mw, mh = yb + 40, 520, 660
s, P = region_map(M, top, mw, mh, 33.6, 41.4, 25.2, 34.6)
for lon, lat, rx, ry, name in ((37.6, 32.5, 92, 62, "Safa"), (35.75, 29.35, 58, 44, "Hisma")):
    a, b_ = P(lon, lat)
    s += f'<ellipse cx="{a:.0f}" cy="{b_:.0f}" rx="{rx}" ry="{ry}" fill="{AM}" opacity="0.22"/>' + J.text(a, b_ + 10, name, 29, AM, "bold", "middle")
for name, sub, lon, lat, anc in (("Dumah", "", 39.88222, 29.80321, "middle"), ("Tayma", "", 38.5, 27.63, "start"), ("Dadan", "al-‘Ula", 37.92, 26.63, "end")):
    a, b_ = P(lon, lat)
    dx, dy = {"middle": (0, -22), "start": (20, 9), "end": (-20, 4)}[anc]
    s += f'<circle cx="{a:.1f}" cy="{b_:.1f}" r="9" fill="{LI}"/>' + J.text(a + dx, b_ + dy, name, 29, LI, "bold", anc)
    if sub:
        s += J.text(a + dx, b_ + dy + 30, sub, 24, T2, "normal", anc)
a, b_ = P(34.75, 26.2)
s += J.text(a, b_, "Laut", 24, BL, "normal", "middle") + J.text(a, b_ + 30, "Merah", 24, BL, "normal", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{mw}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
X, XW = M + mw + 34, TW - mw - 40
p, yp = J.para(X, top + 30, "“Arab Utara Purba” ialah nama bagi sekumpulan tulisan.", 33, T, XW, weight="bold")
g1 = J.text(X, yp + 64, "Di oasis", 32, LI, "bold")
p1, yp = J.para(X, yp + 108, "Dadan, Tayma dan Dumah", 32, T2, XW)
g2 = J.text(X, yp + 64, "Di gurun", 32, AM, "bold")
p2, yp = J.para(X, yp + 108, "Safa, Hisma dan “Thamudik”", 32, T2, XW)
p3, yp = J.para(X, yp + 64, "Dari awal alaf pertama SM hingga mungkin abad ke-5\u00a0M.", 32, T2, XW)
J.check_fit(5, max(yp, top + mh), "x")
J.render(SLUG, 5, J.page(5, h + s + p + g1 + p1 + g2 + p2 + p3 + two_lines(
    "Sumber: OCIANA, Ancient North Arabian. Kawasan jingga: anggaran", "Peta: pantai hari ini · Natural Earth; titik: Pleiades")))

# 6 Dadan --------------------------------------------------------------------------------------------
KEY = "jabal_ikmah"
h, yb, _ = J.headline(330, "Perpustakaan", "di lereng gunung", size=112)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 400, (0.36, 0.2, 0.92, 0.8))
p, yp = J.para(M, top + 400 + 60, "Jabal Ikmah, dekat Dadan, digelar “perpustakaan terbuka”: lebih 300 inskripsi.", 38, T, PW, weight="bold")
p1, yp = J.para(M, yp + 62, "Kebanyakannya dari separuh kedua alaf pertama SM. Sejak 2023, ia tersenarai dalam Memory of the World UNESCO.", 35, T2, PW)
J.check_fit(6, yp, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + p1 + J.sources("World Archaeology 121 (2023); World History Encyclopedia", KEY)))

# 7 Tayma ----------------------------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Raja Babylon", "di Tayma", size=120)
top = yb + 48
q, yq = J.para(M + 44, top + 82, "“Aku Mrdn, hamba Nabonidus, raja Babylon. Aku datang bersama ketua pegawai, Kyt …”", 44, T, TW - 88, weight="bold")
s1, _ = ona(M + TW - 44, yq + 104, "n b n d _ m l k _ b b l".split(), 62, LI, "end")
b = J.panel(M, top, TW, yq + 190 - top) + q + s1 + J.text(M + 44, yq + 158, "nbnd mlk bbl: Nabonidus, raja Babylon", 31, T2)
p, yp = J.para(M, yq + 190 + 66, "Nabonidus ialah raja terakhir Babylon. Pada pertengahan abad ke-6 SM, dia menetap di oasis Tayma sekitar sepuluh tahun.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 62, "Batu gurun menyimpan nama orang bawahannya.", 35, T2, PW)
J.check_fit(7, yp, "x")
J.render(SLUG, 7, J.page(7, h + b + p + p1 + two_lines("Sumber: OCIANA, Esk. 169 (satu huruf pada “hamba” tidak jelas);", "Kootstra, The Taymanitic Onomasticon. Bentuk huruf: carta Unicode")))

# 8 Thamudic ----------------------------------------------------------------------------------------------
h, yb, _ = J.headline(340, "“Thamudik” bukan", "tulisan Thamud", size=108)
r, yr = J.num_rows(yb + 50, [
    ("Nama ciptaan sarjana", "Diberi pada abad ke-19 kepada inskripsi yang belum dikaji dengan teliti."),
    ("Tidak merujuk kepada penulisnya", "Nama itu tidak bermaksud kaum Thamud yang mengukirnya."),
    ("Bukan satu tulisan", "Contohnya bertaburan dari selatan Syria hingga ke Yaman."),
], size=37, sub_size=31)
p, yp = J.para(M, yr + 62, "Sebahagiannya masih menunggu untuk dikaji.", 36, T, PW, weight="bold")
J.check_fit(8, yp)
J.render(SLUG, 8, J.page(8, h + r + p + J.sources("OCIANA (Ohio State University), Thamudic")))

# 9 is it Arabic ---------------------------------------------------------------------------------------------
h, yb, _ = J.headline(315, "Adakah ini", "bahasa Arab?", size=116)
p0 = J.text(M, yb + 62, "Pandangan Al-Jallad (2018):", 34, T2)
top = yb + 90
b, y0 = "", top
for t, d, c in (("Safa dan Hisma", "Tergolong dalam bahasa Arab.", LI), ("Dadan", "Bahasa utamanya serumpun, tetapi bukan Arab.", "#A5DDAF"),
                ("Tayma", "Di luar kelompok Arab.", "#C9B8F5"), ("“Thamudik”", "Bukan satu bahasa; kebanyakannya belum dikelaskan.", AM)):
    b += J.panel(M, y0, TW, 122) + f'<rect x="{M + 28}" y="{y0 + 30}" width="8" height="66" rx="4" fill="{c}"/>'
    b += J.text(M + 60, y0 + 56, t, 36, T, "bold") + J.text(M + 60, y0 + 98, d, 31, T2)
    y0 += 132
p, yp = J.para(M, y0 + 42, "Pandangan lain: menurut Macdonald, bahasa Safa berkait dengan Arab, tetapi berbeza.", 34, T, PW, weight="bold")
J.check_fit(9, yp, "x")
J.render(SLUG, 9, J.page(9, h + p0 + b + p + two_lines("Sumber: Al-Jallad, What is Ancient North Arabian?, hlm. 17–28;", "Macdonald, dipetik The Jordan Times")))

# 10 Pompeii ----------------------------------------------------------------------------------------------------
KEY = "pompeii_jupiter"
h, yb, _ = J.headline(325, "Dari gurun Syria", "ke Pompeii", size=112)
top = yb + 42
ph = J.photo_card(KEY, M, top, TW, 370, (0.05, 0.1, 0.95, 0.92))
p, yp = J.para(M, top + 370 + 60, "Di lorong teater Pompeii, Itali, ada sembilan kelompok grafiti dalam tulisan Safa.", 38, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Menurut hujah Kyle Helms, penulisnya pengembara gurun yang menyertai tentera Rom, lalu mara ke Itali "
                "bersama Legio III Gallica demi menaikkan Vespasian sebagai maharaja.", 35, T2, PW)
J.check_fit(10, yp, KEY)
J.render(SLUG, 10, J.page(10, h + ph + p + p1 + J.sources("Helms, Journal of Roman Studies 111 (2021)", KEY)))

# 11 CTA ------------------------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bahasa Arab Utara Purba", J.globe(900, 1250, 380, 0.45))
