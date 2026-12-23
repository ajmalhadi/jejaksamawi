"""JS195 carousel "Assyria: empayar di sebalik Niniwe" (Kisah Bangsa 7, 13 Feb 2027).

python3 build_js195_assyria.py <out_dir> <geo_dir>
geo_dir: Natural Earth 10m files (public domain): coast.json, lakes.json, rivers.json, see build_js189_kanaan.py.
Site coordinates: Supabase geo 4, 283, 369, 370 (Pleiades): Assur, Kalhu, Dur-Sharrukin, Nineveh.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
GEO = sys.argv[2] if len(sys.argv) > 2 else "."
SLUG, N = "js195-assyria", 11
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
    """Land and rivers only: no modern borders and no modern country names."""
    kx, ky = w / (lon1 - lon0), h / (lat1 - lat0)
    P = lambda lo, la: (x + (lo - lon0) * kx, y + (lat1 - la) * ky)
    s = f'<defs><clipPath id="mp"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath></defs><g clip-path="url(#mp)">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{J.SURF2}"/>'
    for f in json.load(open(os.path.join(GEO, "rivers.json")))["features"]:
        g = f["geometry"]
        if not g:
            continue
        for ln in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            if any(lon0 - .5 < p[0] < lon1 + .5 and lat0 - .5 < p[1] < lat1 + .5 for p in ln):
                s += '<path d="M' + "L".join("%.1f,%.1f" % P(p[0], p[1]) for p in ln) + f'" stroke="{BL}" stroke-width="5" fill="none" opacity="0.6" stroke-linejoin="round"/>'
    return s, P


# 1 cover -----------------------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bangsa: Assyria", "Kotanya terbakar,", "tulisannya kekal",
              "Inilah Assyria, empayar di sebalik kota Niniwe.",
              "assyria_lamassu", "Lamassu, Kalhu (Nimrud)", op=0.95, size=112, cutout=False, credit="c. 883–859 SM")

# 2 the fire ----------------------------------------------------------------------------
KEY = "flood_cast"
h, yb, _ = J.headline(330, "Api yang", "menyelamatkan", size=116)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 290, (0.11, 0.1, 0.89, 0.75))
p, yp = J.para(M, top + 290 + 58, "Pada 612 SM, Niniwe dijarah. Perpustakaan Raja Ashurbanipal turut terbakar.", 38, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Tetapi tablet di dalamnya diperbuat daripada tanah liat. Api membakarnya hingga keras, seperti di dalam relau.", 35, T2, PW)
p2, yp = J.para(M, yp + 60, "Antara yang terselamat: kisah banjir besar dalam Epik Gilgamesh.", 35, LI, PW, weight="bold")
J.check_fit(2, yp, KEY)
J.render(SLUG, 2, J.page(2, h + ph + p + p1 + p2 + J.sources("Wisnom, History Today; British Museum, The Flood Tablet", KEY)))

# 3 Assur ---------------------------------------------------------------------------------
KEY = "assyria_caravan"
h, yb, _ = J.headline(330, "Bermula sebagai", "kota dagang", size=112)
top = yb + 46
ph = J.photo_card(KEY, M, top, 380, 470, (0.14, 0.08, 0.86, 0.92))
X, XW = M + 420, TW - 436
p, yp = J.para(X, top + 34, "Pada mulanya, belum ada negeri bernama Assyria. Yang ada hanya kota Assur di tepi Sungai Tigris.", 36, T, XW, weight="bold")
p1, yp = J.para(X, yp + 60, "Dewa kota itu juga bernama Assur, dan dianggap raja sebenarnya.", 34, T2, XW)
y0 = max(yp + 50, top + 470 + 30)
q, yq = J.para(M + 40, y0 + 62, "Saudagarnya membawa timah dan tekstil dengan karavan keldai ke Kanesh, di Anatolia, "
               "untuk ditukar dengan emas dan perak.", 34, T, TW - 80)
b = J.panel(M, y0, TW, yq + 40 - y0) + q
J.check_fit(3, yq + 40, KEY)
J.render(SLUG, 3, J.page(3, h + ph + p + p1 + b + J.sources("Larsen, Ancient Kanesh; Veenhof (2008); The Met, 326712", KEY)))

# 4 the letter --------------------------------------------------------------------------------
KEY = "assyria_letter"
h, yb, _ = J.headline(330, "Surat yang", "tidak cukup ruang", size=112)
top = yb + 44
ph = J.photo_card(KEY, M, top, TW, 278, (0.08, 0.21, 0.92, 0.77))
p, yp = J.para(M, top + 278 + 54, "Ashur-muttabbil, saudagar dari Assur, menulis surat ini. Isterinya, Kunanniya, antara penerimanya.", 37, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Isinya nampaknya pertikaian keluarga di Kanesh tentang pemilikan hamba perempuan. Apabila tablet penuh, "
                "dia menambah nota pada tablet kecil, dalam sampul tanah liat yang sama.", 34, T2, PW)
p2, yp = J.para(M, yp + 58, "Usianya hampir 4,000 tahun.", 36, LI, PW, weight="bold")
J.check_fit(4, yp, KEY)
J.render(SLUG, 4, J.page(4, h + ph + p + p1 + p2 + J.sources("The Met, laman koleksi 326712", KEY)))

# 5 map of capitals ------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Ibu kota yang", "berpindah", size=116)
top, mw, mh = yb + 40, 430, 660
s, P = region_map(M, top, mw, mh, 42.62, 44.12, 35.12, 36.82)
for i, (name, lon, lat, dx, dy, anc) in enumerate((("Assur", 43.2613, 35.4556, 34, 10, "start"), ("Kalhu", 43.3315, 36.1, 34, 14, "start"),
                                     ("Dur-Sharrukin", 43.2314, 36.5066, 34, 2, "start"), ("Niniwe", 43.1599, 36.3608, -34, 10, "end"))):
    a, b_ = P(lon, lat)
    c = LI if name == "Niniwe" else T
    s += f'<circle cx="{a:.1f}" cy="{b_:.1f}" r="20" fill="{c}"/>' + J.text(a, b_ + 9, str(i + 1), 26, J.ONLIME, "bold", "middle") + J.text(a + dx, b_ + dy, name, 30, c, "bold", anc)
a, b_ = P(42.95, 35.78)
s += J.text(a, b_, "S. Tigris", 25, BL, "normal", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{mw}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
X, XW, y0, g = M + mw + 36, TW - mw - 40, top - 8, ""
for i, (t, d) in enumerate((("1  Assur", "Ibu kota asal, kekal sebagai pusat agama."), ("2  Kalhu", "Dipilih Ashurnasirpal II, raja 883–859 SM."),
                            ("3  Dur-Sharrukin", "Diasaskan Sargon II, lalu ditinggalkan selepas dia terbunuh dalam perang."),
                            ("4  Niniwe", "Dipilih Sennacherib, raja 704–681 SM. Ibu kota besar terakhir."))):
    g += J.text(X, y0 + 38, t, 35, LI if i == 3 else T, "bold")
    d_, y0 = J.para(X, y0 + 84, d, 31, T2, XW)
    g += d_
    y0 += 28
J.check_fit(5, max(y0 - 28, top + mh), "x")
J.render(SLUG, 5, J.page(5, h + s + g + two_lines("Sumber: The Met, Assyria 1365–609 B.C.; The Met, Nineveh",
                                                  "Peta: utara Iraq hari ini · Natural Earth; titik: Pleiades")))

# 6 Nineveh ------------------------------------------------------------------------------------------
KEY = "assyria_siege"
h, yb, _ = J.headline(330, "Istana tanpa", "tandingan", size=120)
top = yb + 46
ph = J.photo_card(KEY, M, top, 400, 600, (0.12, 0.1, 0.9, 0.93))
X, XW = M + 438, TW - 454
p, yp = J.para(X, top + 34, "Itulah nama istana Sennacherib di Niniwe.", 37, T, XW, weight="bold")
p1, yp = J.para(X, yp + 58, "Dindingnya dipahat dengan perang: kota dikepung, pemanah dan barisan tawanan.", 33, T2, XW)
p2, yp = J.para(X, yp + 58, "Dia juga membina sistem air untuk kotanya. Akueduknya di Jerwan mungkin yang tertua diketahui di dunia.", 33, T2, XW)
J.check_fit(6, max(yp, top + 600), KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + p1 + p2 + J.sources("The Met, Nineveh; Columbia University, Jerwan Aqueduct", KEY)))

# 7 deportation ------------------------------------------------------------------------------------------
KEY = "assyria_captives"
h, yb, _ = J.headline(322, "Penduduk yang", "dipindahkan", size=116)
top = yb + 44
ph = J.photo_card(KEY, M, top, 400, 370, (0.2, 0.14, 0.84, 0.88))
X, XW = M + 438, TW - 454
p, yp = J.para(X, top + 34, "Assyria memindahkan ratusan ribu orang, mungkin berjuta-juta.", 36, T, XW, weight="bold")
p1, yp = J.para(X, yp + 56, "Lazimnya mereka dipindahkan bersama keluarga, untuk membangunkan tanah dan mengurangkan risiko pemberontakan.", 32, T2, XW)
y0 = max(yp + 34, top + 370 + 24)
q0 = J.text(M + 40, y0 + 60, "Bekalan dalam sepucuk surat rasmi:", 31, MU)
chips, cx, cy = "", M + 40, y0 + 88
for c in ("makanan", "pakaian", "kantung air", "sepasang kasut", "minyak"):
    sv, sw, sh = J.pill(cx, cy, c, 30, outline=AM, tcolor=AM, padx=22)
    if cx + sw > M + TW - 30:
        cx, cy = M + 40, cy + sh + 16
        sv, sw, sh = J.pill(cx, cy, c, 30, outline=AM, tcolor=AM, padx=22)
    chips += sv
    cx += sw + 14
b = J.panel(M, y0, TW, cy + sh + 26 - y0) + q0 + chips
J.check_fit(7, cy + sh + 26, KEY)
J.render(SLUG, 7, J.page(7, h + ph + p + p1 + b + J.sources("Radner, Mass deportation (UCL, 2012)", KEY)))

# 8 King's Road ----------------------------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Surat yang", "berganti kurier", size=116)
top = yb + 46
b = J.panel(M, top, TW, 252)
xs = [M + 84 + i * (TW - 168) / 4 for i in range(5)]
ly = top + 138
b += f'<line x1="{xs[0]}" y1="{ly}" x2="{xs[-1]}" y2="{ly}" stroke="{LI}" stroke-width="5" stroke-dasharray="2 14" stroke-linecap="round"/>'
for i, x in enumerate(xs):
    b += f'<path d="M{x-34},{ly+26} v-38 l34,-26 l34,26 v38 z" fill="{J.SURF2}" stroke="{T if 0 < i < 4 else LI}" stroke-width="4" stroke-linejoin="round"/><rect x="{x-9}" y="{ly}" width="18" height="26" fill="{T if 0 < i < 4 else LI}"/>'
    if i < 4:
        mx = (x + xs[i + 1]) / 2
        b += f'<rect x="{mx-22}" y="{ly-66}" width="44" height="30" rx="5" fill="{AM}"/><path d="M{mx-20},{ly-64} l20,16 l20,-16" stroke="{J.SURF}" stroke-width="4" fill="none"/>'
b += J.text(M + TW / 2, top + 224, "Setiap stesen: kurier baharu, sepasang baghal baharu", 31, T, "bold", "middle")
p, yp = J.para(M, top + 252 + 60, "Assyria membina “Jalan Raja”, rangkaian stesen untuk urusan negara sahaja.", 38, T, PW, weight="bold")
p1, yp = J.para(M, yp + 60, "Baghal dipakai berpasangan supaya risiko kurier terkandas berkurang. Dari Que di selatan Anatolia ke pusat Assyria, kira-kira 700 km garis lurus, anggarannya empat hingga lima hari.", 35, T2, PW)
p2, yp = J.para(M, yp + 60, "Kelajuan ini menjadi ukuran di Timur Tengah hingga telegraf Uthmaniyah pada 1865.", 35, LI, PW, weight="bold")
J.check_fit(8, yp, "x")
J.render(SLUG, 8, J.page(8, h + b + p + p1 + p2 + two_lines("Sumber: Radner, The King’s Road (UCL, 2012)", "Ilustrasi: Jejak Samawi")))

# 9 Yunus ------------------------------------------------------------------------------------------------------
KEY = "nebi_yunus_1932"
h, yb, _ = J.headline(312, "Kota dalam", "kisah Yunus a.s.", size=104)
top = yb + 36
ph = J.photo_card(KEY, M, top, TW, 180, (0.16, 0.26, 0.92, 0.66))
b, y0 = "", top + 180 + 16
for kind, lab, ref, d in (("quran", None, "QS as-Saffat 37:147–148", "Baginda diutus kepada seratus ribu orang atau lebih, lalu mereka beriman. Nama kotanya tidak disebut."),
                     ("riwayat", None, "Kitab Yunus 1:2", "Kota itu dinamakan Niniwe."),
                     ("hadis", "Riwayat sirah", "Sirah Ibn Ishaq (mursal, lemah)", "Di Taif, Rasulullah ﷺ menyebut Niniwe, kota asal Addas, sebagai kota lelaki soleh, Yunus bin Matta.")):
    sp, sw, sh = J.source_pill(M + 32, y0 + 20, kind, lab)
    q, yq = J.para(M + 32, y0 + 20 + sh + 46, d, 32, T, TW - 80)
    b += J.panel(M, y0, TW, yq + 24 - y0) + sp + J.text(M + 32 + sw + 20, y0 + 20 + sh / 2 + 9, ref, 27, MU) + q
    y0 = yq + 24 + 12
J.check_fit(9, y0 - 12, KEY)
J.render(SLUG, 9, J.page(9, h + ph + b + J.sources("al-Quran; Bible; Ibn Kathir, al-Bidaya wa al-Nihaya 3:136", KEY)))

# 10 fall ----------------------------------------------------------------------------------------------------------
KEY = "nineveh_mounds"
h, yb, _ = J.headline(325, "Tiga bulan,", "lalu runtuh", size=116)
top = yb + 42
ph = J.photo_card(KEY, M, top, TW, 230, (0.2, 0.3, 0.92, 0.68))
y0, p = top + 230 + 14, ""
for yr_, d in (("614 SM", "Kota Assur jatuh kepada orang Media."),
               ("612 SM", "Babylon dan Media mengepung Niniwe kira-kira tiga bulan, lalu memusnahkannya."),
               ("609 SM", "Raja Ashur-uballit dan sekutunya, Mesir, cuba merebut semula Harran.")):
    p += J.text(M, y0 + 40, yr_, 38, LI, "bold")
    d_, y0 = J.para(M + 190, y0 + 38, d, 34, T, TW - 200)
    p += d_
    y0 += 14
q, yq = J.para(M + 36, y0 + 10 + 56, "Orang Assyria hari ini, yang bahasanya sejenis bahasa Aram baharu, percaya mereka keturunan Assyria purba.", 33, T, TW - 72)
b = J.panel(M, y0 + 10, TW, yq + 28 - y0 - 10) + q
J.check_fit(10, yq + 28, KEY)
J.render(SLUG, 10, J.page(10, h + ph + p + b + J.sources("Kronikel ABC 3 (Livius); University of Helsinki", KEY)))

# 11 CTA -----------------------------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bangsa Assyria", J.globe(900, 1250, 380, 0.45))
