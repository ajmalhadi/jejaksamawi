"""JS191 carousel "Hyksos: raja asing di bumi Mesir" (Kisah Bangsa 5, 30 Jan 2027).

python3 build_js191_hyksos.py <out_dir> <geo_dir>
geo_dir: Natural Earth 10m files (public domain), same names as in build_js189_kanaan.py.
Site coordinates: Pleiades 727080 (Avaris), 736963 (Memphis), 756588 (Cusae), 786017 (Thebes).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
GEO = sys.argv[2] if len(sys.argv) > 2 else "."
SLUG, N = "js191-hyksos", 11
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF"
PW = TW - 16


def two_lines(a, b):
    for ln in (a, b):
        if J.tw(ln, 26) > TW + 4:
            print("WARNING source line too wide:", ln)
    return J.text(M, H - M - 18, a, 26, MU) + J.text(M, H - M + 20, b, 26, MU)


def white_ghost(key, x, y, h, op=0.8, cutout=True):
    """Like J.photo_ghost, for a subject on a white backdrop: backdrop removed, own colours kept."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    im = J._open_photo(key)
    w = int(h * im.width / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    fl = im.copy()
    for c in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        ImageDraw.floodfill(fl, c, (255, 0, 255), thresh=60)
    bg = (np.asarray(fl) == (255, 0, 255)).all(axis=2)
    mask = Image.fromarray(((~bg) * 255).astype("uint8")).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6))
    yy = np.mgrid[0:h, 0:w][0]
    a = np.asarray(mask, float) * op * np.clip((0.99 - yy / h) / 0.3, 0, 1)
    rgba = np.dstack([np.asarray(im), a.astype("uint8")]).astype("uint8")
    return J._embed(Image.fromarray(rgba, "RGBA"), x, y, w, h, "PNG")


def region_map(x, y, w, h, lon0, lon1, lat0, lat1):
    """Coast and the Nile only: no modern borders and no modern country names."""
    kx, ky = w / (lon1 - lon0), h / (lat1 - lat0)
    P = lambda lo, la: (x + (lo - lon0) * kx, y + (lat1 - la) * ky)
    s = f'<defs><clipPath id="mp"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath></defs><g clip-path="url(#mp)">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#101A26"/>'
    for f in json.load(open(os.path.join(GEO, "coast.json")))["features"]:
        g = f["geometry"]
        for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            r = poly[0]
            if any(lon0 - 1 < p[0] < lon1 + 1 and lat0 - 1 < p[1] < lat1 + 1 for p in r):
                q = [(min(max(p[0], lon0 - 3), lon1 + 3), min(max(p[1], lat0 - 3), lat1 + 3)) for p in r]
                s += '<path d="M' + "L".join("%.1f,%.1f" % P(*p) for p in q) + f'Z" fill="{J.SURF2}"/>'
    for f in json.load(open(os.path.join(GEO, "rivers.json")))["features"]:
        g = f["geometry"]
        if not g or f["properties"].get("name") not in ("Nile", "Rosetta Branch", "Damietta Branch"):
            continue
        for ln in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            s += ('<polyline points="' + " ".join("%.1f,%.1f" % P(p[0], p[1]) for p in ln)
                  + f'" fill="none" stroke="{BL}" stroke-width="4" opacity="0.75"/>')
    return s, P


# 1 cover ------------------------------------------------------------------------
J.photo_ghost = white_ghost
J.cover_photo(SLUG, "Kisah Bangsa: Hyksos", "Raja asing di", "bumi Mesir",
              "Siapakah Hyksos, raja dari luar yang memerintah utara Mesir?",
              "hyksos_khayan", "Skarab raja Hyksos, Khayan", x=430, y=70, h=700, op=0.95, size=150, credit="c. 1620–1581 SM")

