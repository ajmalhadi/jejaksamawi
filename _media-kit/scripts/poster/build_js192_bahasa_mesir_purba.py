"""JS192 carousel "Bahasa Mesir Purba: tulisan para Firaun" (Kisah Bahasa 5, 31 Jan 2027).

python3 build_js192_bahasa_mesir_purba.py <out_dir>
Hieroglyphs: Noto Sans Egyptian Hieroglyphs (OFL), drawn as paths so no font registration is needed.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SLUG, N = "js192-bahasa-mesir-purba", 11
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI = J.TXT, J.TXT2, J.MUTED, J.LIME
PW = TW - 16

# ---- hieroglyphs (Gardiner code -> code point) ----
FONT = TTFont(os.path.join(J.ASSETS, "fonts", "NotoSansEgyptianHieroglyphs-Regular.ttf"))
GS, CMAP = FONT.getGlyphSet(), FONT.getBestCmap()
G = {"Q3": 0x132AA, "X1": 0x133CF, "V4": 0x1336F, "E23": 0x130ED, "Aa15": 0x1341D, "M17A": 0x131CC, "S29": 0x132F4,
     "N5": 0x131F3, "F31": 0x1311F, "O1": 0x13250, "D21": 0x1308B, "D54": 0x130BB, "F1": 0x130FE}


STROKE = 2.2  # extra outline in px, so thin signs stay readable on a phone


def hiero(cx, cy, code, box, color=T, maxh=None):
    """Draw one sign centred on (cx, cy), scaled to fit box x maxh."""
    g = GS[CMAP[G[code]]]
    bp, pen = BoundsPen(GS), SVGPathPen(GS)
    g.draw(bp)
    g.draw(pen)
    x0, y0, x1, y1 = bp.bounds
    sc = min(box / (x1 - x0), (maxh or box) / (y1 - y0))
    return (f'<path transform="translate({cx - (x0 + x1) / 2 * sc:.1f},{cy + (y0 + y1) / 2 * sc:.1f}) '
            f'scale({sc:.5f},{-sc:.5f})" d="{pen.getCommands()}" fill="{color}" stroke="{color}" stroke-width="{STROKE / sc:.0f}"/>')


def stone_ghost(key, x, y, h, op=0.95, cutout=True):
    """Like J.photo_ghost, for a stone on a dark studio backdrop: outline cut out, own colours kept."""
    import cv2
    import numpy as np
    from PIL import Image, ImageFilter
    im = J._open_photo(key)
    w = int(h * im.width / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    m, tmp = np.zeros((h, w), "uint8"), np.zeros((1, 65))
    cv2.grabCut(np.asarray(im)[..., ::-1].copy(), m, (int(w * .19), int(h * .1), int(w * .63), int(h * .8)), tmp, tmp.copy(), 6, cv2.GC_INIT_WITH_RECT)
    keep = np.isin(m, (1, 3)).astype("uint8")
    n, lab, st, _ = cv2.connectedComponentsWithStats(keep)
    keep = (lab == 1 + st[1:, cv2.CC_STAT_AREA].argmax()).astype("uint8")
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((25, 25), "uint8"))
    mask = Image.fromarray(keep * 255).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6))
    a = np.asarray(mask, float) * op * np.clip((0.97 - np.mgrid[0:h, 0:w][0] / h) / 0.35, 0, 1)
    return J._embed(Image.fromarray(np.dstack([np.asarray(im), a.astype("uint8")]).astype("uint8"), "RGBA"), x, y, w, h, "PNG")


def cartouche(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{J.SURF}" stroke="{LI}" stroke-width="6"/>'
            f'<line x1="{x + w + 12}" y1="{y + 14}" x2="{x + w + 12}" y2="{y + h - 14}" stroke="{LI}" stroke-width="8" stroke-linecap="round"/>')


def two_lines(a, b):
    for ln in (a, b):
        if J.tw(ln, 26) > TW + 4:
            print("WARNING source line too wide:", ln)
    return J.text(M, H - M - 18, a, 26, MU) + J.text(M, H - M + 20, b, 26, MU)


# 1 cover -------------------------------------------------------------------------
J.photo_ghost = stone_ghost
J.cover_photo(SLUG, "Kisah Bahasa: Mesir Purba", "Tulisan para", "Firaun",
              "Berabad-abad maknanya hilang. Bagaimana ia dibaca semula?",
              "alexander_cartouche", "Kartuš Iskandar", x=330, y=20, h=1000, op=0.95, size=160,
              credit="332–305 SM")

# 2 what it is ----------------------------------------------------------------------
KEY = "scribe_palette"
h, yb, _ = J.headline(330, "“Ucapan", "dewa”", size=130)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 330, (0.08, 0.1, 0.92, 0.95))
p, yp = J.para(M, top + 330 + 62, "Itulah nama yang diberikan orang Mesir kepada tulisan mereka. Orang Yunani menyebutnya hieroglif: “ukiran suci”.",
               36, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Contoh terawal ditemui di Abydos, sekitar 3250 SM. Kira-kira 500 tanda lazim digunakan.", 35, T2, PW)
J.check_fit(2, yp, KEY)
J.render(SLUG, 2, J.page(2, h + ph + p + p1 + J.sources("Allen, Middle Egyptian, hlm. 2; Regulski (makam U-j)", KEY)))

# 3 three jobs of a sign ---------------------------------------------------------------
h, yb, _ = J.headline(330, "Satu gambar,", "tiga tugas", size=124)
top, rh = yb + 44, 214
b = ""
for i, (code, t, d) in enumerate((
        ("O1", "Gambar", "Tanda rumah boleh bermaksud “rumah”."),
        ("D21", "Bunyi", "Tanda rumah (p-r) dan mulut (r) turut dipakai untuk mengeja “benih”."),
        ("D54", "Penentu makna", "Tanda di hujung kata, tidak dibunyikan. Kaki berjalan menandakan pergerakan."))):
    y = top + i * (rh + 20)
    b += J.panel(M, y, TW, rh) + hiero(M + 120, y + rh / 2, code, 130, LI, 120)
    b += J.text(M + 236, y + 62, t, 38, T, "bold") + J.para(M + 236, y + 112, d, 31, T2, TW - 280)[0]
yp = top + 3 * rh + 40
J.check_fit(3, yp, "x")
J.render(SLUG, 3, J.page(3, h + b + two_lines("Sumber: Allen, Middle Egyptian, hlm. 3–4;", "University of St Andrews, senarai tanda hieroglif")))

# 4 direction ------------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Mana satu", "permulaannya?", size=120)
top = yb + 46
b = J.panel(M, top, TW, 300) + hiero(M + TW / 2, top + 125, "E23", 300, LI, 170)
b += J.text(M + 44, top + 262, "←  Mula membaca dari sini", 32, T, "bold")
p, yp = J.para(M, top + 300 + 66, "Cari haiwan atau manusia. Mukanya biasanya menghadap ke arah permulaan baris.", 38, T, PW, weight="bold")
p1, yp = J.para(M, yp + 64, "Hieroglif boleh ditulis ke kiri atau ke kanan, malah menegak. Namun orang Mesir lebih gemar menulis dari kanan "
                "ke kiri, seperti tulisan Arab.", 35, T2, PW)
J.check_fit(4, yp, "x")
J.render(SLUG, 4, J.page(4, h + b + p + p1 + two_lines("Sumber: Allen, Middle Egyptian, hlm. 4–5;", "Fitzwilliam Museum, “Writing” (arah muka haiwan)")))

# 5 four scripts, one language -----------------------------------------------------------------
h, yb, _ = J.headline(320, "Satu bahasa,", "empat tulisan", size=120)
r, yr = J.num_rows(yb + 36, [
    ("Hieroglif", "Ukiran di kuil, makam dan monumen."),
    ("Hieratik", "Tulisan tangan, hampir setua hieroglif."),
    ("Demotik", "Daripada hieratik, sekitar 650 SM."),
    ("Qibti", "Huruf Yunani dan beberapa tanda demotik."),
], size=36, sub_size=30)
p, yp = J.para(M, yr + 56, "Bahasa Mesir serumpun jauh dengan bahasa Arab.", 34, T, PW, weight="bold")
J.check_fit(5, yp, "x")
J.render(SLUG, 5, J.page(5, h + r + p + two_lines("Sumber: Allen, Middle Egyptian, hlm. 1–2, 7–9;", "UCL Digital Egypt, “Coptic”; Britannica, “Afro-Asiatic languages”")))

# 6 the last inscription ----------------------------------------------------------------------------
KEY = "philae_kiosk"
h, yb, _ = J.headline(320, "24 Ogos 394:", "ukiran terakhir", size=116)
top = yb + 42
ph = J.photo_card(KEY, M, top, TW, 390, (0.03, 0.1, 0.96, 0.85))
p, yp = J.para(M, top + 390 + 60, "Inskripsi hieroglif terakhir yang diketahui diukir di Philae, selatan Mesir.", 37, T, PW, weight="bold")
p1, yp = J.para(M, yp + 58, "Mesir ketika itu beralih kepada agama Kristian. Hieroglif dikaitkan dengan kuil berhala, lalu ilmu membacanya lenyap.",
                34, T2, PW)
J.check_fit(6, yp, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + p1 + J.sources("Allen, Middle Egyptian, hlm. 9; Hoffmann, LMU (2022)", KEY)))

# 7 Arabic scholars -------------------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Sarjana Arab", "turut mencuba", size=120)
p, yp = J.para(M, yb + 70, "Dhu al-Nun al-Misri (abad ke-9) dan Ibn Wahshiyya (sekitar abad ke-10) dikaitkan dengan karya tentang tulisan purba.",
               36, T, PW, weight="bold")
top, cw, ch = yp + 44, (TW - 24) / 2, 356
b = J.panel(M, top, cw, ch) + J.panel(M + cw + 24, top, cw, ch)
for x, t, d in ((M + 36, "Okasha El-Daly", "Beberapa sarjana Arab berjaya mengenal pasti sekurang-kurangnya separuh tanda abjad hieroglif."),
                (M + cw + 60, "Yale Peabody", "Huruf Arab dalam senarai Ibn Wahshiyya tidak sepadan dengan bunyi hieroglif sebenar.")):
    b += J.text(x, top + 66, t, 36, LI, "bold") + J.para(x, top + 122, d, 33, T, cw - 66)[0]
p1, yp = J.para(M, top + ch + 62, "Penilaian El-Daly dipertikaikan. Senarai itu pun diragui sebagai karya Ibn Wahshiyya.", 34, T2, PW)
J.check_fit(7, yp, "x")
J.render(SLUG, 7, J.page(7, h + p + b + p1 + two_lines("Sumber: El-Daly, UCLA Encyclopedia of Egyptology (2025), hlm. 1, 7–11;",
                                                       "Yale Peabody Museum, Echoes of Egypt (2013)")))

# 8 Rosetta -------------------------------------------------------------------------------------------------
KEY = "rosetta_copy"
h, yb, _ = J.headline(330, "Batu yang", "membuka kunci", size=120)
top = yb + 46
ph = J.photo_card(KEY, M, top, 390, 500, (0.12, 0.09, 0.88, 0.9))
X, XW = M + 390 + 38, TW - 390 - 46
p, yp = J.para(X, top + 36, "Julai 1799: Batu Rosetta ditemui di Rashid, Mesir.", 37, T, XW, weight="bold")
p1, yp = J.para(X, yp + 60, "Satu dekri yang sama, dalam tiga tulisan:", 34, T2, XW)
b = ""
for i, s in enumerate(("Hieroglif", "Demotik", "Yunani")):
    b += J.text(X, yp + 62 + i * 54, "•  " + s, 36, LI, "bold")
p2, yp = J.para(M, max(top + 500, yp + 180) + 64, "Bahasa Yunani masih difahami. Maka teks itu menjadi petunjuk bagi dua tulisan yang lain.", 35, T, PW, weight="bold")
J.check_fit(8, yp, KEY)
J.render(SLUG, 8, J.page(8, h + ph + p + p1 + b + p2 + J.sources("Smithsonian Magazine (2022)", KEY)))

# 9 Ptolemy ---------------------------------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Nama raja", "dalam bingkai", size=120)
top, ch = yb + 52, 210
cwid = TW - 24
b = cartouche(M, top, cwid, ch)
seq = (("Q3", "P"), ("X1", "T"), ("V4", "O"), ("E23", "L"), ("Aa15", "M"), ("M17A", "E"), ("S29", "S"))
step = (cwid - 130) / len(seq)
for i, (code, la) in enumerate(seq):
    cx, hot = M + 65 + step * (i + 0.5), code == "E23"
    b += hiero(cx, top + ch / 2, code, step - 18, LI if hot else T, 110)
    b += J.text(cx, top + ch + 62, la, 46, LI if hot else T, "bold", "middle")
p, yp = J.para(M, top + ch + 136, "Bingkai bujur, atau kartuš, menandakan nama raja. Yang ini: Ptolemy.", 37, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Thomas Young mengenal pasti nama itu. Jean-François Champollion pula membaca tandanya satu demi satu.", 34, T2, PW)
p2, yp = J.para(M, yp + 60, "Di sini singa berbunyi L. Tanda yang sama ialah tanda kedua dalam nama Cleopatra.", 34, LI, PW, weight="bold")
J.check_fit(9, yp, "x")
J.render(SLUG, 9, J.page(9, h + b + p + p1 + p2 + two_lines("Sumber: Davidson, London Review of Books 45(3), 2023;", "Smithsonian Magazine (2022). Tanda disusun sebaris.")))

# 10 Ramesses ---------------------------------------------------------------------------------------------------
KEY = "coptic_leaves"
h, yb, _ = J.headline(320, "Antara kuncinya:", "bahasa Qibti", size=116)
top, ch = yb + 44, 180
b = cartouche(M, top, cwid, ch)
seq = (("N5", "Ra", "matahari"), ("F31", "m-s", "lahir"), ("S29", "s", ""), ("S29", "s", ""))
step = (cwid - 160) / 4
for i, (code, la, mean) in enumerate(seq):
    cx = M + 80 + step * (i + 0.5)
    b += hiero(cx, top + ch / 2, code, 110, LI if i < 2 else T, 104)
    b += J.text(cx, top + ch + 52, la, 40, LI if i < 2 else T, "bold", "middle") + J.text(cx, top + ch + 92, mean, 28, T2, "normal", "middle")
top2 = top + ch + 128
ph = J.photo_card(KEY, M, top2, 300, 330, (0.03, 0.03, 0.5, 0.75))
X, XW = M + 336, TW - 352
p, yp = J.para(X, top2 + 34, "Champollion belajar bahasa Qibti. Di situ, perkataan “matahari” masih ada: ra.", 34, T, XW, weight="bold")
p1, yp = J.para(X, yp + 54, "Menurut kisah masyhur, nama Ramesses dibaca pada 14 September 1822.", 33, LI, XW, weight="bold")
p2, yp = J.para(X, yp + 54, "Quack (2025) meragui tarikh itu.", 33, T2, XW)
J.check_fit(10, max(yp, top2 + 330), KEY)
J.render(SLUG, 10, J.page(10, h + b + ph + p + p1 + p2 + J.sources("National Geographic; Hoffmann, LMU; Quack, Abgadiyat 19", KEY)))

# 11 CTA --------------------------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai bahasa", "Mesir Purba", J.globe(900, 1250, 380, 0.45))
