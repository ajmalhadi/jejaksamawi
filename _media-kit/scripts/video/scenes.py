"""Scene functions: f(c, t, D) draws the stage for one voiceover line (t local seconds, D duration)."""
from kit import *
from worlds import *

def heading(c, a, eyebrow, title, title2=None, y=290):
    if a <= 0: return
    text(c, eyebrow, 60, y, 28, 700, LIME, alpha=a)
    text(c, title, 60, y + 44, 62, 800, TXT, alpha=a)
    if title2: text(c, title2, 60, y + 120, 62, 800, LIME, alpha=a)

def appear(t, t0, d=0.45): return eo((t - t0) / d)

# ================= common =================
def s_title(c, t, D, title=("Jejak Samawi", "Salasilah tradisi samawi"), pill="Perkenalan", art=None):
    a = appear(t, 0.1)
    if art: art(c, t, a)
    logo(c, 540 - 90, 430 - 40*(1-a), 180, a)
    text(c, title[0], 540, 680 + 30*(1-appear(t, .3)), 92, 800, TXT, "c", appear(t, .3))
    text(c, title[1], 540, 800 + 30*(1-appear(t, .5)), 58, 700, LIME, "c", appear(t, .5))
    w = text_w(pill, 32, 700) + 64
    button3d(c, 540 - w/2, 940, w, 72, pill, press=0, a=appear(t, .8), size=32)

def s_cta(c, t, D):
    a = appear(t, 0.05)
    logo(c, 540 - 80, 360, 160, a)
    text(c, "Jejak Samawi", 540, 560, 76, 800, TXT, "c", a)
    text(c, "Terokai sendiri", 540, 660, 46, 600, TXT2, "c", appear(t, .3))
    tp = 1.2
    pointer(c, *path_pos(t, [(0.6, (900, 1120)), (tp, (540, 846))]), t, taps=(tp,), a=appear(t, .6)*(1 - appear(t, tp + .9)))
    button3d(c, 190, 800, 700, 116, "jejaksamawi.my", press=press_curve(t, tp), accent=True, a=appear(t, .5), size=46)
    chip(c, 540 - (text_w("Pautan di bio", 34, 700) + 44)/2, 980, "Pautan di bio", HERO, TXT, 34, appear(t, .9), border=LIME, wght=700)
    text(c, "@jejaksamawi  ·  Instagram & TikTok", 540, 1090, 34, 600, TXT2, "c", appear(t, 1.1))

# ================= video 1: perkenalan =================
def _constellation(c, t, a):
    pts = [(170, 430), (330, 330), (520, 470), (720, 350), (900, 480), (260, 640), (610, 660), (850, 700),
           (400, 860), (700, 900), (160, 920), (930, 960)]
    E = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (2, 6), (6, 7), (5, 8), (6, 9), (8, 10), (7, 11), (9, 11), (2, 5)]
    for i, (u, v) in enumerate(E):
        line(c, [pts[u], pts[v]], [LIME, GREEN, PURPLE, AMBER][i % 4], 2.5, a*0.6, dash=[8, 8] if i % 3 == 2 else None, prog=win(t, .1 + i*.08, .7 + i*.08))
    for i, p in enumerate(pts):
        k = appear(t, .05*i)
        circle(c, p[0], p[1], 9 + 3*math.sin(t*2 + i), [LIME, GREEN, PURPLE, AMBER][i % 4], a*k)

def v1_hook(c, t, D):
    _constellation(c, t, 1.0)
    for i, (lab, x, y) in enumerate([("Nabi", 230, 1060), ("Bangsa", 540, 1060), ("Bahasa", 850, 1060)]):
        k = appear(t, .6 + i*.45)
        w = text_w(lab, 40, 700) + 70
        button3d(c, x - w/2, y + 40*(1-k), w, 92, lab, press=press_curve(t, 1.0 + i*.45), accent=(i == 0), a=k, size=40)
    text(c, "Dari mana asal-usulnya?", 540, 1210, 48, 700, TXT, "c", appear(t, 2.0))

def v1_what(c, t, D):
    a = appear(t, 0)
    globe(c, 540, 760, 360, 30 + t*6, 22, a*0.55, grid=True)
    tree(c, (540 - 540*0.62, 360, 0.62), a, prog=win(t, .2, D*0.7))
    for i, lab in enumerate(["Adam", "hingga hari ini"]):
        pass
    chip(c, 60, 1240, "Interaktif", HERO, TXT, 30, appear(t, 1.0), border=LIME, dot=LIME)
    chip(c, 330, 1240, "Bersumber", HERO, TXT, 30, appear(t, 1.3), border=LINE, dot=GREEN)
    chip(c, 610, 1240, "Dari Adam hingga kini", HERO, TXT, 30, appear(t, 1.6), border=LINE, dot=PURPLE)

def card_ibrahim(c, x, y, w, a=1.0, t=0, sections=0.0, hi_sec=None, tap_child=None):
    """Tokoh card mock. sections: 0..1 reveals rows below the header."""
    if a <= 0: return
    h = 860
    panel(c, x, y, w, h, 36, SURF, LINE, a)
    c.save(); c.push_group()
    text(c, "Tokoh · Cabang Sam", x + 44, y + 40, 26, 700, LIME)
    text(c, "Ibrahim", x + 44, y + 80, 64, 800, TXT)
    text(c, "إبراهيم", x + w - 44, y + 70, 64, 700, TXT2, "r", path=AMIRI)
    cx = x + 44
    cx += chip(c, cx, y + 182, "Disebut dalam al-Quran", HERO, TXT, 24, border=LIME) + 12
    chip(c, cx, y + 182, "Nabi", LIME, ONLIME, 24, wght=700)
    rows = [("Tahun / tempoh", None), ("Pasangan", ["Sarah", "Hajar"]), ("Anak", ["Ismail", "Ishaq"]),
            ("Tempat", None), ("Perbezaan pandangan", None), ("Rujukan", None)]
    for i, (lab, chips_) in enumerate(rows):
        k = clamp(sections*len(rows) - i)
        if k <= 0: continue
        ry = y + 270 + i*95
        c.save(); c.push_group()
        line(c, [(x + 44, ry - 14), (x + w - 44, ry - 14)], LINE, 1.5)
        hi = (hi_sec == i)
        text(c, lab, x + 44, ry + 8, 30, 700, LIME if hi else TXT2)
        if chips_:
            cx = x + 380
            for j, ch in enumerate(chips_):
                pr = press_curve(t, tap_child) if (tap_child is not None and lab == "Anak" and j == 0) else 0
                bw = text_w(ch, 28, 700) + 48
                button3d(c, cx, ry - 2, bw, 58, ch, press=pr, size=28, depth=7)
                cx += bw + 16
        else:
            skeleton(c, x + 380, ry + 18, 200 + (i*53) % 140, 16)
        c.pop_group_to_source(); c.paint_with_alpha(k); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def v1_card(c, t, D):
    heading(c, appear(t, 0), "Kad tokoh", "Setiap tokoh,", "satu kad bersumber")
    k = appear(t, .3, .6)
    card_ibrahim(c, 60, 560 + 200*(1-k), 960, k, t, sections=win(t, .8, D*0.8), hi_sec=[0, 3, 4, 5][int(clamp(win(t, .9, D))*3.99)] if t > 1 else None)

def v1_src(c, t, D):
    heading(c, appear(t, 0), "Sumber", "Al-Quran dan hadis", "sebagai sumber utama")
    items = [("Al-Quran", LIME, "Utama"), ("Hadis & sirah", GREEN, "Utama"), ("Taurat", PURPLE, "Sokongan"),
             ("Bible", PURPLE, "Sokongan"), ("Rekod sejarah", GREEN, "Sokongan")]
    for i, (lab, col, kind) in enumerate(items):
        k = appear(t, .4 + i*.35)
        y = 590 + i*130
        big = kind == "Utama"
        w = 640 if big else 560
        x = 60 if big else 140
        c.save(); c.translate(0, 30*(1-k))
        button3d(c, x, y, w, 100, "", a=k, col=SURF2)
        circle(c, x + 50, y + 50 - 0, 16, col, k)
        text(c, lab, x + 86, y + 26, 40, 700, TXT, alpha=k)
        chip(c, x + w + 24, y + 22, kind, LIME if big else HERO, ONLIME if big else TXT2, 26, k, border=None if big else LINE, wght=700)
        c.restore()

