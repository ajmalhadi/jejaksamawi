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
# 1) POKOK INDUK
# =====================================================================
TOTAL = 6
S = "pokok-induk"
cover(S, "Kenali ciri", "Pokok", "Induk", "Salasilah interaktif tradisi samawi, dari Adam hingga hari ini.",
      tree_deco(760, 930, 0.95, 0.6))

# 2: what is it
deco = tree_deco(620, 1150, 0.7, 0.35)
h, ybot, _ = headline(400, "Apa itu", "Pokok Induk?")
body, yb = para(M, ybot + 110, "Pokok salasilah yang menghubungkan para nabi, khalifah, raja dan tokoh sejarah dalam satu gambaran: siapa keturunan siapa.", 40, TXT2, TW - 40)
sy = yb + 90
stat = (panel(M, sy, TW, 150) + text(M + 44, sy + 98, "5,000+", 64, LIME, "bold")
        + text(M + 44 + tw("5,000+", 64, "bold") + 34, sy + 70, "tokoh, setiap satu", 32, TXT, "bold")
        + text(M + 44 + tw("5,000+", 64, "bold") + 34, sy + 112, "disertakan rujukan.", 32, TXT2))
render_to(S, 2, page(2, h + body + stat, deco))

# 3: every name has a card
h, ybot, _ = headline(330, "Setiap nama,", "ada kadnya")
intro, yb = para(M, ybot + 100, "Klik mana-mana nama untuk membuka kadnya.", 38, TXT2, TW)
ct = yb + 70
card_h = 560
cd = panel(M, ct, TW, card_h)
cd += f'<rect x="{M + 44}" y="{ct + 44}" width="210" height="56" rx="12" fill="{SURF2}" stroke="{GREEN}" stroke-width="2.5"/>'
cd += text(M + 44 + 105, ct + 81, "Nama tokoh", 24, TXT, "bold", "middle")
cd += text(M + 290, ct + 81, "Kad tokoh", 26, MUTED, "bold")
items = [("Sumber", "dari mana maklumat itu datang"), ("Tempat", "lokasi yang dikaitkan dengan tokoh"),
         ("Perbezaan pandangan", "jika riwayat tidak sepakat"), ("Rujukan", "nas, kitab dan kajian yang dipetik")]
for i, (a, b) in enumerate(items):
    y = ct + 176 + i * 104
    cd += f'<line x1="{M + 44}" y1="{y - 50}" x2="{M + TW - 44}" y2="{y - 50}" stroke="{LINE}" stroke-width="1.5"/>'
    cd += text(M + 44, y, a, 34, TXT, "bold")
    cd += text(M + 44, y + 40, b, 28, TXT2)
foot = text(M, ct + card_h + 64, "Garisan putus-putus = sambungan yang tidak pasti.", 32, TXT2)
render_to(S, 3, page(3, h + intro + cd + foot))

# 4: colour legend
deco = globe(1010, 1330, 230, 0.4)
h, ybot, _ = headline(330, "Warna kotak,", "jenis sumber")
body, yb = para(M, ybot + 100, "Warna setiap kotak menunjukkan dari mana nama itu diketahui.", 38, TXT2, TW - 40)
ptop = yb + 64
rows = [
    ("Disebut nama dalam al-Quran", LIME, ""),
    ("Hadis, sirah & rekod sejarah", GREEN, ""),
    ("Riwayat, kitab nasab & Bible", VIOLET, 'stroke-dasharray="14 9"'),
    ("Legenda & hikayat", AMBER, 'stroke-dasharray="2 9" stroke-linecap="round"'),
]
rh = 72
ph_ = 90 + rh * (len(rows) + 1) + 24
pn = panel(M, ptop, TW, ph_)
pn += text(M + 44, ptop + 64, "Panduan warna", 26, MUTED, "bold")
for i, (lab, col, dash) in enumerate(rows):
    y = ptop + 128 + i * rh
    pn += f'<line x1="{M + 44}" y1="{y - 10}" x2="{M + 144}" y2="{y - 10}" stroke="{col}" stroke-width="5" {dash}/>'
    pn += text(M + 180, y, lab, 32, TXT)
y = ptop + 128 + len(rows) * rh
pn += f'<rect x="{M + 64}" y="{y - 32}" width="60" height="40" rx="8" fill="{LIME}"/>'
pn += text(M + 180, y, "Nabi (kotak penuh)", 32, TXT)
render_to(S, 4, page(4, h + body + pn, deco))

