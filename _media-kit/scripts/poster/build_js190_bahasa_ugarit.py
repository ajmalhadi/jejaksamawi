"""JS190 carousel "Bahasa Ugarit: abjad di atas tanah liat" (Kisah Bahasa 4, 24 Jan 2027).

python3 build_js190_bahasa_ugarit.py <out_dir> <geo_dir>
geo_dir: Natural Earth 10m files, see build_js189_kanaan.py (coast.json, lakes.json, rivers.json).
Ugaritic letters: Noto Sans Ugaritic (OFL), drawn as paths so no font registration is needed.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J
import numpy as np
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
GEO = sys.argv[2] if len(sys.argv) > 2 else "."
SLUG, N = "js190-bahasa-ugarit", 11
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF"
PW = TW - 16

# ---- Ugaritic letters ----
FONT = TTFont(os.path.join(J.ASSETS, "fonts", "NotoSansUgaritic-Regular.ttf"))
GS, CMAP, UPM = FONT.getGlyphSet(), FONT.getBestCmap(), FONT["head"].unitsPerEm
# transliteration -> code point (Unicode chart U10380)
U = dict(zip("a b g x d h w z H T y k $ l m D n Z s ' p S q r & G t i u s2".split(), range(0x10380, 0x1039E)))


def uga(x, y, letters, size, color=T, op=1.0, anchor="start", gap=0.12):
    """Draw Ugaritic letters (list of keys of U), left to right, baseline y. Returns (svg, width)."""
    sc, cx, parts = size / UPM, 0.0, []
    for k in letters:
        g = GS[CMAP[U[k]]]
        pen = SVGPathPen(GS)
        g.draw(pen)
        parts.append((cx, pen.getCommands()))
        cx += g.width * sc + size * gap
    w = cx - size * gap
    x0 = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
    s = "".join(f'<path transform="translate({x0 + dx:.1f},{y:.1f}) scale({sc:.5f},{-sc:.5f})" d="{d}" fill="{color}" opacity="{op}"/>'
                for dx, d in parts)
    return s, w


def two_lines(a, b):
    for ln in (a, b):
        if J.tw(ln, 26) > TW + 4:
            print("WARNING source line too wide:", ln)
    return J.text(M, H - M - 18, a, 26, MU) + J.text(M, H - M + 20, b, 26, MU)


def region_map(x, y, w, h, lon0, lon1, lat0, lat1):
    """Coast only: no modern borders and no modern country names."""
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
    return s, P


# 1 cover -------------------------------------------------------------------------
# Drawn clay tablet (make_ugarit_tablet.py), labelled as an illustration: no open-licence photo was found.
tab = Image.open(os.path.join(J.ASSETS, "illustrations", "ugarit-tablet.png")).convert("RGBA").rotate(-7, expand=True, resample=Image.BICUBIC)
tab = tab.resize((820, int(820 * tab.height / tab.width)), Image.LANCZOS)
px, X0, Y0 = np.array(tab).astype(float), 205, 95
px[..., 3] *= np.clip((1010 - (np.arange(tab.height) + Y0)) / 420, 0, 1)[:, None]
deco = J._embed(Image.fromarray(px.astype("uint8"), "RGBA"), X0, Y0, tab.width, tab.height, "PNG")
deco += (f'<defs><linearGradient id="cd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{J.BG}" stop-opacity="0"/>'
         f'<stop offset="0.35" stop-color="{J.BG}" stop-opacity="0.72"/><stop offset="1" stop-color="{J.BG}" stop-opacity="0.94"/>'
         f'</linearGradient></defs><rect x="0" y="560" width="{W}" height="{H - 560}" fill="url(#cd)"/>')
deco += J.text(W - M, H - M - 30, "30 huruf Ugarit", 26, T2, "bold", "end") + J.text(W - M, H - M + 6, "Ilustrasi, bukan tablet asal", 26, MU, "normal", "end")
p0, _, _ = J.pill(M, 640, "Kisah Bahasa: Ugarit", 32)
h, yb, _ = J.headline(845, "Abjad di atas", "tanah liat", size=145, lh=0.9)
p, _ = J.para(M, yb + 72, "Lebih 3,200 tahun dahulu, susunan hurufnya hampir sama dengan abjad Arab.", 38, T, 780)
cta, _, _ = J.pill(M, H - M - 92, "Leret  →", 32, outline=LI, fill=LI, tcolor=J.ONLIME, h=92, padx=40)
J.render(SLUG, 1, J.page(1, p0 + h + p + cta, deco))

# 2 discovery ------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Sebuah makam", "membuka kota", size=116)
top, mw, mh = yb + 44, 470, 560
s, P = region_map(M, top, mw, mh, 32.6, 37.3, 31.2, 36.6)
for name, lon, lat, dx, dy, anc, hot in (("Ugarit", 35.7853, 35.6021, -24, 12, "end", 1), ("Byblos", 35.6461, 34.1192, -18, 9, "end", 0),
                                         ("Baitulmaqdis", 35.2350, 31.7772, 6, -20, "middle", 0)):
    a, b_ = P(lon, lat)
    if hot:
        s += f'<circle cx="{a}" cy="{b_}" r="20" fill="{LI}" opacity="0.2"/>'
    s += f'<circle cx="{a}" cy="{b_}" r="9" fill="{LI if hot else T}"/>' + J.text(a + dx, b_ + dy, name, 38 if hot else 27, LI if hot else T, "bold", anc)
a, b_ = P(33.95, 33.1)
s += J.text(a, b_, "Laut", 24, BL, "normal", "middle") + J.text(a, b_ + 30, "Mediterranean", 24, BL, "normal", "middle")
a, b_ = P(33.2, 35.05)
s += J.text(a, b_, "Cyprus", 24, T2, "normal", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{mw}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
X, XW = M + mw + 36, TW - mw - 44
p, yp = J.para(X, top + 36, "1928: sebuah makam purba ditemui secara tidak sengaja di Ras Shamra, pantai Syria.", 34, T, XW, weight="bold")
p1, yp = J.para(X, yp + 60, "Mei 1929: ahli arkeologi menemui tablet pertama.", 34, T2, XW)
p2, yp = J.para(X, yp + 60, "Kota itu ialah Ugarit.", 34, LI, XW, weight="bold")
J.check_fit(2, max(yp, top + mh), "x")
J.render(SLUG, 2, J.page(2, h + s + p + p1 + p2 + two_lines("Sumber: The Met, “Ugarit”; Craigie, BAR 9(5), 1983",
                                                          "Peta: pantai hari ini · Natural Earth, Pleiades, CDLI")))

# 3 thirty signs ------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Nampak seperti paku,", "tetapi abjad", size=108)
top, cw = yb + 48, (TW - 24) / 2
b = J.panel(M, top, cw, 260) + J.panel(M + cw + 24, top, cw, 260)
b += J.text(M + 40, top + 128, "Ratusan", 76, T, "bold") + J.para(M + 40, top + 186, "tanda dalam tulisan paku Mesopotamia", 29, T2, cw - 70)[0]
x2 = M + cw + 64
b += J.text(x2, top + 128, "30", 112, LI, "bold") + J.para(x2, top + 186, "tanda sahaja dalam tulisan Ugarit", 29, T2, cw - 70)[0]
p, yp = J.para(M, top + 260 + 66, "Hampir semua tanda mewakili konsonan sahaja, seperti huruf Arab.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 62, "Kawasan lain di Levant juga memakai abjad ketika itu. Contoh Ugarit terselamat kerana ditulis pada tanah liat, "
                "bukan kulit, kayu atau papirus.", 35, T2, PW)
J.check_fit(3, yp, "x")
J.render(SLUG, 3, J.page(3, h + b + p + p1 + two_lines("Sumber: Haring, The Egyptian background of early alphabetic writing", "(2025), hlm. 243; The Met, “Ugarit”")))

# 4 decipherment ---------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Dibaca dalam", "kira-kira setahun", size=120)
r, yr = J.num_rows(yb + 50, [
    ("Virolleaud perasan sesuatu", "Tandanya kurang 30: nampaknya ini abjad."),
    ("Bauer mengambil lima hari", "April 1930: bekas pemecah kod ini memberi bunyi kepada 20 tanda."),
    ("Dhorme membetulkannya", "Beberapa bacaan Bauer salah."),
], size=37, sub_size=31)
p, yp = J.para(M, yr + 62, "Mulai musim panas 1930, tablet itu dapat dibaca dan diterjemah.", 35, T, PW, weight="bold")
J.check_fit(4, yp, "x")
J.render(SLUG, 4, J.page(4, h + r + p + two_lines("Sumber: Craigie, BAR 9(5), 1983;", "Corré, “Anatomy of a Decipherment”, Wisconsin Academy (1966)")))

# 5 order --------------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Abjad, hawwaz,", "hutti, kalaman", size=112)
top, rh = yb + 40, 142
b = J.panel(M, top, TW, rh * 4 + 20)
LAT = {"a": "’", "x": "kh", "H": "ḥ", "T": "ṭ", "$": "sh", "D": "dh"}
for i, (ar, ks, extra) in enumerate((("أبجد", "a b g x d", "x"), ("هوز", "h w z", ""), ("حطي", "H T y", ""), ("كلمن", "k $ l m D n", "$ D"))):
    y = top + 84 + i * rh
    for c, k in enumerate(ks.split()):
        cx, dim = M + 76 + c * 104, k in extra.split()
        b += uga(cx, y, [k], 62, T2 if dim else LI, 0.45 if dim else 1, "middle")[0]
        b += J.text(cx, y + 40, LAT.get(k, k), 26, MU if dim else T, "normal", "middle")
    b += J.arabic(M + TW - 40, y - 52, ar, 62)[0]
p, yp = J.para(M, top + rh * 4 + 20 + 58, "Buang tiga huruf kelabu, dan susunannya sama dengan abjad Arab lama.", 34, T, PW, weight="bold")
J.check_fit(5, yp, "x")
J.render(SLUG, 5, J.page(5, h + b + p + two_lines("Sumber: CDLI Wiki, “Ugaritic”; Haring (2025), hlm. 249;", "Arnold, “The Present Order of the Alphabet in Arabic”")))

# 6 extra sounds ----------------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Lima bunyi yang", "anda kenal", size=116)
p, yp = J.para(M, yb + 72, "Abjad Semitik yang lazim hanya ada 22 huruf. Ugarit menulis bunyi tambahan yang turut ada dalam bahasa Arab:", 35, T2, PW)
top, cw = yp + 40, (TW - 4 * 16) / 5
b = ""
for i, (k, la, ar) in enumerate((("x", "kh", "خ"), ("D", "dh", "ذ"), ("Z", "ẓ", "ظ"), ("&", "th", "ث"), ("G", "gh", "غ"))):
    x = M + i * (cw + 16)
    b += J.panel(x, top, cw, 330) + uga(x + cw / 2, top + 110, [k], 78, LI, 1, "middle")[0]
    b += J.text(x + cw / 2, top + 178, la, 36, T, "bold", "middle") + J.arabic(x + cw / 2, top + 206, ar, 66, anchor="middle")[0]
p1, yp = J.para(M, top + 330 + 64, "Huruf Arab berkembang daripada tulisan Nabati. Enam huruf ditambah kepada 22 huruf asal.",
                35, T, PW, weight="bold")
J.check_fit(6, yp, "x")
J.render(SLUG, 6, J.page(6, h + p + b + p1 + two_lines("Sumber: Unicode, carta Ugaritic (U+10380); Arnold, “The Present Order", "of the Alphabet in Arabic”; Cambridge, The Ancient Languages…")))

# 7 words --------------------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Kata serumpun", "dengan Arab", size=116)
top, rh = yb + 42, 104
b = J.panel(M, top, TW, 96 + rh * 5)
cs = (M + 44, M + 230, M + 500, M + 700)
for x, s_, c in zip(cs, ("Maksud", "Ugarit", "Dibaca", "Arab"), (MU, LI, LI, T2)):
    b += J.text(x, top + 60, s_, 29, c, "bold")
b += f'<line x1="{M + 40}" y1="{top + 84}" x2="{M + TW - 40}" y2="{top + 84}" stroke="{MU}" stroke-width="2" opacity="0.6"/>'
for i, (m, ks, la, ar) in enumerate((("bapa", "a b", "’b", "ab"), ("rumah", "b t", "bt", "bayt"), ("tangan", "y d", "yd", "yad"),
                                     ("anjing", "k l b", "klb", "kalb"), ("raja", "m l k", "mlk", "malik"))):
    y = top + 154 + i * rh
    b += J.text(cs[0], y, m, 34, T2) + uga(cs[1], y, ks.split(), 52, LI)[0]
    b += J.text(cs[2], y, la, 42, LI, "bold") + J.text(cs[3], y, ar, 42, T, "bold")
p, yp = J.para(M, top + 96 + rh * 5 + 56, "Tulisan Ugarit lazimnya tidak menulis vokal.", 34, T, PW, weight="bold")
J.check_fit(7, yp, "x")
J.render(SLUG, 7, J.page(7, h + b + p + two_lines("Sumber: Klein Dictionary (Sefaria): av, bayit, yad, kelev, melekh;", "Haring (2025), hlm. 243")))

# 8 Baal ------------------------------------------------------------------------------------------------
KEY = "smiting_god"
h, yb, _ = J.headline(340, "Mitos Kanaan", "ditulis sendiri", size=116)
top = yb + 48
ph = J.photo_card(KEY, M, top, 330, 460, (0.08, 0.0, 0.92, 1.0))
p, yp = J.para(M + 366, top + 36, "Enam tablet menceritakan perjuangan dewa Baal mencari kedudukan. Penulisnya jurutulis bernama Ilimilku.", 35, T, TW - 382, weight="bold")
p1, yp = J.para(M + 366, yp + 60, "Patung di kiri ialah dewa Kanaan. Identitinya tidak dapat dipastikan.", 33, T2, TW - 382)
top += 460
p2, yp = J.para(M, top + 66, "Sebelum itu, agama orang Kanaan dikenali terutamanya melalui Bible. Kini teks mereka sendiri dapat dibaca.", 35, T2, PW)
J.check_fit(8, yp, KEY)
J.render(SLUG, 8, J.page(8, h + ph + p + p1 + p2 + J.sources("CDLI Wiki; The Met, “Gods and Goddesses of Canaan”", KEY)))

# 9 fall --------------------------------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Surat-surat akhir", "sebuah kota", size=120)
r, yr = J.num_rows(yb + 50, [
    ("Kebuluran", "Raja Ammurapi mengadu kepada Firaun tentang kelaparan."),
    ("Musuh mendarat", "Surat minta bantuan ke Carchemish mungkin tidak sempat dihantar."),
    ("Sekitar 1200 SM: musnah", "Kota itu terbakar dan ditinggalkan."),
], size=38, sub_size=31)
p, yp = J.para(M, yr + 62, "Tulisannya turut dilupakan, lebih 3,000 tahun.", 35, T, PW, weight="bold")
J.check_fit(9, yp, "x")
J.render(SLUG, 9, J.page(9, h + r + p + two_lines("Sumber: Atwood, “The Ugarit Archives”, Archaeology (2021);", "The Met, “Ugarit”")))

# 10 second order ---------------------------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Ada satu lagi", "susunan huruf", size=116)
top = yb + 50
b = J.panel(M, top, TW, 250)
for i, (k, la) in enumerate((("h", "h"), ("l", "l"), ("H", "ḥ"), ("m", "m"))):
    cx = M + TW / 2 + (i - 1.5) * 190
    b += uga(cx, top + 128, [k], 104, LI, 1, "middle")[0] + J.text(cx, top + 200, la, 40, T, "bold", "middle")
p, yp = J.para(M, top + 250 + 68, "Sebuah tablet Ugarit bermula dengan h-l-ḥ-m, bukan a-b-g-d.", 36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 62, "Bukti lebih awal ialah serpihan batu kapur dari Thebes, Mesir, kira-kira abad ke-15 SM. Susunan ini kekal dalam tulisan Arab Selatan purba dan Habsyah.", 35, T2, PW)
p2, yp = J.para(M, yp + 62, "Dua tradisi susunan huruf bertemu di satu kota.", 35, T2, PW)
J.check_fit(10, yp)
J.render(SLUG, 10, J.page(10, h + b + p + p1 + p2 + J.sources("Haring (2025), hlm. 248–250; Universiteit Leiden (2015)")))

# 11 CTA --------------------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bahasa Ugarit", J.globe(900, 1250, 380, 0.45))
