"""JS189 carousel "Kanaan: penduduk tanah yang didatangi Ibrahim" (Kisah Bangsa 4, 23 Jan 2027).

python3 build_js189_kanaan.py <out_dir> <geo_dir>
geo_dir holds Natural Earth 10m files (public domain, raw.githubusercontent.com/nvkelso/natural-earth-vector/
master/geojson/): ne_10m_land -> coast.json, ne_10m_lakes -> lakes.json, ne_10m_rivers_lake_centerlines -> rivers.json.
Site coordinates: Pleiades 668216 (Byblos), 678393 (Sidon), 678437 (Tyre), 779967430 (Hazor), 687928 (Jerusalem),
687915 (Hebron), 687839 (Ascalon), 687902 (Gaza); Shechem = Tell Balata pin already on the site.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
GEO = sys.argv[2] if len(sys.argv) > 2 else "."
SLUG, N = "js189-kanaan", 11
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI, BL = J.TXT, J.TXT2, J.MUTED, J.LIME, "#9CC8FF"
PW = TW - 16


def two_lines(a, b):
    for ln in (a, b):
        if J.tw(ln, 26) > TW + 4:
            print("WARNING source line too wide:", ln)
    return J.text(M, H - M - 18, a, 26, MU) + J.text(M, H - M + 20, b, 26, MU)


def region_map(x, y, w, h, lon0, lon1, lat0, lat1):
    """Coast, lakes and the Jordan only: no modern borders and no modern country names."""
    kx, ky = w / (lon1 - lon0), h / (lat1 - lat0)
    P = lambda lo, la: (x + (lo - lon0) * kx, y + (lat1 - la) * ky)
    s = f'<defs><clipPath id="mp"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath></defs><g clip-path="url(#mp)">'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#101A26"/>'

    def polys(fn, fill):
        out = ""
        for f in json.load(open(os.path.join(GEO, fn)))["features"]:
            g = f["geometry"]
            for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
                r = poly[0]
                if not any(lon0 - 1 < p[0] < lon1 + 1 and lat0 - 1 < p[1] < lat1 + 1 for p in r):
                    continue
                q = [(min(max(p[0], lon0 - 3), lon1 + 3), min(max(p[1], lat0 - 3), lat1 + 3)) for p in r]
                out += '<path d="M' + "L".join("%.1f,%.1f" % P(*p) for p in q) + f'Z" fill="{fill}"/>'
        return out
    s += polys("coast.json", J.SURF2)
    for f in json.load(open(os.path.join(GEO, "rivers.json")))["features"]:
        g = f["geometry"]
        if not g or "Jordan" not in str(f["properties"].get("name")):
            continue
        for ln in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            s += ('<polyline points="' + " ".join("%.1f,%.1f" % P(p[0], p[1]) for p in ln)
                  + f'" fill="none" stroke="{BL}" stroke-width="3" opacity="0.75"/>')
    s += polys("lakes.json", "#3F6E9C")
    return s, P


# 1 cover ------------------------------------------------------------------------
J.cover_photo(SLUG, "Kisah Bangsa: Kanaan", "Tanah itu sudah", "berpenghuni",
              "Siapakah orang Kanaan, penduduk tanah yang didatangi Ibrahim a.s.?",
              "jericho_frith", "Mata air Jericho, Palestin", cutout=False, size=120, credit="Francis Frith, c. 1857")

# 2 arrival ------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Bukan tanah", "yang kosong", size=120)
top = yb + 44
sp, sw, sh = J.source_pill(M + 40, top + 32, "quran")
q, yq = J.para(M + 40, top + 138, "“Dan Kami selamatkan dia dan (sepupunya) Nabi Lut ke negeri yang Kami limpahkan berkat padanya "
               "untuk umat manusia.”", 34, T, TW - 80)
b = J.panel(M, top, TW, yq + 40 - top) + sp + J.text(M + 40 + sw + 24, top + 66, "QS al-Anbiya’ 21:71", 30, MU) + q
top = yq + 40 + 24
sp, sw, sh = J.source_pill(M + 40, top + 32, "riwayat")
q, yq = J.para(M + 40, top + 138, "Kejadian menamakan penduduknya. Ketika Ibrahim a.s. tiba di Syikhem, “orang Kanaan” sudah diam di negeri itu.",
               34, T, TW - 80)
b += J.panel(M, top, TW, yq + 40 - top) + sp + J.text(M + 40 + sw + 24, top + 66, "Kejadian 12:6", 30, MU) + q
J.check_fit(2, yq + 40)
J.render(SLUG, 2, J.page(2, h + b + J.sources("QS al-Anbiya’ 21:71 (terj. Basmeih); Kejadian 12:5–6")))

# 3 purchase -------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Beliau membeli", "tanah kuburan", size=112)
top = yb + 46
sp, sw, sh = J.source_pill(M + 40, top + 36, "riwayat")
q, yq = J.para(M + 40, top + 146, "Menurut Kejadian, apabila Sarah wafat di Hebron, Ibrahim a.s. menyebut dirinya orang asing dan "
               "pendatang di situ.", 34, T, TW - 80)
q2, yq = J.para(M + 40, yq + 58, "Beliau meminta tanah kuburan daripada penduduk tempatan.", 34, T, TW - 80)
b = J.panel(M, top, TW, yq + 44 - top) + sp + J.text(M + 40 + sw + 24, top + 70, "Kejadian 23:2–20", 30, MU) + q + q2
top = yq + 44 + 24
b += J.panel(M, top, TW, 214)
b += J.text(M + 40, top + 128, "400", 112, LI, "bold") + J.text(M + 40, top + 174, "syikal perak", 28, T2)
q, yq = J.para(M + 330, top + 62, "dibayar kepada Efron, orang Het, untuk ladang dan gua Makhpela di Hebron (al-Khalil).", 34, T, TW - 370)
J.check_fit(3, top + 214)
J.render(SLUG, 3, J.page(3, h + b + q + J.sources("Kejadian 23:2–20")))

# 4 map --------------------------------------------------------------------------------
h, yb, _ = J.headline(320, "Dari Sidon", "hingga Gaza", size=112)
top, mw, mh = yb + 40, 500, 610
s, P = region_map(M, top, mw, mh, 33.5, 36.75, 31.05, 34.4)
for name, lon, lat, dx, dy, anc in (
        ("Byblos", 35.6461, 34.1192, -18, 9, "end"), ("Sidon", 35.3728, 33.5619, -18, 9, "end"),
        ("Tyre", 35.2018, 33.2693, -18, 9, "end"), ("Hazor", 35.5668, 33.0192, 20, 9, "start"),
        ("Syikhem", 35.2851, 32.2133, -18, 9, "end"), ("Baitulmaqdis", 35.2350, 31.7772, -16, -14, "middle"),
        ("Hebron", 35.1022, 31.5248, -6, 36, "middle"), ("Asqalan", 34.5505, 31.6648, -14, 2, "end"),
        ("Gaza", 34.4517, 31.5202, -16, 24, "end")):
    a, b_ = P(lon, lat)
    hot = name in ("Sidon", "Gaza")
    s += f'<circle cx="{a:.1f}" cy="{b_:.1f}" r="8" fill="{LI if hot else T}"/>'
    s += J.text(a + dx, b_ + dy, name, 27, LI if hot else T, "bold", anc)
a, b_ = P(34.13, 32.75)
s += J.text(a, b_, "Laut", 24, BL, "normal", "middle") + J.text(a, b_ + 30, "Mediterranean", 24, BL, "normal", "middle")
s += f'</g><rect x="{M}" y="{top}" width="{mw}" height="{mh}" rx="28" fill="none" stroke="{J.LINE}" stroke-width="2"/>'
X, XW = M + mw + 36, TW - mw - 44
p, yp = J.para(X, top + 36, "Begitulah Kejadian 10:19 melukiskan sempadan orang Kanaan.", 33, T2, XW)
p1, yp = J.para(X, yp + 58, "Kanaan bukan satu kerajaan. Ia terdiri daripada banyak negara kota.", 33, T, XW, weight="bold")
p2, yp = J.para(X, yp + 58, "Sempadannya berbeza mengikut sumber. Byblos di utara Sidon juga negara kota Kanaan.", 33, T2, XW)
J.check_fit(4, max(yp, top + mh), "x")
J.render(SLUG, 4, J.page(4, h + s + p + p1 + p2 + two_lines(
    "Sumber: Kejadian 10:19; Encyclopaedia Judaica, “Canaan, Land of”", "Peta: pantai dan sungai hari ini · Natural Earth, Pleiades")))

# 5 first mention ------------------------------------------------------------------------
KEY = "kanaan_scarab"
h, yb, _ = J.headline(340, "“Pencuri dan", "orang Kanaan”", size=120)
top = yb + 48
ph = J.photo_card(KEY, M, top, 430, 310, (0, 0, 1, 1))
p, yp = J.para(M + 466, top + 40, "Pada abad ke-18 SM, nama mereka muncul dalam sepucuk surat dari Mari, di Syria hari ini.", 35, T, TW - 482, weight="bold")
top += 310 + 66
p2, yp = J.para(M, top, "Menurut surat itu, “pencuri dan orang Kanaan” berada di sebuah kota bernama Rahisum.", 35, T2, PW)
p1, yp = J.para(M, yp + 66, "Itulah antara sebutan terawal nama Kanaan yang diketahui.", 37, T, PW, weight="bold")
J.check_fit(5, yp, KEY)
J.render(SLUG, 5, J.page(5, h + ph + p + p2 + p1 + J.sources("Encyclopaedia Judaica, “Canaan, Land of”; Live Science", KEY)))

# 6 Amarna --------------------------------------------------------------------------------
KEY = "amarna_tyre"
h, yb, _ = J.headline(340, "Raja kecil menulis", "kepada Firaun", size=104)
top = yb + 48
ph = J.photo_card(KEY, M, top, 340, 440, (0.17, 0.15, 0.83, 0.85))
p, yp = J.para(M + 376, top + 36, "Pada abad ke-14 SM, penguasa kota-kota Kanaan tunduk kepada Mesir.", 35, T, TW - 392, weight="bold")
p1, yp = J.para(M + 376, yp + 58, "Tablet ini daripada Abi-milku, penguasa Tyre. Sebagai balasan kesetiaannya, dia mengharapkan perlindungan.",
                33, T2, TW - 392)
top += 440 + 24
q, yq = J.para(M + 40, top + 62, "Penguasa Baitulmaqdis, Abdi-Heba, turut merayu bantuan tentera Firaun dalam surat-suratnya.", 34, T, TW - 80)
b = J.panel(M, top, TW, yq + 40 - top) + q
J.check_fit(6, yq + 40, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + p1 + b + J.sources("The Met, objek 544696; USC, El-Amarna Tablets (EA 285–290)", KEY)))

# 7 trade -----------------------------------------------------------------------------------
KEY = "kanaan_jar"
h, yb, _ = J.headline(340, "Tempayan yang", "merentas laut", size=116)
top = yb + 48
ph = J.photo_card(KEY, M, top, 340, 440, (0.12, 0.14, 0.88, 0.9))
p, yp = J.para(M + 376, top + 36, "Tempayan seperti ini mengisi kapal dagang.", 35, T, TW - 392, weight="bold")
p1, yp = J.para(M + 376, yp + 58, "Sebuah kapal karam di Uluburun, Türkiye, sekitar 1300 SM. Antara muatannya, tempayan Kanaan: "
                "ada yang berisi damar, ada zaitun, ada manik kaca.", 33, T2, TW - 392)
top += 440 + 24
b = J.panel(M, top, TW, 190)
b += J.text(M + 40, top + 122, "±150", 100, LI, "bold")
q, yq = J.para(M + 340, top + 78, "tempayan Kanaan ditemui dalam satu kapal itu sahaja.", 35, T, TW - 380)
J.check_fit(7, top + 190, KEY)
J.render(SLUG, 7, J.page(7, h + ph + p + p1 + b + q + J.sources("Pulak, “The Uluburun Shipwreck…” (2008), hlm. 295–297", KEY)))

# 8 religion --------------------------------------------------------------------------------------
KEY = "kanaan_deity"
h, yb, _ = J.headline(330, "Dewa-dewa", "orang Kanaan", size=112)
top = yb + 44
ph = J.photo_card(KEY, M, top, 260, 400, (0.18, 0.07, 0.82, 0.95))
p, yp = J.para(M + 296, top + 34, "Mereka menyembah banyak dewa. Patung gangsa bersalut emas ini mungkin El, ketua dewa mereka.", 34, T, TW - 312, weight="bold")
p1, yp = J.para(M + 296, yp + 56, "Patung dewa muda yang mengangkat senjata pula mungkin Baal.", 33, T2, TW - 312)
top += 424
sp, sw, sh = J.source_pill(M + 40, top + 30, "quran")
q, yq = J.para(M + 40, top + 132, "Ilyas a.s. menegur kaumnya: “Patutkah kamu menyembah berhala Ba‘la, dan kamu meninggalkan (ibadat kepada) "
               "sebijak-bijak pencipta?”", 32, T, TW - 80)
b = J.panel(M, top, TW, yq + 34 - top) + sp + J.text(M + 40 + sw + 24, top + 64, "QS as-Saffat 37:125", 30, MU) + q
J.check_fit(8, yq + 34, KEY)
J.render(SLUG, 8, J.page(8, h + ph + p + p1 + b + J.sources("The Met, objek 322889; QS as-Saffat 37:123–125", KEY)))

# 9 Merneptah ---------------------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Dua nama pada", "satu batu", size=120)
p, yp = J.para(M, yb + 72, "Sekitar 1208 SM, satu petikan pada batu bersurat Firaun Merneptah menyebut:", 35, T2, PW)
r, yr = J.num_rows(yp + 40, [
    ("Kanaan", "Sebuah negeri, didakwa telah dijarah."),
    ("Israel", "Ditandai sebagai kaum, bukan kota."),
], size=38, sub_size=31)
p1, yp = J.para(M, yr + 56, "Inilah sebutan bertulis tertua tentang Israel yang diketahui. Kanaan tercatat kira-kira 500 tahun lebih awal.", 36, T, PW, weight="bold")
J.check_fit(9, yp, "x")
J.render(SLUG, 9, J.page(9, h + p + r + p1 + two_lines("Sumber: Biblical Archaeology Society, stela Merneptah;",
                                                       "Encyclopaedia Judaica, “Canaan, Land of”")))

# 10 legacy ------------------------------------------------------------------------------------------
h, yb, _ = J.headline(340, "Ke mana orang", "Kanaan pergi?", size=116)
p, yp = J.para(M, yb + 72, "Di pantai utara, budaya mereka berterusan di Tyre, Sidon dan Byblos. Orang Yunani menggelar mereka "
               "“Fenisia”. Nama yang mereka sendiri pakai mungkin “Kanaan”.", 35, T2, PW)
top = yp + 44
q, yq = J.para(M + 340, top + 68, "keturunan penduduk Lubnan hari ini dapat dimodelkan daripada penduduk Sidon zaman Kanaan.", 34, T, TW - 380)
b = J.panel(M, top, TW, max(yq + 44 - top, 220)) + J.text(M + 40, top + 128, "±93%", 92, LI, "bold") + q
b += J.text(M + 40, top + 176, "model DNA, 2017", 27, T2)
end = top + max(yq + 44 - top, 220)
p1, yp = J.para(M, end + 64, "Kajian itu membandingkan DNA lima individu purba dari Sidon dengan 99 penduduk Lubnan hari ini.", 34, T, PW, weight="bold")
J.check_fit(10, yp, "x")
J.render(SLUG, 10, J.page(10, h + p + b + p1 + two_lines("Sumber: Haber et al., American Journal of Human Genetics 101 (2017);",
                                                       "Encyclopaedia Judaica, “Canaan, Land of”; The Met, “The Phoenicians”")))

# 11 CTA ----------------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "bangsa Kanaan", J.globe(900, 1250, 380, 0.45))
