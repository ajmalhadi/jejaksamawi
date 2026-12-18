import base64, math, os, sys
from PIL import ImageFont
import cairosvg

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get("JS_ASSETS", os.path.join(HERE, "..", "..", "assets"))
FONT = os.path.join(ASSETS, "fonts", "PlusJakartaSans-Variable.ttf")
LOGO = os.path.join(ASSETS, "logo", "icon-512.png")
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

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
    words, lines, cur = text.split(), [], ""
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

def render(n, svg):
    with open(f"{OUT}/slide-{n}.svg", "w") as fh:
        fh.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{OUT}/jejak-samawi-{n}.png", output_width=W, output_height=H)

TW = W - 2 * M

# ---------- Slide 1: cover
deco = globe(910, 1340, 400) + network([(380, 1120), (560, 1050), (760, 1130), (930, 1030), (1080, 1090)], lime_idx=(3,))
p, _, ph = pill(M, 300, "Perkenalkan", 32)
h, ybot, _ = headline(300 + ph + 200, "Jejak", "Samawi", size=200, lh=0.88)
sub, _ = para(M, ybot + 105, "Salasilah tradisi samawi, dari Adam hingga hari ini.", 42, TXT2, 760)
cta, _, _ = pill(M, H - M - 92, "Leret  →", 32, outline=LIME, fill=LIME, tcolor=ONLIME, h=92, padx=40)
render(1, page(1, p + h + sub + cta, deco))

# ---------- Slide 2: what is it
deco = globe(780, 1250, 380, 0.45) + network([(0, 1090), (180, 1040), (360, 1150), (560, 1010), (760, 1100)], lime_idx=(2,))
h, ybot, _ = headline(400, "Apa itu", "Jejak Samawi?")
body, yb = para(M, ybot + 110, "Model interaktif yang menghubungkan sejarah manusia dalam satu gambaran: siapa keturunan siapa, di mana mereka hidup, bila, dan bahasa apa yang mereka tuturkan.", 40, TXT2, TW - 40)
stat_y = yb + 90
stat = (f'<rect x="{M}" y="{stat_y}" width="{TW}" height="150" rx="28" fill="{SURF}" stroke="{LINE}" stroke-width="2"/>'
        + text(M + 44, stat_y + 98, "5,000+", 64, LIME, "bold")
        + text(M + 44 + tw("5,000+", 64, "bold") + 34, stat_y + 70, "tokoh, setiap satu", 32, TXT, "bold")
        + text(M + 44 + tw("5,000+", 64, "bold") + 34, stat_y + 112, "disertakan rujukan.", 32, TXT2))
render(2, page(2, h + body + stat, deco))

