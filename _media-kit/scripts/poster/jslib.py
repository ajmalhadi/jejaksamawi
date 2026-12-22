"""jslib: Jejak Samawi poster engine (SVG -> PNG via cairosvg).

Import it from a new builder script:
    import sys, os; sys.path.insert(0, "<skill>/scripts/poster")
    import jslib as J
    J.setup(out_dir="out", total=5, size=(1080, 1350))
    J.render("my-slug", 1, J.page(1, body_svg, deco_svg))

Everything returns SVG strings; compose them and pass to page(). Brand tokens, fonts and
the logo come from the skill's assets (override with env JS_ASSETS).
Extracted unchanged from the Duet builders (Dec 2026) so new posters match the approved look.
"""
import base64, math, os, sys
from PIL import ImageFont
import cairosvg

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get("JS_ASSETS", os.path.join(HERE, "..", "..", "assets"))
FONT = os.path.join(ASSETS, "fonts", "PlusJakartaSans-Variable.ttf")
LOGO = os.path.join(ASSETS, "logo", "icon-512.png")
BASE = os.getcwd()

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
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # Plus Jakarta Sans has no Arabic signs: draw the salawat sign with Amiri
    return s.replace("\uFDFA", '<tspan font-family="Amiri">\uFDFA</tspan>')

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

def setup(out_dir=None, total=None, size=None):
    """Set output folder, slide count (for the n/TOTAL counter) and canvas size."""
    global BASE, TOTAL, W, H, TW
    if out_dir: BASE = out_dir
    if total: TOTAL = total
    if size: W, H = size; TW = W - 2 * M


def render(slug, n, svg):
    """Write <BASE>/carousel-<slug>/<slug>-<n>.png"""
    render_to(slug, n, svg)


