"""JS288 carousel "Siapa yang percaya?": Abu Bakr al-Siddiq and the morning after the Isra' (Dec 2026).

No figures or portraits of the Prophet or the Companions: places and a manuscript only.
python3 build_js288_israk_mikraj.py <out_dir>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jslib as J

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SLUG, N = "js288-israk-mikraj", 8
J.setup(out_dir=OUT, total=N)
M, W, H, TW = J.M, J.W, J.H, J.TW
T, T2, MU, LI = J.TXT, J.TXT2, J.MUTED, J.LIME

# 1 cover -----------------------------------------------------------------
J.cover_photo(SLUG, "Hari Istimewa: Israk Mikraj", "Siapa yang", "percaya?",
              "Ketika Quraisy mengejek, Abu Bakar r.a. terus membenarkan.",
              "jerusalem_ducamp", "Baitulmaqdis, Palestin", cutout=False, credit="Maxime Du Camp, 1850")

# 2 the night -------------------------------------------------------------
h, yb, _ = J.headline(320, "Satu malam,", "dua masjid", size=112)
top = yb + 40
ar, _, ah = J.arabic(W - M - 44, top + 30, "سُبْحَانَ الَّذِي أَسْرَىٰ بِعَبْدِهِ لَيْلًا", 68, T, maxw=TW - 88)
tr, yt = J.para(M + 44, top + 30 + ah + 52, "“Maha Suci Allah yang telah menjalankan hambaNya (Muhammad) pada malam hari "
                "dari Masjid Al-Haraam (di Makkah) ke Masjid Al-Aqsa (di Palestin)...”", 31, T2, TW - 88)
sp, sw, _ = J.source_pill(M + 44, yt + 26, "quran")
ref = J.text(M + 44 + sw + 24, yt + 60, "QS al-Isra' 17:1", 30, MU)
card = J.panel(M, top, TW, yt + 102 - top)
top = yt + 124
ph = J.photo_card("aqsa_court", M, top, TW, 1112 - top, (0.03, 0.22, 0.97, 0.75))
p, yp = J.para(M, 1164, "Tarikh Israk Mikraj dikhilafkan ulama; 27 Rejab yang masyhur disambut.", 27, T2, TW)
J.check_fit(2, yp, "aqsa_court")
J.render(SLUG, 2, J.page(2, h + card + ar + tr + sp + ref + ph + p + J.sources("terjemahan Basmeih; Fath al-Bari 7/254-255 (hadis 3887)", "aqsa_court")))

# 3 the morning -----------------------------------------------------------
h, yb, _ = J.headline(340, "Pagi itu, baginda", "duduk menyendiri", size=108)
top, pw, rh = yb + 50, 350, 470
ph = J.photo_card("haram_futuh", M, top, pw, rh, (0.27, 0.12, 0.84, 0.90))
x = M + pw + 36
p, yp = J.para(x, top + 36, "Nabi ﷺ tahu kaumnya akan mendustakan baginda. Baginda duduk seorang diri, bersedih.", 36, T2, W - M - x)
p2, yp = J.para(x, yp + 76, "Abu Jahal datang dan bertanya dengan nada mengejek:", 36, T2, W - M - x)
top += rh + 28
b = J.panel(M, top, TW, 176)
b += J.text(M + 44, top + 74, "“Ada apa-apa yang berlaku?”", 42, T, "bold")
b += J.text(M + 44, top + 134, "Baginda ﷺ menjawab: “Ya.”", 36, LI, "bold")
J.check_fit(3, top + 176, "haram_futuh")
J.render(SLUG, 3, J.page(3, h + ph + p + p2 + b + J.sources("Musnad Ahmad 2819, riwayat Ibn Abbas r.a.", "haram_futuh")))

# 4 the crowd -------------------------------------------------------------
h, yb, _ = J.headline(370, "Berita itu", "menggemparkan", size=112)
p, yp = J.para(M, yb + 80, "Abu Jahal memanggil orang ramai. Nabi ﷺ mengulangi berita yang sama di hadapan mereka.", 36, T2, TW)
r, yr = J.num_rows(yp + 46, [
    ("Ada yang bertepuk tangan", "Hairan akan berita yang mereka anggap dusta."),
    ("Ada yang meletakkan tangan di kepala", "Juga kerana hairan akan berita itu."),
    ("Ada yang murtad", "Sebahagian orang yang sebelum itu telah beriman."),
], size=36, sub_size=30)
J.check_fit(4, yr)
J.render(SLUG, 4, J.page(4, h + p + r + J.sources("Musnad Ahmad 2819; al-Hakim, al-Mustadrak 4407")))

# 5 climax ----------------------------------------------------------------
h, yb, _ = J.headline(340, "Lalu mereka mencari", "Abu Bakar r.a.", size=108)
y = yb + 44


def bubble(y, who, s, mine):
    """Dialogue bubble: left = the people, right (lime edge) = Abu Bakr."""
    bw = 740
    x = M + TW - bw if mine else M
    body, yl = J.para(x + 36, y + 96, s, 34, T if mine else T2, bw - 72, weight="bold" if mine else "normal")
    bh = yl + 34 - y
    o = f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="28" fill="{J.SURF2 if mine else J.SURF}" stroke="{LI if mine else J.LINE}" stroke-width="2"/>'
    return o + J.text(x + 36, y + 48, who, 26, LI if mine else MU, "bold") + body, y + bh + 18


body = ""
for who, s, mine in (
    ("Mereka", "“Sahabatmu mendakwa dia dibawa ke Baitulmaqdis malam tadi.”", False),
    ("Abu Bakar r.a.", "“Adakah dia berkata begitu?”", True),
    ("Mereka", "“Ya.”", False),
    ("Abu Bakar r.a.", "“Jika dia berkata begitu, maka benarlah dia.”", True),
):
    b, y = bubble(y, who, s, mine)
    body += b
J.check_fit(5, y - 18)
J.render(SLUG, 5, J.page(5, h + body + J.sources("al-Hakim, al-Mustadrak 4407, riwayat Aisyah r.a. (makna)")))

# 6 his reason ------------------------------------------------------------
h, yb, _ = J.headline(330, "Dia percaya perkara", "yang lebih jauh", size=108)
top = yb + 44
ar, _, ah = J.arabic(W - M - 44, top + 44, "إِنِّي لَأُصَدِّقُهُ فِيمَا هُوَ أَبْعَدُ مِنْ ذَلِكَ", 72, T, maxw=TW - 88)
tr, yt = J.para(M + 44, top + 44 + ah + 64, "“Aku membenarkannya dalam perkara yang lebih jauh daripada itu: "
                "berita dari langit, pada waktu pagi atau petang.”", 38, T, TW - 88)
sp, sw, _ = J.source_pill(M + 44, yt + 36, "hadis", "Riwayat")
ref = J.text(M + 44 + sw + 24, yt + 70, "Kata Abu Bakar r.a. (terjemahan makna)", 28, MU)
card = J.panel(M, top, TW, yt + 122 - top)
p, yp = J.para(M, yt + 184, "Jika wahyu dari langit pun beliau percaya, perjalanan ke Baitulmaqdis bukan alasan untuk ragu.", 36, T2, TW)
p2, yp = J.para(M, yp + 74, "Menurut riwayat ini, kerana itulah beliau digelar al-Siddiq, orang yang membenarkan.", 36, LI, TW, weight="bold")
J.check_fit(6, yp)
J.render(SLUG, 6, J.page(6, h + card + ar + tr + sp + ref + p + p2 + J.sources("al-Hakim, al-Mustadrak 4407; al-Silsilah al-Sahihah 306")))

# 7 the proof -------------------------------------------------------------
h, yb, _ = J.headline(340, "Quraisy menguji,", "Allah tunjukkan", size=108)
top = yb + 46
ph = J.photo_card("aqsa_salzmann", M, top, TW, 310, (0.02, 0.0, 0.98, 0.50))
p, yp = J.para(M, top + 374, "Mereka meminta Nabi ﷺ menggambarkan masjid itu. Antara mereka ada yang pernah sampai ke sana.", 36, T2, TW)
p2, yp = J.para(M, yp + 70, "Baginda berdiri di al-Hijr. Allah menampakkan Baitulmaqdis, lalu baginda menerangkannya sambil melihatnya.", 36, T2, TW)
p3, yp = J.para(M, yp + 76, "Mereka mengaku: gambaran itu tepat.", 40, T, TW, weight="bold")
J.check_fit(7, yp, "aqsa_salzmann")
J.render(SLUG, 7, J.page(7, h + ph + p + p2 + p3 + J.sources("Sahih al-Bukhari 3886; Musnad Ahmad 2819", "aqsa_salzmann")))

# 8 CTA -------------------------------------------------------------------
J.cta_slide(SLUG, "Terokai kisah", "Abu Bakar al-Siddiq", J.globe(900, 1250, 380, 0.45))