# 2 name ---------------------------------------------------------------------------
KEY = "hyksos_ring"
h, yb, _ = J.headline(340, "Hyksos ialah", "nama raja", size=124)
top = yb + 48
ph = J.photo_card(KEY, M, top, 340, 380, (0.2, 0.14, 0.82, 0.8))
p, yp = J.para(M + 376, top + 36, "Asalnya sebutan Mesir, heqa khasut: “penguasa negeri asing”.", 36, T, TW - 392, weight="bold")
p1, yp = J.para(M + 376, yp + 60, "Nama itu merujuk kepada raja-raja mereka, bukan seluruh kaum yang tinggal di sana.", 34, T2, TW - 392)
top += 380 + 28
q, yq = J.para(M + 40, top + 64, "Dalam petikan Josephus daripada penulis Mesir, Manetho, nama itu ditafsir sebagai “raja gembala”.", 34, T, TW - 80)
b = J.panel(M, top, TW, yq + 42 - top) + q
J.check_fit(2, yq + 42, KEY)
J.render(SLUG, 2, J.page(2, h + ph + p + p1 + b + J.sources("Egymonuments; Stantis et al. (2020); Against Apion 1.82", KEY)))

# 3 earlier migrants ------------------------------------------------------------------
KEY = "aamu_shu"
h, yb, _ = J.headline(330, "Pendatang tiba", "lebih awal", size=120)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 370, (0.0, 0.17, 1.0, 0.74))
p, yp = J.para(M, top + 370 + 58, "Sebahagian lukisan makam di Beni Hasan: dua lelaki dari Asia barat, lebih 200 tahun sebelum Hyksos berkuasa.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 62, "Sejak zaman Dinasti ke-12, ramai pendatang dari Palestin, Lubnan dan Syria menetap di timur laut Delta.", 34, T2, PW)
J.check_fit(3, yp, KEY)
J.render(SLUG, 3, J.page(3, h + ph + p + p1 + J.sources("The Met, objek 544548; Egymonuments; Stantis et al. (2020)", KEY)))

# 4 map -----------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Mesir yang", "berpecah", size=116)
top, mw, mh = yb + 40, 490, 640
s, P = region_map(M, top, mw, mh, 28.9, 35.0, 24.9, 32.0)
for name, sub, lon, lat, dx, dy, anc, hot in (
        ("Avaris", "ibu kota Hyksos", 31.8229, 30.7863, 20, 4, "start", 1), ("Memphis", "", 31.2551, 29.8495, 20, 9, "start", 0),
        ("Cusae", "sempadan", 30.8180, 27.4382, -20, 6, "end", 0), ("Thebes", "raja tempatan", 32.6319, 25.6648, 20, 6, "start", 0)):
    a, b_ = P(lon, lat)
    s += f'<circle cx="{a:.1f}" cy="{b_:.1f}" r="9" fill="{LI if hot else T}"/>' + J.text(a + dx, b_ + dy, name, 29, LI if hot else T, "bold", anc)
    if sub:
        s += J.text(a + dx, b_ + dy + 30, sub, 24, T2, "normal", anc)
a, b_ = P(30.3, 31.66)
s += J.text(a + 40, b_, "Laut Mediterranean", 24, BL, "normal", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{mw}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
X, XW = M + mw + 36, TW - mw - 44
p, yp = J.para(X, top + 30, "Hyksos memerintah utara Mesir kira-kira seratus tahun, hingga sekitar 1530 SM.", 33, T, XW, weight="bold")
p1, yp = J.para(X, yp + 54, "Raja tempatan di Thebes memegang Mesir Hulu. Lebih ke selatan, budaya Kerma dari Nubia.", 33, T2, XW)
p2 = J.text(X, yp + 104, "±25,000", 72, LI, "bold")
p3, yp = J.para(X, yp + 154, "anggaran penduduk Avaris di puncaknya.", 32, T2, XW)
J.check_fit(4, max(yp, top + mh), "x")
J.render(SLUG, 4, J.page(4, h + s + p + p1 + p2 + p3 + two_lines(
    "Sumber: Egymonuments; Stantis et al. (2020); Archaeology (2018)", "Peta: pantai dan sungai hari ini · Natural Earth, Pleiades")))

# 5 invasion or not ---------------------------------------------------------------------------
h, yb, _ = J.headline(325, "Penceroboh atau", "pendatang?", size=108)
top = yb + 40
q, yq = J.para(M + 40, top + 116, "Kira-kira 1,200 tahun kemudian, Manetho menulis tentang penceroboh yang membakar kota dan meruntuhkan kuil.", 34, T2, TW - 80)
b = J.panel(M, top, TW, yq + 40 - top) + J.text(M + 40, top + 62, "Kisah lama", 30, "#F1BC62", "bold") + q
top = yq + 40 + 24
q, yq = J.para(M + 330, top + 120, "daripada 75 individu yang diuji giginya di tapak Avaris membesar di luar Delta Nil.", 34, T, TW - 370)
b += J.panel(M, top, TW, yq + 44 - top) + J.text(M + 40, top + 62, "Kajian 2020", 30, LI, "bold") + J.text(M + 40, top + 180, "53%", 110, LI, "bold") + q
p, yp = J.para(M, yq + 44 + 62, "Ramai tiba sebelum Hyksos berkuasa. Dapatan ini menyokong pandangan bahawa "
               "kuasa diambil dari dalam, bukan melalui serangan.", 33, T, PW, weight="bold")
J.check_fit(5, yp, "x")
J.render(SLUG, 5, J.page(5, h + b + p + two_lines("Sumber: Stantis et al., PLOS ONE 15(7), 2020;", "Josephus, Against Apion 1.75–76 (memetik Manetho)")))

# 6 horses -------------------------------------------------------------------------------------
KEY = "chariot_tablet"
h, yb, _ = J.headline(330, "Kuda dan kereta", "sampai ke Mesir", size=108)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 400, (0.05, 0.08, 0.95, 0.92))
p, yp = J.para(M, top + 400 + 62, "Sekitar 1600 SM, kuda dan kereta kuda sampai ke Mesir melalui Hyksos.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Orang Mesir kemudian menjadikannya lebih ringan dan laju. Busur komposit, roda tembikar yang lebih baik "
                "dan tanaman baharu turut tiba pada zaman itu.", 34, T2, PW)
J.check_fit(6, yp, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + p1 + J.sources("The Met, objek 548483; Egymonuments", KEY)))