def legend_lines(c, t, x, y, a=1.0, t0=0.3, step=0.35, rows=None):
    rows = rows or [("Disebut dalam al-Quran", "quran"), ("Hadis, sirah, rekod sejarah", "hadis"),
                    ("Riwayat, kitab nasab, Bible", "riwayat"), ("Legenda, hikayat", "legenda"), ("Sambungan tidak pasti", "uncertain")]
    for i, (lab, st) in enumerate(rows):
        col, dash, lw = ESTYLE[st]
        yy = y + i*118
        k = appear(t, t0 + i*step)
        line(c, [(x, yy + 30), (x + 220, yy + 30)], col, 7, a*k, dash=[d*1.8 for d in dash] if dash else None, prog=win(t, t0 + i*step, t0 + i*step + .6))
        text(c, lab, x + 260, yy + 8, 36, 650, TXT, alpha=a*k)

def v1_legend(c, t, D):
    heading(c, appear(t, 0), "Cara membaca", "Garisan", "memberitahu sumbernya")
    panel(c, 60, 560, 960, 660, 36, SURF, LINE, appear(t, .1))
    legend_lines(c, t, 120, 620)

FEATS = [("Pokok Induk", "Salasilah tokoh"), ("Peta Induk", "Glob 3D lokasi"), ("Sungai Bangsa", "Jalur masa bangsa"), ("Evolusi Bahasa", "Keluarga bahasa")]
def _tiles(c, t, pressed=None, ptime=0.0, a=1.0):
    for i, (n, d) in enumerate(FEATS):
        x = 60 + (i % 2)*490; y = 580 + (i // 2)*330
        k = appear(t, .2 + i*.25) * a
        pr = press_curve(t, ptime, .4) if pressed == i else 0
        button3d(c, x, y + 30*(1-k), 470, 290, "", press=pr, a=k, r=40, depth=16, active=(pressed == i and t > ptime + .15))
        on = pressed == i and t > ptime + .15
        text(c, f"0{i+1}", x + 40, y + 36 + pr*16 + 30*(1-k), 30, 800, ONLIME if on else LIME, alpha=k)
        text(c, n, x + 40, y + 150 + pr*16 + 30*(1-k), 46, 800, ONLIME if on else TXT, alpha=k)
        text(c, d, x + 40, y + 212 + pr*16 + 30*(1-k), 30, 600, ONLIME if on else MUTED, alpha=k)

def v1_four(c, t, D):
    heading(c, appear(t, 0), "Empat ciri", "Satu laman,", "empat cara meneroka")
    _tiles(c, t)

def _feature(c, t, D, i, art):
    heading(c, appear(t, 0), f"Ciri 0{i+1}", FEATS[i][0])
    k = appear(t, .2, .6)
    panel(c, 60, 470, 960, 820, 40, HERO, LINE, k)
    c.save(); rrect(c, 60, 470, 960, 820, 40); c.clip()
    art(c, t, k)
    c.restore()

def v1_f1(c, t, D):
    def art(c, t, k):
        tree(c, (110 + 0*t, 540, 0.66), k, prog=win(t, .2, 2.5), fold_btn={"nuh": "−"} if t > 2.5 else None,
             fold_t={"yafith": eio(win(t, 3.0, 3.6))}, hi="ibrahim", hi_a=win(t, 1.5, 2.2))
        search_bar(c, 100, 500, 620, 84, "Cari nama dalam pokok…", "Ibrahim"[:int(clamp(win(t, .6, 1.6))*7)], t, k, focus=True)
    _feature(c, t, D, 0, art)

def v1_f2(c, t, D):
    def art(c, t, k):
        globe(c, 540, 880, 330, 20 + t*9, 25, k)
        for i, (lo, la) in enumerate([(39.8, 21.4), (31.1, 30.0), (35.2, 31.8), (44.4, 33.3)]):
            x, y, cz = geo_xy(lo, la, 20 + t*9, 25, 540, 880, 330)
            if cz > 0: pin(c, x, y, k*appear(t, .6 + i*.2))
        slider(c, 180, 1220, 720, 0.3 + 0.5*eio(win(t, 1.2, D)), k*appear(t, 1.0), label="Garis masa")
    _feature(c, t, D, 1, art)

def v1_f3(c, t, D):
    def art(c, t, k):
        lanes(c, 260, 560, 700, 64, k, prog=eio(win(t, .2, 2.5)), flow=t)
        chip(c, 100, 1180, "Semua wilayah ▾", SURF2, TXT, 30, k*appear(t, 1.2), border=LINE)
    _feature(c, t, D, 2, art)

def v1_f4(c, t, D):
    def art(c, t, k):
        forest(c, 540, 1120, 0.95, 0.5 + t*0.12, k, grow=eio(win(t, 0.1, D*0.8)))
    _feature(c, t, D, 3, art)

def v1_refs(c, t, D):
    heading(c, appear(t, 0), "Rujukan", "Semua sumber,", "satu senarai")
    k = appear(t, .2)
    search_bar(c, 60, 560, 960, 96, "Cari ayat, kitab, pengarang atau topik…", "", t, k)
    ps = press_curve(t, 1.6)
    lab = "Susun: paling banyak dipetik" if t > 1.75 else "Susun: abjad / kitab"
    button3d(c, 60, 690, 600, 84, lab + "  ▾", press=ps, a=appear(t, .5), size=30)
    pointer(c, *path_pos(t, [(.8, (900, 1000)), (1.5, (360, 730))]), t, taps=(1.6,), a=appear(t, .8)*(1 - appear(t, 2.6)))
    for i in range(5):
        y = 820 + i*96; kk = appear(t, .7 + i*.12)
        order = [0, 1, 2, 3, 4] if t < 1.75 else [2, 0, 4, 1, 3]
        j = order[i]
        rrect(c, 60, y, 960, 80, 20); fill(c, SURF, kk); c.fill()
        circle(c, 100, y + 40, 9, [LIME, GREEN, PURPLE, GREEN, AMBER][j], kk)
        skeleton(c, 130, y + 24, 360 + (j*71) % 200, 16, kk, col=SURF2)
        skeleton(c, 130, y + 50, 180 + (j*37) % 120, 10, kk*0.8, col=LINE)
        text(c, "karya ↗", 990, y + 22, 26, 700, LIME, "r", kk)

def art_title_v1(c, t, a): _constellation(c, t, 0.5*a)

# ================= video 2: pokok induk =================
def p_intro(c, t, D):
    k = appear(t, 0)
    tree(c, (540 - 540*0.78 + 0, 330, 0.78), k, prog=win(t, .1, D*0.75))

CAM_FULL = (540 - 540*0.78, 330, 0.78)
CAM_IBR = (540 - 290*1.25, 600 - 740*1.25 + 160, 1.25)

def p_search(c, t, D):
    typed = "Ibrahim"[:int(clamp(win(t, 1.0, 2.4))*7.99)]
    go = eio(win(t, 3.2, 4.4))
    cam = tuple(lerp(a, b, go) for a, b in zip(CAM_FULL, CAM_IBR))
    tree(c, cam, 1.0, hi="ibrahim", hi_a=win(t, 4.2, 4.8))
    k = appear(t, .1)
    search_bar(c, 60, 300, 960, 100, "Cari nama dalam pokok…", typed, t, k, focus=t > .9)
    # dropdown
    dk = appear(t, 2.4, .3) * (1 - appear(t, 3.3, .25))
    if dk > 0:
        panel(c, 60, 420, 960, 130, 26, SURF, LINE, dk)
        text(c, "Ibrahim", 110, 446, 38, 750, TXT, alpha=dk); text(c, "Cabang Sam · Nabi", 110, 496, 26, 500, MUTED, alpha=dk)
        text(c, "إبراهيم", 970, 446, 40, 700, TXT2, "r", dk, path=AMIRI)
    pointer(c, *path_pos(t, [(.2, (900, 1100)), (.8, (520, 350)), (2.8, (520, 350)), (3.1, (400, 480))]), t, taps=(.85, 3.15), a=appear(t, .2)*(1 - appear(t, 3.6)))
    callout(c, 60, 1210, "Kotak carian: terus ke tokoh", appear(t, 1.0))

def p_tap(c, t, D):
    tree(c, CAM_IBR, 1.0, hi="ibrahim", hi_a=1 - win(t, 1.2, 1.6), sel="ibrahim" if t > 1.0 else None)
    ix, iy = tree_pos("ibrahim", CAM_IBR)
    pointer(c, *path_pos(t, [(.0, (800, 1200)), (.8, (ix, iy))]), t, taps=(.9,), a=1 - appear(t, 1.6))
    k = appear(t, 1.3, .6)
    card_ibrahim(c, 40, 1960 - 1350*k, 1000, k, t, sections=0)

CARD_Y = 330
def p_card(c, t, D):
    card_ibrahim(c, 40, CARD_Y, 1000, 1, t, sections=win(t, .2, 2.4), hi_sec=None, tap_child=D - 1.6)
    callout(c, 560, 1210, "Tekan nama untuk berpindah", appear(t, D*0.55))
    pointer(c, *path_pos(t, [(D - 2.6, (900, 1300)), (D - 1.8, (480, CARD_Y + 270 + 2*95 + 26))]), t, taps=(D - 1.6,), a=appear(t, D - 2.6)*(1 - appear(t, D - .6)))

def p_views(c, t, D):
    k = appear(t, 0)
    panel(c, 40, 300, 1000, 980, 36, SURF, LINE, k)
    secs = ["Tempat", "Perbezaan pandangan", "Pandangan tiga tradisi & kajian"]
    for i, s_ in enumerate(secs):
        y = 350 + i*110; kk = appear(t, .2 + i*.4)
        text(c, s_, 90, y, 34, 750, LIME if i == 2 else TXT, alpha=kk)
        skeleton(c, 90, y + 56, 600 - i*120, 14, kk)
    tabs = ["Islam", "Yahudi", "Kristian", "Akademik"]
    sel = int(clamp(win(t, 1.8, D - .3))*3.99)
    x = 90
    for i, tb in enumerate(tabs):
        w = text_w(tb, 30, 700) + 56
        tp = 1.8 + i*(D - 2.1)/4
        button3d(c, x, 720, w, 76, tb, press=press_curve(t, tp), active=(i == sel), a=appear(t, 1.4), size=30)
        x += w + 18
    pk = appear(t, 1.6)
    panel(c, 90, 840, 900, 380, 26, HERO, LINE, pk, sh=False)
    for j in range(5):
        skeleton(c, 130, 890 + j*62, [760, 700, 780, 640, 420][(j + sel) % 5], 16, pk)
    tp = 1.8 + sel*(D - 2.1)/4
    xs = [90]; 
    for tb in tabs[:-1]: xs.append(xs[-1] + text_w(tb, 30, 700) + 56 + 18)
    px = xs[sel] + (text_w(tabs[sel], 30, 700) + 56)/2
    pointer(c, px, 765, t, taps=(tp,), a=appear(t, 1.6)*(1 - appear(t, D - .3)))

def p_mapref(c, t, D):
    k = appear(t, 0)
    panel(c, 40, 300, 1000, 560, 36, SURF, LINE, k)
    text(c, "Peta lokasi", 90, 340, 34, 750, TXT, alpha=k)
    c.save(); rrect(c, 90, 400, 900, 420, 24); c.clip()
    globe(c, 540, 610, 1500, 40, 28, k, grid=True)
    for i, (lo, la) in enumerate([(44.0, 31.0), (35.2, 31.8), (39.8, 21.4), (36.3, 34.0)]):
        x, y, cz = geo_xy(lo, la, 40, 28, 540, 610, 1500)
        pin(c, x, y, appear(t, .5 + i*.3), n=i + 1)
    c.restore()
    k2 = appear(t, D*0.45)
    panel(c, 40, 900, 1000, 390, 36, SURF, LINE, k2)
    text(c, "Rujukan", 90, 940, 34, 750, TXT, alpha=k2)
    for i in range(3):
        y = 1010 + i*86
        circle(c, 100, y + 20, 9, [LIME, GREEN, PURPLE][i], k2)
        skeleton(c, 130, y + 12, 520 - i*60, 16, k2)
        text(c, "karya ↗", 990, y + 2, 28, 700, LIME, "r", appear(t, D*0.45 + .3 + i*.2))

def p_nav(c, t, D):
    k = appear(t, 0)
    panel(c, 40, 300, 1000, 520, 36, SURF, LINE, k)
    names = ["Ibrahim", "Ismail", "Ishaq"]
    t1, t2, t3 = D*0.18, D*0.42, D*0.72
    idx = 0 + (t > t1 + .2) - 0 + (t > t2 + .2)*0
    cur = "Ibrahim" if t < t1 + .2 else ("Ismail" if t < t2 + .2 else "Ibrahim")
    text(c, cur, 90, 360, 64, 800, TXT, alpha=k)
    for j in range(4): skeleton(c, 90, 470 + j*60, [760, 640, 700, 420][j], 16, k)
    bw = [300, 330, 300]
    labs = [("◀ Sebelum", False), ("Seterusnya ▶", True), ("Kongsi tokoh", False)]
    xs = [40, 360, 710]
    for i, ((lab, acc), x) in enumerate(zip(labs, xs)):
        tp = [t2, t1, t3][i]
        button3d(c, x, 880, [300, 330, 330][i], 104, lab, press=press_curve(t, tp), accent=acc, a=appear(t, .3 + i*.15), size=32)
    pts = [(.2, (900, 1300)), (t1 - .3, (525, 932)), (t2 - .3, (190, 932)), (t3 - .3, (875, 932))]
    pointer(c, *path_pos(t, pts), t, taps=(t1, t2, t3), a=appear(t, .2))
    callout(c, 60, 1060, "Tokoh lain", appear(t, t1 + .2))
    sk = appear(t, t3 + .25, .4)
    if sk > 0:
        panel(c, 300, 1150, 720, 120, 30, HERO, LIME, sk)
        text(c, "Pautan tokoh disalin", 340, 1178, 34, 700, TXT, alpha=sk)
        text(c, "Kongsi ↗", 990, 1180, 30, 700, LIME, "r", sk)

def p_fold(c, t, D):
    cam = (540 - 520*0.85, 330, 0.85)
    tf = D*0.35; tu = D*0.7
    fold = eio(win(t, tf + .1, tf + .8)) * (1 - eio(win(t, tu + .1, tu + .8)))
    tree(c, cam, 1.0, fold_t={"nuh": fold}, fold_btn={"nuh": "+" if fold > 0.5 else "−"})
    nx, ny = tree_pos("nuh", cam)
    w = text_w("Nuh", int(28*0.7*1.0) if False else 19, 650)
    bx = nx + (text_w("Nuh", max(15, int(28*0.7)), 650) + 52)/2 + 26
    pointer(c, *path_pos(t, [(.3, (900, 1250)), (tf - .5, (bx, ny))]), t, taps=(tf, tu), a=appear(t, .3))
    callout(c, 60, 1180, "− lipat cabang   + buka cabang", appear(t, tf))

def _toolbar(c, t, presses, y=300, a=1.0, labs=None):
    labs = labs or [("−", 92), ("+", 92), ("Muat semua", 260), ("Ringkaskan", 250), ("Skrin penuh", 250)]
    x = 40; pos = []
    for i, (lab, w) in enumerate(labs):
        button3d(c, x, y, w - 14, 92, lab, press=presses.get(i, 0), a=a, size=30 if len(lab) > 2 else 44)
        pos.append((x + (w - 14)/2, y + 46)); x += w
    return pos

def p_zoom(c, t, D):
    t1, t2, t3 = D*0.15, D*0.32, D*0.62
    z = 0.75 * (1 + 0.5*eio(win(t, t1, t1 + .5)) - 0.5*eio(win(t, t2, t2 + .5)))
    fit = eio(win(t, t3, t3 + .7))
    s_ = lerp(z, 0.56, fit)
    fx, fy = lerp(290, 540, fit), lerp(760, 620, fit)
    cam = (540 - fx*s_, 850 - fy*s_, s_)
    c.save(); rrect(c, 40, 420, 1000, 860, 30); c.clip(); tree(c, cam, 1.0); c.restore()
    c.set_line_width(2); fill(c, LINE); rrect(c, 40, 420, 1000, 860, 30); c.stroke()
    pos = _toolbar(c, t, {1: press_curve(t, t1), 0: press_curve(t, t2), 2: press_curve(t, t3)})
    pointer(c, *path_pos(t, [(.0, (900, 1300)), (t1 - .3, pos[1]), (t2 - .3, pos[0]), (t3 - .3, pos[2])]), t, taps=(t1, t2, t3), a=appear(t, .1))
    lab = "Zum masuk" if t < t2 else ("Zum keluar" if t < t3 else "Muat semua: seluruh pokok")
    callout(c, 60, 1180, lab, appear(t, t1))

def p_short(c, t, D):
    t1, t2 = D*0.12, D*0.62
    fold = eio(win(t, t1 + .1, t1 + .9))
    full = eio(win(t, t2 + .1, t2 + .8))
    x0 = lerp(40, 0, full); y0 = lerp(420, 230, full); w0 = lerp(1000, 1080, full); h0 = lerp(860, 1180, full)
    c.save(); rrect(c, x0, y0, w0, h0, lerp(30, 0, full)); fill(c, HERO); c.fill_preserve(); c.clip()
    tree(c, (540 - 540*0.62, y0 + 60, 0.62), 1.0, fold_t={"yafith": fold, "ishaq": fold})
    c.restore()
    labs = [("−", 92), ("+", 92), ("Muat semua", 260), ("Buka semua" if t > t1 + .15 else "Ringkaskan", 250), ("Skrin penuh", 250)]
    pos = _toolbar(c, t, {3: press_curve(t, t1), 4: press_curve(t, t2)}, a=1 - full*0.0, labs=labs)
    pointer(c, *path_pos(t, [(.0, (900, 1300)), (t1 - .3, pos[3]), (t2 - .3, pos[4])]), t, taps=(t1, t2), a=appear(t, .05)*(1 - appear(t, t2 + .8)))
    callout(c, 60, 1180, "Ringkaskan: cabang besar dilipat" if t < t2 else "Skrin penuh", appear(t, t1))

def p_legend(c, t, D):
    k = appear(t, 0)
    panel(c, 40, 300, 1000, 640, 36, SURF, LINE, k)
    legend_lines(c, t, 100, 350)
    kk = appear(t, D*0.5)
    node(c, 260, 1060, "Nabi", "nabi", kk, size=34, h=80)
    text(c, "kotak lime = Nabi", 380, 1040, 34, 650, TXT2, alpha=kk)
    line(c, [(130, 1180), (330, 1180)], MUTED, 3, appear(t, D*0.6)); circle(c, 130, 1180, 10, MUTED, appear(t, D*0.6)); circle(c, 330, 1180, 10, MUTED, appear(t, D*0.6))
    text(c, "garisan nipis = pasangan", 380, 1158, 34, 650, TXT2, alpha=appear(t, D*0.6))

def art_title_tree(c, t, a): tree(c, (540 - 540*0.62, 1100, 0.62), 0.35*a, prog=win(t, 0, 3))

# ================= video 3: peta induk =================
def m_intro(c, t, D):
    globe(c, 540, 800, 420, 10 + t*10, 22, appear(t, 0))

def m_drag(c, t, D):
    td = (0.3, D*0.5)
    rot = 10 + 70*eio(win(t, *td))
    zin, zout = D*0.62, D*0.82
    R = 380 * (1 + 0.18*eio(win(t, zin, zin + .4)) - 0.18*eio(win(t, zout, zout + .4)))
    globe(c, 540, 780, R, rot, 24)
    bx = 920
    for i, lab in enumerate(["+", "−", "⤢", "⛶"]):
        button3d(c, bx, 300 + i*112, 110, 96, lab, press=press_curve(t, zin) if i == 0 else press_curve(t, zout) if i == 1 else 0, size=44, r=26)
    dragx = lerp(300, 760, eio(win(t, *td)))
    pts = [(0, (300, 800)), (td[0], (300, 800)), (td[1], (760, 800)), (zin - .3, (975, 348)), (zout - .3, (975, 460))]
    pointer(c, *path_pos(t, pts), t, taps=(zin, zout), drag=td[0] < t < td[1])
    if td[0] < t < td[1]:
        line(c, [(300, 800), (dragx, 800)], LIME, 4, 0.6, dash=[6, 8])
    callout(c, 60, 1210, "Seret: pusing glob" if t < zin - .2 else "+ / − : zum", appear(t, .3))

def m_heat(c, t, D):
    hk = eio(win(t, .2, 1.6))
    globe(c, 540, 760, 400, 42, 25, 1, heat_k=hk)
    k = appear(t, 1.0)
    g = cairo.LinearGradient(160, 0, 920, 0)
    base = hx(SURF2); li = hx(LIME)
    g.add_color_stop_rgba(0, *base[:3], k); g.add_color_stop_rgba(1, *li[:3], k)
    rrect(c, 160, 1230, 760, 30, 15); c.set_source(g); c.fill()
    text(c, "Kurang tokoh", 160, 1180, 28, 600, MUTED, alpha=k)
    text(c, "Lebih ramai", 920, 1180, 28, 700, LIME, "r", k)

def tokoh_list(c, x, y, title, names, a=1.0, t=0, sel=None, tsel=0, btn_t=None):
    if a <= 0: return
    h = 150 + len(names)*92 + (120 if btn_t is not None else 0)
    panel(c, x, y, 620, h, 30, SURF, LINE, a)
    c.save(); c.push_group()
    text(c, title, x + 36, y + 32, 34, 750, TXT)
    text(c, "Tekan nama untuk melihat lokasi", x + 36, y + 80, 24, 500, MUTED)
    for i, n in enumerate(names):
        yy = y + 130 + i*92
        on = sel == i and t > tsel
        rrect(c, x + 24, yy, 572, 76, 20); fill(c, LIME if on else HERO); c.fill()
        circle(c, x + 60, yy + 38, 9, ONLIME if on else [LIME, GREEN, PURPLE, AMBER][i % 4])
        text(c, n, x + 86, yy + 18, 32, 700, ONLIME if on else TXT)
    if btn_t is not None:
        by = y + 130 + len(names)*92 + 18
        button3d(c, x + 24, by, 572, 84, "Buka kad dalam Pokok Induk", press=press_curve(t, btn_t), accent=True, size=28)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    return h

def m_country(c, t, D):
    tt = 1.0
    fly = eio(win(t, tt + .2, tt + 1.4))
    lon = lerp(60, 30.8, fly); lat = lerp(30, 26.8, fly); R = lerp(400, 640, fly)
    cy = lerp(760, 820, fly)
    globe(c, 540, cy, R, lon, lat, 1, hi="Egypt", hi_a=appear(t, tt, .3))
    ex, ey, _ = geo_xy(30.8, 26.8, lon, lat, 540, cy, R)
    pointer(c, *path_pos(t, [(0, (900, 1300)), (tt - .1, (ex, ey))]), t, taps=(tt,), a=1 - appear(t, tt + .6))
    tokoh_list(c, 400, 330, "Tokoh di negara ini", ["Musa", "Harun", "Yusuf"], appear(t, tt + 1.3, .5), t)

def m_open(c, t, D):
    globe(c, 540, 820, 640, 30.8, 26.8, 1, hi="Egypt", hi_a=0.6)
    ts, tb = 0.6, D*0.55
    tokoh_list(c, 400, 330, "Tokoh di negara ini", ["Musa", "Harun", "Yusuf"], 1, t, sel=0, tsel=ts, btn_t=tb)
    pointer(c, *path_pos(t, [(0, (900, 1300)), (ts - .2, (700, 498)), (tb - .3, (710, 794))]), t, taps=(ts, tb), a=1 - appear(t, tb + .7))
    k = appear(t, tb + .4, .6)
    if k > 0:
        panel(c, 40, 1960 - 900*k, 1000, 900, 36, SURF, LINE, k)
        text(c, "Musa", 90, 1960 - 900*k + 50, 64, 800, TXT, alpha=k)
        text(c, "موسى", 990, 1960 - 900*k + 40, 64, 700, TXT2, "r", k, path=AMIRI)
        for j in range(4): skeleton(c, 90, 1960 - 900*k + 170 + j*60, [700, 600, 760, 420][j], 16, k)

def m_search(c, t, D):
    globe(c, 540, 860, 420, 33 + t*2, 27, 0.9)
    typed = "Musa"[:int(clamp(win(t, .8, 1.8))*4.99)]
    search_bar(c, 40, 300, 1000, 100, "Cari tokoh di peta…", typed, t, appear(t, 0), focus=t > .6)
    dk = appear(t, 1.9, .3)
    if dk > 0:
        panel(c, 40, 420, 1000, 120, 26, SURF, LINE, dk)
        text(c, "Musa", 90, 444, 38, 750, TXT, alpha=dk); text(c, "3 lokasi", 90, 492, 24, 500, MUTED, alpha=dk)
        pin(c, 960, 500, dk)
    pointer(c, *path_pos(t, [(0, (900, 1300)), (.5, (500, 350)), (2.3, (500, 350)), (2.7, (400, 480))]), t, taps=(.55, 2.8), a=1 - appear(t, 3.3))

def m_filter(c, t, D):
    globe(c, 540, 900, 400, 40, 27, 0.8, dim=None)
    t1, t2 = D*0.12, D*0.58
    button3d(c, 40, 300, 430, 92, "Tamadun: Semua ▾", press=press_curve(t, t1), size=30)
    button3d(c, 500, 300, 320, 92, "Garis masa", size=30)
    mk = appear(t, t1 + .2, .3) * (1 - appear(t, t2 - .3, .3))
    if mk > 0:
        panel(c, 40, 410, 520, 470, 26, SURF, LINE, mk)
        text(c, "Tapis ikut tamadun", 80, 436, 26, 700, MUTED, alpha=mk)
        rrect(c, 64, 486, 472, 70, 18); fill(c, LIME, mk); c.fill()
        text(c, "Semua", 110, 502, 30, 700, ONLIME, alpha=mk)
        for j in range(4):
            y = 576 + j*72
            circle(c, 96, y + 34, 9, [GREEN, PURPLE, AMBER, BLUE][j], mk)
            skeleton(c, 124, y + 26, 220 + (j*47) % 120, 16, mk)
    button3d(c, 600, 1150, 420, 88, "Panduan warna", press=press_curve(t, t2), size=30)
    lk = appear(t, t2 + .2, .35)
    if lk > 0:
        panel(c, 560, 760, 460, 360, 26, SURF, LINE, lk)
        for j, col in enumerate([LIME, GREEN, PURPLE, AMBER]):
            circle(c, 610, 820 + j*72, 12, col, lk); skeleton(c, 640, 812 + j*72, 260 - j*30, 16, lk)
    pointer(c, *path_pos(t, [(0, (900, 1400)), (t1 - .3, (255, 346)), (t2 - .3, (810, 1194))]), t, taps=(t1, t2), a=appear(t, .1))

YEAR_SEQ = ["2000 SM", "1500 SM", "1000 SM", "500 SM", "1 M", "600 M"]
def _tlpanel(c, t, v, a=1.0, play=None, chk=True, rng_open=0.0, ylabel=None):
    panel(c, 40, 1000, 1000, 270, 30, SURF, LINE, a)
    if a <= 0: return
    slider(c, 110, 1120, 860, v, a, label=ylabel or YEAR_SEQ[int(clamp(v)*5.99)])
    button3d(c, 80, 1170, 250, 76, "±100 tahun ▾", a=a, size=26, press=rng_open)
    checkbox(c, 370, 1188, chk, "Tunjuk legenda", a, 26)
    button3d(c, 760, 1170, 230, 76, "▶ Main", accent=True, press=play or 0, a=a, size=28)

def _tl_pins(c, v, cx=540, cy=700, R=380, lon=38, lat=28):
    sites = [(44.4, 33.3, .05), (35.2, 31.8, .2), (31.1, 30.0, .35), (39.8, 21.4, .6), (33.5, 36.3, .75), (44.0, 31.0, .9), (36.3, 34.0, .45)]
    for lo, la, yv in sites:
        x, y, cz = geo_xy(lo, la, lon, lat, cx, cy, R)
        aa = clamp(1 - abs(v - yv)*5)
        if cz > 0: pin(c, x, y, aa)

def m_tl(c, t, D):
    t1 = D*0.12
    on = t > t1 + .15
    globe(c, 540, 700, 380, 38, 28, 1, heat_k=0.4)
    button3d(c, 40, 300, 430, 92, "Tamadun: Semua ▾", size=30)
    button3d(c, 500, 300, 380, 92, "Garis masa: hidup" if on else "Garis masa", press=press_curve(t, t1), active=on, size=30)
    v = 0.1 + 0.75*eio(win(t, D*0.4, D*0.95))
    _tl_pins(c, v)
    _tlpanel(c, t, v, appear(t, t1 + .3))
    kx = 110 + 860*v
    pointer(c, *path_pos(t, [(0, (900, 1400)), (t1 - .3, (690, 346)), (D*0.35, (110 + 860*0.1, 1120)), (D*0.4, (110 + 860*0.1, 1120))]) if t < D*0.4 else (kx, 1120), t, taps=(t1,), drag=t > D*0.4, a=1 - appear(t, D - .2))

def m_play(c, t, D):
    globe(c, 540, 700, 380, 38, 28, 1, heat_k=0.4)
    t1, t2, t3 = D*0.12, D*0.35, D*0.55
    rng = 1.0 if t1 < t < t1 + .2 else 0
    chk = not (t2 < t)
    v = 0.1 + 0.85*((t - t3)/(D - t3)) if t > t3 else 0.1
    _tl_pins(c, clamp(v))
    _tlpanel(c, t, clamp(v), 1, play=press_curve(t, t3), chk=chk, rng_open=press_curve(t, t1))
    mk = appear(t, t1 + .2, .2)*(1 - appear(t, t2 - .4, .2))
    if mk > 0:
        panel(c, 80, 690, 300, 470, 22, SURF, LINE, mk)
        for j, r in enumerate(["±25 tahun", "±50 tahun", "±100 tahun", "±250 tahun", "±500 tahun"]):
            on = j == 2
            rrect(c, 96, 706 + j*88, 268, 72, 16); fill(c, LIME if on else HERO, mk); c.fill()
            text(c, r, 120, 724 + j*88, 28, 650, ONLIME if on else TXT, alpha=mk)
    pointer(c, *path_pos(t, [(0, (900, 1400)), (t1 - .3, (205, 1208)), (t2 - .3, (390, 1208)), (t3 - .3, (875, 1208))]), t, taps=(t1, t2, t3), a=1 - appear(t, t3 + .8))
    labs = [(0, "Julat tahun"), (t2, "Tunjuk legenda"), (t3, "Main: zaman bergerak")]
    lab = [l for tt, l in labs if t >= tt - .1][-1]
    callout(c, 60, 300, lab, appear(t, .2))

def m_jump(c, t, D):
    tb = D*0.4
    sw = eio(win(t, tb + .3, tb + 1.1))
    c.save(); c.translate(0, -900*sw)
    panel(c, 40, 300, 1000, 900, 36, SURF, LINE, 1)
    text(c, "Peta lokasi", 90, 340, 34, 750, TXT)
    c.save(); rrect(c, 90, 400, 900, 560, 24); c.clip()
    globe(c, 540, 680, 1700, 33, 29.5, 1)
    for i, (lo, la) in enumerate([(31.1, 30.0), (33.9, 28.5), (35.5, 31.5)]):
        x, y, cz = geo_xy(lo, la, 33, 29.5, 540, 680, 1700); pin(c, x, y, 1, n=i + 1)
    c.restore()
    button3d(c, 90, 1000, 560, 96, "Lihat di Peta Induk ↗", press=press_curve(t, tb), accent=True, size=32)
    c.restore()
    if sw > 0:
        globe(c, 540, 780 + 900*(1 - sw), 420, lerp(80, 33, sw), 28, sw, hi="Egypt", hi_a=sw)
        x, y, cz = geo_xy(33.9, 28.5, 33, 28, 540, 780 + 900*(1 - sw), 420); pin(c, x, y, appear(t, tb + 1.2))
    pointer(c, *path_pos(t, [(0, (900, 1400)), (tb - .3, (370, 1048))]), t, taps=(tb,), a=1 - appear(t, tb + .5))

def m_fit(c, t, D):
    t1, t2 = D*0.2, D*0.6
    full = eio(win(t, t2 + .1, t2 + .8))
    R = lerp(560, 380, eio(win(t, t1 + .1, t1 + .7)))
    R = lerp(R, 470, full)
    x0 = lerp(40, 0, full); y0 = lerp(280, 200, full); w0 = lerp(1000, 1080, full); h0 = lerp(1000, 1260, full)
    c.save(); rrect(c, x0, y0, w0, h0, lerp(30, 0, full)); fill(c, HERO); c.fill_preserve(); c.clip()
    globe(c, 540, y0 + h0/2, R, 40 + t*5, 26, 1)
    c.restore()
    for i, lab in enumerate(["+", "−", "⤢", "⛶"]):
        button3d(c, 900, 320 + i*112, 110, 96, lab, press=press_curve(t, t1) if i == 2 else press_curve(t, t2) if i == 3 else 0, size=44, r=26)
    pointer(c, *path_pos(t, [(0, (700, 1400)), (t1 - .3, (955, 592)), (t2 - .3, (955, 704))]), t, taps=(t1, t2), a=1 - appear(t, t2 + .6))
    callout(c, 60, 1200, "⤢ Muat semua" if t < t2 else "⛶ Skrin penuh", appear(t, t1))

def art_title_globe(c, t, a): globe(c, 540, 1500, 520, 20 + t*8, 25, 0.5*a)

# ================= video 4: sungai bangsa =================
LX, LY, LW, LR = 230, 470, 780, 72
def s_intro(c, t, D):
    lanes(c, LX, LY, LW, LR, appear(t, 0), prog=eio(win(t, .2, D*0.7)), flow=t)

def s_lane(c, t, D):
    lanes(c, LX, LY, LW, LR, 1, prog=1, flow=t, hi=3 if t > 1 else None, dim={3} if t > 1 else None)
    k = appear(t, D*0.4)
    y = LY + 10*LR + 70
    line(c, [(LX, y), (LX + LW*eo(win(t, D*0.4, D*0.8)), y)], LIME, 6, k)
    if k > 0:
        x = LX + LW*eo(win(t, D*0.4, D*0.8))
        c.move_to(x + 6, y - 16); c.line_to(x + 30, y); c.line_to(x + 6, y + 16); c.close_path(); fill(c, LIME, k); c.fill()
    text(c, "masa", LX, y + 26, 30, 700, LIME, alpha=k)
    callout(c, 60, 300, "1 jalur = 1 bangsa", appear(t, .9))

def s_morph(c, t, D):
    rows = [("Bertukar nama atau bahasa", GREEN), ("Bercabang", PURPLE), ("Diserap ke bangsa lain", AMBER), ("Berterusan hingga hari ini", BLUE)]
    for i, (lab, col) in enumerate(rows):
        t0 = 0.2 + i*D*0.22
        k = appear(t, t0); p = eio(win(t, t0 + .2, t0 + 1.6))
        y = 330 + i*235
        text(c, lab, 60, y, 36, 750, TXT, alpha=k)
        ly = y + 120; x0, x1 = 80, 1000
        hh = 34
        if k <= 0: continue
        if i == 0:
            xm = lerp(x0, x1, .5)
            xe = lerp(x0, x1, p)
            rrect(c, x0, ly - hh/2, max(hh, min(xe, xm) - x0), hh, hh/2); fill(c, col, k); c.fill()
            if xe > xm:
                rrect(c, xm + 6, ly - hh/2, xe - xm - 6, hh, hh/2); fill(c, "#7FC08B", k); c.fill()
                text(c, "nama baharu", xm + 20, ly - 70, 26, 650, MUTED, alpha=appear(t, t0 + 1.0))
            text(c, "nama awal", x0 + 10, ly - 70, 26, 650, MUTED, alpha=k)
        elif i == 1:
            xb = lerp(x0, x1, .4); xe = lerp(x0, x1, p)
            rrect(c, x0, ly - hh/2, max(hh, min(xe, xb) - x0), hh, hh/2); fill(c, col, k); c.fill()
            if xe > xb:
                for dy in (-44, 44):
                    pts = [(xb - 20, ly), (xb + 80, ly + dy), (xe, ly + dy)]
                    line(c, pts, col, hh, k, cap=cairo.LINE_CAP_ROUND)
        elif i == 2:
            xe = lerp(x0, x1, p); xm = lerp(x0, x1, .65)
            rrect(c, x0, ly + 30 - hh/2, x1 - x0, hh, hh/2); fill(c, GREEN, k*0.9); c.fill()
            pts = [(x0, ly - 40), (xm - 120, ly - 40), (xm, ly + 30)]
            line(c, pts, col, hh, k, prog=p)
        else:
            xe = lerp(x0, x1 - 30, p)
            rrect(c, x0, ly - hh/2, xe - x0 + hh, hh, hh/2); fill(c, col, k); c.fill()
            if p > .95:
                c.move_to(x1 - 20, ly - 24); c.line_to(x1 + 16, ly); c.line_to(x1 - 20, ly + 24); c.close_path(); fill(c, col, k); c.fill()
                text(c, "Hari ini", x1, ly + 34, 26, 700, MUTED, "r", k)

def s_color(c, t, D):
    lanes(c, LX, LY, LW, LR, 1, prog=1, flow=t)
    k = appear(t, .5)
    panel(c, 60, 300, 960, 120, 30, SURF, LINE, k)
    text(c, "Warna = keluarga bahasa", 100, 336, 36, 750, TXT, alpha=k)
    for i, col in enumerate([GREEN, PURPLE, AMBER, BLUE, PINK, ORANGE]):
        circle(c, 640 + i*60, 360, 18, col, appear(t, .7 + i*.12))

def s_region(c, t, D):
    t1, t2 = D*0.15, D*0.5
    sel = t > t2 + .1
    dim = {1, 4, 7} if sel else None
    lanes(c, LX, LY + 60, LW, LR, 1, prog=1, flow=t, dim=dim)
    button3d(c, 40, 300, 520, 92, "Wilayah dipilih ▾" if sel else "Semua wilayah ▾", press=press_curve(t, t1), active=sel, size=30)
    mk = appear(t, t1 + .2, .3)*(1 - appear(t, t2 + .2, .25))
    if mk > 0:
        panel(c, 40, 410, 520, 460, 26, SURF, LINE, mk)
        rrect(c, 60, 430, 480, 68, 16); fill(c, HERO, mk); c.fill(); text(c, "Semua wilayah", 90, 446, 28, 700, TXT, alpha=mk)
        for j in range(5):
            on = j == 1 and t > t2 - .1
            rrect(c, 60, 510 + j*70, 480, 60, 14); fill(c, LIME if on else SURF, mk); c.fill()
            skeleton(c, 90, 532 + j*70, 200 + (j*61) % 140, 16, mk, col=ONLIME if on else SURF2)
    pointer(c, *path_pos(t, [(0, (900, 1400)), (t1 - .3, (300, 346)), (t2 - .3, (300, 600))]), t, taps=(t1, t2), a=1 - appear(t, t2 + .6))
    callout(c, 600, 310, "Fokus satu wilayah", appear(t, t2 + .3))

def s_search(c, t, D):
    lanes(c, LX, 700, LW, 54, 0.5, prog=1, flow=t)
    typed = "Melayu"[:int(clamp(win(t, .8, 2.2))*6.99)]
    search_bar(c, 40, 300, 1000, 100, "Cari bangsa, nama lain atau bahasa…", typed, t, appear(t, 0), focus=t > .6)
    dk = appear(t, 2.3, .3)
    if dk > 0:
        panel(c, 40, 420, 1000, 130, 26, SURF, LINE, dk)
        text(c, "Melayu", 90, 444, 38, 750, TXT, alpha=dk)
        skeleton(c, 90, 506, 420, 14, dk)
    for i, lab in enumerate(["nama bangsa", "nama lama", "bahasa"]):
        chip(c, 60 + i*320, 1180, lab, HERO, TXT2, 28, appear(t, 1.0 + i*.3)*(dk > 0 or 1), border=LINE, dot=LIME)
    pointer(c, *path_pos(t, [(0, (900, 1400)), (.5, (500, 350))]), t, taps=(.55,), a=1 - appear(t, 1.4))

def sg_card(c, x, y, a=1.0, t=0, sec=1.0, hi=None):
    if a <= 0: return
    panel(c, x, y, 1000, 900, 36, SURF, LINE, a)
    c.save(); c.push_group()
    text(c, "Bangsa", x + 50, y + 40, 26, 700, LIME)
    text(c, "Melayu", x + 50, y + 80, 64, 800, TXT)
    rows = ["Fasa nama dan bahasa", "Bermula", "Pengakhiran / Hari ini", "Hubungan dengan bangsa lain", "Kad dalam Pokok Induk", "Sumber"]
    for i, r in enumerate(rows):
        k = clamp(sec*len(rows) - i)
        if k <= 0: continue
        ry = y + 190 + i*112
        c.save(); c.push_group()
        line(c, [(x + 50, ry - 18), (x + 950, ry - 18)], LINE, 1.5)
        text(c, r, x + 50, ry, 32, 750, LIME if hi == i else TXT2)
        if i == 0:
            for j, col in enumerate([GREEN, "#7FC08B", "#5FA06C"]):
                rrect(c, x + 50 + j*200, ry + 52, 190, 26, 13); fill(c, col); c.fill()
        elif i == 3:
            for j in range(3): chip(c, x + 50 + j*230, ry + 46, "Bangsa " + "ABC"[j], HERO, TXT, 24, border=LINE)
        elif i == 4:
            button3d(c, x + 50, ry + 44, 300, 62, "Buka kad →", size=26, depth=7)
        else:
            skeleton(c, x + 50, ry + 58, 380 + (i*77) % 200, 14)
        c.pop_group_to_source(); c.paint_with_alpha(k); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def s_tap(c, t, D):
    lanes(c, LX, LY, LW, LR, 1, prog=1, flow=t, hi=3 if t > .9 else None)
    yy = lane_y(3, LY, LR)
    pointer(c, *path_pos(t, [(0, (900, 1400)), (.7, (LX + LW*0.45, yy))]), t, taps=(.8,), a=1 - appear(t, 1.4))
    k = appear(t, 1.2, .6)
    sg_card(c, 40, 1960 - 1630*k, k, t, sec=win(t, 1.6, D)*0.35)

def s_card(c, t, D):
    sg_card(c, 40, 330, 1, t, sec=win(t, .2, D*0.6)*0.5, hi=[0, 1, 2][int(clamp(win(t, .4, D))*2.99)])

def s_rel(c, t, D):
    sg_card(c, 40, 330, 1, t, sec=0.5 + 0.5*win(t, .1, D*0.6), hi=[3, 4, 5][int(clamp(win(t, .4, D))*2.99)])

def s_page(c, t, D):
    k = appear(t, 0)
    panel(c, 60, 300, 960, 900, 36, SURF, LINE, k)
    rrect(c, 100, 340, 880, 70, 35); fill(c, SURF2, k); c.fill()
    text(c, "jejaksamawi.my/bangsa/…", 140, 356, 30, 600, TXT2, alpha=k)
    text(c, "Melayu", 110, 460, 70, 800, TXT, alpha=k)
    for j in range(6): skeleton(c, 110, 580 + j*64, [800, 720, 760, 600, 680, 420][j], 16, k)
    tb = D*0.55
    button3d(c, 110, 1040, 380, 96, "Kongsi ↗", press=press_curve(t, tb), accent=True, a=appear(t, .5), size=34)
    pointer(c, *path_pos(t, [(0, (900, 1400)), (tb - .3, (300, 1088))]), t, taps=(tb,), a=1 - appear(t, tb + .6))
    sk = appear(t, tb + .3)
    if sk > 0:
        panel(c, 300, 1230, 720, 100, 30, HERO, LIME, sk)
        text(c, "Pautan halaman disalin", 340, 1258, 32, 700, TXT, alpha=sk)

def art_title_lanes(c, t, a): lanes(c, 230, 1180, 780, 46, 0.35*a, prog=eio(win(t, 0, 3)), flow=t, labels=False, axis=False)

# ================= video 5: evolusi bahasa =================
FX, FY, FS = 540, 1060, 1.0
def e_intro(c, t, D):
    forest(c, FX, FY, FS, 0.4 + t*0.1, appear(t, 0), grow=eio(win(t, .1, D)))

def e_neuron(c, t, D):
    yaw = 0.6 + t*0.05
    forest(c, FX, FY, FS, yaw, 1, grow=1, fam_on={0} if t > .8 else None, contacts=t < .8)
    sx, sy = forest_pos(0, 0, yaw, FX, FY, FS)
    k = appear(t, 1.2)
    callout(c, sx + 90, sy + 40, "Badan sel = bahasa induk", k, target=(sx, sy))
    callout(c, 60, 300, "1 neuron = 1 keluarga bahasa", appear(t, .9))

def e_grow(c, t, D):
    yaw = 0.5 + t*0.06
    forest(c, FX, FY, FS, yaw, 1, grow=eio(win(t, .5, D*0.9)), contacts=False)
    k = appear(t, .4)
    line(c, [(1010, 1150), (1010, 1150 - 700*eo(win(t, .5, D*0.8)))], LIME, 6, k)
    c.move_to(994, 1150 - 700*eo(win(t, .5, D*0.8)) + 4); c.line_to(1010, 1150 - 700*eo(win(t, .5, D*0.8)) - 22); c.line_to(1026, 1150 - 700*eo(win(t, .5, D*0.8)) + 4); c.close_path(); fill(c, LIME, k); c.fill()
    text(c, "masa", 990, 400, 30, 700, LIME, "r", alpha=k)
    callout(c, 60, 1210, "Lantai: peta dunia", appear(t, 1.0))

def ct_legend(c, t, y, on, presses=None, a=1.0):
    pos = []
    for i, n in enumerate(CT_NAMES):
        w = 490; x = 40 + (i % 2)*510
        if i == 2: y += 96
        button3d(c, x, y, w, 78, "", press=(presses or {}).get(i, 0), a=a, col=SURF2 if on[i] else BG)
        pr = (presses or {}).get(i, 0)*7
        line(c, [(x + 22, y + 39 + pr), (x + 58, y + 39 + pr)], CT_COLS[i], 6, a*(1 if on[i] else .3), dash=[8, 6])
        text(c, n, x + 68, y + 22 + pr, 26, 700, TXT if on[i] else MUTED, alpha=a)
        pos.append((x + w/2, y + 39))
    return pos

def e_contact(c, t, D):
    yaw = 0.55 + t*0.04
    forest(c, FX, FY, FS, yaw, 1, grow=1, ct_a=eio(win(t, .3, 1.5)))
    ct_legend(c, t, 300, (1, 1, 1, 1), a=appear(t, 1.0))
    callout(c, 60, 1200, "Sentuhan, bukan keturunan", appear(t, .8))

def e_toggle(c, t, D):
    t1, t2 = D*0.2, D*0.6
    on = [1, 1, 1, 1]
    if t > t1 + .1: on[1] = 0
    if t > t2 + .1: on[1] = 1
    forest(c, FX, FY, FS, 0.6, 1, grow=1, ct_on=on)
    pos = ct_legend(c, t, 300, on, {1: press_curve(t, t1) + press_curve(t, t2)})
    pointer(c, *path_pos(t, [(0, (900, 1500)), (t1 - .3, pos[1])]), t, taps=(t1, t2))
    callout(c, 60, 1200, "Sembunyi" if t1 < t < t2 else "Papar", appear(t, t1))

def e_rotate(c, t, D):
    td = (.3, D*0.35); tr = D*0.45; ts = D*0.8
    yaw = 0.6 + 1.2*eio(win(t, *td))
    if t > tr: yaw += (min(t, ts) - tr)*0.8
    if t > ts: yaw = lerp(yaw, 0.4, eio(win(t, ts, ts + .7)))
    forest(c, FX, FY + 60, FS, yaw, 1, grow=1)
    rot = tr < t < ts
    button3d(c, 40, 300, 330, 88, "⏸ Henti putaran" if rot else "⟳ Putar 3D", press=press_curve(t, tr), active=rot, size=28)
    button3d(c, 390, 300, 280, 88, "Set semula", press=press_curve(t, ts), size=28)
    button3d(c, 690, 300, 330, 88, "⛶ Skrin penuh", size=28)
    pts = [(0, (300, 900)), (td[0], (300, 900)), (td[1], (760, 900)), (tr - .3, (205, 344)), (ts - .3, (530, 344))]
    pointer(c, *path_pos(t, pts), t, taps=(tr, ts), drag=td[0] < t < td[1], a=1 - appear(t, ts + .6))

def lang_card(c, x, y, a=1.0, sec=1.0, crumb=False, ck=0.0):
    if a <= 0: return
    panel(c, x, y, 1000, 780, 36, SURF, LINE, a)
    c.save(); c.push_group()
    text(c, "Bahasa", x + 50, y + 40, 26, 700, LIME)
    skeleton(c, x + 50, y + 96, 420, 34, 1, col=TXT2)
    rows = ["Tempoh", "Kawasan", "Salasilah", "Sentuhan dengan bahasa lain", "Rujukan"]
    for i, r in enumerate(rows):
        k = clamp(sec*len(rows) - i)
        if k <= 0: continue
        ry = y + 190 + i*112
        c.save(); c.push_group()
        line(c, [(x + 50, ry - 18), (x + 950, ry - 18)], LINE, 1.5)
        text(c, r, x + 50, ry, 32, 750, TXT2)
        if i == 3:
            for j in range(3):
                line(c, [(x + 50 + j*240, ry + 66), (x + 100 + j*240, ry + 66)], CT_COLS[j], 6, dash=[8, 6]); skeleton(c, x + 112 + j*240, ry + 58, 110, 14)
        else: skeleton(c, x + 50, ry + 56, 360 + (i*83) % 220, 14)
        c.pop_group_to_source(); c.paint_with_alpha(k); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def e_card(c, t, D):
    yaw = 0.6
    sel = (2, 9)
    sx, sy = forest_pos(*sel, yaw, FX, 1000, 0.8)
    k = appear(t, 1.1, .6)
    forest(c, FX, 1000, 0.8, yaw, 1 - 0.6*k, grow=1, sel=sel, sel_a=appear(t, .8))
    pointer(c, *path_pos(t, [(0, (900, 1500)), (.6, (sx, sy))]), t, taps=(.75,), a=1 - appear(t, 1.2))
    lang_card(c, 40, 1960 - 1560*k, k, sec=win(t, 1.4, D*0.9))

def crumb(c, y, items, a=1.0, sel=None, t=0):
    x = 40
    for i, it in enumerate(items):
        w = chip(c, x, y, it, LIME if i == len(items) - 1 else SURF2, ONLIME if i == len(items) - 1 else TXT, 28, a*appear(t, .3 + i*.35), wght=700)
        x += w
        if i < len(items) - 1:
            text(c, "›", x + 14, y + 6, 36, 700, MUTED, alpha=a*appear(t, .45 + i*.35)); x += 50

def e_crumb(c, t, D):
    forest(c, FX, 1100, 0.95, 0.6, 0.5, grow=1, sel=(2, 9), sel_a=1)
    panel(c, 30, 290, 1020, 120, 30, HERO, LINE, appear(t, 0))
    crumb(c, 322, ["Keluarga", "Cabang", "Kumpulan", "Bahasa"], 1, t=t)
    callout(c, 60, 450, "Laluan dahan", appear(t, 1.6))

def e_family(c, t, D):
    t1, t2 = D*0.12, D*0.55
    solo = t > t2 + .1
    forest(c, FX, 1150, 0.85, 0.6, 1, grow=1, fam_on={2} if solo else None, contacts=not solo)
    button3d(c, 40, 300, 340, 88, "Keluarga ▾", press=press_curve(t, t1), size=30)
    mk = appear(t, t1 + .2, .3)*(1 - appear(t, t2 + .5, .3))
    if mk > 0:
        panel(c, 40, 410, 1000, 520, 26, SURF, LINE, mk)
        text(c, "Keluarga bahasa yang dipaparkan", 80, 440, 28, 700, TXT2, alpha=mk)
        chip(c, 840, 430, "Semua", SURF2, TXT, 26, mk)
        for j in range(5):
            y = 510 + j*82
            checkbox(c, 80, y + 10, not (solo and j != 2), "", mk)
            circle(c, 150, y + 30, 10, FAM_COLS[j], mk); skeleton(c, 176, y + 22, 240 + (j*53) % 120, 16, mk)
            button3d(c, 760, y, 240, 62, "Ini sahaja", press=press_curve(t, t2) if j == 2 else 0, size=24, depth=7, a=mk)
    pointer(c, *path_pos(t, [(0, (900, 1500)), (t1 - .3, (210, 344)), (t2 - .3, (880, 705))]), t, taps=(t1, t2), a=1 - appear(t, t2 + .8))

def e_layers(c, t, D):
    t1, t2, t3 = D*0.12, D*0.4, D*0.7
    mapon = not (t1 + .1 < t < t1 + 1.4)
    trad = t > t2 + .1
    forest(c, FX, 1120, 0.9, 0.6, 1, grow=1, floor=mapon)
    if trad:
        k = appear(t, t2 + .1)
        for i, (x, y) in enumerate([(300, 760), (720, 700)]):
            circle(c, x, y, 16, "#F2DFB4", k); line(c, [(x, y), (x + 40, y + 200)], "#F2DFB4", 3, k, dash=[4, 8])
    button3d(c, 40, 300, 300, 88, "Peta dunia", press=press_curve(t, t1) + press_curve(t, t1 + 1.3), active=mapon, size=28)
    button3d(c, 360, 300, 330, 88, "Lapisan tradisi", press=press_curve(t, t2), active=trad, size=28)
    lab = ["Label: automatik", "Label: semua", "Label: tiada"][0 if t < t3 + .1 else 1]
    button3d(c, 40, 410, 400, 88, lab + " ▾", press=press_curve(t, t3), size=28)
    pointer(c, *path_pos(t, [(0, (900, 1500)), (t1 - .3, (190, 344)), (t2 - .3, (525, 344)), (t3 - .3, (240, 454))]), t, taps=(t1, t1 + 1.3, t2, t3))
    if t > t3 + .1:
        for fi in range(5):
            x, y = forest_pos(fi, 3, 0.6, FX, 1120, 0.9)
            skeleton(c, x - 50, y - 40, 100, 14, appear(t, t3 + .2), col=TXT2)

def e_time(c, t, D):
    tp = D*0.3
    g = 0.15 if t < tp else 0.15 + 0.85*eio(win(t, tp, D*0.8))
    forest(c, FX, 1060, 0.95, 0.6 + t*0.03, 1, grow=g)
    panel(c, 40, 1200, 1000, 120, 30, SURF, LINE, 1)
    button3d(c, 70, 1218, 200, 80, "▶ Main", press=press_curve(t, tp), accent=True, size=28)
    yr = int(lerp(-12500, 2026, g))
    slider(c, 320, 1260, 660, g, 1, label=(f"{-yr} SM" if yr < 0 else f"{yr} M"))
    pointer(c, *path_pos(t, [(0, (900, 1500)), (tp - .3, (170, 1258))]), t, taps=(tp,), a=1 - appear(t, tp + .6))
    callout(c, 60, 300, "Pudar = pupus", appear(t, D*0.75))

def art_title_forest(c, t, a): forest(c, 540, 1500, 0.7, 0.4 + t*0.1, 0.4*a, grow=eio(win(t, 0, 3)), floor=False)
