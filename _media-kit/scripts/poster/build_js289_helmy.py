"""JS289 carousel "Siapakah Nadja?": Dr Mohamed Helmy and Anna Boros, Berlin 1942-1945 (Dec 2026).

For International Holocaust Remembrance Day, 27 January. Certificates are shown as data panels, never
as a mock document. Berlin photos are c. 1890-1906 and credited with their date.
python3 build_js289_helmy.py <out_dir>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SLUG, N = "js289-helmy", 9
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI = J.TXT, J.TXT2, J.MUTED, J.LIME
PW = TW - 16

# 1 cover -----------------------------------------------------------------
J.cover_photo(SLUG, "Hari Istimewa: Peringatan Holocaust", "Siapakah", "Nadja?",
              "Gestapo mencari seorang gadis Yahudi. Dia ada di depan mata mereka.",
              "berlin_gate", "Pintu Brandenburg, Berlin", cutout=False, credit="c. 1890–1900")

# 2 the doctor --------------------------------------------------------------
KEY = "berlin_dom"
h, yb, _ = J.headline(330, "Doktor Mesir", "di kota Berlin", size=108)
top = yb + 44
ph = J.photo_card(KEY, M, top, 380, 330, (0.33, 0, 0.92, 0.80))
p, yp = J.para(M + 420, top + 48, "Mohamed Helmy lahir di Khartoum pada 1901.", 36, T2, TW - 430)
p2, yp = J.para(M + 420, yp + 76, "Pada 1922, beliau ke Jerman untuk belajar perubatan.", 36, T2, TW - 430)
p += p2
r, yr = J.num_rows(top + 352, [
    ("Nazi menggelarnya “Hamit”, bukan Arya", "Hilang kerja, dilarang mengahwini tunangnya."),
    ("Ditahan pada 1939 dan 1940", "Bersama warga Mesir lain. Dibebaskan kerana sakit."),
], size=32, sub_size=27)
J.check_fit(2, yr, KEY)
J.render(SLUG, 2, J.page(2, h + ph + p + r + J.sources("USHMM: Mohamed Helmy; Yad Vashem (30 Sept 2013)", KEY)))

# 3 the danger ----------------------------------------------------------------
h, yb, _ = J.headline(340, "Pesakitnya", "dalam bahaya", size=112)
p, yp = J.para(M, yb + 84, "Oktober 1941: orang Yahudi di Berlin mula dihantar ke ghetto dan pusat pembunuhan, kebanyakannya di timur.", 36, T2, PW)
top = yp + 46
b = J.panel(M, top, TW, 216)
b += J.text(M + 44, top + 112, "60,000+", 96, LI, "bold")
b += J.text(M + 44, top + 174, "orang Yahudi dihantar pergi dari Berlin", 34, T2)
p2, yp = J.para(M, top + 280, "Anna Boros, pesakit remaja Dr. Helmy, memerlukan tempat bersembunyi.", 36, T, PW, weight="bold")
p3, yp = J.para(M, yp + 74, "Dr. Helmy sendiri pernah ditahan dan wajib melapor kepada polis. Beliau tetap membantu.", 36, LI, PW, weight="bold")
J.check_fit(3, yp)
J.render(SLUG, 3, J.page(3, h + p + b + p2 + p3 + J.sources("USHMM: Berlin; Mohamed Helmy; Marriage certificate")))

# 4 becoming Nadja --------------------------------------------------------------
h, yb, _ = J.headline(360, "Anna menjadi", "Nadja", size=124)
p, yp = J.para(M, yb + 84, "Dia disembunyikan di tempat yang semua orang boleh nampak.", 38, T2, PW)
top, cw, ch = yp + 50, (TW - 88) // 2, 470
b = ""
for x, who, col, rows in ((M, "Anna Boros", T, ("Gadis Yahudi", "Lahir di Arad, Romania", "Pesakit Dr. Helmy", "Diburu Gestapo")),
                          (M + TW - cw, "Nadja", LI, ("Gadis Muslim", "“Anak saudara” doktor", "Pembantu di klinik", "Bertudung"))):
    b += J.panel(x, top, cw, ch) + J.text(x + 36, top + 82, who, 46, col, "bold")
    b += f'<line x1="{x + 36}" y1="{top + 114}" x2="{x + cw - 36}" y2="{top + 114}" stroke="{J.LINE}" stroke-width="2"/>'
    for i, s in enumerate(rows):
        b += J.text(x + 36, top + 182 + i * 76, s, 31, T2)
b += J.text(W / 2, top + ch / 2 + 18, "→", 56, LI, "bold", "middle")
p2, yp = J.para(M, top + ch + 70, "Dua nama, seorang gadis yang sama.", 38, T, PW, weight="bold")
J.check_fit(4, yp)
J.render(SLUG, 4, J.page(4, h + p + b + p2 + J.sources("ERINNERN.AT: Anna Boros; Times of Israel (temu bual Steinke)")))

# 5 two papers --------------------------------------------------------------------
h, yb, _ = J.headline(325, "Jun 1943:", "dua helai sijil", size=108)
top = yb + 42
b = ""
for i, (d, t1, desc) in enumerate((
    ("10 Jun", "Sijil masuk Islam", "Atas nama Institut Pusat Islam di Berlin, disediakan oleh sahabat Dr. Helmy, Kamal el-Din Galal."),
    ("16 Jun", "Sijil perkahwinan", "Ditulis dalam bahasa Arab, di rumah Dr. Helmy. Pengantin lelaki seorang warga Mesir."),
)):
    y = top + i * 250
    b += J.panel(M, y, TW, 228) + J.text(M + 40, y + 74, d, 48, LI, "bold")
    b += J.text(M + 260, y + 72, t1, 38, T, "bold")
    q, _ = J.para(M + 260, y + 118, desc, 31, T2, TW - 310)
    b += q
top += 2 * 250 + 38
p, yp = J.para(M, top, "Kedua-duanya diatur untuk melindungi Anna. Dengan perkahwinan itu, dia dijangka dapat keluar dari Jerman.", 34, T2, PW)
p2, yp = J.para(M, yp + 70, "Pejabat pendaftaran menolak. Rancangan gagal.", 36, T, PW, weight="bold")
J.check_fit(5, yp)
J.render(SLUG, 5, J.page(5, h + b + p + p2 + J.sources("USHMM; Steinke, MBJGK 2/2020; ERINNERN.AT; Times of Israel")))

# 6 climax ---------------------------------------------------------------------------
KEY = "berlin_charlottenburg"
h, yb, _ = J.headline(330, "Gestapo masuk", "ke klinik", size=112)
top = yb + 44
ph = J.photo_card(KEY, M, top, 350, 306, (0.27, 0.08, 0.73, 0.80))
p, yp = J.para(M + 390, top + 60, "Musim luruh 1943, Charlottenburg.", 40, T, TW - 400, weight="bold")
p2, yp = J.para(M + 390, yp + 78, "Mereka datang mencari Anna.", 40, T2, TW - 400)
p3, yp = J.para(M, top + 368, "Di meja hadapan ada seorang gadis bertudung, sedang menyusun sampel darah dan air kencing. Dia mempersilakan mereka duduk.", 36, T2, PW)
p2 += p3
p3, yp = J.para(M, yp + 70, "Mereka menggeledah laci dan almari, tetapi tidak mengenalinya.", 36, T2, PW)
p4, yp = J.para(M, yp + 82, "Gadis itulah Anna.", 52, LI, PW, weight="bold")
J.check_fit(6, yp, KEY)
J.render(SLUG, 6, J.page(6, h + ph + p + p2 + p3 + p4 + J.sources("Steinke, IranWire; ERINNERN.AT: Anna Boros; USHMM", KEY)))

# 7 the letter -------------------------------------------------------------------------
h, yb, _ = J.headline(335, "1944: rahsia", "itu terbongkar", size=112)
p, yp = J.para(M, yb + 80, "Ibu Anna ditangkap dan disoal siasat. Dia mendedahkan bahawa Dr. Helmy menyembunyikan anaknya.", 36, T2, PW)
r, yr = J.num_rows(yp + 32, [
    ("Anna dipindahkan segera", "Ke rumah Frieda Szturmann, wanita Jerman."),
    ("Sepucuk surat ditulis", "Anna “mengaku” telah menipu doktor itu."),
    ("Surat ditunjukkan kepada Gestapo", "Dr. Helmy terlepas daripada tangkapan."),
], size=34, sub_size=28)
p2, yp = J.para(M, yr + 58, "Nenek Anna juga berlindung di rumah Frieda.", 34, T, PW, weight="bold")
J.check_fit(7, yp)
J.render(SLUG, 7, J.page(7, h + p + r + p2 + J.sources("USHMM, Holocaust Encyclopedia: Mohamed Helmy")))

# 8 today --------------------------------------------------------------------------------
h, yb, _ = J.headline(330, "Empat nyawa", "terselamat", size=112)
p, yp = J.para(M, yb + 70, "Anna, ibu, bapa tiri dan neneknya hidup hingga perang tamat. Pada 2013, Dr. Helmy menjadi penyelamat Arab pertama yang diiktiraf Yad Vashem.", 32, T2, PW)
top = yp + 36
ar, _, ah = J.arabic(W - M - 44, top + 34, "وَمَنْ أَحْيَاهَا فَكَأَنَّمَا أَحْيَا النَّاسَ جَمِيعًا", 68, T, maxw=TW - 88)
tr, yt = J.para(M + 44, top + 34 + ah + 56, "“...dan sesiapa yang menjaga keselamatan hidup seorang manusia, maka seolah-olah dia telah menjaga keselamatan hidup manusia semuanya.”", 33, T2, TW - 88)
sp, sw, _ = J.source_pill(M + 44, yt + 28, "quran")
ref = J.text(M + 44 + sw + 24, yt + 62, "QS al-Ma'idah 5:32", 30, MU)
card = J.panel(M, top, TW, yt + 106 - top)
p2, yp = J.para(M, yt + 172, "27 Januari: hari mengingati enam juta orang Yahudi mangsa Holocaust dan jutaan mangsa Nazi yang lain.", 32, T, PW, weight="bold")
J.check_fit(8, yp)
J.render(SLUG, 8, J.page(8, h + p + card + ar + tr + sp + ref + p2 + J.sources("Yad Vashem (2013, 2017); USHMM; terjemahan Basmeih")))

# 9 CTA --------------------------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "Dr. Mohamed Helmy", J.globe(900, 1250, 380, 0.45))