# 7 Rhind papyrus ----------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Matematik pada", "zaman Hyksos", size=104)
top = yb + 40
b = J.panel(M, top, TW, 210) + J.text(M + 40, top + 146, "84", 130, LI, "bold")
q, yq = J.para(M + 290, top + 64, "soalan matematik terkandung dalam Papirus Matematik Rhind, kini di British Museum.", 36, T, TW - 330)
r, yr = J.num_rows(top + 210 + 22, [
    ("Disalin oleh Ahmose", "Seorang jurutulis, bukan raja yang senama."),
    ("Tahun ke-33 Apophis", "Tarikhnya mengikut raja Hyksos itu."),
    ("Daripada naskhah lama", "Teks asalnya dari zaman Dinasti ke-12."),
], size=35, sub_size=29)
J.check_fit(7, yr)
J.render(SLUG, 7, J.page(7, h + b + q + r + J.sources("British Museum, EA10057; Google Arts & Culture")))

# 8 letter ---------------------------------------------------------------------------------------------
KEY = "hyksos_apophis"
h, yb, _ = J.headline(325, "Surat yang", "dipintas", size=112)
top = yb + 42
ph = J.photo_card(KEY, M, top, 400, 360, (0.1, 0.0, 0.9, 1.0))
p, yp = J.para(M + 436, top + 36, "Kamose, raja Thebes, bangkit melawan raja Hyksos, Apophis.", 36, T, TW - 452, weight="bold")
p1, yp = J.para(M + 436, yp + 58, "Tenteranya memintas utusan yang membawa surat Apophis ke Kush, di selatan Mesir.", 34, T2, TW - 452)
top = max(top + 360, yp + 14) + 28
q, yq = J.para(M + 40, top + 64, "Dalam surat itu, Apophis meminta bantuan raja Kush dan mencadangkan mereka membahagikan Mesir.", 35, T, TW - 80, weight="bold")
q1, yq = J.para(M + 40, yq + 56, "Kamose mengukir kisah ini pada batu bersurat di Karnak.", 33, T2, TW - 80)
b = J.panel(M, top, TW, yq + 42 - top) + q + q1
J.check_fit(8, yq + 42, KEY)
J.render(SLUG, 8, J.page(8, h + ph + p + p1 + b + J.sources("Digital Karnak, stela Kamose; Shinnie, Ancient Nubia, bab 9", KEY)))

