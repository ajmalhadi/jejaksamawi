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

# ---------- Threads cover (single image, 4:5 portrait 1080x1350)
TW = W - 2 * M

def render_cover(svg, name):
    with open(f"{OUT}/{name}.svg", "w") as fh:
        fh.write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{OUT}/{name}.png", output_width=W, output_height=H)

deco = globe(930, 1400, 400, 0.5) + network(
    [(560, 1250), (700, 1190), (840, 1265), (960, 1170), (1080, 1215)], lime_idx=(3,))

logo = f'<image x="{M}" y="{M - 6}" width="92" height="92" href="data:image/png;base64,{LOGO_B64}"/>'
handle = text(W - M, M + 52, "@jejaksamawi", 28, TXT2, "bold", "end")

p, _, ph = pill(M, 250, "Salasilah tradisi samawi", 30)
h, ybot, _ = headline(250 + ph + 200, "Jejak", "Samawi", size=210, lh=0.88)
sub, ysub = para(M, ybot + 100, "Sejarah manusia dalam satu model interaktif, dari Adam hingga hari ini.", 40, TXT2, 800)

# feature chips, two rows
chips = ["Pokok Induk", "Peta Induk", "Sungai Bangsa", "Evolusi Bahasa"]
cy = ysub + 80
cx = M
cs = ""
for c in chips:
    w = tw(c, 26, "bold") + 44
    if cx + w > W - M:
        cx = M
        cy += 72
    s, w, chh = pill(cx, cy, c, 26, outline=LINE, fill=SURF, tcolor=TXT, padx=22)
    cs += s
    cx += w + 16

stat_y = cy + 96
stat = (text(M, stat_y + 20, "5,000+", 56, TXT, "bold")
        + text(M + tw("5,000+", 56, "bold") + 24, stat_y + 2, "tokoh, setiap satu", 28, TXT, "bold")
        + text(M + tw("5,000+", 56, "bold") + 24, stat_y + 38, "disertakan rujukan.", 28, TXT2))

cta, _, _ = pill(M, H - M - 92, "jejaksamawi.my", 34, outline=LIME, fill=LIME, tcolor=ONLIME, h=92, padx=42)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="{W}" height="{H}" fill="{BG}"/>{grid()}{deco}{logo}{handle}{p}{h}{sub}{cs}{stat}{cta}</svg>')
render_cover(svg, "cover-threads-jejak-samawi")
print("stat bottom", stat_y + 45, "cta top", H - M - 92)
