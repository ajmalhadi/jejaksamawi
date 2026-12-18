"""JS014 Matlamat Jejak Samawi (17 Dec 2026): the approved worked example of the story-video template.
Copy this file to scenes_<series>.py for a new video; the shared blocks live in scenes_story.py."""
from scenes_story import *


# ---------- scenes (one per voice-over line) ----------
def z_hook(c, t, D):
    glow(c, 540, 760, 560, LIME, 0.07*appear(t, .2))
    big_words(c, t, ["Mengapa", "Jejak Samawi", "dibina?"], y0=560, size=110, gap=140, delay=0.3)

def z_single(c, t, D):
    heading(c, appear(t, 0), "Selalunya", "Kisah yang", "berdiri sendiri")
    items = ["Satu nama", "Satu mukjizat", "Satu pengajaran"]
    for i, it in enumerate(items):
        a = appear(t, .5 + i*.6)
        x = [90, 300, 510][i]; y = 720 + i*230
        panel(c, x, y + 40*(1 - a), 480, 150, 28, SURF, LINE, a)
        circle(c, x + 60, y + 75 + 40*(1-a), 14, LIME, a)
        text(c, it, x + 96, y + 52 + 40*(1-a), 40, 700, TXT, alpha=a)
    # no connecting lines: isolated stories
    k = appear(t, 2.6)
    text(c, "…tanpa tempat, zaman dan kaumnya.", 540, 1440, 34, 600, MUTED, "c", k)

def z_place(c, t, D):
    heading(c, appear(t, 0), "Hakikatnya", "Setiap nabi", "ada zamannya")
    photo_card(c, "nile", 60, 560, 960, 640, t, appear(t, .1), dur=D, pan=(-30, 0))
    for i, lab in enumerate(["Tempat", "Zaman", "Kaum", "Bahasa"]):
        a = appear(t, 1.0 + i*.45)
        w = text_w(lab, 32, 700) + 48
        xs = [60, 290, 500, 700][i]
        chip(c, xs, 1290 + 20*(1-a), lab, HERO, LIME, 32, a, border=LIME, wght=700)

def z_egypt(c, t, D):
    heading(c, appear(t, 0), "Contohnya", "Dua nabi,", "satu negeri: Mesir")
    photo_card(c, "giza", 60, 560, 600, 470, t, appear(t, .1), dur=D, credit=False)
    mini_globe_card(c, t, 690, 560, 330, 470, appear(t, .3), ["Egypt"], 31, 26, pins=())
    text(c, photo_credit('giza'), 66, 1046, 21, 500, MUTED, alpha=appear(t, .1))
    rows = [("Yusuf a.s.", "dibesarkan di Mesir", "QS Yusuf 12:21"), ("Musa a.s.", "berdepan Firaun, penguasa Mesir", "QS az-Zukhruf 43:51")]
    for i, (n, d, r) in enumerate(rows):
        a = appear(t, 1.0 + i*1.6)
        y = 1110 + i*170
        panel(c, 60, y + 20*(1-a), 960, 148, 26, SURF, LINE, a)
        node(c, 180, y + 74 + 20*(1-a), n, "nabi", a, w=210, size=30)
        text(c, d, 310, y + 30 + 20*(1-a), 34, 600, TXT, alpha=a)
        chip(c, 310, y + 84 + 20*(1-a), r, HERO, LIME, 22, a, border=LIME, wght=700)

def z_questions(c, t, D):
    heading(c, appear(t, 0), "Soalan yang jarang ditanya", "Siapa di", "sekeliling mereka?")
    cx, cy = 540, 960
    glow(c, cx, cy, 260, LIME, 0.10*appear(t, .2))
    node(c, cx, cy, "Seorang nabi", "nabi", appear(t, .2), w=290, size=34, h=80)
    qs = [("Siapa sezaman?", 230, 680), ("Bangsa apa?", 850, 680), ("Bahasa apa?", 230, 1260), ("Ke mana keturunannya?", 800, 1260)]
    for i, (q, x, y) in enumerate(qs):
        a = appear(t, .7 + i*.75)
        curve(c, (cx, cy), (x, y), PURPLE, 3, a, [10, 8], eo(win(t, .7 + i*.75, 1.3 + i*.75)))
        w = text_w(q, 32, 700) + 48
        chip(c, x - w/2, y - 29, q, SURF2, TXT, 32, a, border=PURPLE, wght=700)

