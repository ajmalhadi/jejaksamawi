"""JS196 carousel "Aram Imperial: bahasa rasmi empayar" (Kisah Bahasa 7, 14 Feb 2027).

python3 build_js196_aram_imperial.py <out_dir> <geo_dir>
geo_dir: Natural Earth 10m files (public domain): coast.json, lakes.json, see build_js189_kanaan.py.
Letters: Noto Sans Imperial Aramaic (OFL), drawn as paths, right to left (Unicode reference shapes).
Map points: Supabase geo 70, 76 (Kalhu, Persepolis); Natural Earth populated places
(Aswan for Elephantine, Kandahar); Bactria and Taxila are approximate (Rawalpindi district).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
GEO = sys.argv[2] if len(sys.argv) > 2 else "."
SLUG, N = "js196-aram-imperial", 11
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL, AM = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF", "#F1BC62"
PW = TW - 16

FONT = TTFont(os.path.join(J.ASSETS, "fonts", "NotoSansImperialAramaic-Regular.ttf"))
GS, CMAP, UPM = FONT.getGlyphSet(), FONT.getBestCmap(), FONT["head"].unitsPerEm
LETTERS = ("’", "b", "g", "d", "h", "w", "z", "ḥ", "ṭ", "y", "k", "l", "m", "n", "s", "‘", "p", "ṣ", "q", "r", "š", "t")


def letter(cx, y, i, size, color=T):
    """Draw the i-th letter (0 = aleph) centred on cx, baseline y."""
    g, sc, pen = GS[CMAP[0x10840 + i]], size / UPM, SVGPathPen(GS)
    g.draw(pen)
    return f'<path transform="translate({cx - g.width * sc / 2:.1f},{y:.1f}) scale({sc:.5f},{-sc:.5f})" d="{pen.getCommands()}" fill="{color}"/>'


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


# 1 cover -------------------------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bahasa: Aram Imperial", "Ditolak raja,", "dipakai empayar",
              "Bagaimana bahasa suku dari Syria menjadi bahasa rasmi dari Mesir ke Afghanistan.",
              "assyria_winged", "Makhluk bersayap, Nimrud", x=60, y=60, h=800, op=0.85, size=150,
              credit="Relief Assyria, c. 883–859 SM")

# 2 the king's letter -----------------------------------------------------------------------
h, yb, _ = J.headline(330, "Surat yang", "ditegur raja", size=124)
top = yb + 50
a1 = J.text(M + 44, top + 66, "Permintaan pegawai", 30, MU, "bold")
q1, y1 = J.para(M + 44, top + 122, "“Jika raja berkenan, izinkan aku menulis kepada raja di atas kepingan kulit Aram.”", 39, T, TW - 88, weight="bold")
a2 = J.text(M + 44, y1 + 84, "Jawapan raja", 30, MU, "bold")
q2, y2 = J.para(M + 44, y1 + 140, "“Mengapa kamu tidak mahu menulis kepadaku dalam bahasa Akkadia?”", 39, LI, TW - 88, weight="bold")
b = J.panel(M, top, TW, y2 + 50 - top) + a1 + q1 + a2 + q2
p, yp = J.para(M, y2 + 50 + 66, "Raja itu ialah Sargon II dari Assyria (721–705 SM). Pegawainya bernama Sin-iddina.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Cara menulis itu, kata raja, ialah peraturan yang tetap.", 35, T2, PW)
J.check_fit(2, yp, "x")
J.render(SLUG, 2, J.page(2, h + b + p + p1 + two_lines("Sumber: State Archives of Assyria 17, no. 2 (Oracc)", "Terjemahan bebas; sebahagian tablet rosak")))

# 3 the Arameans ------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Bahasa suku", "dari Syria", size=124)
r, yr = J.num_rows(yb + 42, [
    ("Akhir abad ke-12 SM", "Orang Aram mula disebut secara langsung dalam teks tulisan paku."),
    ("Abad ke-11 hingga ke-8 SM", "Suku-suku berbahasa Aram menduduki utara Syria."),
    ("720 SM", "Sargon II memusnahkan Hamat. Kerajaan-kerajaan Aram di barat berakhir."),
], size=36, sub_size=31)
p, yp = J.para(M, yr + 58, "Kerajaannya tumbang, bahasanya terus hidup.", 36, T, PW, weight="bold")
J.check_fit(3, yp)
J.render(SLUG, 3, J.page(3, h + r + p + J.sources("Rosenthal, Aramaic i (Encyclopaedia Iranica); jejaksamawi.my")))

# 4 resettled peoples ---------------------------------------------------------------------------
KEY = "assyria_boat"
h, yb, _ = J.headline(330, "Orang dipindah,", "bahasa merebak", size=116)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 420, (0.09, 0.2, 0.91, 0.76))
p, yp = J.para(M, top + 420 + 56, "Assyria menakluk bangsa-bangsa Semitik di barat dan memindahkan ramai antara mereka.", 37, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Menjelang abad ke-8 SM, bahasa Aram digunakan secara meluas di samping Akkadia.", 35, T2, PW)
J.check_fit(4, yp, KEY)
J.render(SLUG, 4, J.page(4, h + ph + p + p1 + J.sources("Zamazalová, Aramaic and Hebrew (Oracc, 2019)", KEY)))

# 5 lion weights ------------------------------------------------------------------------------------
KEY = "lion_weight"
h, yb, _ = J.headline(330, "Satu singa,", "dua tulisan", size=124)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 400, (0.08, 0.13, 0.92, 0.8))
p, yp = J.para(M, top + 400 + 60, "Pemberat gangsa dari istana Nimrud ditulis dalam Akkadia dan Aram.", 37, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Singa porselin ini tiruan tahun 1882. Pada pemberat asal, kedua-dua tulisan menyebut berat yang sama: tiga mina diraja.", 35, T2, PW)
J.check_fit(5, yp, KEY)
J.render(SLUG, 5, J.page(5, h + ph + p + p1 + J.sources("Zamazalová (Oracc, 2019); The Met 891626", KEY)))

# 6 the 22 letters -----------------------------------------------------------------------------------
h, yb, _ = J.headline(310, "Rahsianya:", "22 huruf", size=120)
top, cols, rh = yb + 40, 6, 124
b = J.panel(M, top, TW, 4 * rh + 40)
cw = (TW - 40) / cols
for i, tr in enumerate(LETTERS):
    cx = M + TW - 20 - cw * (i % cols + 0.5)
    y = top + 20 + rh * (i // cols)
    b += letter(cx, y + 70, i, 66, LI) + J.text(cx, y + 110, tr, 27, T2, "normal", "middle")
p, yp = J.para(M, top + 4 * rh + 40 + 54, "Setiap huruf mewakili satu konsonan.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 58, "Lebih ringkas daripada tulisan paku, dan lazimnya ditulis dengan dakwat di atas kulit dan papirus.", 35, T2, PW)
J.check_fit(6, yp, "x")
J.render(SLUG, 6, J.page(6, h + b + p + p1 + two_lines("Sumber: Zamazalová (Oracc, 2019); Encyclopaedia Iranica", "Bentuk huruf: carta Unicode; bentuk pada naskhah berbeza")))

# 7 at the wall --------------------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Bahasa rahsia", "di tepi tembok", size=120)
top = yb + 50
q, yq = J.para(M + 44, top + 82, "“Bercakaplah dengan kami dalam bahasa Aram, kerana kami memahaminya.”", 46, T, TW - 88, weight="bold")
b = J.panel(M, top, TW, yq + 100 - top) + q + J.text(M + 44, yq + 64, "Bible, 2 Raja-raja 18:26", 30, LI, "bold")
p, yp = J.para(M, yq + 100 + 70, "Menurut Bible, utusan Assyria mengugut Baitulmaqdis dari luar tembok. Pegawai Raja Hizkia meminta dia bercakap Aram supaya rakyat di atas tembok tidak faham.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 62, "Utusan itu enggan. Dia melaung dalam bahasa orang Yehuda supaya semua mendengar.", 35, T2, PW)
J.check_fit(7, yp)
J.render(SLUG, 7, J.page(7, h + b + p + p1 + J.sources("Bible, 2 Raja-raja 18:26–28 (terjemahan bebas)")))

# 8 map ------------------------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Dari Mesir", "ke Afghanistan", size=116)
top, mw, mh = yb + 36, TW, 430
s, P = region_map(M, top, mw, mh, 25.5, 76.5, 17.5, 44.5)
for name, lon, lat, anc in (("Elephantine", 32.899, 24.088, "start"), ("Nimrud", 43.3315, 36.1, "middle"), ("Persepolis", 52.8903, 29.9344, "start"),
                            ("Kandahar", 65.695, 31.61, "middle"), ("Taxila", 72.8, 33.75, "below")):
    a, c = P(lon, lat)
    dx, dy = {"middle": (0, -20), "below": (0, 40), "start": (18, 9), "end": (-18, 9)}[anc]
    late = name in ("Kandahar", "Taxila")
    s += f'<circle cx="{a:.1f}" cy="{c:.1f}" r="9" fill="{AM if late else LI}"/>' + J.text(a + dx, c + dy, name, 28, AM if late else LI, "bold", "middle" if anc == "below" else anc)
a, c = P(67.2, 36.7)
s += f'<ellipse cx="{a:.0f}" cy="{c:.0f}" rx="66" ry="30" fill="{LI}" opacity="0.2"/>' + J.text(a, c + 10, "Bactria", 28, LI, "bold", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{mw}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
p, yp = J.para(M, top + mh + 58, "Akhir abad ke-6 SM: empayar Parsi menyeragamkan bahasa Aram untuk pentadbirannya.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 58, "Pada abad ke-3 SM, inskripsi Aram Raja Asoka masih dipahat, antaranya di Kandahar dan Taxila (jingga).", 34, T2, PW)
J.check_fit(8, yp, "x")
J.render(SLUG, 8, J.page(8, h + s + p + p1 + two_lines("Sumber: Gzella, hlm. 35–37; Encyclopaedia Iranica", "Peta: contoh tempat temuan; Bactria, Taxila anggaran · Natural Earth")))

# 9 Elephantine ------------------------------------------------------------------------------------------
KEY = "elephantine_ducamp"
h, yb, _ = J.headline(330, "Surat dari pulau", "di Sungai Nil", size=112)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 370, (0.285, 0.24, 0.72, 0.665))
p, yp = J.para(M, top + 370 + 54, "407 SM: ketua komuniti Yahudi di Elephantine menulis draf surat kepada Bagohi, gabenor Parsi di Yehuda.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 58, "Dia meminta bantuan membina semula kuil mereka. Satu catatan Aram yang masih ada menyebut kuil itu boleh dibina semula.", 34, T2, PW)
J.check_fit(9, yp, KEY)
J.render(SLUG, 9, J.page(9, h + ph + p + p1 + J.sources("Pap. Berlin P. 13495, P. 13497; Encyclopaedia Iranica", KEY)))

# 10 legacy -------------------------------------------------------------------------------------------------
KEY = "palmyra_relief"
h, yb, _ = J.headline(330, "Empayar tumbang,", "tulisan kekal", size=112)
top, pw = yb + 46, 380
ph = J.photo_card(KEY, M, top, pw, 560, (0.12, 0.14, 0.88, 0.84))
X, XW = M + pw + 40, TW - pw - 44
y0 = top + 34
b = ""
for t, d, c in (("Tulisan Ibrani", "Tulisan orang Yahudi berasal daripada tulisan Aram.", LI),
                ("Tulisan Arab", "Berkembang daripada tulisan Aram Nabati.", "#A5DDAF"),
                ("Parsi Pertengahan", "Kata Aram ditulis, tetapi dibaca sebagai padanan bahasa Iran.", AM)):
    b += J.text(X, y0, t, 35, c, "bold")
    q, yq = J.para(X, y0 + 48, d, 32, T2, XW)
    b += q
    y0 = yq + 74
p, yp = J.para(M, top + 560 + 62, "Bahasa Aram sendiri belum mati. Ia masih dituturkan, antaranya di Ma‘lula, Syria.", 36, T, PW, weight="bold")
J.check_fit(10, max(yp, y0 - 74), KEY)
J.render(SLUG, 10, J.page(10, h + ph + b + p + J.sources("Encyclopaedia Iranica; jejaksamawi.my", KEY)))

# 11 CTA ----------------------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bahasa Aram Imperial", J.globe(900, 1250, 380, 0.45))
