import base64, math, os, sys
from PIL import ImageFont
import cairosvg

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get("JS_ASSETS", os.path.join(HERE, "..", "..", "assets"))
FONT = os.path.join(ASSETS, "fonts", "PlusJakartaSans-Variable.ttf")
LOGO = os.path.join(ASSETS, "logo", "icon-512.png")
BASE = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()

W, H = 1080, 1350
M = 96
BG, HERO, SURF, SURF2, LINE = "#141A22", "#1C2430", "#1E2633", "#273142", "#2E3949"
TXT, TXT2, MUTED = "#F1F3EE", "#C9D1DC", "#9BA7B6"
LIME, ONLIME = "#DCEB94", "#17200C"
GREEN, VIOLET, AMBER = "#A5DDAF", "#C9B8F5", "#F1BC62"
FAM = "Plus Jakarta Sans"
TOTAL = 5

_fonts = {}
def font(size, weight):
    key = (size, weight)
    if key not in _fonts:
        f = ImageFont.truetype(FONT, size)
        f.set_variation_by_name("Bold" if weight == "bold" else "Regular")
        _fonts[key] = f
    return _fonts[key]

def tw(text, size, weight="normal"):
    return font(size, weight).getlength(text)

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def wrap(text, size, weight, maxw):
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, size, weight) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, size, fill, weight="normal", anchor="start", opacity=1):
    return (f'<text x="{x}" y="{y}" font-family="{FAM}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" opacity="{opacity}">{esc(s)}</text>')

def para(x, y, s, size, fill, maxw, lh=1.45, weight="normal"):
    out = []
    for i, ln in enumerate(wrap(s, size, weight, maxw)):
        out.append(text(x, y + i * size * lh, ln, size, fill, weight))
    n = len(wrap(s, size, weight, maxw))
    return "".join(out), y + (n - 1) * size * lh

def rich(x, y, parts, size):
    """parts: list of (string, color, weight)"""
    spans = "".join(f'<tspan fill="{c}" font-weight="{w}">{esc(s)}</tspan>' for s, c, w in parts)
    return f'<text x="{x}" y="{y}" font-family="{FAM}" font-size="{size}" xml:space="preserve">{spans}</text>'

def pill(x, y, label, size=30, outline=LIME, fill="none", tcolor=LIME, weight="bold", padx=26, h=None, anchor="start"):
    h = h or int(size * 1.9)
    w = tw(label, size, weight) + padx * 2
    if anchor == "end":
        x = x - w
    r = h / 2
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{outline}" stroke-width="2.5"/>'
    s += text(x + w / 2, y + h / 2 + size * 0.35, label, size, tcolor, weight, "middle")
    return s, w, h

def headline(y, l1, l2, maxw=W - 2 * M, size=136, lh=1.06):
    size = min(size, int(size * maxw / max(tw(l1, size, "bold"), tw(l2, size, "bold"))))
    s = text(M, y, l1, size, TXT, "bold") + text(M, y + size * lh, l2, size, LIME, "bold")
    return s, y + size * lh, size