# 9 fall -----------------------------------------------------------------------------------------------------
KEY = "ahmose_head"
h, yb, _ = J.headline(330, "Avaris", "ditawan", size=118)
top = yb + 42
ph = J.photo_card(KEY, M, top, 320, 460, (0.12, 0.05, 0.88, 0.97))
p, yp = J.para(M + 356, top + 36, "Ahmose I menawan Avaris dan membuka zaman Kerajaan Baharu Mesir.", 36, T, TW - 372, weight="bold")
p1, yp = J.para(M + 356, yp + 58, "Seorang askarnya mencatat pada makamnya: selepas itu, kota Sharuhen dikepung selama tiga tahun.", 34, T2, TW - 372)
top += 460 + 26
q, yq = J.para(M + 40, top + 62, "Menurut ahli arkeologi Manfred Bietak, rakyat Avaris tidak diusir, tetapi diagihkan ke seluruh Mesir sebagai hamba dan askar.",
               33, T, TW - 80)
b = J.panel(M, top, TW, yq + 38 - top) + q
J.check_fit(9, yq + 38, KEY)
J.render(SLUG, 9, J.page(9, h + ph + p + p1 + b + J.sources("Ahmose anak Ibana; Egymonuments; Archaeology (2018)", KEY)))

# 10 Yusuf ------------------------------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Raja pada zaman", "Yusuf a.s.?", size=104)
top = yb + 38
sp, sw, sh = J.source_pill(M + 40, top + 30, "quran")
q, yq = J.para(M + 40, top + 132, "Al-Quran menyebut “raja” Mesir dalam kisah Yusuf a.s., tanpa menamakannya.", 34, T, TW - 80, weight="bold")
b = J.panel(M, top, TW, yq + 36 - top) + sp + J.text(M + 40 + sw + 24, top + 64, "QS Yusuf 12:54", 30, MU) + q
top = yq + 36 + 22
q, yq = J.para(M + 40, top + 108, "Al-Maududi berpendapat baginda daripada kalangan raja Hyksos.", 33, T, TW - 80)
b += J.panel(M, top, TW, yq + 34 - top) + J.text(M + 40, top + 58, "Satu pandangan", 29, "#F1BC62", "bold") + q
top = yq + 34 + 22
q, yq = J.para(M + 40, top + 108, "Sarjana Bible Israel Knohl mengandaikan sekitar 1200 SM. Itu kira-kira 300 tahun selepas Hyksos.", 33, T, TW - 80)
b += J.panel(M, top, TW, yq + 34 - top) + J.text(M + 40, top + 58, "Pandangan lain", 29, "#F1BC62", "bold") + q
p, yp = J.para(M, yq + 34 + 56, "Kaitan ini hanya pandangan, bukan kepastian.", 34, LI, PW, weight="bold")
J.check_fit(10, yp, "x")
J.render(SLUG, 10, J.page(10, h + b + p + two_lines("Sumber: QS Yusuf 12:54; Maududi, Tafhim al-Qur’an (Surah Yusuf);",
                                                    "Knohl, Harvard Divinity Bulletin (2018); Stantis et al. (2020)")))

# 11 CTA ----------------------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "Hyksos di Mesir", J.globe(900, 1250, 380, 0.45))
