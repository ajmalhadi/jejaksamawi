"""Scenes for video 06 (Jejak Samawi bukan kisah nabi sahaja). f(c, t, D)."""
from kit import *
from worlds import *
from scenes import heading, appear

CATS = [("Keluarga & sahabat", GREEN), ("Khalifah & sultan", BLUE), ("Raja & permaisuri", PINK),
        ("Pemerintah tamadun purba", ORANGE), ("Bangsa dunia", PURPLE), ("Bahasa dunia", AMBER)]
SPINE = ["Adam", "Nuh", "Ibrahim", "Musa", "Isa", "Muhammad"]

def spine(c, x, y0, y1, prog, a=1.0, size=30, w=None, glow_k=0.0):
    """Vertical backbone of prophets, drawn top->bottom with generation dots between nodes."""
    if a <= 0: return []
    n = len(SPINE); pts = [(x, lerp(y0, y1, i/(n - 1))) for i in range(n)]
    c.save(); c.push_group()
    line(c, [pts[0], pts[-1]], LIME, 5, 0.9, prog=prog)
    for i in range(n - 1):
        for k in (1, 2, 3):
            yy = lerp(pts[i][1], pts[i + 1][1], k/4)
            if prog >= (yy - y0)/(y1 - y0): circle(c, x, yy, 4, BG); circle(c, x, yy, 2.5, LIME, 0.8)
    if glow_k > 0:
        gy = lerp(y0, y1, glow_k % 1.0); glow(c, x, gy, 120, LIME, 0.35)
    for i, (px, py) in enumerate(pts):
        k = clamp((prog - i/(n - 1)) * (n - 1) * 1.6 + 1) if i else clamp(prog*8)
        node(c, px, py, SPINE[i], "nabi", k, size=size, w=w)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    return pts

def burst_pos(i, cx, cy, r):
    ang = -math.pi/2 + (i - 2.5) * 0.62 + (math.pi if i >= 3 else 0) * 0
    angs = [-150, -110, -70, -30, 30, 150]
    an = math.radians(angs[i]); return cx + r*math.cos(an), cy + r*math.sin(an)*0.95

# ---------------- 1. hook ----------------
def n_hook(c, t, D):
    heading(c, appear(t, 0), "Jejak Samawi", "Bukan kisah", "nabi sahaja")
    cx, cy = 540, 960
    tp = 0.75
    burst = eo(win(t, tp + 0.1, tp + 1.0))
    # branches burst out
    labs = ["Keluarga", "Khalifah", "Raja", "Tamadun", "Bangsa", "Bahasa"]
    for i, lab in enumerate(labs):
        k = eo(win(t, tp + 0.1 + i*0.08, tp + 0.8 + i*0.08))
        if k <= 0: continue
        r = 330*k; px, py = burst_pos(i, cx, cy, r)
        col = CATS[i][1]
        line(c, [(cx, cy), (px, py)], col, 3, 0.8*k, dash=[2, 9] if False else None)
        w = text_w(lab, 32, 700) + 64
        button3d(c, px - w/2, py - 36, w, 72, lab, a=k, size=32, col=SURF2)
        circle(c, px - w/2 + 4, py, 0, col)
    # central button
    w = 470
    pointer(c, *path_pos(t, [(0.15, (860, 1300)), (tp - 0.05, (cx, cy + 10))]), t, taps=(tp,), a=appear(t, .15)*(1 - appear(t, tp + .8)))
    button3d(c, cx - w/2, cy - 60, w, 120, "Kisah nabi", press=press_curve(t, tp, .35), accent=True, a=appear(t, .05), size=46, depth=14)
    # 'sahaja' struck through
    sa = appear(t, 1.6)
    if sa > 0:
        tw = text_w("sahaja?", 44, 700)
        text(c, "sahaja?", cx, cy + 300, 44, 700, MUTED, "c", sa)
        line(c, [(cx - tw/2 - 10, cy + 330), (cx + tw/2 + 10, cy + 330)], ORANGE, 6, sa, prog=win(t, 2.0, 2.5))