def grid():
    step = 90
    lines = [f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(step // 2, W, step)]
    lines += [f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(step // 2, H, step)]
    return f'<g stroke="{HERO}" stroke-width="1.5">{"".join(lines)}</g>'

def globe(cx, cy, r, op=0.55):
    g = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BG}" stroke="{MUTED}" stroke-width="2"/>']
    for k in (0.25, 0.5, 0.75, 0.93):
        rx = r * math.cos(k * math.pi / 2)
        g.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.1f}" ry="{r}" fill="none" stroke="{LINE}" stroke-width="1.6"/>')
    g.append(f'<line x1="{cx}" y1="{cy - r}" x2="{cx}" y2="{cy + r}" stroke="{LINE}" stroke-width="1.6"/>')
    for lat in (-60, -30, 0, 30, 60):
        a = math.radians(lat)
        yy = cy + r * math.sin(a)
        hw = r * math.cos(a)
        g.append(f'<ellipse cx="{cx}" cy="{yy:.1f}" rx="{hw:.1f}" ry="{hw * 0.12:.1f}" fill="none" stroke="{LINE}" stroke-width="1.6"/>')
    return f'<g opacity="{op}">{"".join(g)}</g>'

def network(pts, lime_idx=(), op=0.9):
    s = f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{MUTED}" stroke-width="1.6" opacity="0.45"/>'
    for i, (x, y) in enumerate(pts):
        if i in lime_idx:
            s += f'<circle cx="{x}" cy="{y}" r="18" fill="{LIME}" opacity="0.15"/>'
            s += f'<circle cx="{x}" cy="{y}" r="8" fill="{LIME}"/>'
        else:
            s += f'<circle cx="{x}" cy="{y}" r="5.5" fill="{TXT2}" opacity="0.8"/>'
    return f'<g opacity="{op}">{s}</g>'

with open(LOGO, "rb") as fh:
    LOGO_B64 = base64.b64encode(fh.read()).decode()

def chrome(n):
    s = f'<image x="{M}" y="{M - 6}" width="92" height="92" href="data:image/png;base64,{LOGO_B64}"/>'
    p, _, _ = pill(W - M, M + 14, f"{n}/{TOTAL}", 26, outline=LINE, tcolor=TXT2, weight="bold", padx=22, anchor="end")
    return s + p

def page(n, body, deco=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="{BG}"/>{grid()}{deco}{chrome(n)}{body}</svg>')


TW = W - 2 * M

# ================= Feature carousels (Pokok Induk, Peta Induk, Sungai Bangsa, Evolusi Bahasa) =================
# Same look as carousel-perkenalan. Usage: python3 bina-carousel-ciri.py [base_dir]
# Output: <base_dir>/carousel-<slug>/<slug>-N.png

TEAL, ORANGE, BLUE = "#6FD3C1", "#F2A65A", "#9DB0FF"


def render_to(slug, n, svg):
    out = os.path.join(BASE, f"carousel-{slug}")
    os.makedirs(out, exist_ok=True)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{out}/{slug}-{n}.png", output_width=W, output_height=H)


def cover(slug, eyebrow, l1, l2, sub, deco, size=190):
    p, _, ph = pill(M, 300, eyebrow, 32)
    h, ybot, _ = headline(300 + ph + 190, l1, l2, size=size, lh=0.9)
    s, _ = para(M, ybot + 105, sub, 42, TXT2, 780)
    cta, _, _ = pill(M, H - M - 92, "Leret  →", 32, outline=LIME, fill=LIME, tcolor=ONLIME, h=92, padx=40)
    render_to(slug, 1, page(1, p + h + s + cta, deco))


def cta_slide(slug, l1, l2, deco):
    h, ybot, _ = headline(400, l1, l2, size=124)
    btn, bw, bh = pill(M, ybot + 90, "jejaksamawi.my", 44, outline=LIME, fill=LIME, tcolor=ONLIME, h=112, padx=48)
    y0 = ybot + 90 + bh + 92
    info = text(M, y0, "Pautan di bio", 36, TXT, "bold")
    info += rich(M, y0 + 58, [("Ikuti ", TXT2, "normal"), ("@jejaksamawi", TXT, "bold"), (" di Instagram & TikTok.", TXT2, "normal")], 34)
    credit = text(M, H - M + 10, "Maklumat di laman web akan dikemas kini dari semasa ke semasa.", 26, MUTED)
    render_to(slug, TOTAL, page(TOTAL, h + btn + info + credit, deco))


def panel(x, y, w, h, r=28):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{SURF}" stroke="{LINE}" stroke-width="2"/>'


def num_rows(top, rows, size=34, sub_size=28, rh=None, numcol=LIME):
    """rows: list of (title, desc). Numbered circles + text, inside one panel."""
    s, y = "", top + 60
    items = []
    for i, (t, d) in enumerate(rows):
        lines = wrap(d, sub_size, "normal", TW - 200) if d else []
        hh = size * 1.25 + len(lines) * sub_size * 1.42
        items.append((t, lines, hh))
    total = sum(it[2] for it in items) + 52 * (len(items) - 1) + 120
    s += panel(M, top, TW, total)
    for i, (t, lines, hh) in enumerate(items):
        cy = y + 6
        s += f'<circle cx="{M + 76}" cy="{cy}" r="30" fill="none" stroke="{numcol}" stroke-width="2.5"/>'
        s += text(M + 76, cy + 11, str(i + 1), 30, numcol, "bold", "middle")
        s += text(M + 140, y + 18, t, size, TXT, "bold")
        for k, ln in enumerate(lines):
            s += text(M + 140, y + 18 + size * 1.25 + k * sub_size * 1.42, ln, sub_size, TXT2)
        y += hh + 52
    return s, top + total


# ---------- illustrations ----------
def tree_deco(ox, oy, sc=1.0, op=0.85):
    """Small genealogy tree: boxes joined by elbow lines. One lime (Nabi) box."""
    bw, bh = 120 * sc, 52 * sc
    lv = [[(0, 0)], [(-260, 170), (260, 170)], [(-390, 340), (-130, 340), (130, 340), (390, 340)],
          [(-455, 510), (-325, 510), (-65, 510), (65, 510), (325, 510), (455, 510)]]
    s = []
    def c(p):
        return ox + p[0] * sc, oy + p[1] * sc
    links = [(0, 0, 1, 0), (0, 0, 1, 1), (1, 0, 2, 0), (1, 0, 2, 1), (1, 1, 2, 2), (1, 1, 2, 3),
             (2, 0, 3, 0), (2, 0, 3, 1), (2, 1, 3, 2), (2, 2, 3, 3), (2, 3, 3, 4), (2, 3, 3, 5)]
    for a, i, b, j in links:
        x1, y1 = c(lv[a][i]); x2, y2 = c(lv[b][j])
        my = (y1 + y2) / 2
        dash = ' stroke-dasharray="10 8"' if (b, j) == (3, 3) else ""
        s.append(f'<path d="M{x1},{y1 + bh / 2} V{my} H{x2} V{y2 - bh / 2}" fill="none" stroke="{MUTED}" stroke-width="2"{dash} opacity="0.7"/>')
    for li, row in enumerate(lv):
        for k, p in enumerate(row):
            x, y = c(p)
            if (li, k) == (1, 0):
                s.append(f'<rect x="{x - bw / 2}" y="{y - bh / 2}" width="{bw}" height="{bh}" rx="{10 * sc}" fill="{LIME}"/>')
            else:
                col = [GREEN, VIOLET, AMBER, MUTED][(li + k) % 4]
                dash = ' stroke-dasharray="8 6"' if col == VIOLET else (' stroke-dasharray="2 6" stroke-linecap="round"' if col == AMBER else "")
                s.append(f'<rect x="{x - bw / 2}" y="{y - bh / 2}" width="{bw}" height="{bh}" rx="{10 * sc}" fill="{SURF2}" stroke="{col}" stroke-width="2.5"{dash}/>')
    return f'<g opacity="{op}">{"".join(s)}</g>'


def river_deco(y0, op=0.8, lanes=None, sp=1.0):
    """Horizontal flowing lanes (peoples) that split, merge and end."""
    lanes = lanes or [
        (0, 1080, 0, 0, "#E8B04B", 22),
        (120, 1080, 90, 60, "#F38C75", 18),
        (0, 640, 190, 140, "#9CC8FF", 16),
        (260, 1080, 260, 300, "#FF7A7A", 16),
        (0, 1080, 380, 360, "#FFE17A", 20),
    ]
    s = []
    for x1, x2, ya, yb, col, wdt in lanes:
        a, b = y0 + ya * sp, y0 + yb * sp
        mid = (x1 + x2) / 2
        s.append(f'<path d="M{x1},{a} C{mid},{a} {mid},{b} {x2},{b}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linecap="round" opacity="0.55"/>')
    return f'<g opacity="{op}">{"".join(s)}</g>'


def neuron_deco(ox, oy, sc=1.0, op=0.75, floor=True):
    """Branching 'neuron' trees rising from a tilted floor."""
    s = []
    fl = [(ox - 420 * sc, oy), (ox + 60 * sc, oy - 150 * sc), (ox + 520 * sc, oy), (ox + 40 * sc, oy + 150 * sc)]
    if floor:
        s.append(f'<polygon points="{" ".join(f"{x},{y}" for x, y in fl)}" fill="none" stroke="{LINE}" stroke-width="2"/>')
    def branch(x, y, ln, ang, depth, col):
        if depth == 0:
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5 * sc}" fill="{col}"/>')
            return
        x2 = x + ln * math.sin(math.radians(ang)); y2 = y - ln * math.cos(math.radians(ang))
        s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{1.2 + depth * 0.9}" opacity="0.8"/>')
        branch(x2, y2, ln * 0.72, ang - 24, depth - 1, col)
        branch(x2, y2, ln * 0.72, ang + 22, depth - 1, col)
    for bx, by_, col in ((-180, 20, "#F1BC62"), (60, -60, "#9CC8FF"), (280, 10, "#A5DDAF"), (90, 80, "#F38C75")):
        branch(ox + bx * sc, oy + by_ * sc, 130 * sc, 0, 4, col)
    return f'<g opacity="{op}">{"".join(s)}</g>'


# =====================================================================
# Carousel: Jejak Samawi is not only about prophets
# Usage: python3 bina-carousel-bukan-nabi.py [base_dir]
# Output: <base_dir>/carousel-bukan-nabi-sahaja/bukan-nabi-sahaja-N.png
# =====================================================================
TOTAL = 6
S = "bukan-nabi-sahaja"
TAN = "#C8A27A"


def node(x, y, w, h, col, dash="", fill=SURF2, label=None, lsize=24, lcol=TXT):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{col}" stroke-width="3" {dash}/>'
    if label:
        s += text(x + w / 2, y + h / 2 + lsize * 0.36, label, lsize, lcol, "bold", "middle")
    return s


DOT = 'stroke-dasharray="2 9" stroke-linecap="round"'
DASH = 'stroke-dasharray="14 9"'


def wide_tree(ox, oy, op=0.6, sc=1.0):
    """Lime prophet box at the top, branching out to many coloured boxes."""
    s = []
    bw, bh = 110 * sc, 48 * sc
    rows = [[0], [-330, 0, 330], [-450, -250, -60, 120, 300, 470], [-500, -380, -240, -110, 20, 150, 290, 420, 540]]
    par = [None, [0, 0, 0], [0, 0, 1, 1, 2, 2], [0, 1, 1, 2, 3, 3, 4, 5, 5]]
    cols = [GREEN, VIOLET, AMBER, MUTED, TAN, GREEN, AMBER, VIOLET, GREEN]
    for li in range(1, 4):
        for k, x in enumerate(rows[li]):
            px = rows[li - 1][par[li][k]]
            x1, y1 = ox + px * sc, oy + (li - 1) * 150 * sc + bh / 2
            x2, y2 = ox + x * sc, oy + li * 150 * sc - bh / 2
            my = (y1 + y2) / 2
            s.append(f'<path d="M{x1},{y1} V{my} H{x2} V{y2}" fill="none" stroke="{MUTED}" stroke-width="2" opacity="0.7"/>')
    for li, row in enumerate(rows):
        for k, x in enumerate(row):
            X, Y = ox + x * sc - bw / 2, oy + li * 150 * sc - bh / 2
            if li == 0:
                s.append(node(X, Y, bw, bh, LIME, fill=LIME))
            else:
                col = cols[(k + li) % len(cols)]
                d = DOT if col == AMBER else (DASH if col in (VIOLET, TAN) else "")
                s.append(node(X, Y, bw, bh, col, d))
    return f'<g opacity="{op}">{"".join(s)}</g>'


# ---------- 1: cover ----------
deco = wide_tree(690, 925, 0.55, 0.6)
cover(S, "Salah faham biasa", "Bukan kisah", "nabi sahaja",
      "Jejak Samawi menjejak sejarah manusia secara keseluruhan.", deco, size=170)

# ---------- 2: prophets at the centre, branching to all humanity ----------
h, ybot, _ = headline(400, "Nabi di pusat,", "manusia seluruhnya")
body, yb = para(M, ybot + 110, "Salasilah para nabi ialah tulang belakang Jejak Samawi, berpandukan al-Quran dan hadis sebagai rujukan utama.", 40, TXT2, TW - 40)
body2, yb2 = para(M, yb + 90, "Dari situ, pokok ini bercabang kepada bangsa, kerajaan dan tokoh sejarah di seluruh dunia.", 40, TXT2, TW - 40)
render_to(S, 2, page(2, h + body + body2, wide_tree(560, 985, 0.4, 0.7)))

# ---------- 3: who is inside ----------
h, ybot, _ = headline(330, "Siapa lagi", "yang ada?")
intro, yb = para(M, ybot + 100, "Selain para nabi, anda juga akan bertemu:", 38, TXT2, TW)
kinds = ["Keluarga & sahabat", "Khalifah & sultan", "Raja & permaisuri", "Pemerintah tamadun purba",
         "Bangsa & kaum", "Bahasa-bahasa dunia", "Tokoh legenda & mitos"]
x, y = M, yb + 70
chips = ""
for i, k in enumerate(kinds):
    size, padx, hh = 32, 30, 76
    w = tw(k, size, "bold") + padx * 2
    if x + w > M + TW:
        x, y = M, y + hh + 24
    last = (i == len(kinds) - 1)
    col = AMBER if last else TXT2
    dash = DOT if last else ""
    chips += f'<rect x="{x}" y="{y}" width="{w}" height="{hh}" rx="{hh / 2}" fill="{SURF}" stroke="{col}" stroke-width="3" {dash}/>'
    chips += text(x + w / 2, y + hh / 2 + size * 0.35, k, size, AMBER if last else TXT, "bold", "middle")
    x += w + 20
sy = y + 76 + 80
stat = (panel(M, sy, TW, 150) + text(M + 44, sy + 98, "5,000+", 64, LIME, "bold")
        + text(M + 44 + tw("5,000+", 64, "bold") + 34, sy + 70, "tokoh merentas zaman,", 32, TXT, "bold")
        + text(M + 44 + tw("5,000+", 64, "bold") + 34, sy + 112, "setiap satu dengan rujukan.", 32, TXT2))
render_to(S, 3, page(3, h + intro + chips + stat))

# ---------- 4: legends & myths included for reference ----------
h, ybot, _ = headline(330, "Legenda & mitos", "turut dirujuk")
body, yb = para(M, ybot + 100, "Tokoh yang dikenali melalui hikayat, epik dan kisah asal-usul sesuatu bangsa turut dimasukkan, supaya anda dapat melihat bagaimana setiap bangsa menceritakan asal-usulnya.", 34, TXT2, TW - 20)
top = yb + 64
ph4 = 400
pn = panel(M, top, TW, ph4)
pn += text(M + 44, top + 64, "Cara ia dipaparkan", 26, MUTED, "bold")
# legend node with tag
pn += node(M + 44, top + 100, 200, 64, AMBER, DOT, label="Nama tokoh", lsize=24)
tg, _, _ = pill(M + 270, top + 106, "Legenda / hikayat", 24, outline=AMBER, tcolor=AMBER, padx=22, h=52)
pn += tg
pn += text(M + 44, top + 216, "Kotak bertitik jingga dengan tanda pada kadnya.", 28, TXT2)
pn += f'<line x1="{M + 44}" y1="{top + 262}" x2="{M + TW - 44}" y2="{top + 262}" stroke="{LINE}" stroke-width="1.5"/>'
pn += f'<line x1="{M + 44}" y1="{top + 318}" x2="{M + 184}" y2="{top + 318}" stroke="{AMBER}" stroke-width="4" stroke-dasharray="14 9"/>'
pn += text(M + 214, top + 310, "Leluhur menurut mitos / tradisi", 30, TXT, "bold")
pn += text(M + 214, top + 352, "Garis ini hanya muncul apabila nod ditekan.", 26, TXT2)
foot, _ = para(M, top + ph4 + 72, "Dimasukkan untuk rujukan, dan ditanda supaya mudah dibezakan daripada nas dan rekod sejarah.", 30, TXT, TW, weight="bold")
render_to(S, 4, page(4, h + body + pn + foot))

# ---------- 5: every source is marked ----------
h, ybot, _ = headline(330, "Setiap sumber,", "ditanda jelas")
body, yb = para(M, ybot + 100, "Al-Quran dan hadis kekal rujukan utama. Sumber lain dibezakan melalui warna dan garisan kotak.", 36, TXT2, TW - 20)
ptop = yb + 60
rows = [
    ("Disebut nama dalam al-Quran", LIME, ""),
    ("Hadis, sirah & rekod sejarah", GREEN, ""),
    ("Riwayat, kitab nasab & Bible", VIOLET, DASH),
    ("Legenda & hikayat", AMBER, DOT),
    ("Prasejarah & arkeologi", TAN, DASH),
]
rh = 68
ph_ = 90 + rh * (len(rows) + 1) + 20
pn = panel(M, ptop, TW, ph_)
pn += text(M + 44, ptop + 64, "Panduan warna", 26, MUTED, "bold")
for i, (lab, col, dash) in enumerate(rows):
    y = ptop + 128 + i * rh
    pn += f'<line x1="{M + 44}" y1="{y - 10}" x2="{M + 144}" y2="{y - 10}" stroke="{col}" stroke-width="5" {dash}/>'
    pn += text(M + 180, y, lab, 32, TXT)
y = ptop + 128 + len(rows) * rh
pn += f'<rect x="{M + 64}" y="{y - 32}" width="60" height="40" rx="8" fill="{LIME}"/>'
pn += text(M + 180, y, "Nabi (kotak penuh)", 32, TXT)
foot = rich(M, ptop + ph_ + 72, [("Di Peta Induk, suis ", TXT2, "normal"), ("Tunjuk legenda", TXT, "bold"), (" boleh dimatikan.", TXT2, "normal")], 30)
render_to(S, 5, page(5, h + body + pn + foot, globe(1010, 1330, 230, 0.35)))

# ---------- 6: CTA ----------
cta_slide(S, "Terokai sejarah", "manusia",
          globe(1080, 1000, 290, 0.4) + network([(0, 1180), (150, 1110), (330, 1200), (520, 1080), (700, 1160), (880, 1060)], lime_idx=(5,)))
print("done")
