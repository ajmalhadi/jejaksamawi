"""JS187 carousel "Elam: jiran timur Mesopotamia" (Kisah Bangsa 3, 16 Jan 2027).

python3 build_js187_elam.py <out_dir> <rivers.json>
rivers.json = ne_10m_rivers_lake_centerlines.geojson, Natural Earth, public domain
(raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/).
Site coordinates: Pleiades 912936 (Susa), 922729 (Malyan), 459393126 (Tchogha Zanbil).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
RIVERS = sys.argv[2] if len(sys.argv) > 2 else "rivers.json"
SLUG, N = "js187-elam", 10
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF"
PW = TW - 16


def two_lines(a, b):
    """Two hand-written source lines at the bottom of a slide."""
    for ln in (a, b):
        if J.tw(ln, 26) > TW + 4:
            print("WARNING source line too wide:", ln)
    return J.text(M, H - M - 18, a, 26, MU) + J.text(M, H - M + 20, b, 26, MU)


def region_map(x, y, w, h, lon0, lon1, lat0, lat1):
    """Land and rivers only: no modern borders and no modern country names."""
    kx, ky = w / (lon1 - lon0), h / (lat1 - lat0)
    P = lambda lo, la: (x + (lo - lon0) * kx, y + (lat1 - la) * ky)
    s = f'<defs><clipPath id="mp"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath></defs><g clip-path="url(#mp)">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#101A26"/>'
    for c in json.load(open(os.path.join(J.ASSETS, "countries110.json"))):
        g = c["geom"]
        for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            ring = poly[0]
            if any(lon0 - 25 < a < lon1 + 25 and lat0 - 20 < b < lat1 + 20 for a, b in ring):
                d = "M" + "L".join("%.1f,%.1f" % P(a, b) for a, b in ring) + "Z"
                s += f'<path d="{d}" fill="{J.SURF2}" stroke="{J.SURF2}" stroke-width="2"/>'
    for f in json.load(open(RIVERS))["features"]:
        n = str(f["properties"].get("name"))
        if not any(k in n for k in ("Tigris", "Euphrates", "Shatt al Arab", "Karkheh")) or not f["geometry"]:
            continue
        g = f["geometry"]
        for ln in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            pts = " ".join("%.1f,%.1f" % P(a, b) for a, b, *_ in ln)
            s += f'<polyline points="{pts}" fill="none" stroke="{BL}" stroke-width="3" opacity="0.75" stroke-linejoin="round"/>'
    return s, P


# 1 cover ----------------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bangsa: Elam", "Jiran yang", "menakluk Ur",
              "Elam, kuasa besar di timur Mesopotamia, di barat daya Iran hari ini.",
              "elam_bull", "Lembu perak melutut", x=300, y=-30, h=1060, size=150,
              credit="barat daya Iran, c. 3100–2900 SM")

# 2 map ------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Dari dataran", "ke tanah tinggi", size=112)
top, mh = yb + 46, 420
s, P = region_map(M, top, TW, mh, 42.6, 54.6, 28.3, 34.0)
for name, lon, lat, dx, dy, anc, hot in (
        ("Babylon", 44.4209, 32.5364, 16, -10, "start", 0), ("Ur", 46.1063, 30.9607, -16, 30, "end", 0),
        ("Susa", 48.2535, 32.1899, 0, -26, "middle", 1), ("Chogha Zanbil", 48.5208, 32.0083, 22, 26, "start", 0),
        ("Anshan", 52.4078, 30.0117, 0, -26, "middle", 1)):
    a, b = P(lon, lat)
    if hot:
        s += f'<circle cx="{a}" cy="{b}" r="20" fill="{LI}" opacity="0.2"/>'
    s += f'<circle cx="{a}" cy="{b}" r="9" fill="{LI if hot else T}"/>'
    s += J.text(a + dx, b + dy, name, 36 if hot else 27, LI if hot else T, "bold", anc)
a, b = P(50.0, 28.75)
s += J.text(a, b, "Teluk", 26, BL, "normal", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{TW}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
p, yp = J.para(M, top + mh + 60, "Susa berdiri di dataran, tidak jauh dari Mesopotamia. Anshan pula di tanah tinggi Fars.", 34, T2, PW)
p2, yp = J.para(M, yp + 60, "Raja Elam Pertengahan digelar “raja Anshan dan Susa”. Sempadan Elam berubah mengikut zaman.",
                34, T, PW, weight="bold")
J.check_fit(2, yp, "x")
J.render(SLUG, 2, J.page(2, h + s + p + p2 + two_lines(
    "Sumber: Iranica: Vallat, “Elam i”; Carter, “Elam ii”; Abdi, “Maliān”", "Peta: laluan sungai dan pantai hari ini · Natural Earth, Pleiades")))

# 3 early Susa -------------------------------------------------------------------
KEY = "elam_beaker"
h, yb, _ = J.headline(340, "Bikar yang terlalu", "sayang dibuang", size=108)
top = yb + 48
ph = J.photo_card(KEY, M, top, 360, 400, (0.08, 0.12, 0.92, 0.96))
p, yp = J.para(M + 396, top + 36, "Bikar dari Susa ini pernah pecah lalu dibaiki. Lubang ditebuk di kiri dan kanan retakan, "
               "mungkin untuk diikat dengan jalur kain atau kulit.", 34, T, TW - 412, weight="bold")
p1, yp = J.para(M + 396, yp + 58, "Usianya lebih 5,000 tahun.", 34, T2, TW - 412)
top += 424
b = J.panel(M, top, TW, 226)
b += J.text(M + 40, top + 124, "1,700", 104, LI, "bold") + J.text(M + 40, top + 172, "tablet (anggaran)", 28, T2)
q, yq = J.para(M + 400, top + 56, "bertulisan Proto-Elam diketahui, kebanyakannya dari Susa. Tulisannya belum dapat dibaca.", 32, T, TW - 436)
J.check_fit(3, top + 226, KEY)
J.render(SLUG, 3, J.page(3, h + ph + p + p1 + b + q + J.sources("The Met, objek 323792; Kelley, Proto-Elamite (Cambridge)", KEY)))

# 4 fall of Ur ---------------------------------------------------------------------
h, yb, _ = J.headline(340, "Dahulu dikuasai,", "kemudian menakluk", size=108)
r, yr = J.num_rows(yb + 44, [
    ("Abad ke-21 SM: Susa di bawah Ur", "Raja Shulgi dari Ur merebutnya semula."),
    ("2004 SM: keadaan berbalik", "Orang Elam dan sekutunya menakluk Ur di bawah pimpinan Kindattu, raja Shimashki."),
    ("Raja terakhir ditawan", "Ibbi-Sin dibawa ke Elam sebagai tawanan."),
], size=38, sub_size=31)
p, yp = J.para(M, yr + 62, "Sebuah ratapan Sumeria mengumpamakan Elam seperti gelombang banjir yang melanda Ur.", 35, T, PW, weight="bold")
J.check_fit(4, yp, "x")
J.render(SLUG, 4, J.page(4, h + r + p + two_lines("Sumber: Vallat, Encyclopaedia Iranica, “Elam i”;",
                                                  "ETCSL 2.2.3, Ratapan Sumer dan Ur, baris 403–410")))

# 5 ziggurat -----------------------------------------------------------------------
KEY = "elam_plaque"
h, yb, _ = J.headline(340, "Kota suci yang", "tidak pernah siap", size=112)
top, ph_ = yb + 46, 350
b = J.panel(M, top, TW, ph_)
cx, base = M + 300, top + ph_ - 58
sc = 440 / 105.2                       # px per metre, same scale both ways
for i in range(5):                     # five levels; step proportions are schematic
    ww, hh = 440 * (1 - i * 0.185), 53 * sc / 5
    b += (f'<rect x="{cx - ww / 2:.1f}" y="{base - (i + 1) * hh:.1f}" width="{ww:.1f}" height="{hh:.1f}" '
          f'fill="{J.SURF2}" stroke="{MU}" stroke-width="2" stroke-dasharray="7 6"/>')
now = base - 24.75 * sc
b += f'<line x1="{M + 40}" y1="{now:.1f}" x2="{M + 560}" y2="{now:.1f}" stroke="{LI}" stroke-width="3"/>'
b += J.text(cx, base + 38, "105 m setiap sisi", 26, T2, "normal", "middle")
b += J.text(M + 600, top + 96, "53 m", 60, T, "bold") + J.text(M + 600, top + 134, "anggaran tinggi asal", 28, T2)
b += J.text(M + 600, now + 22, "24.75 m", 60, LI, "bold") + J.text(M + 600, now + 60, "tinggi hari ini", 28, T2)
top += ph_ + 24
ph = J.photo_card(KEY, M, top, 250, 250, (0.05, 0.22, 0.95, 0.92))
p, yp = J.para(M + 282, top + 34, "Chogha Zanbil diasaskan Raja Untash-Napirisha. Namanya terpahat pada plak ini.", 33, T, TW - 298, weight="bold")
p1, yp = J.para(M + 282, yp + 56, "Ribuan bata yang tidak sempat digunakan masih ada di tapaknya.", 33, T2, TW - 298)
J.check_fit(5, max(yp, top + 250), KEY)
J.render(SLUG, 5, J.page(5, h + b + ph + p + p1 + J.sources("UNESCO, Tchogha Zanbil (no. 113); The Met, objek 324680", KEY)))

# 6 booty -------------------------------------------------------------------------
KEY = "elam_helmet"
h, yb, _ = J.headline(340, "Kod Hammurabi", "ditemui di Iran", size=112)
top = yb + 46
ph = J.photo_card(KEY, M, top, TW, 330, (0.06, 0.05, 0.96, 0.62))
p, yp = J.para(M, top + 392, "Mengapa di Susa, bukan di Babylon? Pada abad ke-12 SM, Raja Elam Shutruk-Nahhunte membawanya "
               "pulang sebagai rampasan perang.", 35, T2, PW)
p2, yp = J.para(M, yp + 62, "Begitu juga stela kemenangan Naram-Sin, raja Akkadia. Kedua-duanya kini di Louvre.", 35, T, PW, weight="bold")
J.check_fit(6, yp, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + p2 + J.sources("Louvre, The Code of Hammurabi dan Sb 4; Vallat, Iranica", KEY)))

# 7 Genesis 14 --------------------------------------------------------------------
h, yb, _ = J.headline(350, "Raja Elam dalam", "Kitab Kejadian", size=112)
top = yb + 54
sp, sw, sh = J.source_pill(M + 40, top + 36, "riwayat")
q, yq = J.para(M + 40, top + 146, "Kejadian (Taurat versi Yahudi) menamakan Kedorlaomer, raja Elam, sebagai ketua pakatan empat raja.", 34, T, TW - 80)
q2, yq = J.para(M + 40, yq + 60, "Pakatan itu menawan Lut a.s. Ibrahim a.s. mengejar mereka lalu membebaskannya.", 34, T, TW - 80)
b = J.panel(M, top, TW, yq + 44 - top) + sp + J.text(M + 40 + sw + 24, top + 70, "Kejadian 14:1–16", 30, MU) + q + q2
p, yp = J.para(M, yq + 44 + 66, "Unsur namanya memang Elam. Namun kisah dan raja ini tidak diketahui daripada sumber purba yang lain.",
               35, T, PW, weight="bold")
J.check_fit(7, yp)
J.render(SLUG, 7, J.page(7, h + b + p + J.sources("Kejadian 14:1–16; Encyclopaedia Judaica, “Chedorlaomer”")))

# 8 sack of Susa ---------------------------------------------------------------------
h, yb, _ = J.headline(340, "Garam ditabur", "di bumi Elam", size=116)
p, yp = J.para(M, yb + 70, "Pada 646 SM, raja Assyria Ashurbanipal menjarah Susa. Inilah dakwaannya dalam inskripsinya sendiri:", 35, T2, PW)
r, yr = J.num_rows(yp + 38, [
    ("Wilayahnya ditabur garam", "Dalam kemaraan selama sebulan 25 hari."),
    ("32 patung raja dibawa pergi", "Dari Susa dan dua kota lain ke Assyria."),
    ("Makam raja-raja dirobohkan", "Tulang mereka turut dibawa."),
], size=37, sub_size=30)
p2, yp = J.para(M, yr + 58, "Namun kerajaan Elam bangkit semula selepas itu.", 34, T, PW, weight="bold")
J.check_fit(8, yp, "x")
J.render(SLUG, 8, J.page(8, h + p + r + p2 + two_lines("Sumber: RINAP 5, Ashurbanipal 011, vi 48–80;",
                                                      "Vallat, Encyclopaedia Iranica, “Elam i”")))

# 9 legacy -----------------------------------------------------------------------------
KEY = "elam_tablet"
h, yb, _ = J.headline(340, "Kerajaan hilang,", "bahasanya bekerja", size=108)
top = yb + 48
ph = J.photo_card(KEY, M, top, 380, 340, (0.24, 0.16, 0.76, 0.78))
p, yp = J.para(M + 416, top + 38, "Elam menjadi wilayah empayar Parsi, mungkin sejak 539 SM.", 35, T, TW - 432, weight="bold")
p1, yp = J.para(M + 416, yp + 60, "Tablet kecil ini mencatat 205 ekor biri-biri, dalam bahasa Elam.", 33, T2, TW - 432)
top += 364
b = J.panel(M, top, TW, 250)
b += J.text(M + 40, top + 136, "±70%", 104, LI, "bold") + J.text(M + 40, top + 190, "atau lebih", 30, T2)
q, yq = J.para(M + 370, top + 70, "tablet arkib kubu Persepolis, pangkalan agensi pentadbiran Parsi, ditulis dalam bahasa Elam.", 34, T, TW - 410)
J.check_fit(9, top + 250, KEY)
J.render(SLUG, 9, J.page(9, h + ph + p + p1 + b + q + J.sources("Iranica, Persepolis Fortification Archive; The Met, 323243", KEY)))

# 10 CTA ---------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bangsa Elam", J.globe(900, 1250, 380, 0.45))
