"""JS290 carousel "Dari tawanan ke laksamana": Zheng He (Cheng Ho), 1381-1433 (Dec 2026).

For Chinese New Year, 6 February 2027. Slide 8 states openly that sources differ on his religion.
No portrait of Zheng He is used, only period objects, a manuscript and a dated photo of Melaka.
python3 build_js290_cheng_ho.py <out_dir>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SLUG, N = "js290-cheng-ho", 9
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI = J.TXT, J.TXT2, J.MUTED, J.LIME
PW = TW - 16

# 1 cover -----------------------------------------------------------------
J.cover_photo(SLUG, "Hari Istimewa: Tahun Baru Cina", "Dari tawanan", "ke laksamana",
              "Anak Haji dari Yunnan ini memimpin armada maharaja Ming hingga ke Melaka.",
              "ming_dragon_jar", "Tempayan naga dinasti Ming", x=150, y=-190, h=1240, credit="Zaman Xuande, 1426–35")

# 2 the family --------------------------------------------------------------
h, yb, _ = J.headline(330, "Anak seorang", "Haji", size=116)
p, yp = J.para(M, yb + 84, "Namanya Ma He. Dia lahir dalam keluarga Muslim yang berasal dari Kunyang, Yunnan.", 38, T2, PW)
r, yr = J.num_rows(yp + 44, [
    ("Bapa dan datuk bergelar Haji", "Gelaran orang yang telah menunaikan haji di Makkah."),
    ("Bapa yang pemurah", "Menurut epitafnya, dia selalu membantu orang miskin dan mereka yang tiada tempat bergantung."),
    ("Anak lelaki kedua", "Dengan seorang abang dan empat saudara perempuan."),
], size=34, sub_size=28)
J.check_fit(2, yr)
J.render(SLUG, 2, J.page(2, h + p + r + J.sources("Li Zhigang, epitaf Ma Haji (1405); Yang Wei, EAA 19:2 (2014)")))

# 3 captured ----------------------------------------------------------------
h, yb, _ = J.headline(360, "1381: perang", "sampai ke Yunnan", size=112)
p, yp = J.para(M, yb + 84, "Tentera Ming menyerang Yunnan untuk menghapuskan saki-baki kuasa Mongol.", 38, T2, PW)
top = yp + 50
b = J.panel(M, top, TW, 230)
b += J.text(M + 44, top + 118, "11 tahun", 96, LI, "bold")
b += J.text(M + 44, top + 182, "usia Ma He ketika ditawan", 34, T2)
p2, yp = J.para(M, top + 306, "Dia dikasi, lalu dijadikan khadam di istana seorang putera raja Ming, Zhu Di.", 38, T, PW, weight="bold")
p3, yp = J.para(M, yp + 80, "Setahun kemudian, bapanya meninggal dunia. Abangnya yang mengebumikan jenazah.", 38, T2, PW)
J.check_fit(3, yp)
J.render(SLUG, 3, J.page(3, h + p + b + p2 + p3 + J.sources("Yang Wei, EAA 19:2 (2014), hlm. 26; epitaf Ma Haji (1405)")))

# 4 new name ------------------------------------------------------------------
KEY = "nanjing_pagoda_tile"
h, yb, _ = J.headline(340, "Nama baharu", "daripada maharaja", size=108)
top = yb + 50
ph = J.photo_card(KEY, M, top, 400, 340)
x = M + 440
p, yp = J.para(x, top + 42, "1399: Zhu Di memberontak. Ma He berjasa dalam perang.", 35, T2, TW - 446)
p2, yp = J.para(x, yp + 70, "1402: Zhu Di menjadi Maharaja Yongle.", 35, T, TW - 446, weight="bold")
top += 380
b = J.panel(M, top, TW, 226)
b += J.text(M + 44, top + 108, "Ma He", 60, T2, "bold") + J.text(M + 268, top + 106, "→", 56, MU, "bold")
b += J.text(M + 356, top + 108, "Zheng He", 60, LI, "bold")
b += J.text(M + 44, top + 174, "Kita mengenalinya sebagai Cheng Ho.", 34, T2)
p3, yp = J.para(M, top + 290, "Nama keluarga Zheng ialah anugerah atas jasanya.", 36, T, PW, weight="bold")
J.check_fit(4, yp, KEY)
J.render(SLUG, 4, J.page(4, h + ph + p + p2 + b + p3 + J.sources("Yang Wei, EAA 19:2 (2014), hlm. 26; epitaf Ma Haji (1405)", KEY)))

# 5 forty days ------------------------------------------------------------------
h, yb, _ = J.headline(330, "1405: dalam", "kira-kira 40 hari", size=108)
top = yb + 48
b = ""
for i, (d, t1, desc) in enumerate((
    ("1 Jun", "Untuk bapanya", "Pada perayaan Duanyang, seorang menteri menulis epitaf Ma Haji. Ia turut memuji anaknya, bekas tawanan itu."),
    ("11 Julai", "Untuk maharajanya", "Rekod istana mencatat Cheng Ho diutus ke negara-negara di “Lautan Barat”."),
)):
    y = top + i * 278
    b += J.panel(M, y, TW, 254) + J.text(M + 40, y + 76, d, 46, LI, "bold")
    b += J.text(M + 270, y + 74, t1, 38, T, "bold")
    q, _ = J.para(M + 270, y + 122, desc, 31, T2, TW - 310)
    b += q
top += 2 * 278 + 40
p, yp = J.para(M, top, "Itulah permulaan tujuh pelayaran, 1405–1433. Bagi ekspedisi terbesar, angka yang disebut ialah 27,000 hingga 30,000 orang.", 36, T, PW, weight="bold")
J.check_fit(5, yp)
J.render(SLUG, 5, J.page(5, h + b + p + J.sources("Epitaf Ma Haji; Ming Shi-lu (terj. Wade); Wade, ARI WP 31, hlm. 12")))

# 6 Melaka ------------------------------------------------------------------------
KEY = "malacca_1865"
h, yb, _ = J.headline(330, "Singgah", "di Melaka", size=112)
top = yb + 44
ph = J.photo_card(KEY, M, top, 330, 450)
x = M + 374
p, yp = J.para(x, top + 40, "Armada itu membina gudang berpagar di Melaka, dengan empat pintu dan menara kawalan.", 35, T2, TW - 380)
p2, yp = J.para(x, yp + 72, "Jurubahasanya, Ma Huan, menulis bahawa raja dan rakyat Melaka beragama Islam.", 35, T, TW - 380, weight="bold")
top += 480
b = J.panel(M, top, TW, 210)
b += J.text(M + 40, top + 132, "540+", 92, LI, "bold")
q, _ = J.para(M + 340, top + 66, "orang dalam rombongan raja Melaka ke istana Maharaja Yongle, 14 Ogos 1411.", 32, T2, TW - 380)
J.check_fit(6, top + 210, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + p2 + b + q + J.sources("Ma Huan (terj. Mills), hlm. 108–114; Ming Shi-lu, 14 Ogos 1411", KEY)))

# 7 climax ----------------------------------------------------------------------------
KEY = "haram_futuh"
h, yb, _ = J.headline(325, "Tujuh orang", "menuju Makkah", size=112)
top = yb + 44
ph = J.photo_card(KEY, M, top, 340, 400, (0.10, 0, 0.88, 1))
x = M + 384
p, yp = J.para(x, top + 40, "Pelayaran terakhir, 1431–1433.", 38, T, TW - 390, weight="bold")
p2, yp = J.para(x, yp + 72, "Dari Calicut di India, seorang ketua kasim menghantar tujuh orang ke Makkah, termasuk jurubahasa.", 36, T2, TW - 390)
p3, yp = J.para(M, top + 466, "Setahun pergi dan balik. Mereka membawa pulang lukisan Kaabah.", 44, LI, PW, weight="bold")
p4, yp = J.para(M, yp + 78, "Tiada bukti dalam sumber yang kami semak bahawa Cheng Ho sendiri ke sana.", 34, T2, PW)
J.check_fit(7, yp, KEY)
J.render(SLUG, 7, J.page(7, h + ph + p + p2 + p3 + p4 + J.sources("Ma Huan, Ying-yai Sheng-lan (terj. Mills), hlm. 177", KEY)))

# 8 what the sources say ------------------------------------------------------------------
h, yb, _ = J.headline(335, "Adakah dia kekal", "seorang Muslim?", size=100)
p, yp = J.para(M, yb + 74, "Sumber memberi gambaran yang bercampur.", 36, T2, PW)
r, yr = J.num_rows(yp + 34, [
    ("Lahir dalam keluarga Muslim", "Dicatat pada epitaf bapanya melalui gelaran Haji."),
    ("1417: singgah di makam Islam", "Batu bersurat di Lingshan, Quanzhou, mencatat upacara membakar kemenyan olehnya di situ."),
    ("Turut serta dalam upacara lain", "Dia menjalankan upacara negara untuk Tianfei, dewi pelaut, dan dikatakan juga penganut Buddha."),
], size=34, sub_size=28)
p2 = ""
p3, yp = J.para(M, yr + 66, "Kisahnya mengingatkan kita: sejarah China dan sejarah Islam pernah belayar bersama.", 36, T, PW, weight="bold")
J.check_fit(8, yp)
J.render(SLUG, 8, J.page(8, h + p + r + p2 + p3 + J.sources("Yang Wei, EAA 19:2 (2014), hlm. 26; Kerajaan Quanzhou")))

# 9 CTA --------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "Laksamana Cheng Ho", J.globe(900, 1250, 380, 0.45))
