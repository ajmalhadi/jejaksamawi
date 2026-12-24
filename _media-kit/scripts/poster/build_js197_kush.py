"""JS197 carousel "Kush: kerajaan Nubia di selatan Mesir" (Kisah Bangsa 8, 20 Feb 2027).

python3 build_js197_kush.py <out_dir> <geo_dir>
geo_dir: Natural Earth 10m files (public domain): coast.json, rivers.json, see build_js189_kanaan.py.
Site coordinates: Supabase geo 2, 22, 67, 77 (Thebes, Memphis, Gebel Barkal/Napata, Kerma); Meroe = Glottolog/site pin.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
GEO = sys.argv[2] if len(sys.argv) > 2 else "."
SLUG, N = "js197-kush", 12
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
    names = ("Nile", "Rosetta Branch", "Damietta Branch", "El Bahr el Azraq", "El Bahr el Abyad", "Blue Nile", "White Nile", "Atbara")
    for f in json.load(open(os.path.join(GEO, "rivers.json")))["features"]:
        g = f["geometry"]
        if not g or not (f["properties"].get("name") in names or f["properties"].get("name_en") in names):
            continue
        for ln in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            s += ('<polyline points="' + " ".join("%.1f,%.1f" % P(p[0], p[1]) for p in ln)
                  + f'" fill="none" stroke="{BL}" stroke-width="4" opacity="0.75"/>')
    return s, P


# 1 cover -----------------------------------------------------------------------------
_open = J._open_photo


def _cover_crop(key):
    im = _open(key)
    return im.crop((int(im.width * 0.16), int(im.height * 0.13), int(im.width * 0.94), int(im.height * 0.83)))


J._open_photo = _cover_crop  # cover only: bring the statue up, clear of the headline
J.cover_photo(SLUG, "Kisah Bangsa: Kush", "Jiran Mesir", "jadi Firaun",
              "Pernah ditakluk Mesir. Kemudian, raja mereka menakluk Mesir pula.",
              "kush_king", "Raja Kush berlutut, gangsa", cutout=False, op=0.95, size=150, credit="c. 721–664 SM")
J._open_photo = _open

# 2 who ----------------------------------------------------------------------------------
KEY = "kush_archer_ring"
h, yb, _ = J.headline(335, "Negeri para", "pemanah", size=124)
top = yb + 46
ph = J.photo_card(KEY, M, top, 400, 400, (0.27, 0.16, 0.73, 0.84))
X, XW = M + 436, TW - 452
p, yp = J.para(X, top + 36, "Di selatan Mesir, di sepanjang Sungai Nil, terletak Nubia.", 36, T, XW, weight="bold")
p1, yp = J.para(X, yp + 60, "Orang Mesir menulis nama wilayah itu dengan lambang busur: Ta-Sety, “negeri busur”.", 34, T2, XW)
top = max(top + 400, yp + 14) + 28
q, yq = J.para(M + 40, top + 64, "Kush ialah nama yang digunakan orang Mesir purba bagi kerajaan Nubia yang berpusat di Kerma.", 35, T, TW - 80, weight="bold")
b = J.panel(M, top, TW, yq + 42 - top) + q
J.check_fit(2, yq + 42, KEY)
J.render(SLUG, 2, J.page(2, h + ph + p + p1 + b + J.sources("Honegger, The Archers of Kerma, hlm. 70; ISAC: Kerma Culture", KEY)))

# 3 Kerma ----------------------------------------------------------------------------------
KEY = "kerma_beaker"
h, yb, _ = J.headline(330, "Bermula di", "kota Kerma", size=122)
top = yb + 44
ph = J.photo_card(KEY, M, top, 380, 430, (0.02, 0.28, 0.98, 0.96))
X, XW = M + 416, TW - 432
p, yp = J.para(X, top + 36, "Sekitar 2500 SM, sebuah kota tumbuh berhampiran Lata (jeram) Ketiga Sungai Nil.", 36, T, XW, weight="bold")
p1, yp = J.para(X, yp + 60, "Pusat keagamaannya Deffufa, menara bata lumpur setinggi lima tingkat.", 34, T2, XW)
top = max(top + 430, yp + 14) + 28
q, yq = J.para(M + 40, top + 64, "Makam diraja terbesar berupa busut tanah, bergaris pusat hampir 90 meter.", 35, T, TW - 80, weight="bold")
q1, yq = J.para(M + 40, yq + 56, "Pemanahnya pernah bertembung dengan Mesir.", 33, T2, TW - 80)
b = J.panel(M, top, TW, yq + 42 - top) + q + q1
J.check_fit(3, yq + 42, KEY)
J.render(SLUG, 3, J.page(3, h + ph + p + p1 + b + J.sources("Archaeology (2020); ISAC (Chicago): Kerma Culture", KEY)))

# 4 Egyptian rule ------------------------------------------------------------------------------
KEY = "huy_tribute"
h, yb, _ = J.headline(330, "Kemudian Mesir", "menakluknya", size=112)
top = yb + 46
ph = J.photo_card(KEY, M, top, TW, 340, (0.2, 0.1, 0.62, 0.92))
p, yp = J.para(M, top + 340 + 60, "Sekitar 1500 SM, Firaun Kerajaan Baharu menundukkan Kush. Seorang gabenor Mesir dihantar memerintahnya.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 62, "Emas, gading dan kayu hitam mengalir ke utara. Lukisan makam gabenor Huy ini menunjukkan orang Nubia "
                "membawa persembahan kepada Firaun.", 34, T2, PW)
J.check_fit(4, yp, KEY)
J.render(SLUG, 4, J.page(4, h + ph + p + p1 + J.sources("ISAC, University of Chicago: New Kingdom; The Met, 548571", KEY)))

# 5 map --------------------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Tiga pusat,", "satu sungai", size=112)
top, mw, mh = yb + 40, 470, 680
s, P = region_map(M, top, mw, mh, 27.6, 37.6, 15.2, 31.9)
for name, sub, lon, lat, dx, dy, anc, hot in (
        ("Memphis", "", 31.2611, 29.8555, 18, 9, "start", 0), ("Thebes", "", 32.6572, 25.7189, 18, 9, "start", 0),
        ("Kerma", "1", 30.41, 19.60, -18, 9, "end", 1), ("Napata", "2", 31.828, 18.537, 6, -20, "start", 1),
        ("Meroe", "3", 33.7333, 16.9333, 18, 9, "start", 1)):
    a, b_ = P(lon, lat)
    s += f'<circle cx="{a:.1f}" cy="{b_:.1f}" r="9" fill="{LI if hot else T}"/>' + J.text(a + dx, b_ + dy, name, 29, LI if hot else T, "bold", anc)
a, b_ = P(29.4, 23.2)
s += J.text(a, b_, "NUBIA", 30, T2, "bold", "middle")
a, b_ = P(29.6, 27.6)
s += J.text(a, b_, "MESIR", 30, T2, "bold", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{mw}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
X, XW = M + mw + 36, TW - mw - 44
y, bl = top + 34, ""
for nm, tx in (("Kerma", "Pusat Kush yang pertama, c. 2500–1500 SM."),
               ("Napata", "Pusat kerajaan baharu pada abad ke-8 SM, di kawasan gunung suci Gebel Barkal."),
               ("Meroe", "Dari abad ke-3 SM, kebanyakan makam diraja dibina di sini.")):
    bl += J.text(X, y, nm, 40, LI, "bold")
    q, y = J.para(X, y + 50, tx, 33, T, XW)
    bl += q
    y += 74
J.check_fit(5, max(y - 74, top + mh), "x")
J.render(SLUG, 5, J.page(5, h + s + bl + two_lines(
    "Sumber: ISAC, University of Chicago; UNESCO no. 1073, no. 1336", "Peta: pantai dan sungai hari ini · Natural Earth, Pleiades")))

# 6 Piye ----------------------------------------------------------------------------------------------
KEY = "kush_ram"
h, yb, _ = J.headline(330, "Raja yang marah", "kerana kuda", size=108)
top = yb + 44
ph = J.photo_card(KEY, M, top, 330, 400, (0.22, 0.13, 0.76, 0.79))
X, XW = M + 366, TW - 382
p, yp = J.para(X, top + 36, "Sekitar 730 SM, Raja Piye dari Napata mara ke utara dan menewaskan gabungan pemerintah Mesir.", 36, T, XW, weight="bold")
p1, yp = J.para(X, yp + 60, "Kemenangannya dipahat pada sebuah stela di Napata.", 34, T2, XW)
top = max(top + 400, yp + 14) + 26
q, yq = J.para(M + 40, top + 64, "Di kota Hermopolis, baginda mendapati kuda di kandang raja yang kalah kelaparan.", 35, T, TW - 80, weight="bold")
q1, yq = J.para(M + 40, yq + 56, "Menurut stela itu, hal tersebut lebih menyakitkan hatinya daripada kesalahan lain raja itu.", 33, T2, TW - 80)
b = J.panel(M, top, TW, yq + 42 - top) + q + q1
J.check_fit(6, yq + 42, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + p1 + b + J.sources("Stela Piye, terj. Ritner (Attalus); The Met", KEY)))

# 7 Taharqa -----------------------------------------------------------------------------------------------
KEY = "taharqa_shabti"
h, yb, _ = J.headline(330, "Dari Sudan", "ke takhta Mesir", size=112)
top = yb + 44
ph = J.photo_card(KEY, M, top, 340, 440, (0.2, 0.06, 0.8, 0.62))
X, XW = M + 376, TW - 392
p, yp = J.para(X, top + 36, "Raja-raja Kush menjadi Dinasti ke-25 Mesir. Antaranya Taharqa, c. 690–664 SM.", 36, T, XW, weight="bold")
p1, yp = J.para(X, yp + 60, "Pembinaan dan seni mencapai tahap baharu pada zamannya.", 34, T2, XW)
p2, yp = J.para(X, yp + 60, "Bible menamakannya Tirhakah.", 34, T2, XW)
top = max(top + 440, yp + 14) + 24
q, yq = J.para(M + 40, top + 62, "Pada 671 SM, Assyria menawan Memphis. Kush kemudian kehilangan Mesir, tetapi "
               "bertahan di selatan lebih 900 tahun lagi.", 34, T, TW - 80, weight="bold")
b = J.panel(M, top, TW, yq + 40 - top) + q
J.check_fit(7, yq + 40, KEY)
J.render(SLUG, 7, J.page(7, h + ph + p + p1 + p2 + b + J.sources("Pope, UEE (2019); 2 Raja-raja 19:9; CDLI (Oxford); UNESCO", KEY)))

# 8 pyramids --------------------------------------------------------------------------------------------------
KEY = "meroe_pyramids"
h, yb, _ = J.headline(330, "Lebih banyak", "piramid", size=122)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 390, (0.0, 0.03, 1.0, 0.78))
y = top + 390
n1 = J.text(M, y + 120, "200+", 120, LI, "bold")
nx = M + J.tw("200+", 120, "bold") + 40
p, yp = J.para(nx, y + 66, "piramid di Meroe sahaja. Sudan memiliki lebih banyak piramid daripada Mesir.", 36, T, M + TW - nx, weight="bold")
p1, yp = J.para(M, max(yp, y + 120) + 66, "Bentuknya lebih kecil dan curam. Raja, ratu dan putera dimakamkan di situ.", 34, T2, PW)
J.check_fit(8, yp, KEY)
J.render(SLUG, 8, J.page(8, h + ph + n1 + p + p1 + J.sources("National Geographic History", KEY)))

# 9 queen ---------------------------------------------------------------------------------------------------------
KEY = "meroe_queen"
h, yb, _ = J.headline(330, "Ratu yang", "menentang Rom", size=114)
top = yb + 44
ph = J.photo_card(KEY, M, top, 360, 520, (0.0, 0.0, 1.0, 0.86))
X, XW = M + 396, TW - 412
p, yp = J.para(X, top + 36, "Sekitar 25 SM, tentera Kush menyerang Aswan dan menumbangkan patung Kaisar Augustus.", 36, T, XW, weight="bold")
p1, yp = J.para(X, yp + 60, "Strabo menamakan ratunya Candace, gelaran ratu Kush. Sebelah matanya buta.", 34, T2, XW)
p2, yp = J.para(X, yp + 60, "Rom membalas dan merobohkan Napata.", 34, T2, XW)
top = max(top + 520, yp + 14) + 26
q, yq = J.para(M + 40, top + 62, "Akhirnya utusan Kush menemui Augustus. Cukai yang dikenakan ke atas mereka dibatalkan.", 34, T, TW - 80, weight="bold")
b = J.panel(M, top, TW, yq + 38 - top) + q
J.check_fit(9, yq + 38, KEY)
J.render(SLUG, 9, J.page(9, h + ph + p + p1 + p2 + b + J.sources("Strabo 17.1.54; British Museum; National Geographic History", KEY)))

# 10 head of Augustus -----------------------------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Kaisar di bawah", "tapak kaki", size=112)
top = yb + 46
# drawn steps with a buried bronze disc: a diagram, not a picture of the head
d, sx, sy, sw, sh = "", M + 40, top + 70, 170, 62
bh = 430
d += J.panel(M, top, TW, bh)
d += J.text(M + 40, top + 56, "Tangga kuil di Meroe", 28, MU, "bold")
for i in range(4):
    x0, y0 = M + 150 + i * 130, top + 262 - i * 48
    d += f'<rect x="{x0}" y="{y0}" width="{TW - 150 - i * 130 - 40}" height="48" fill="{J.SURF2}" stroke="{J.LINE}" stroke-width="2"/>'
gy = top + 310
d += f'<line x1="{M + 40}" y1="{gy}" x2="{M + TW - 40}" y2="{gy}" stroke="{AM}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
cx, cy = M + 420, gy + 58
d += f'<circle cx="{cx}" cy="{cy}" r="34" fill="{LI}"/>' + J.text(cx + 54, cy + 11, "kepala gangsa", 31, LI, "bold")
p, yp = J.para(M, top + bh + 64, "Kebanyakan patung dipulangkan. Tetapi satu kepala Augustus ditanam di bawah tangga kuil.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 62, "Menurut British Museum, ia mungkin sengaja diletakkan di situ supaya sentiasa dipijak.", 34, T2, PW)
J.check_fit(10, yp, "x")
J.render(SLUG, 10, J.page(10, h + d + p + p1 + two_lines("Sumber: British Museum, 1911,0901.1 (The Meroë Head)", "Rajah: ilustrasi, bukan pelan sebenar kuil")))

# 11 writing and end --------------------------------------------------------------------------------------------------
h, yb, _ = J.headline(325, "Boleh dibaca,", "belum difahami", size=112)
top = yb + 42
b = J.panel(M, top, TW, 210) + J.text(M + 40, top + 146, "23", 130, LI, "bold")
q, yq = J.para(M + 250, top + 62, "tanda dalam tulisan Meroitik, tulisan Kush sendiri. Bunyinya sudah diketahui sejak lebih 100 tahun lalu.", 34, T, TW - 290)
b += q
r, yr = J.num_rows(top + 210 + 24, [
    ("Lebih 2,000 inskripsi", "Ditemui di utara Sudan dan selatan Mesir."),
    ("Tidak lebih 100 perkataan", "Yang dapat diterjemah dengan agak pasti."),
], size=35, sub_size=29)
p, yp = J.para(M, yr + 62, "Kush berakhir pada abad ke-4 M. Sebahagian kisahnya masih menunggu untuk difahami.", 35, T, PW, weight="bold")
J.check_fit(11, yp)
J.render(SLUG, 11, J.page(11, h + b + r + p + J.sources("Rilly, Meroitic, UEE (2016), hlm. 2–5; UNESCO no. 1336")))

# 12 CTA -----------------------------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "Kush di Nubia", J.globe(900, 1250, 380, 0.45))