def save_png(svg, path):
    """Write one SVG string to an exact PNG path (single posters, covers)."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=path, output_width=W, output_height=H)


# ---------- Arabic (cairosvg cannot shape Arabic, so it is drawn with PIL + raqm) ----------
AMIRI = os.path.join(ASSETS, "fonts", "Amiri-Bold.ttf")


def arabic(x, y, s, size, color=TXT, anchor="end", maxw=None):
    """Return an <image> with correctly shaped Arabic text. (x, y) = baseline-ish top-left/right.
    anchor: 'end' (right-aligned at x, default for RTL), 'start' or 'middle'."""
    import io
    from PIL import Image, ImageDraw, ImageFont as _IF
    f = _IF.truetype(AMIRI, size, layout_engine=_IF.Layout.RAQM)
    l, t, r, b = f.getbbox(s, direction="rtl", language="ar")
    w, h = r - l + 8, b - t + 8
    if maxw and w > maxw:
        return arabic(x, y, s, int(size * maxw / w), color, anchor)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - t), s, font=f, fill=color, direction="rtl", language="ar")
    buf = io.BytesIO(); im.save(buf, "PNG")
    x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f'<image x="{x0}" y="{y}" width="{w}" height="{h}" href="data:image/png;base64,{b64}"/>', w, h


def source_pill(x, y, kind, label=None):
    """Pill coloured by source type: quran | hadis | riwayat | legenda | nabi."""
    col = {"quran": LIME, "hadis": GREEN, "riwayat": VIOLET, "legenda": AMBER, "nabi": LIME}[kind]
    lab = label or {"quran": "Al-Quran", "hadis": "Hadis / sirah", "riwayat": "Riwayat / Bible",
                    "legenda": "Legenda / hikayat", "nabi": "Nabi"}[kind]
    fill_ = LIME if kind == "nabi" else "none"
    return pill(x, y, lab, 26, outline=col, fill=fill_, tcolor=ONLIME if kind == "nabi" else col, padx=22)


# ---------- photos (standard carousel look since 22 Dec 2026, first used in JS287) ----------
PHOTO_DIR = os.environ.get("JS_PHOTOS", os.path.join(ASSETS, "photos"))


def photo_info(key):
    """Registry entry of a photo in assets/photos/photos.json (add new ones with find_photos.py)."""
    import json
    with open(os.path.join(PHOTO_DIR, "photos.json"), encoding="utf-8") as fh:
        reg = json.load(fh)
    if key not in reg:
        raise KeyError(f"photo '{key}' is not in photos.json; add it with scripts/video/find_photos.py")
    return reg[key]


def photo_credit(key):
    """On-screen credit: 'title, maker, date · The Met (CC0)'."""
    o = photo_info(key)
    where = "The Met" if "Metropolitan" in o.get("source", "") else o.get("source", "")
    lic = "CC0" if "CC0" in o.get("licence", "") else o.get("licence", "")
    return f"{o['credit_bm']} · {where} ({lic})"


def _open_photo(key):
    from PIL import Image
    return Image.open(os.path.join(PHOTO_DIR, photo_info(key)["file"])).convert("RGB")


def _embed(im, x, y, w, h, fmt="JPEG", extra=""):
    import io
    buf = io.BytesIO()
    im.save(buf, fmt, **({"quality": 90} if fmt == "JPEG" else {}))
    b64 = base64.b64encode(buf.getvalue()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/{fmt.lower()};base64,{b64}" {extra}/>'


def photo_card(key, x, y, w, h, box=(0, 0, 1, 1)):
    """Rounded photo card. box = crop (left, top, right, bottom) as fractions, then cover-fit to w x h."""
    from PIL import Image
    im = _open_photo(key)
    a, b = im.size
    im = im.crop((int(box[0] * a), int(box[1] * b), int(box[2] * a), int(box[3] * b)))
    a, b = im.size
    k = min(a / w, b / h)
    cw, ch = w * k, h * k
    im = im.crop((int((a - cw) / 2), int((b - ch) / 2), int((a + cw) / 2), int((b + ch) / 2)))
    im = im.resize((int(w * 2), int(h * 2)), Image.LANCZOS)
    cid = f"ph_{key}_{int(x)}_{int(y)}"
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath></defs>'
            + _embed(im, x, y, w, h, extra=f'clip-path="url(#{cid})"')
            + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28" fill="none" stroke="{LINE}" stroke-width="2"/>')


def photo_ghost(key, x, y, h, op=0.8, cutout=True):
    """Semi-transparent photo that melts into the background, in brand tones.
    cutout=True : light subject on a plain, darker studio backdrop (busts, medals): backdrop removed.
    cutout=False: places, manuscripts, anything else: whole photo kept, top and bottom fade."""
    import numpy as np
    from PIL import Image
    im = _open_photo(key)
    w = int(h * im.width / im.height)
    im = im.resize((w, h), Image.LANCZOS)
    g = np.asarray(im.convert("L"), float) / 255
    rgb = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)
    col = rgb(BG) * (1 - g[..., None]) + rgb(TXT) * g[..., None]
    yy, xx = np.mgrid[0:h, 0:w]
    ramp = lambda v, span: np.clip(v / span, 0, 1)
    a = ramp(xx / w - 0.04, 0.30) * ramp(1 - xx / w, 0.10) * ramp(yy / h, 0.08) * ramp(0.97 - yy / h, 0.32)
    if not cutout:  # full-bleed place or manuscript: soft top and bottom only
        a = ramp(yy / h, 0.30) * ramp(1 - yy / h, 0.40)
    else:
        e = int(w * 0.06)
        side = (np.median(g[:, :e], axis=1)[:, None] * (1 - xx / w) + np.median(g[:, -e:], axis=1)[:, None] * (xx / w))
        a = a * ramp(g - side - 0.07, 0.16) ** 0.8
    rgba = np.dstack([col, 255 * a * op]).astype("uint8")
    return _embed(Image.fromarray(rgba, "RGBA"), x, y, w, h, "PNG")


def cover_photo(slug, eyebrow, l1, l2, sub, key, name, x=215, y=40, h=1290, op=0.8, cutout=True, size=160,
                credit=None):
    """Standard cover (renders itself as slide 1): photo_ghost behind, text low so the face stays clear.
    name = bold label above the credit; credit = shorter credit when the registry one does not fit.
    cutout=True : move the photo with x, y, h until the subject sits top right.
    cutout=False: full-bleed place or manuscript, sized automatically (x, y, h are ignored)."""
    credit = f"{credit} · {photo_credit(key).split(' · ')[-1]}" if credit else photo_credit(key)
    if not cutout:
        im = _open_photo(key)
        h = max(900, math.ceil(W * im.height / im.width))
        x, y = (W - int(h * im.width / im.height)) / 2, 0
    deco = photo_ghost(key, x, y, h, op, cutout)
    deco += (f'<defs><linearGradient id="cover_dk" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="{BG}" stop-opacity="0"/><stop offset="0.35" stop-color="{BG}" stop-opacity="0.72"/>'
             f'<stop offset="1" stop-color="{BG}" stop-opacity="0.94"/></linearGradient></defs>'
             f'<rect x="0" y="560" width="{W}" height="{H - 560}" fill="url(#cover_dk)"/>')
    deco += text(W - M, H - M - 30, name, 26, TXT2, "bold", "end")
    deco += text(W - M, H - M + 6, credit, 26, MUTED, "normal", "end")
    e, _, _ = pill(M, 640, eyebrow, 32)
    hd, yb, _ = headline(845, l1, l2, size=size, lh=0.9)
    p, yp = para(M, yb + 72, sub, 38, TXT, 780)
    if yp > 1130:
        print("WARNING slide 1: sub text is too long (keep it to 2 lines)")
    if tw(credit, 26) > 620:
        print("WARNING slide 1: photo credit runs into the button; pass a shorter credit=")
    c, _, _ = pill(M, H - M - 92, "Leret  →", 32, outline=LIME, fill=LIME, tcolor=ONLIME, h=92, padx=40)
    render_to(slug, 1, page(1, e + hd + p + c, deco))


def sources(src, key=None):
    """Bottom lines of a content slide: 'Sumber: ...' and, with a photo key, 'Gambar: ...'."""
    lines = ["Sumber: " + src] + (["Gambar: " + photo_credit(key)] if key else [])
    for ln in lines:
        if tw(ln, 26) > TW + 4:
            print("WARNING source line is wider than the slide:", ln)
    ys = [H - M - 18, H - M + 20] if key else [H - M + 10]
    return "".join(text(M, yy, ln, 26, MUTED) for yy, ln in zip(ys, lines))


def check_fit(n, y_bottom, key=None):
    """Warn when slide content (its lowest baseline or panel edge) would touch the source lines."""
    limit = H - M - 18 - 40 if key else H - M + 10 - 40
    if y_bottom > limit:
        print(f"WARNING slide {n}: content ends at y={y_bottom:.0f}, limit is {limit}; shorten the text")
