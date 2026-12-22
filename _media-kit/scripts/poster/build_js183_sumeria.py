"""JS183 carousel "Sumeria: antara bangsa terawal menulis" (Kisah Bangsa 1, 2 Jan 2027).

python3 build_js183_sumeria.py <out_dir> <rivers.json>
rivers.json = ne_10m_rivers_lake_centerlines.geojson, Natural Earth, public domain
(raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/).
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
RIVERS = sys.argv[2] if len(sys.argv) > 2 else "rivers.json"
SLUG, N = "js183-sumeria", 9
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF"
PW = TW - 16


def two_sources(src, img):
    """Source + a hand-written credit line, for slides with two photos or a map."""
    for ln in (src, img):
        if J.tw(ln, 26) > TW + 4:
            print("WARNING source line too wide:", ln)
    return J.text(M, H - M - 18, src, 26, MU) + J.text(M, H - M + 20, img, 26, MU)


def city_map(x, y, w, h, lon0, lon1, lat0, lat1):
    """Southern Iraq: land, Gulf, rivers (today's course) and the city-states."""
    ky = h / (lat1 - lat0)
    kx = w / (lon1 - lon0)
    P = lambda lo, la: (x + (lo - lon0) * kx, y + (lat1 - la) * ky)
    s = f'<defs><clipPath id="mp"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath></defs><g clip-path="url(#mp)">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#101A26"/>'
    for c in json.load(open(os.path.join(J.ASSETS, "countries110.json"))):
        g = c["geom"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            ring = poly[0]
            if not any(lon0 - 14 < a < lon1 + 14 and lat0 - 12 < b < lat1 + 12 for a, b in ring):
                continue
            d = "M" + "L".join("%.1f,%.1f" % P(a, b) for a, b in ring) + "Z"
            iraq = c["name"] == "Iraq"
            s += f'<path d="{d}" fill="{J.SURF2 if iraq else J.SURF}" stroke="{J.LINE}" stroke-width="2"/>'
    for f in json.load(open(RIVERS))["features"]:
        n = str(f["properties"].get("name"))
        if not any(k in n for k in ("Tigris", "Euphrates", "Shatt al Arab", "Furat")) or not f["geometry"]:
            continue
        g = f["geometry"]
        for ln in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            pts = " ".join("%.1f,%.1f" % P(a, b) for a, b, *_ in ln)
            s += f'<polyline points="{pts}" fill="none" stroke="{BL}" stroke-width="4" opacity="0.75" stroke-linejoin="round"/>'
    return s, P


# 1 cover -----------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bangsa: Sumeria", "Antara bangsa", "terawal menulis",
              "Bukan bermula dengan kisah raja, tetapi catatan ekonomi seperti agihan bijirin.",
              "sumer_worshiper", "Arca pemuja Sumeria", x=270, y=-60, h=1160, size=150,
              credit="Eshnunna, c. 2900–2600 SM")

# 2 map ---------------------------------------------------------------------
h, yb, _ = J.headline(340, "Tanah di antara", "dua sungai", size=108)
top, mh = yb + 46, 420
s, P = city_map(M, top, TW, mh, 42.9, 49.1, 29.75, 32.95)
for name, lon, lat, dx, dy, anc, hot in (
        ("Kish", 44.5949, 32.5455, 20, 10, "start", 0), ("Nippur", 45.23056, 32.12676, 20, -10, "start", 0),
        ("Lagash", 46.4097, 31.4193, 20, 10, "start", 0), ("Uruk", 45.6391, 31.3234, 0, -28, "middle", 1),
        ("Ur", 46.1063, 30.9607, 0, 46, "middle", 0)):
    a, b = P(lon, lat)
    if hot:
        s += f'<circle cx="{a}" cy="{b}" r="22" fill="{LI}" opacity="0.2"/>'
    s += f'<circle cx="{a}" cy="{b}" r="10" fill="{LI if hot else T}"/>'
    s += J.text(a + dx, b + dy, name, 34 if hot else 30, LI if hot else T, "bold", anc)
a, b = P(48.0, 32.3)
s += J.text(a, b, "Sungai Tigris", 26, BL, "normal", "middle")
a, b = P(44.0, 31.0)
s += J.text(a, b, "Sungai Furat", 26, BL, "normal", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{TW}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
p, yp = J.para(M, top + mh + 62, "Sumeria: selatan Mesopotamia, kini selatan Iraq.", 34, T2, PW)
p2, yp = J.para(M, yp + 62, "Ia himpunan negara kota. Pada alaf ke-3 SM, sekurang-kurangnya "
                "sedozen kota besar berdiri merdeka.", 34, T2, PW)
J.check_fit(2, yp, "x")
J.render(SLUG, 2, J.page(2, h + s + p + p2 + two_sources(
    "Sumber: Such-Gutiérrez, National Geographic (2023)", "Peta: laluan sungai dan sempadan hari ini · Natural Earth")))

# 3 Uruk -----------------------------------------------------------------------
KEY = "sumer_tablet_emmer"
h, yb, _ = J.headline(350, "Kota yang terlalu", "besar untuk diingat", size=112)
p, yp = J.para(M, yb + 80, "Sekitar 3200 SM, Uruk ialah penempatan terbesar di selatan Mesopotamia, "
               "mungkin juga di dunia.", 36, T2, PW)
top, s = yp + 46, 320
ph = J.photo_card(KEY, M, top, s, s, (0.10, 0.28, 0.90, 0.72))
b = J.panel(M + s + 24, top, TW - s - 24, s)
b += J.text(M + s + 68, top + 150, "250 hektar", 88, LI, "bold")
b += J.text(M + s + 68, top + 216, "anggaran keluasan", 32, T2) + J.text(M + s + 68, top + 260, "kota Uruk", 32, T2)
p2, yp = J.para(M, top + s + 66, "Kuil-kuil besarnya menerima dan mengagihkan hasil. Semua itu perlu direkodkan.",
                36, T, PW, weight="bold")
J.check_fit(3, yp, KEY)
J.render(SLUG, 3, J.page(3, h + p + ph + b + p2 + J.sources("The Met, Uruk: The First City; The Origins of Writing", KEY)))

# 4 barley ------------------------------------------------------------------------
KEY = "sumer_tablet_barley"
h, yb, _ = J.headline(340, "Bukan puisi,", "tetapi barli", size=120)
top, ph_h = yb + 46, 430
ph = J.photo_card(KEY, M, top, 430, ph_h, (0.18, 0.29, 0.82, 0.71))
bx, bw = M + 454, TW - 454
b = J.panel(bx, top, bw, ph_h)
b += J.text(bx + 40, top + 72, "Cara membacanya", 32, LI, "bold")
q1, y1 = J.para(bx + 40, top + 130, "Bulatan = angka", 32, T, bw - 70, weight="bold")
q2, y2 = J.para(bx + 40, y1 + 62, "Lukisan ringkas = perkara yang dicatat", 32, T, bw - 70, weight="bold")
q3, y3 = J.para(bx + 40, y2 + 62, "Saiz sebenar tablet ini: 5.4 × 6 cm.", 32, T2, bw - 70)
p, yp = J.para(M, top + ph_h + 66, "Tablet tanah liat ini kemungkinan besar merekodkan agihan bijirin oleh sebuah "
               "kuil besar. Tulisan terawal kebanyakannya mencatat urusan ekonomi.", 36, T2, PW)
J.check_fit(4, max(yp, y3), KEY)
J.render(SLUG, 4, J.page(4, h + ph + b + q1 + q2 + q3 + p + J.sources("The Met, laman koleksi no. objek 329081 dan 327385", KEY)))

# 5 pictures to wedges ---------------------------------------------------------------
h, yb, _ = J.headline(340, "Daripada lukisan", "kepada baji", size=112)
top, cw = yb + 46, (TW - 84) / 2
ph = J.photo_card("sumer_tablet_malt", M, top, cw, 290, (0.10, 0.28, 0.90, 0.72))
ph += J.photo_card("sumer_tablet_knives", M + cw + 84, top, cw, 290, (0.24, 0.10, 0.74, 0.90))
ph += J.text(W / 2, top + 163, "→", 56, LI, "bold", "middle")
for x, a, c, col in ((M, "Lukisan", "sekitar 3100–2900 SM", T), (M + cw + 84, "Tulisan paku", "sekitar 2600–2350 SM", LI)):
    ph += J.text(x + cw / 2, top + 342, a, 38, col, "bold", "middle") + J.text(x + cw / 2, top + 384, c, 28, T2, "normal", "middle")
p, yp = J.para(M, top + 450, "Lama-kelamaan, lukisan diganti dengan tanda berbentuk baji. Hujung batang buluh "
               "ditekan pada tanah liat yang masih lembap.", 35, T2, PW)
p2, yp = J.para(M, yp + 62, "Dengan tulisan inilah kemudiannya dicatat urusan agama, politik, sastera dan ilmu.", 35, T, PW, weight="bold")
J.check_fit(5, yp, "x")
J.render(SLUG, 5, J.page(5, h + ph + p + p2 + two_sources(
    "Sumber: The Met, The Origins of Writing", "Gambar: tablet malt dan barli; tablet pisau tembaga · The Met (CC0)")))

# 6 who were they ------------------------------------------------------------------------
h, yb, _ = J.headline(360, "Siapakah", "orang Sumeria?", size=120)
r, yr = J.num_rows(yb + 60, [
    ("“Orang berkepala hitam”", "Gelaran rakyat dalam puisi Raja Shulgi dari Ur."),
    ("Bahasa tanpa saudara", "Tidak berkaitan dengan mana-mana bahasa lain yang diketahui."),
    ("Penulis pertama dunia?", "Pandangan paling popular mengaitkan tablet terawal Uruk dengan orang Sumeria, "
     "tetapi belum semua sarjana bersetuju."),
], size=38, sub_size=31)
J.check_fit(6, yr)
J.render(SLUG, 6, J.page(6, h + r + J.sources("ETCSL 2.4.2.01; Britannica; The Met, The Origins of Writing")))

# 7 fall of Ur ------------------------------------------------------------------------------
KEY = "ur_headdress"
h, yb, _ = J.headline(340, "Kotanya jatuh,", "tulisannya kekal", size=108)
top = yb + 46
ph = J.photo_card(KEY, M, top, TW, 390, (0, 0.07, 1, 0.80))
p, yp = J.para(M, top + 454, "Sekitar 2004 SM, orang Elam menakluk kota Ur dan menawan raja terakhirnya.", 36, T2, PW)
p2, yp = J.para(M, yp + 66, "Bahasa Akkadia mengambil tempat bahasa Sumeria dalam pertuturan. Namun bahasa "
                "Sumeria terus ditulis hampir hingga awal Masihi.", 36, T, PW, weight="bold")
J.check_fit(7, yp, KEY)
J.render(SLUG, 7, J.page(7, h + ph + p + p2 + J.sources("Such-Gutiérrez, National Geographic (2023); Britannica", KEY)))

# 8 sixty -----------------------------------------------------------------------------------
h, yb, _ = J.headline(350, "Jejaknya ada", "pada jam anda", size=120)
top = yb + 54
b = J.panel(M, top, TW, 210)
b += J.text(M + 48, top + 148, "60", 140, LI, "bold")
q, _ = J.para(M + 260, top + 88, "Orang Sumeria menggunakan asas kiraan 60. Hari ini, sejam ada 60 minit.", 34, T, TW - 300)
top += 234
steps = [("Sumeria", "asas kiraan 60"), ("Babylon", "mewarisi asas kiraan itu"),
         ("Ptolemy dari Iskandariah", "darjah dibahagi kepada 60 bahagian"),
         ("Al-Biruni, sekitar 1000 M", "mengira masa bulan baharu dalam jam, minit dan saat")]
rh = 86
b += J.panel(M, top, TW, rh * len(steps) + 44)
for i, (a, d) in enumerate(steps):
    y = top + 64 + i * rh
    if i < len(steps) - 1:
        b += f'<line x1="{M + 58}" y1="{y}" x2="{M + 58}" y2="{y + rh}" stroke="{MU}" stroke-width="3" opacity="0.6"/>'
    b += f'<circle cx="{M + 58}" cy="{y}" r="13" fill="{LI if i == 3 else T}"/>'
    b += J.text(M + 104, y - 1, a, 32, T, "bold") + J.text(M + 104, y + 36, d, 28, T2)
end = top + rh * len(steps) + 44
J.check_fit(8, end, "x")
J.render(SLUG, 8, J.page(8, h + b + q + two_sources(
    "Sumber: O’Connor & Robertson, MacTutor; Coolman, Live Science;", "al-Biruni, Chronology, terj. Sachau (1879), hlm. 147–149")))

# 9 CTA -------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bangsa Sumeria", J.globe(900, 1250, 380, 0.45))