# 5: how to explore
h, ybot, _ = headline(330, "Cara", "meneroka")
rs, _ = num_rows(ybot + 100, [
    ("Seret", "untuk bergerak di sekitar pokok."),
    ("Roda tetikus atau cubit", "untuk zum masuk dan keluar."),
    ("Butang − / +", "untuk melipat atau membuka cabang."),
    ("Muat semua & Skrin penuh", "untuk melihat keseluruhan salasilah."),
])
render_to(S, 5, page(5, h + rs))

cta_slide(S, "Terokai", "Pokok Induk",
          globe(1080, 1000, 290, 0.4) + network([(0, 1180), (150, 1110), (330, 1200), (520, 1080), (700, 1160), (880, 1060)], lime_idx=(5,)))

# =====================================================================
# 2) PETA INDUK
# =====================================================================
TOTAL = 5
S = "peta-induk"
deco = globe(800, 1290, 380, 0.75) + "".join(
    f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}"/>' for x, y, r, c, o in
    [(720, 1090, 30, LIME, 0.18), (720, 1090, 11, LIME, 1), (870, 1170, 7, TXT2, 0.85), (630, 1220, 7, TXT2, 0.85), (950, 1060, 7, TXT2, 0.85)])
cover(S, "Kenali ciri", "Peta", "Induk", "Setiap lokasi dalam salasilah, di atas sebuah glob 3D.", deco)

# 2: what is it + brightness legend
deco = globe(900, 1260, 300, 0.4)
h, ybot, _ = headline(400, "Apa itu", "Peta Induk?")
body, yb = para(M, ybot + 110, "Semua tempat daripada kad Pokok Induk dipetakan pada glob. Seret untuk memusingkan glob, zum untuk mendekati sesuatu kawasan.", 40, TXT2, TW - 40)
ly = yb + 90
lg = panel(M, ly, TW, 200)
lg += text(M + 44, ly + 64, "Kecerahan negara", 26, MUTED, "bold")
steps = [HERO, SURF2, "#3A4A3A", "#6E7F4A", "#A6B86E", LIME]
sw = (TW - 88) / len(steps)
for i, col in enumerate(steps):
    lg += f'<rect x="{M + 44 + i * sw}" y="{ly + 92}" width="{sw - 6}" height="34" rx="6" fill="{col}" stroke="{LINE}" stroke-width="1.5"/>'
lg += text(M + 44, ly + 168, "Sedikit tokoh", 26, TXT2)
lg += text(M + TW - 44, ly + 168, "Ramai tokoh", 26, TXT2, anchor="end")
render_to(S, 2, page(2, h + body + lg, deco))

# 3: press a country
h, ybot, _ = headline(330, "Tekan negara,", "kenali tokohnya")
rs, yb = num_rows(ybot + 100, [
    ("Tekan sesebuah negara", "Glob terbang ke negara itu."),
    ("Lihat senarai tokohnya", "Warna titik dalam senarai menunjukkan tamadun."),
    ("Buka kad tokoh", "Sumber, tempat dan rujukan, sama seperti di Pokok Induk."),
])
pdeco = globe(760, 1420, 300, 0.5) + f'<circle cx="700" cy="1210" r="28" fill="{LIME}" opacity="0.18"/><circle cx="700" cy="1210" r="10" fill="{LIME}"/>'
render_to(S, 3, page(3, h + rs, pdeco))

# 4: filters
h, ybot, _ = headline(330, "Tapis ikut", "tamadun & masa")
top = ybot + 100
gap = 32
c1h = 280
c = panel(M, top, TW, c1h)
c += text(M + 44, top + 74, "Tamadun", 36, TXT, "bold")
d, _ = para(M + 44, top + 128, "Paparkan satu tamadun sahaja, atau semua.", 28, TXT2, TW - 88)
c += d
lab = "Tamadun: Semua"
pw = tw(lab, 26, "bold") + 24 * 2 + 30
py = top + 176
c += f'<rect x="{M + 44}" y="{py}" width="{pw}" height="56" rx="28" fill="none" stroke="{TXT2}" stroke-width="2.5"/>'
c += text(M + 44 + 24, py + 37, lab, 26, TXT, "bold")
tx = M + 44 + pw - 34
c += f'<polygon points="{tx},{py + 24} {tx + 14},{py + 24} {tx + 7},{py + 34}" fill="{TXT}"/>'
t2 = top + c1h + gap
c2h = 330
c += panel(M, t2, TW, c2h)
c += text(M + 44, t2 + 74, "Garis masa", 36, TXT, "bold")
d, yy = para(M + 44, t2 + 128, "Pilih julat dari ±25 hingga ±500 tahun, kemudian tekan Main untuk melihat peta bergerak merentas zaman.", 28, TXT2, TW - 88)
c += d
bx, by0 = M + 44, yy + 64
c += f'<line x1="{bx}" y1="{by0}" x2="{M + TW - 200}" y2="{by0}" stroke="{MUTED}" stroke-width="3"/>'
c += f'<circle cx="{bx + 300}" cy="{by0}" r="14" fill="{TXT}"/>'
pl, _, _ = pill(M + TW - 44, by0 - 28, "▶ Main", 24, outline=TXT2, tcolor=TXT, padx=20, h=56, anchor="end")
c += pl
render_to(S, 4, page(4, h + c))