# ---------------- 2. backbone ----------------
def n_spine(c, t, D):
    heading(c, appear(t, 0), "Tulang belakang", "Salasilah", "para nabi")
    prog = eio(win(t, 0.2, D*0.55))
    tq = D*0.55
    spine(c, 250, 580, 1180, prog, appear(t, 0.1), size=30, w=230, glow_k=(max(0, t - tq)/1.6) if t > tq else 0)
    # sources
    ka = appear(t, 1.2)
    chip(c, 520, 560, "Rujukan utama", HERO, TXT, 28, ka, border=LIME, dot=LIME, wght=700)
    pointer(c, *path_pos(t, [(tq - 1.0, (960, 1320)), (tq - 0.1, (760, 745))]), t, taps=(tq, tq + 1.0),
            a=appear(t, tq - 1.0)*(1 - appear(t, tq + 1.7)))
    button3d(c, 520, 680, 480, 120, "Al-Quran", press=press_curve(t, tq, .35), accent=True, a=appear(t, 1.5), size=44, depth=14)
    button3d(c, 520, 840, 480, 120, "Hadis", press=press_curve(t, tq + 1.0, .35), col=GREEN, tcol=ONLIME, a=appear(t, 1.8), size=44, depth=14)
    # link lines from sources to spine
    for j, yy in enumerate((740, 900)):
        k = eo(win(t, tq + 0.15 + j*1.0, tq + 0.8 + j*1.0))
        curve(c, (520, yy), (365, lerp(580, 1180, (j + 2)/5)), [LIME, GREEN][j], 3, 0.9, dash=None, prog=k, vertical=False)
    text(c, "sebagai rujukan utama", 760, 1010, 30, 600, TXT2, "c", appear(t, 2.2))

# ---------------- 3. branching ----------------
def n_branch(c, t, D):
    heading(c, appear(t, 0), "Bercabang", "Sejarah manusia", "secara keseluruhan")
    x = 540
    spine(c, x, 600, 1240, 1.0, appear(t, 0), size=24, w=180)
    pts = [(x, lerp(600, 1240, i/5)) for i in range(6)]
    for i, (lab, col) in enumerate(CATS):
        side = -1 if i % 2 == 0 else 1
        base = pts[min(5, i)]
        k = eio(win(t, 0.4 + i*0.35, 1.4 + i*0.35))
        if k <= 0: continue
        tip = (x + side*360, base[1] + 40)
        curve(c, (x + side*95, base[1]), tip, col, 4, 0.95, prog=k, vertical=False)
        # small twigs
        for j in range(3):
            bx = tip[0] + side*(-50 - j*75)
            tw = (bx + side*34, tip[1] - 46 - (j % 2)*14)
            kk = eo(win(t, 1.0 + i*0.35 + j*0.12, 1.5 + i*0.35 + j*0.12))
            if kk > 0:
                line(c, [(bx, tip[1]), (lerp(bx, tw[0], kk), lerp(tip[1], tw[1], kk))], col, 2.5, 0.7*kk)
                circle(c, tw[0], tw[1], 7*kk, col)
        circle(c, tip[0], tip[1], 14*eo(win(t, 1.1 + i*0.35, 1.4 + i*0.35)), col)
        glow(c, tip[0], tip[1], 60, col, 0.25*k)

