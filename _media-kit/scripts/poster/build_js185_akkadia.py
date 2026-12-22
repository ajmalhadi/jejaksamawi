"""JS185 carousel "Akkadia: empayar Sargon di Mesopotamia" (Kisah Bangsa 2, 9 Jan 2027).

python3 build_js185_akkadia.py <out_dir> <rivers.json>
rivers.json = ne_10m_rivers_lake_centerlines.geojson, Natural Earth, public domain
(raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageFilter
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
RIVERS = sys.argv[2] if len(sys.argv) > 2 else "rivers.json"
SLUG, N = "js185-akkadia", 10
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


def ghost_by_colour(key, x, y, h, op=0.85):
    """Like J.photo_ghost, for a coloured (green copper) subject on a neutral grey backdrop.
    jslib's cutout needs a subject lighter than its backdrop; here saturation makes the mask."""
    im = J._open_photo(key)
    w = int(h * im.width / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    a = np.asarray(im, float)
    sat = (a.max(2) - a.min(2)) / 255
    seed = Image.fromarray((np.clip((sat - 0.05) / 0.06, 0, 1) * 255).astype("uint8"))
    # close the gaps (eye sockets, dark beard rows), then soften the edge
    k = 31
    seed = seed.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.MinFilter(k))
    mask = np.asarray(seed.filter(ImageFilter.GaussianBlur(2)), float) / 255
    g = np.clip((np.asarray(im.convert("L"), float) / 255) * 1.25, 0, 1)
    rgb = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)
    col = rgb(J.BG) * (1 - g[..., None]) + rgb(T) * g[..., None]
    yy = np.mgrid[0:h, 0:w][0]
    mask = mask * np.clip((0.97 - yy / h) / 0.30, 0, 1)
    out = np.dstack([col, 255 * mask * op]).astype("uint8")
    return J._embed(Image.fromarray(out, "RGBA"), x, y, w, h, "PNG")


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
        if not any(k in n for k in ("Tigris", "Euphrates", "Shatt al Arab", "Furat")) or not f["geometry"]:
            continue
        g = f["geometry"]
        for ln in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            pts = " ".join("%.1f,%.1f" % P(a, b) for a, b, *_ in ln)
            s += f'<polyline points="{pts}" fill="none" stroke="{BL}" stroke-width="3" opacity="0.75" stroke-linejoin="round"/>'
    return s, P


# 1 cover: the photo mask is swapped for the colour-based one -----------------
_ghost = J.photo_ghost
J.photo_ghost = lambda key, x, y, h, op, cutout: ghost_by_colour(key, x, y, h, op)
J.cover_photo(SLUG, "Kisah Bangsa: Akkadia", "Empayar dari", "kota yang hilang",
              "Sargon menyatukan Mesopotamia. Tapak ibu kotanya belum ditemui.",
              "akkad_head", "Kepala pemerintah, identiti tidak diketahui", x=305, y=-20, h=960, size=150,
              credit="c. 2300–2000 SM")
J.photo_ghost = _ghost

# 2 map -------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Satu rantau,", "banyak raja", size=112)
top, mh = yb + 46, 420
s, P = region_map(M, top, TW, mh, 33.0, 54.0, 28.6, 37.0)
for name, lon, lat, dx, dy, anc in (("Mari", 40.8887, 34.5504, -16, 36, "end"), ("Kish", 44.5949, 32.5455, -16, -8, "end"),
                                    ("Nippur", 45.23056, 32.12676, 18, 0, "start"),
                                    ("Uruk", 45.6391, 31.3234, -18, 14, "end"), ("Ur", 46.1063, 30.9607, 8, 40, "middle")):
    a, b = P(lon, lat)
    s += f'<circle cx="{a}" cy="{b}" r="8" fill="{T}"/>' + J.text(a + dx, b + dy, name, 28, T, "bold", anc)
for lab, lon, lat, anc in (("Mediterranean", 33.2, 33.9, "start"), ("Teluk", 50.6, 28.95, "middle")):
    a, b = P(lon, lat)
    s += J.text(a + (8 if anc == "start" else 0), b, lab, 24, BL, "normal", anc)
s += J.text(M + TW - 30, top + 48, "Agade: ?", 34, LI, "bold", "end")
s += f'</g><rect x="{M}" y="{top}" width="{TW}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
p, yp = J.para(M, top + mh + 60, "Sebelum Sargon, kota-kota Sumeria saling bersaing, masing-masing dengan dinastinya.", 34, T2, PW)
p2, yp = J.para(M, yp + 60, "Raja-raja Semitik dari Agade (Akkad) kemudian menyatukannya. Tapak Agade belum ditemui.",
                34, T, PW, weight="bold")
J.check_fit(2, yp, "x")
J.render(SLUG, 2, J.page(2, h + s + p + p2 + two_lines(
    "Sumber: The Met, The Akkadian Period", "Peta: laluan sungai dan pantai hari ini · Natural Earth")))