cta_slide(S, "Terokai", "Peta Induk", globe(1080, 1000, 290, 0.45) + network([(0, 1180), (150, 1110), (330, 1200), (520, 1080), (700, 1160), (880, 1060)], lime_idx=(5,)))

# =====================================================================
# 3) SUNGAI BANGSA
# =====================================================================
TOTAL = 5
S = "sungai-bangsa"
cover(S, "Kenali ciri", "Sungai", "Bangsa", "Jalur masa bangsa-bangsa, dari zaman purba hingga kini.", river_deco(935, 0.85, sp=0.5))

# 2: what is it
h, ybot, _ = headline(400, "Apa itu", "Sungai Bangsa?")
body, yb = para(M, ybot + 110, "Jalur masa bangsa-bangsa manusia, dari zaman purba hingga hari ini. Setiap jalur ialah satu bangsa, dan setiap bangsa ada kadnya sendiri.", 40, TXT2, TW - 40)
note = rich(M, yb + 110, [("Terdapat dalam tab ", TXT2, "normal"), ("Jadual Bangsa", TXT, "bold"), (" di laman web.", TXT2, "normal")], 32)
render_to(S, 2, page(2, h + body + note, river_deco(1050, 0.45)))

# 3: each lane has a story (mini diagram per behaviour)
h, ybot, _ = headline(330, "Setiap jalur,", "ada ceritanya")
top = ybot + 100
beh = [("Bertukar nama atau bahasa", "rename"), ("Bercabang kepada bangsa baharu", "split"),
       ("Diserap ke dalam bangsa lain", "merge"), ("Berterusan hingga hari ini", "cont")]
rh = 122
pn = panel(M, top, TW, rh * len(beh) + 60)
for i, (lab, kind) in enumerate(beh):
    y = top + 60 + i * rh + 40
    x0, x1 = M + 44, M + 264
    col = "#E8B04B"
    if kind == "rename":
        pn += f'<line x1="{x0}" y1="{y}" x2="{x0 + 100}" y2="{y}" stroke="{col}" stroke-width="16" stroke-linecap="round"/>'
        pn += f'<line x1="{x0 + 120}" y1="{y}" x2="{x1}" y2="{y}" stroke="#F38C75" stroke-width="16" stroke-linecap="round"/>'
    elif kind == "split":
        pn += f'<path d="M{x0},{y} H{x0 + 90} C{x0 + 150},{y} {x0 + 150},{y - 30} {x1},{y - 30}" fill="none" stroke="{col}" stroke-width="14" stroke-linecap="round"/>'
        pn += f'<path d="M{x0 + 90},{y} C{x0 + 150},{y} {x0 + 150},{y + 30} {x1},{y + 30}" fill="none" stroke="{col}" stroke-width="14" stroke-linecap="round"/>'
    elif kind == "merge":
        pn += f'<path d="M{x0},{y - 30} C{x0 + 110},{y - 30} {x0 + 120},{y} {x1 - 40},{y}" fill="none" stroke="{MUTED}" stroke-width="12" stroke-linecap="round" opacity="0.8"/>'
        pn += f'<line x1="{x0}" y1="{y + 18}" x2="{x1}" y2="{y + 18}" stroke="{col}" stroke-width="16" stroke-linecap="round"/>'
    else:
        pn += f'<line x1="{x0}" y1="{y}" x2="{x1 - 20}" y2="{y}" stroke="{col}" stroke-width="16" stroke-linecap="round"/>'
        pn += f'<polygon points="{x1 - 10},{y - 16} {x1 + 14},{y} {x1 - 10},{y + 16}" fill="{col}"/>'
    pn += text(M + 320, y + 12, lab, 32, TXT)