def z_lens(c, t, D):
    heading(c, appear(t, 0), "Matlamat", "Lensa yang lebih luas:", "manusia dan tamadun")
    # a timeline of eras under a moving lens
    x0, x1, y = 110, 970, 1000
    line(c, [(x0, y), (x1, y)], LINE, 6, appear(t, .2))
    eras = [(0.08, BLUE), (0.25, AMBER), (0.42, GREEN), (0.6, PINK), (0.78, PURPLE), (0.94, ORANGE)]
    for i, (f, col) in enumerate(eras):
        a = appear(t, .3 + i*.15)
        circle(c, lerp(x0, x1, f), y, 12, col, a)
        line(c, [(lerp(x0, x1, f), y - 60), (lerp(x0, x1, f), y - 14)], col, 3, a*0.7)
    # globe behind
    globe(c, 540, 760, 220, 35 + t*4, 25, 0.35*appear(t, .1), heat={"Egypt": .8, "Iraq": .8, "Saudi Arabia": .8, "Palestine": .8, "Syria": .7, "Jordan": .7, "Iran": .6, "Turkey": .6}, grid=False)
    lx = lerp(x0 + 80, x1 - 80, 0.5 + 0.4*math.sin(t*0.9))
    la = appear(t, .8)
    c.save(); fill(c, LIME, 0.10*la); c.arc(lx, y, 120, 0, 2*math.pi); c.fill(); c.restore()
    circle(c, lx, y, 120, None, la, stroke=LIME, lw=6)
    line(c, [(lx + 85, y + 85), (lx + 160, y + 160)], LIME, 14, la)
    labs = ["Bangsa", "Bahasa", "Tamadun", "Sejarah"]
    for i, l in enumerate(labs):
        a = appear(t, 1.4 + i*.35)
        w = text_w(l, 30, 700) + 48
        xs = 60 + i*245
        chip(c, xs, 1290, l, HERO, TXT, 30, a, border=LINE, wght=700)

def z_ayah4913(c, t, D):
    ayah_card(c, t, 790,
              "وَجَعَلْنَاكُمْ شُعُوبًا وَقَبَائِلَ لِتَعَارَفُوا",
              "\u201c…dan Kami telah menjadikan kamu berbagai bangsa dan bersuku puak, supaya kamu berkenal-kenalan…\u201d",
              "QS al-Hujurat 49:13", bg="kufic")

def z_notjust(c, t, D):
    heading(c, appear(t, 0), "Tetapi", "Sejarah bukan", "sekadar ini")
    items = [("Nama", 220), ("Tarikh", 540), ("Peta", 860)]
    for i, (lab, x) in enumerate(items):
        a = appear(t, .4 + i*.4)
        fade = 1 - 0.6*appear(t, 2.4)
        w = text_w(lab, 44, 800) + 64
        chip(c, x - w/2, 900, lab, SURF2, TXT, 44, a*fade, border=LINE, wght=800)
    k = eo(win(t, 2.2, 2.9))
    line(c, [(110, 938), (970, 938)], ORANGE, 6, appear(t, 2.2), prog=k)

def z_life(c, t, D):
    glow(c, 540, 820, 520, AMBER, 0.08*appear(t, .2))
    big_words(c, t, ["Sejarah ialah", "kisah kehidupan."], y0=700, size=96, gap=130, delay=0.45)

def z_ayah2520(c, t, D):
    ayah_card(c, t, 560,
              "إِلَّا إِنَّهُمْ لَيَأْكُلُونَ الطَّعَامَ وَيَمْشُونَ فِي الْأَسْوَاقِ",
              "\u201cDan Kami tidak mengutus Rasul-rasul sebelummu melainkan orang-orang yang tentu makan minum dan berjalan di pasar-pasar…\u201d",
              "QS al-Furqan 25:20", title="Para rasul juga manusia")

def z_ayah18110(c, t, D):
    ayah_card(c, t, 560,
              "قُلْ إِنَّمَا أَنَا بَشَرٌ مِثْلُكُمْ يُوحَىٰ إِلَيَّ",
              "\u201cKatakanlah (wahai Muhammad): Sesungguhnya aku hanyalah seorang manusia seperti kamu, diwahyukan kepadaku…\u201d",
              "QS al-Kahf 18:110", title="Manusia, yang menerima wahyu")