# 3 cupbearer --------------------------------------------------------------------
KEY = "akkad_seal_hunt"
h, yb, _ = J.headline(340, "Pembawa cawan", "menjadi raja", size=112)
p, yp = J.para(M, yb + 72, "Senarai Raja Sumeria menyebut bapa Sargon seorang tukang kebun, dan Sargon sendiri "
               "pembawa cawan Ur-Zababa, raja Kish.", 35, T2, PW)
top = yp + 40
ph = J.photo_card(KEY, M, top, TW, 270, (0.04, 0.17, 0.94, 0.80))
top += 294
b = J.panel(M, top, TW, 100)
b += J.text(M + 40, top + 65, "Sharru-ken", 42, LI, "bold") + J.text(M + TW - 40, top + 63, "“raja yang sah”", 34, T, "normal", "end")
p2, yp = J.para(M, top + 160, "Itulah asal nama Sargon. Meterai di atas milik Balu-ili, juga pembawa cawan.", 35, T2, PW)
J.check_fit(3, yp, KEY)
J.render(SLUG, 3, J.page(3, h + p + ph + b + p2 + J.sources("ETCSL 2.1.1; The Met, The Akkadian Period; objek 329090", KEY)))

# 4 conquest -----------------------------------------------------------------------
h, yb, _ = J.headline(330, "34 pertempuran,", "satu penakluk", size=112)
p, yp = J.para(M, yb + 72, "Itulah dakwaan inskripsi Sargon. Banyak yang kita tahu datang daripada salinan zaman Babylon Lama.", 35, T2, PW)
r, yr = J.num_rows(yp + 36, [
    ("Uruk ditakluk", "Rajanya, Lugalzagesi, dibawa dengan pasung leher ke gerbang Enlil."),
    ("Ur dan Umma menyusul", "Tembok kedua-dua kota dirobohkan."),
    ("Dari laut ke laut", "Dari Laut Atas hingga Laut Bawah, difahami sebagai Mediterranean dan Teluk."),
], size=37, sub_size=30)
J.check_fit(4, yr, "x")
J.render(SLUG, 4, J.page(4, h + p + r + two_lines("Sumber: CDLI, RIME 2.01.01.01 dan 2.01.01.11; Zólyomi (2013);",
                                                  "Gough, Rosetta 1 (2006)")))

# 5 ships ----------------------------------------------------------------------------
h, yb, _ = J.headline(350, "Kapal dari jauh", "berlabuh di Agade", size=108)
top, rh = yb + 54, 92
steps = [("Dilmun", "berpusat di Bahrain"), ("Magan", "biasanya dikaitkan dengan Oman"), ("Meluhha", "wilayah Tamadun Indus")]
b = J.panel(M, top, TW, rh * 3 + 96)
b += J.text(M + 40, top + 60, "Kapal yang disebut dalam inskripsi Sargon", 32, T2)
for i, (a, d) in enumerate(steps):
    y = top + 122 + i * rh
    b += f'<circle cx="{M + 54}" cy="{y}" r="11" fill="{BL}"/>'
    b += J.text(M + 92, y + 13, a, 40, T, "bold") + J.text(M + TW - 40, y + 12, d, 32, T2, "normal", "end")
    if i < 2:
        b += f'<line x1="{M + 40}" y1="{y + rh / 2}" x2="{M + TW - 40}" y2="{y + rh / 2}" stroke="{J.LINE}" stroke-width="2"/>'
top += rh * 3 + 120
b += J.panel(M, top, TW, 220)
b += J.text(M + 40, top + 146, "5,400", 120, LI, "bold")
q, yq = J.para(M + 430, top + 74, "orang makan roti di hadapannya setiap hari, menurut inskripsi itu.", 34, T, TW - 470)
J.check_fit(5, max(yq, top + 220), "x")
J.render(SLUG, 5, J.page(5, h + b + q + two_lines("Sumber: CDLI, RIME 2.01.01.11; Parpola et al., JESHO 20 (1977);",
                                                  "UNESCO, Qal’at al-Bahrain")))

# 6 Enheduanna ---------------------------------------------------------------------------
h, yb, _ = J.headline(350, "Anak perempuannya", "di kuil Ur", size=108)
p, yp = J.para(M, yb + 72, "Di Ur, kota Sumeria yang penting, Sargon menempatkan anaknya, Enheduanna.", 35, T2, PW)
r, yr = J.num_rows(yp + 42, [
    ("Imam besar", "Dilantik untuk dewa bulan, Nanna."),
    ("Namanya terpahat", "Cakera batu dari Ur, kini di Penn Museum, mencatat nama dan jawatannya."),
    ("Penulis pertama yang dikenali?", "Himne kuil dikaitkan dengannya, tetapi sejauh mana beliau menulisnya masih dibahaskan."),
], size=38, sub_size=31)
J.check_fit(6, yr)
J.render(SLUG, 6, J.page(6, h + p + r + J.sources("Penn Museum (2012); World History Encyclopedia, Enheduanna")))

