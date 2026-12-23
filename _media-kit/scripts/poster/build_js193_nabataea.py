"""JS193 carousel "Nabataea: pembina kota Petra" (Kisah Bangsa 6, 6 Feb 2027).

python3 build_js193_nabataea.py <out_dir> <geo_dir>
geo_dir: Natural Earth 10m files (public domain), same names as in build_js189_kanaan.py.
Site coordinates: Supabase geo (UNESCO): Petra, Hegra, al-Bad'; UNESCO list no. 20: Damascus.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
GEO = sys.argv[2] if len(sys.argv) > 2 else "."
SLUG, N = "js193-nabataea", 11
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL, AM = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF", "#F1BC62"
PW = TW - 16


def two_lines(a, b):
    for ln in (a, b):
        if J.tw(ln, 26) > TW + 4:
            print("WARNING source line too wide:", ln)
    return J.text(M, H - M - 18, a, 26, MU) + J.text(M, H - M + 20, b, 26, MU)


def region_map(x, y, w, h, lon0, lon1, lat0, lat1):
    """Coast, main lakes and the Nile only: no modern borders and no modern country names."""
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


# 1 cover ------------------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bangsa: Nabataea", "Dulu dilarang", "membina rumah",
              "Kemudian, bangsa ini memahat kota Petra pada tebing batu.",
              "petra_khazneh", "Khazneh, Petra", op=0.95, size=132, cutout=False, credit="c. 1898–1914")

# 2 the ban ------------------------------------------------------------------------
KEY = "nabataea_camel"
h, yb, _ = J.headline(335, "Rumah boleh", "membawa maut", size=116)
top = yb + 46
ph = J.photo_card(KEY, M, top, 350, 440, (0.12, 0.3, 0.88, 0.9))
p, yp = J.para(M + 386, top + 36, "Penulis Yunani, Diodorus, mencatat adat orang Nabataea:", 34, T2, TW - 402)
rows = ""
for i, t in enumerate(("Tidak menanam bijirin", "Tidak menanam pokok buah", "Tidak meminum arak", "Tidak membina rumah")):
    yy = yp + 66 + i * 58
    rows += f'<path d="M{M+390},{yy-20} l18,18 m0,-18 l-18,18" stroke="{AM}" stroke-width="5" stroke-linecap="round"/>' + J.text(M + 428, yy, t, 33, T, "bold")
top += 440 + 28
q, yq = J.para(M + 40, top + 64, "Hukuman bagi pelanggar ialah mati. Pada mereka, sesiapa yang memiliki semua itu "
               "mudah dipaksa tunduk kepada pihak berkuasa.", 34, T, TW - 80)
b = J.panel(M, top, TW, yq + 42 - top) + q
J.check_fit(2, yq + 42, KEY)
J.render(SLUG, 2, J.page(2, h + ph + p + rows + b + J.sources("Diodorus Siculus, 19.94", KEY)))

# 3 hidden cistern (drawn cross-section) ----------------------------------------------
h, yb, _ = J.headline(325, "Air yang", "disembunyikan", size=112)
top, ch = yb + 40, 384
cx, gy = M + TW / 2, top + 96
s = f'<defs><clipPath id="cs"><rect x="{M}" y="{top}" width="{TW}" height="{ch}" rx="28"/></clipPath></defs><g clip-path="url(#cs)">'
s += f'<rect x="{M}" y="{top}" width="{TW}" height="{ch}" fill="{J.SURF}"/><rect x="{M}" y="{gy}" width="{TW}" height="{ch}" fill="#5A4636"/>'
for k, (dy, op) in enumerate(((70, .35), (150, .25), (235, .3))):
    s += f'<path d="M{M},{gy+dy} C{M+260},{gy+dy-26} {M+560},{gy+dy+30} {M+TW},{gy+dy-8}" stroke="#7A6250" stroke-width="6" fill="none" opacity="{op}"/>'
cav = f'M{cx-26},{gy} L{cx-26},{gy+48} C{cx-60},{gy+80} {cx-250},{gy+90} {cx-290},{gy+264} L{cx+290},{gy+264} C{cx+250},{gy+90} {cx+60},{gy+80} {cx+26},{gy+48} L{cx+26},{gy} Z'
s += f'<path d="{cav}" fill="#141A22" stroke="#D9CDBD" stroke-width="7"/>'
s += f'<defs><clipPath id="cv"><path d="{cav}"/></clipPath></defs><rect x="{cx-300}" y="{gy+140}" width="600" height="130" fill="{BL}" opacity="0.55" clip-path="url(#cv)"/>'
s += f'<rect x="{cx-44}" y="{gy-12}" width="88" height="20" rx="6" fill="#7A6250"/>'
s += J.text(cx + 66, gy - 28, "mulut kecil, ditutup rata", 28, T) + J.text(cx, gy + 214, "air hujan", 32, T, "bold", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{TW}" height="{ch}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
p, yp = J.para(M, top + ch + 58, "Mereka menggali takungan bawah tanah yang semakin luas ke dalam. Tandanya hanya mereka yang tahu.", 35, T, PW, weight="bold")
p1, yp = J.para(M, yp + 58, "Apabila musuh datang, mereka berundur ke padang pasir. Sekitar 312 SM, Antigonus I, bekas jeneral Iskandar Agung, gagal menakluk wilayah mereka.", 33, T2, PW)
J.check_fit(3, yp, "x")
J.render(SLUG, 3, J.page(3, h + s + p + p1 + two_lines("Sumber: Diodorus Siculus, 19.94 (Livius); The Met, Nabataean Kingdom", "Ilustrasi: Jejak Samawi, berdasarkan huraian Diodorus")))

# 4 map -----------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Dari padang pasir", "ke jalan dagang", size=100)
top, mw, mh = yb + 40, 490, 660
s, P = region_map(M, top, mw, mh, 32.2, 40.2, 25.0, 34.6)
for name, sub, lon, lat, dx, dy, anc, hot in (
        ("Damsyik", "", 36.3064, 33.5114, 20, 9, "start", 0), ("Petra", "ibu kota", 35.4433, 30.3306, 20, 4, "start", 1),
        ("al-Bad‘", "", 35.0147, 28.4747, 20, 9, "start", 0), ("al-Hijr", "Hegra", 37.955, 26.7836, 20, 4, "start", 0)):
    a, b_ = P(lon, lat)
    s += f'<circle cx="{a:.1f}" cy="{b_:.1f}" r="9" fill="{LI if hot else T}"/>' + J.text(a + dx, b_ + dy, name, 29, LI if hot else T, "bold", anc)
    if sub:
        s += J.text(a + dx, b_ + dy + 30, sub, 24, T2, "normal", anc)
a, b_ = P(35.35, 26.0)
s += J.text(a, b_, "Laut Merah", 24, BL, "normal", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{mw}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
X, XW = M + mw + 36, TW - mw - 44
p, yp = J.para(X, top + 30, "Bangsa Arab purba ini asalnya pengembara di utara Tanah Arab.", 33, T, XW, weight="bold")
g = J.text(X, yp + 66, "Melalui Petra:", 30, MU)
yy = yp + 66
for t, c in (("Kemenyan Arab", AM), ("Sutera China", "#F5A9CB"), ("Rempah India", "#F38C75")):
    yy += 56
    g += f'<circle cx="{X+10}" cy="{yy-11}" r="9" fill="{c}"/>' + J.text(X + 34, yy, t, 33, T, "bold")
p1, yp = J.para(X, yy + 66, "Pada zaman Aretas III, kerajaan ini sampai ke Damsyik buat seketika.", 32, T2, XW)
J.check_fit(4, max(yp, top + mh), "x")
J.render(SLUG, 4, J.page(4, h + s + p + g + p1 + two_lines(
    "Sumber: The Met, Nabataean Kingdom and Petra; UNESCO no. 326", "Peta: pantai hari ini · Natural Earth; titik: UNESCO, data Jejak Samawi")))

# 5 Petra ----------------------------------------------------------------------------------
KEY = "petra_khazneh_side"
h, yb, _ = J.headline(330, "Kota yang", "dipahat", size=120)
top = yb + 44
ph = J.photo_card(KEY, M, top, 430, 590, (0.2, 0.12, 0.92, 0.98))
X, XW = M + 466, TW - 480
p, yp = J.para(X, top + 36, "Petra separuh dibina, separuh dipahat pada batu.", 37, T, XW, weight="bold")
p1, yp = J.para(X, yp + 62, "Nama lamanya Raqmu. Makam dan monumennya dipahat dari atas ke bawah.", 34, T2, XW)
p2, yp = J.para(X, yp + 62, "Kemuncak Petra: zaman Aretas IV, 9 SM–40\u00a0M.", 34, T2, XW)
J.check_fit(5, max(yp, top + 590), KEY)
J.render(SLUG, 5, J.page(5, h + ph + p + p1 + p2 + J.sources("The Met; UNESCO no. 326; AMNH, Building at Petra", KEY)))

# 6 water ------------------------------------------------------------------------------------
KEY = "petra_canal"
h, yb, _ = J.headline(330, "Air mengalir", "di celah batu", size=112)
top = yb + 44
ph = J.photo_card(KEY, M + TW - 400, top, 400, 600, (0.0, 0.28, 1.0, 1.0))
XW = TW - 440
p, yp = J.para(M, top + 36, "Kemahiran menyimpan air dibawa ke kota.", 37, T, XW, weight="bold")
y0 = yp + 24
for i, (t, d) in enumerate((("Saluran", "dipahat di sepanjang laluan Siq"), ("Paip", "ditanam di bawah tanah"),
                            ("Takungan", "kedap air, terlindung daripada musuh"), ("Terowong", "mengalihkan air hujan bermusim"))):
    y0 += 52
    g = J.text(M, y0, t, 34, LI, "bold")
    d_, y0 = J.para(M, y0 + 42, d, 31, T2, XW)
    p += g + d_
    y0 += 14
J.check_fit(6, max(y0, top + 600), KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + J.sources("AMNH, Building at Petra; UNESCO no. 326", KEY)))

# 7 Kamkam -------------------------------------------------------------------------------------
KEY = "hegra_tombs"
h, yb, _ = J.headline(325, "Makam milik", "dua wanita", size=112)
top = yb + 42
ph = J.photo_card(KEY, M, top, TW, 330, (0.0, 0.34, 1.0, 1.0))
p, yp = J.para(M, top + 330 + 54, "Di al-Hijr (Hegra), Kamkam dan anak perempuannya, Kulaybat, membina makam untuk diri dan keturunan mereka.", 35, T, PW, weight="bold")
q, yq = J.para(M + 40, yp + 30 + 56, "Inskripsinya mengutuk dan mendenda sesiapa yang menjual makam itu atau mengeluarkan jasad di dalamnya. "
               "Tarikhnya sekitar 1 SM/1 M.", 33, T2, TW - 80)
b = J.panel(M, yp + 30, TW, yq + 36 - yp - 30) + q
J.check_fit(7, yq + 38, KEY)
J.render(SLUG, 7, J.page(7, h + ph + p + b + J.sources("Livius, Nabataean Inscriptions. Gambar umum al-Hijr", KEY)))

# 8 al-Hijr and Madyan ----------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Tempat sama,", "zaman berbeza", size=108)
top = yb + 40


def place(top, ref, a, b):
    sp, sw, sh = J.source_pill(M + 40, top + 30, "quran")
    q, y = J.para(M + 40, top + 132, a, 34, T, TW - 80, weight="bold")
    q1, y = J.para(M + 40, y + 54, b, 33, T2, TW - 80)
    return J.panel(M, top, TW, y + 36 - top) + sp + J.text(M + 40 + sw + 24, top + 64, ref, 30, MU) + q + q1, y + 36


b1, y1 = place(top, "QS al-Hijr 15:80–82", "Al-Quran menyebut penduduk al-Hijr yang memahat rumah pada gunung.",
               "Makam berhias Nabataea yang ada di sana hari ini bertarikh abad ke-1 SM hingga ke-1 M.")
b2, y2 = place(y1 + 24, "QS al-A‘raf 7:85", "Syu‘aib a.s. diutus kepada penduduk Madyan.",
               "Oasis al-Bad‘ dikenal pasti sebagai Madyan. Makam batunya juga Nabataea, dari zaman yang jauh lebih lewat.")
J.check_fit(8, y2, "x")
J.render(SLUG, 8, J.page(8, h + b1 + b2 + two_lines("Sumber: al-Quran; UNESCO no. 1293;", "Kementerian Kebudayaan Perancis, Al-Bad‘")))

# 9 script --------------------------------------------------------------------------------------------
h, yb, _ = J.headline(325, "Warisan pada", "huruf Arab", size=112)
r, yr = J.num_rows(yb + 42, [
    ("Menulis dalam bahasa Aram", "Bahasa Arab kebanyakannya hanya dituturkan."),
    ("Tulisan Nabataea", "Berkembang daripada tulisan Aram Imperial."),
    ("Digunakan untuk bahasa Arab", "Bahasa yang mereka tuturkan mula ditulis."),
], size=35, sub_size=29)
ar, aw, ah = J.arabic(M + TW - 40, yr + 44, "العربية", 96, LI, "end")
p, yp = J.para(M + 40, yr + 20 + 66, "Daripadanya lahir tulisan Arab yang kita kenali hari ini.", 35, T, 540, weight="bold")
pb = max(yp + 40, yr + 44 + ah + 24)
b = J.panel(M, yr + 20, TW, pb - yr - 20)
J.check_fit(9, pb)
J.render(SLUG, 9, J.page(9, h + r + b + p + ar + J.sources("OCIANA (Ohio State University), Aramaic")))

# 10 end ------------------------------------------------------------------------------------------------
KEY = "petra_siq"
h, yb, _ = J.headline(330, "Kota yang", "ditinggalkan", size=112)
top = yb + 44
ph = J.photo_card(KEY, M, top, 380, 600, (0.12, 0.02, 0.88, 1.0))
X, XW, y0, p = M + 420, TW - 436, top + 6, ""
for yr_, d in (("106 M", "Rom di bawah Trajan menjadikan kerajaan ini wilayah Arabia."),
               ("Kemudian", "Laluan dagang beralih ke utara dan ke laut."),
               ("363 M", "Gempa bumi merosakkan bangunan dan sistem air."),
               ("c. 700 M", "Hanya sedikit penduduk yang tinggal.")):
    p += J.text(X, y0 + 34, yr_, 38, LI, "bold")
    d_, y0 = J.para(X, y0 + 80, d, 32, T, XW)
    p += d_
    y0 += 30
J.check_fit(10, max(y0 - 30, top + 600), KEY)
J.render(SLUG, 10, J.page(10, h + ph + p + J.sources("The Met; AMNH, Building at Petra", KEY)))

# 11 CTA ----------------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bangsa Nabataea", J.globe(900, 1250, 380, 0.45))