# ---------------- 4. categories ----------------
def n_cats(c, t, D):
    heading(c, appear(t, 0), "Cabang-cabangnya", "Seluruh sejarah", "manusia")
    taps = [0.55 + i*(D - 1.6)/6 for i in range(6)]
    cur = max([i for i, tp in enumerate(taps) if t >= tp + 0.15], default=-1)
    for i, (lab, col) in enumerate(CATS):
        x = 60 + (i % 2)*490; y = 560 + (i // 2)*250
        k = appear(t, .1 + i*.12)
        pr = press_curve(t, taps[i], .4)
        on = (i <= cur)
        c.save(); c.translate(0, 30*(1 - k))
        button3d(c, x, y, 470, 220, "", press=pr, a=k, r=36, depth=16, active=(i == cur))
        lit = (i == cur)
        yo = pr*16
        circle(c, x + 56, y + 58 + yo, 16, ONLIME if lit else col, k)
        if on and not lit:
            c.set_line_width(4); fill(c, BG, k); c.move_to(x + 48, y + 59 + yo); c.line_to(x + 54, y + 65 + yo); c.line_to(x + 65, y + 51 + yo); c.stroke()
        ls = wrap(lab, 40, 400, 800)
        for j, l in enumerate(ls):
            text(c, l, x + 40, y + 100 + yo + j*50 - (25 if len(ls) > 1 else 0) + 20, 40, 800, ONLIME if lit else TXT, alpha=k)
        c.restore()
    # pointer hops tile to tile
    keys = [(0.1, (900, 1420))]
    for i, tp in enumerate(taps):
        keys.append((tp - 0.05, (60 + (i % 2)*490 + 330, 560 + (i // 2)*250 + 150)))
    pointer(c, *path_pos(t, keys), t, taps=tuple(taps), a=appear(t, .2)*(1 - appear(t, taps[-1] + .8)))

# ---------------- 5. legends ----------------
def n_legend(c, t, D):
    heading(c, appear(t, 0), "Turut dimasukkan", "Legenda, hikayat", "dan mitos")
    k0 = appear(t, .1)
    panel(c, 60, 560, 960, 760, 40, HERO, LINE, k0)
    # small sky of the tree in background
    node(c, 540, 690, "Pokok Induk", "nabi", k0, size=34, h=80)
    line(c, [(540, 730), (540, 820)], LIME, 4, k0)
    tips = [(220, 990, "Legenda"), (540, 1050, "Hikayat"), (860, 990, "Mitos")]
    for i, (x, y, lab) in enumerate(tips):
        k = eo(win(t, 0.4 + i*0.35, 1.1 + i*0.35))
        curve(c, (540, 820), (x, y - 40), AMBER, 4, 0.95, dash=[2, 9], prog=k)
        node(c, x, y, lab, "legenda", k, size=34, h=78, hi=0.6*k)
        for j in range(4):
            an = t*1.4 + j*1.57 + i
            circle(c, x + 120*math.cos(an)*0.9, y + 50*math.sin(an), 3.5, AMBER, 0.6*k)
    kb = appear(t, 1.8)
    w = text_w("Sebagai rujukan", 32, 700) + 64
    button3d(c, 540 - w/2, 1170, w, 76, "Sebagai rujukan", a=kb, size=32, press=press_curve(t, 2.3, .35), col=SURF2)
    pointer(c, *path_pos(t, [(1.6, (900, 1420)), (2.25, (560, 1210))]), t, taps=(2.3,), a=appear(t, 1.6)*(1 - appear(t, 3.2)))

# ---------------- 6. origin stories ----------------
def n_origin(c, t, D):
    heading(c, appear(t, 0), "Asal-usul", "Setiap bangsa", "dengan kisahnya")
    x, y, w, rh, n = 330, 600, 660, 72, 8
    k0 = appear(t, .05)
    lanes(c, x, y, w, rh, k0, prog=eio(win(t, 0, 1.6)), n=n, flow=t, labels=True, axis=False)
    for i in range(n):
        a0 = LANES[i][0]; x0 = x + w*a0; ly = lane_y(i, y, rh)
        k = eo(win(t, 0.9 + i*0.22, 1.4 + i*0.22))
        if k <= 0: continue
        bx = x0 - 6
        # speech bubble with dotted amber outline = origin story
        c.save(); c.translate(bx, ly); c.scale(k, k)
        rrect(c, -34, -24, 68, 44, 16); fill(c, HERO); c.fill_preserve()
        c.set_dash([2, 6]); c.set_line_width(3); fill(c, AMBER); c.stroke(); c.set_dash([])
        c.move_to(-6, 20); c.line_to(2, 32); c.line_to(8, 20); fill(c, AMBER); c.fill()
        for j in (-12, 0, 12): circle(c, j, -2, 3.5, AMBER)
        c.restore()
    callout(c, 120, 1240, "Kisah asal-usul setiap bangsa", appear(t, 2.6), size=30,
            target=(x + w*LANES[3][0] - 6, lane_y(3, y, rh) + 26))

# ---------------- 7. clearly marked ----------------
def n_mark(c, t, D):
    heading(c, appear(t, 0), "Ditanda dengan jelas", "Mudah dibezakan", "daripada nas")
    t_hide, t_show = D*0.40, D*0.72
    hidden = eio(win(t, t_hide + .1, t_hide + .5)) * (1 - eio(win(t, t_show + .1, t_show + .5)))
    # left column: scripture & history
    for col_i, (x, title, rows) in enumerate([
            (60, "Nas & rekod sejarah", [("Nabi", "nabi", LIME, None), ("Sahabat", "hadis", GREEN, None), ("Khalifah", "hadis", GREEN, None)]),
            (550, "Legenda & hikayat", [("Wira legenda", "legenda", AMBER, [2, 8]), ("Raja hikayat", "legenda", AMBER, [2, 8]), ("Tokoh mitos", "legenda", AMBER, [2, 8])])]):
        k = appear(t, .15 + col_i*.3)
        ca = k * (1 - 0.8*hidden if col_i == 1 else 1)
        panel(c, x, 560, 470, 600, 34, SURF, LINE, ca)
        text(c, title, x + 36, 600, 32, 800, LIME if col_i == 0 else AMBER, alpha=ca)
        for j, (lab, kind, col, dash) in enumerate(rows):
            yy = 720 + j*140
            kk = appear(t, .4 + col_i*.3 + j*.15) * ca
            line(c, [(x + 40, yy + 60), (x + 430, yy + 60)], col, 4, kk*0.8, dash=dash)
            node(c, x + 235, yy, lab, kind, kk, size=32, h=72, w=340)
    # toggle
    lab = "Tunjuk legenda" if (t_hide + .15 < t < t_show + .15) else "Sembunyi legenda"
    w = 520
    button3d(c, 540 - w/2, 1210, w, 90, lab, a=appear(t, .9), size=36, press=max(press_curve(t, t_hide, .35), press_curve(t, t_show, .35)),
             active=(t_hide + .15 < t < t_show + .15))
    pointer(c, *path_pos(t, [(t_hide - .9, (920, 1450)), (t_hide - .05, (600, 1255)), (t_show - .05, (620, 1258))]), t,
            taps=(t_hide, t_show), a=appear(t, t_hide - .9)*(1 - appear(t, t_show + .9)))

# ---------------- 8. 5,000+ with references ----------------
def n_count(c, t, D):
    heading(c, appear(t, 0), "Bersumber", "Setiap tokoh", "ada rujukan")
    u = eio(win(t, 0.1, 1.5))
    v = int(round(5000*u / 50.0))*50
    num = f"{v:,}" + ("+" if u >= 1 else "")
    glow(c, 540, 690, 330, LIME, 0.12*appear(t, .1))
    text(c, "Lebih", 540, 560, 36, 700, TXT2, "c", appear(t, .1))
    text(c, num, 540, 600, 170, 800, LIME, "c", appear(t, .1))
    text(c, "tokoh", 540, 830, 44, 700, TXT, "c", appear(t, .3))
    # mosaic of mini cards, each with a reference tick
    cols, rows_ = 8, 4
    for r in range(rows_):
        for q in range(cols):
            i = r*cols + q
            k = eo(win(t, 0.5 + (q + r)*0.07, 0.9 + (q + r)*0.07))
            if k <= 0: continue
            x = 80 + q*118; y = 940 + r*96
            rrect(c, x, y + 20*(1 - k), 104, 80, 16); fill(c, SURF, k); c.fill_preserve(); c.set_line_width(2)
            fill(c, [LIME, GREEN, PURPLE, AMBER][(i*7) % 4], 0.7*k); c.stroke()
            skeleton(c, x + 14, y + 22 + 20*(1 - k), 56, 10, k)
            tk = eo(win(t, 1.4 + (q + r)*0.05, 1.7 + (q + r)*0.05))
            if tk > 0:
                circle(c, x + 82, y + 56, 13*tk, LIME)
                c.set_line_width(3.5); fill(c, ONLIME, tk); c.move_to(x + 76, y + 56); c.line_to(x + 81, y + 61); c.line_to(x + 89, y + 51); c.stroke()