# ---------- Slide 3: features
h, ybot, _ = headline(330, "Apa yang anda", "boleh terokai")
cards = [
    ("Pokok Induk", "Salasilah interaktif. Klik nama untuk kad, tempat dan rujukan."),
    ("Peta Induk", "Glob 3D lokasi setiap tokoh dalam salasilah."),
    ("Sungai Bangsa", "Garis masa bangsa-bangsa manusia."),
    ("Evolusi Bahasa", "Keluarga bahasa dunia dalam 3D, merentas masa."),
]
gap = 28
cw = (TW - gap) / 2
ch = 360
top = ybot + 90
cs = ""
for i, (title, desc) in enumerate(cards):
    x = M + (i % 2) * (cw + gap)
    y = top + (i // 2) * (ch + gap)
    cs += f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="28" fill="{SURF}" stroke="{LINE}" stroke-width="2"/>'
    pl, _, phh = pill(x + 32, y + 32, title, 26, padx=20)
    cs += pl
    d, _ = para(x + 34, y + 32 + phh + 52, desc, 28, TXT2, cw - 68, lh=1.42)
    cs += d
    # small icon at bottom
    ix, iy = x + 34, y + ch - 70
    if i == 0:  # tree
        cs += (f'<g stroke="{MUTED}" stroke-width="2" fill="none"><line x1="{ix+60}" y1="{iy-14}" x2="{ix+60}" y2="{iy+4}"/>'
               f'<line x1="{ix+16}" y1="{iy+4}" x2="{ix+104}" y2="{iy+4}"/><line x1="{ix+16}" y1="{iy+4}" x2="{ix+16}" y2="{iy+20}"/>'
               f'<line x1="{ix+104}" y1="{iy+4}" x2="{ix+104}" y2="{iy+20}"/></g>'
               f'<rect x="{ix+44}" y="{iy-40}" width="32" height="26" rx="6" fill="{LIME}"/>'
               f'<rect x="{ix}" y="{iy+20}" width="32" height="26" rx="6" fill="{SURF2}" stroke="{MUTED}" stroke-width="1.5"/>'
               f'<rect x="{ix+88}" y="{iy+20}" width="32" height="26" rx="6" fill="{SURF2}" stroke="{MUTED}" stroke-width="1.5"/>')
    elif i == 1:  # globe
        cs += globe(ix + 40, iy + 4, 40, 0.9) + f'<circle cx="{ix+56}" cy="{iy-6}" r="7" fill="{LIME}"/>'
    elif i == 2:  # timeline
        cs += f'<line x1="{ix}" y1="{iy+6}" x2="{ix+cw-90}" y2="{iy+6}" stroke="{MUTED}" stroke-width="2"/>'
        for k, xx in enumerate((ix + 10, ix + 110, ix + 210, ix + cw - 100)):
            col = LIME if k == 3 else TXT2
            cs += f'<circle cx="{xx}" cy="{iy+6}" r="{9 if k == 3 else 6}" fill="{col}"/>'
    else:  # layers
        for k in range(3):
            yy = iy + 24 - k * 20
            col = LIME if k == 2 else MUTED
            cs += f'<polygon points="{ix},{yy} {ix+60},{yy-18} {ix+120},{yy} {ix+60},{yy+18}" fill="{SURF2 if k < 2 else "none"}" stroke="{col}" stroke-width="2"/>'
render(3, page(3, h + cs))

# ---------- Slide 4: sources
deco = globe(1010, 1330, 230, 0.4)
h, ybot, _ = headline(360, "Berpaksikan", "sumber")
body, yb = para(M, ybot + 105, "Al-Quran dan hadis sebagai rujukan utama. Kitab Taurat, Bible dan rekod sejarah sebagai rujukan sokongan.", 40, TXT2, TW - 40)
ptop = yb + 64
rows = [
    ("Disebut dalam al-Quran", LIME, ""),
    ("Hadis, sirah & rekod sejarah", GREEN, ""),
    ("Riwayat, kitab nasab & Bible", VIOLET, 'stroke-dasharray="14 9"'),
    ("Legenda & hikayat", AMBER, 'stroke-dasharray="2 9" stroke-linecap="round"'),
]
rh = 72
ph_ = 90 + rh * len(rows) + 24
panel = f'<rect x="{M}" y="{ptop}" width="{TW}" height="{ph_}" rx="28" fill="{SURF}" stroke="{LINE}" stroke-width="2"/>'
panel += text(M + 44, ptop + 64, "Panduan warna", 26, MUTED, "bold")
for i, (lab, col, dash) in enumerate(rows):
    y = ptop + 128 + i * rh
    panel += f'<line x1="{M+44}" y1="{y-10}" x2="{M+144}" y2="{y-10}" stroke="{col}" stroke-width="5" {dash}/>'
    panel += text(M + 180, y, lab, 32, TXT)
foot = text(M, ptop + ph_ + 68, "Setiap tokoh disertakan rujukannya.", 32, TXT2)
render(4, page(4, h + body + panel + foot, deco))

# ---------- Slide 5: CTA
deco = globe(1080, 1000, 290, 0.4) + network([(0, 1180), (150, 1110), (330, 1200), (520, 1080), (700, 1160), (880, 1060)], lime_idx=(5,))
h, ybot, _ = headline(400, "Mulakan", "penjejakan anda", size=124)
btn, bw, bh = pill(M, ybot + 90, "jejaksamawi.my", 44, outline=LIME, fill=LIME, tcolor=ONLIME, h=112, padx=48)
y0 = ybot + 90 + bh + 92
info = text(M, y0, "Pautan di bio", 36, TXT, "bold")
info += rich(M, y0 + 58, [("Ikuti ", TXT2, "normal"), ("@jejaksamawi", TXT, "bold"), (" di Instagram & TikTok.", TXT2, "normal")], 34)
credit = text(M, H - M + 10, "Maklumat di laman web akan dikemas kini dari semasa ke semasa.", 26, MUTED)
render(5, page(5, h + btn + info + credit, deco))
print("done")