# 7 four quarters ---------------------------------------------------------------------------
h, yb, _ = J.headline(340, "“Raja Empat", "Penjuru”", size=120)
p, yp = J.para(M, yb + 72, "Empayar ini memuncak pada zaman Naram-Sin, cucu Sargon.", 35, T2, PW)
top, ph_ = yp + 38, 400
b = J.panel(M, top, TW, ph_)
cx, cy = W / 2, top + ph_ / 2
b += f'<line x1="{cx}" y1="{cy - 92}" x2="{cx}" y2="{cy + 92}" stroke="{MU}" stroke-width="3" stroke-dasharray="8 8"/>'
b += f'<line x1="{cx - 150}" y1="{cy}" x2="{cx + 150}" y2="{cy}" stroke="{MU}" stroke-width="3" stroke-dasharray="8 8"/>'
b += f'<circle cx="{cx}" cy="{cy}" r="60" fill="{J.SURF}" stroke="{LI}" stroke-width="3"/>' + J.text(cx, cy + 10, "Agade", 30, LI, "bold", "middle")
b += J.text(cx, cy - 142, "Anatolia", 38, T, "bold", "middle") + J.text(cx, cy - 108, "utara", 26, MU, "normal", "middle")
b += J.text(cx, cy + 134, "Tanah Arab", 38, T, "bold", "middle") + J.text(cx, cy + 168, "selatan", 26, MU, "normal", "middle")
b += J.text(cx - 285, cy + 2, "Mediterranean", 34, T, "bold", "middle") + J.text(cx - 285, cy + 38, "barat", 26, MU, "normal", "middle")
b += J.text(cx + 285, cy + 2, "Pedalaman Iran", 34, T, "bold", "middle") + J.text(cx + 285, cy + 38, "timur", 26, MU, "normal", "middle")
p2, yp = J.para(M, top + ph_ + 62, "Menurut inskripsinya, penduduk Agade memohon agar beliau dijadikan dewa kota mereka.", 35, T, PW, weight="bold")
J.check_fit(7, yp, "x")
J.render(SLUG, 7, J.page(7, h + p + b + p2 + two_lines("Sumber: The Met, The Akkadian Period; ETCSL 2.1.1; AHA;",
                                                      "inskripsi patung Bassetki, CDLI: RIME 2.01.04.10")))

# 8 fall ----------------------------------------------------------------------------------------
h, yb, _ = J.headline(350, "“Siapa raja?", "Siapakah raja?”", size=116)
p, yp = J.para(M, yb + 72, "Pada akhir zaman Shar-kali-sharri, anak Naram-Sin, takhta nampaknya direbut. Senarai Raja "
               "Sumeria mencatat soalan ini.", 35, T2, PW)
top = yp + 42
b = J.panel(M, top, TW, 230)
for x, big, small in ((M + TW * 0.27, "4 raja", "dinamakan"), (M + TW * 0.73, "3 tahun", "kesemuanya")):
    b += J.text(x, top + 122, big, 84, LI if "4" in big else T, "bold", "middle") + J.text(x, top + 180, small, 32, T2, "normal", "middle")
b += f'<line x1="{W / 2}" y1="{top + 44}" x2="{W / 2}" y2="{top + 186}" stroke="{J.LINE}" stroke-width="3"/>'
p2, yp = J.para(M, top + 296, "Mengapa empayar ini runtuh? Ada kajian mengaitkannya dengan kemarau besar kira-kira "
                "4,200 tahun lalu. Ada pula sarjana yang mempersoalkannya.", 35, T, PW, weight="bold")
J.check_fit(8, yp, "x")
J.render(SLUG, 8, J.page(8, h + p + b + p2 + two_lines("Sumber: ETCSL 2.1.1; The Met, The Akkadian Period;",
                                                      "Marshall, Nature 601 (2022); Jaffe et al., PNAS 116 (2019)")))

# 9 legacy -----------------------------------------------------------------------------------------
KEY = "akkad_tablet_bitumen"
h, yb, _ = J.headline(340, "Empayar runtuh,", "bahasa kekal", size=112)
top = yb + 50
ph = J.photo_card(KEY, M, top, 340, 380, (0.10, 0.12, 0.90, 0.84))
p, yp = J.para(M + 376, top + 40, "Sekitar 2000 SM, bahasa Akkadia menggantikan bahasa Sumeria dalam pertuturan.", 35, T, TW - 392, weight="bold")
p1, yp = J.para(M + 376, yp + 62, "Ia berpecah kepada dialek Assyria di utara dan Babylon di selatan.", 35, T2, TW - 392)
top += 404
sp, sw, sh = J.source_pill(M + 40, top + 34, "riwayat")
q, yq = J.para(M + 40, top + 136, "Akkad turut disebut dalam Kitab Kejadian (Taurat versi Yahudi) sebagai antara kota "
               "terawal kerajaan Namrud.", 34, T, TW - 80)
b = J.panel(M, top, TW, yq + 40 - top) + sp + J.text(M + 40 + sw + 24, top + 68, "Kejadian 10:8–10", 30, MU) + q
J.check_fit(9, yq + 40, KEY)
J.render(SLUG, 9, J.page(9, h + ph + p + p1 + b + J.sources("Britannica, Akkadian language; Kejadian 10:8–10", KEY)))

# 10 CTA --------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bangsa Akkadia", J.globe(900, 1250, 380, 0.45))