foot, _ = para(M, top + rh * len(beh) + 60 + 70, "Tekan jalur untuk kad bangsa: fasa nama dan bahasa, hubungan dengan bangsa lain dan sumbernya.", 30, TXT2, TW)
render_to(S, 3, page(3, h + pn + foot))

# 4: colour = language family (generic, no list of families)
h, ybot, _ = headline(330, "Warna jalur,", "keluarga bahasa")
body, yb = para(M, ybot + 100, "Setiap bangsa diwarnakan mengikut keluarga bahasanya, jadi bangsa yang berkongsi akar bahasa mudah dikenal pasti.", 38, TXT2, TW - 20)
top = yb + 70
ph4 = 380
pn = panel(M, top, TW, ph4)
lane_cols = ["#E8B04B", "#E8B04B", "#9CC8FF", "#9CC8FF", "#FFE17A"]
for i, col in enumerate(lane_cols):
    y = top + 70 + i * 60
    x1 = M + 44 + (i % 3) * 60
    pn += f'<line x1="{x1}" y1="{y}" x2="{M + TW - 44}" y2="{y}" stroke="{col}" stroke-width="16" stroke-linecap="round" opacity="0.85"/>'
foot, _ = para(M, top + ph4 + 76, "Panduan warna penuh ada di laman web.", 32, TXT2, TW)
render_to(S, 4, page(4, h + body + pn + foot))

cta_slide(S, "Terokai", "Sungai Bangsa", river_deco(975, 0.5, sp=0.52))

# =====================================================================
# 4) EVOLUSI BAHASA
# =====================================================================
TOTAL = 5
S = "evolusi-bahasa"
cover(S, "Kenali ciri", "Evolusi", "Bahasa", "Keluarga bahasa dunia, tumbuh seperti neuron dalam 3D.", neuron_deco(720, 1260, 0.95, 0.7))

# 2: how to read the model
h, ybot, _ = headline(400, "Hutan neuron", "bahasa")
body, yb = para(M, ybot + 100, "Setiap keluarga bahasa tumbuh di atas peta dunia.", 38, TXT2, TW)
rs, yb2 = num_rows(yb + 70, [
    ("Kiri ke kanan", "barat ke timur"),
    ("Belakang ke hadapan", "utara ke selatan"),
    ("Dahan naik", "mengikut masa, hingga hari ini"),
], numcol=TXT2)
render_to(S, 2, page(2, h + body + rs))

# 3: open a family, read its card (generic, no list of families)
h, ybot, _ = headline(330, "Tekan keluarga,", "buka cabangnya")
rs, yb3 = num_rows(ybot + 100, [
    ("Pilih keluarga bahasa", "Butang Keluarga memaparkan atau menyembunyikan setiap keluarga."),
    ("Tekan satu keluarga", "Cabang-cabangnya terbuka untuk diterokai."),
    ("Buka kad bahasa", "Tarikh, kawasan, tulisan, status, tokoh berkaitan dan rujukan."),
])
render_to(S, 3, page(3, h + rs))

# 4: contacts + tradition layer
h, ybot, _ = headline(330, "Bahasa saling", "bersentuhan")
body, yb = para(M, ybot + 100, "Garis putus-putus menghubungkan bahasa yang saling mempengaruhi, termasuk merentas keluarga.", 36, TXT2, TW - 20)
top = yb + 54
ctype = [("Tulisan", "#F5A9CB"), ("Pinjaman kata", LIME), ("Peralihan bahasa", "#F38C75"), ("Terjemahan", "#9CC8FF")]
rh = 62
pn = panel(M, top, TW, 90 + rh * len(ctype))
pn += text(M + 44, top + 64, "Jenis sentuhan", 26, MUTED, "bold")
for i, (n, col) in enumerate(ctype):
    y = top + 128 + i * rh
    pn += f'<line x1="{M + 44}" y1="{y - 10}" x2="{M + 144}" y2="{y - 10}" stroke="{col}" stroke-width="5" stroke-dasharray="14 9"/>'
    pn += text(M + 180, y, n, 32, TXT)
ft = top + 90 + rh * len(ctype) + 64
foot, _ = para(M, ft, "Tarikh hanya dipaparkan bila ada sumber. Lapisan tradisi (al-Quran dan Bible) boleh dibuka berasingan.", 30, TXT2, TW)
render_to(S, 4, page(4, h + body + pn + foot))

cta_slide(S, "Terokai", "Evolusi Bahasa", neuron_deco(960, 1175, 0.6, 0.45, floor=False))
print("done")