def z_four(c, t, D):
    heading(c, appear(t, 0), "Setiap kisah", "Ada rasa", "di dalamnya")
    words = [("Kegembiraan", LIME), ("Pengorbanan", AMBER), ("Cinta", PINK), ("Kesedihan", BLUE)]
    for i, (w_, col) in enumerate(words):
        a = appear(t, .3 + i*.75)
        x = 60 + (i % 2)*490; y = 640 + (i // 2)*330
        panel(c, x, y + 30*(1-a), 470, 290, 32, SURF, LINE, a)
        glow(c, x + 235, y + 145, 200, col, 0.16*a)
        circle(c, x + 70, y + 80 + 30*(1-a), 18, col, a)
        text(c, w_, x + 235, y + 160 + 30*(1-a), 48, 800, TXT, "c", a)

def z_well(c, t, D):
    heading(c, appear(t, 0), "Seorang anak muda", "Dicampak ke", "dalam perigi")
    cx, cy = 540, 960
    a = appear(t, .2)
    # top view of a stone well, light fading downward
    for i in range(14):
        ang = i/14*2*math.pi
        bx, by = cx + 250*math.cos(ang), cy + 250*math.sin(ang)
        c.save(); c.translate(bx, by); c.rotate(ang)
        rrect(c, -36, -46, 72, 92, 14); fill(c, SURF2, a); c.fill_preserve(); c.set_line_width(2); fill(c, LINE, a); c.stroke()
        c.restore()
    g = cairo.RadialGradient(cx, cy, 10, cx, cy, 215)
    g.add_color_stop_rgba(0, 0.02, 0.03, 0.04, a); g.add_color_stop_rgba(1, *hx(HERO)[:3], a)
    c.set_source(g); c.arc(cx, cy, 215, 0, 2*math.pi); c.fill()
    # small light far below, dimming
    la = a*(1 - 0.7*clamp(t/D))
    glow(c, cx, cy, 90 - 50*clamp(t/D), LIME, 0.35*la)
    # rope
    line(c, [(cx + 330, 640), (cx + 40, cy - 30)], AMBER, 4, appear(t, .6), prog=eo(win(t, .6, 1.6)))
    src_chip(c, 60, 1330, "quran", "QS Yusuf 12:15", appear(t, 1.0))

def z_father(c, t, D):
    heading(c, appear(t, 0), "Seorang ayah", "Menangisi anak", "kesayangannya")
    # quiet lamp light fading behind a quote card
    glow(c, 540, 860, 420, TXT, 0.10*(1 - 0.6*clamp(t/D))*appear(t, .2))
    k = appear(t, .4)
    panel(c, 90, 720 + 40*(1-k), 900, 400, 34, SURF, LINE, k)
    para(c, "\u201c…dan putihlah dua belah matanya disebabkan ratap tangis dukacitanya…\u201d", 140, 790 + 40*(1-k), 44, 800, 600, TXT, alpha=k*appear(t, .8))
    src_chip(c, 140, 1030 + 40*(1-k), "quran", "QS Yusuf 12:84", k*appear(t, 1.2))

def z_hills(c, t, D):
    heading(c, appear(t, 0), "Seorang ibu", "Berlari di antara", "dua bukit")
    a = appear(t, .1)
    base = 1180
    for (hx_, hw, hh, col) in [(250, 300, 260, SURF2), (830, 300, 230, SURF2)]:
        c.move_to(hx_ - hw/2 - 60, base); c.curve_to(hx_ - hw/3, base - hh, hx_ + hw/3, base - hh, hx_ + hw/2 + 60, base); c.close_path()
        fill(c, col, a); c.fill_preserve(); c.set_line_width(2); fill(c, LINE, a); c.stroke()
    line(c, [(60, base), (1020, base)], LINE, 3, a)
    # seven passes, back and forth
    runs = 7; prog = clamp((t - 0.6) / max(1.0, D - 1.2)) * runs
    done = int(prog); frac = prog - done
    for i in range(min(done, runs)):
        yy = base - 40 - i*16
        line(c, [(330, yy), (750, yy)], LIME if i == runs - 1 else LIME, 3, 0.25 + 0.06*i)
    if done < runs:
        yy = base - 40 - done*16
        x = lerp(330, 750, frac) if done % 2 == 0 else lerp(750, 330, frac)
        line(c, [(330 if done % 2 == 0 else 750, yy), (x, yy)], LIME, 4, 0.9)
        circle(c, x, yy, 10, LIME, 0.95)
    n = min(runs, done + (1 if done < runs else 0))
    text(c, f"{n} / 7", 540, 760, 64, 800, LIME, "c", appear(t, .6))
    text(c, "kali, mencari air", 540, 840, 34, 600, TXT2, "c", appear(t, .7))
    src_chip(c, 60, 1330, "hadis", "Sahih al-Bukhari 3364", appear(t, 1.0))

def z_real(c, t, D):
    photo_card(c, "sinai", 60, 300, 960, 700, t, appear(t, .05), dur=D, pan=(20, 0))
    text(c, "Bukan legenda yang jauh.", 60, 1090, 54, 800, TXT, alpha=appear(t, .4))
    for i, w_ in enumerate(["Pernah hidup.", "Merasa.", "Diuji."]):
        a = appear(t, 1.2 + i*.6)
        text(c, w_, 60 + [0, 360, 610][i], 1190 + 20*(1-a), 48, 800, LIME, alpha=a)

def z_ayah12111(c, t, D):
    ayah_card(c, t, 790,
              "لَقَدْ كَانَ فِي قَصَصِهِمْ عِبْرَةٌ لِأُولِي الْأَلْبَابِ",
              "\u201cDemi sesungguhnya, kisah Nabi-nabi itu mengandungi pelajaran yang mendatangkan iktibar bagi orang-orang yang mempunyai akal fikiran.\u201d",
              "QS Yusuf 12:111", bg="blue")

def z_goal(c, t, D):
    heading(c, appear(t, 0), "Matlamat Jejak Samawi", "Menghidupkan semula", "sejarah mereka")
    tree(c, (540 - 540*0.62, 640, 0.62), appear(t, .1), prog=eo(win(t, .2, D*0.8)))

def _tile(c, x, y, w, h, lab, a, draw):
    panel(c, x, y + 30*(1-a), w, h, 30, SURF, LINE, a)
    c.save(); rrect(c, x, y + 30*(1-a), w, h, 30); c.clip()
    draw(x, y + 30*(1-a), w, h)
    c.restore()
    text(c, lab, x + 34, y + h - 76 + 30*(1-a), 40, 800, TXT, alpha=a)

def z_pillars(c, t, D):
    heading(c, appear(t, 0), "Dalam satu gambaran bersumber", "Salasilah, peta,", "bangsa dan bahasa")
    W2, H2 = 470, 380
    specs = [
        ("Salasilah", lambda x, y, w, h, a: tree(c, (x + 70, y + 28, 0.19), a*0.9, prog=1, size=24)),
        ("Peta", lambda x, y, w, h, a: globe(c, x + w/2, y + 150, 120, 35 + t*8, 25, a, heat={"Egypt": .8, "Saudi Arabia": .9, "Iraq": .8, "Palestine": .9, "Syria": .7}, grid=False)),
        ("Bangsa", lambda x, y, w, h, a: lanes(c, x + 20, y + 30, w - 40, 24, a, prog=1, n=8, labels=False, axis=False, flow=t)),
        ("Bahasa", lambda x, y, w, h, a: forest(c, x + w/2, y + 250, 0.42, 0.5 + t*0.15, a, floor=False, labels=False)),
    ]
    for i, (lab, fn) in enumerate(specs):
        a = appear(t, .3 + i*.5)
        x = 60 + (i % 2)*490; y = 640 + (i // 2)*410
        _tile(c, x, y, W2, H2, lab, a, lambda X, Y, w, h, fn=fn, a=a: fn(X, Y, w, h, a))

def z_stat(c, t, D):
    k = eo(win(t, .2, 2.0))
    glow(c, 540, 860, 520, LIME, 0.08*appear(t, .1))
    text(c, "Lebih", 540, 640, 48, 700, TXT2, "c", appear(t, .1))
    text(c, f"{int(5000*k):,}", 540, 720, 190, 800, LIME, "c", appear(t, .1))
    text(c, "tokoh", 540, 940, 64, 800, TXT, "c", appear(t, .5))
    text(c, "setiap satu disertakan rujukan.", 540, 1050, 40, 600, TXT2, "c", appear(t, 1.0))

def z_series(c, t, D):
    heading(c, appear(t, 0), "Siri baharu", "Generasi Nabi", None)
    para(c, "Para nabi, diceritakan bersama zaman dan tamadun mereka.", 60, 430, 34, 900, 600, TXT2, alpha=appear(t, .3))
    x0, x1, y = 120, 960, 900
    prog = eio(win(t, .5, D*0.8))
    line(c, [(x0, y), (x1, y)], LINE, 6, appear(t, .2))
    line(c, [(x0, y), (lerp(x0, x1, prog), y)], LIME, 6)
    names = [(0.0, "Adam a.s."), (0.2, "Nuh a.s."), (0.38, "Ibrahim a.s."), (0.55, "Musa a.s."), (0.72, "Isa a.s."), (1.0, "Muhammad ﷺ")]
    for i, (f, lab) in enumerate(names):
        a = clamp((prog - f)*8 + (1 if f == 0 else 0)) * appear(t, .5)
        x = lerp(x0, x1, f)
        circle(c, x, y, 16, LIME, a)
        up = i % 2 == 0
        text(c, lab, x, y + (40 if up else -96), 30, 700, TXT, "c", a)
    chip(c, 60, 1180, "Generasi Nabi · Zaman 1: Adam a.s.", HERO, LIME, 32, appear(t, 1.6), border=LIME, wght=700)

def z_close(c, t, D):
    glow(c, 540, 860, 560, LIME, 0.07*appear(t, .2))
    big_words(c, t, ["Kerana mereka,", "sama seperti kita."], y0=720, size=92, gap=128, delay=0.6)


def art_js014(c, t, a):
    # faint Kufic folio behind the title
    photo_card(c, "kufic", 140, 1060, 800, 520, t, 0.28*a, credit=False, dim=0.4)
