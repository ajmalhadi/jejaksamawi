"""Drawing kit: brand tokens, easing, cairo primitives, PIL text, 3D buttons, pointer."""
import math, functools
import cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.environ.get("JS_ASSETS", os.path.join(HERE, "..", "..", "assets"))
FONTS = os.path.join(ASSETS, "fonts")
JAK = f"{FONTS}/PlusJakartaSans-Variable.ttf"
LORA = f"{FONTS}/Lora-Variable.ttf"
AMIRI = f"{FONTS}/Amiri-Bold.ttf"
LOGO = os.path.join(ASSETS, "logo", "icon-512.png")

def hx(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255, a)

BG, HERO, SURF, SURF2, LINE = "#141A22", "#1C2430", "#1E2633", "#273142", "#2E3949"
TXT, TXT2, MUTED = "#F1F3EE", "#C9D1DC", "#9BA7B6"
LIME, ONLIME = "#DCEB94", "#17200C"
GREEN, PURPLE, AMBER = "#A5DDAF", "#C9B8F5", "#F1BC62"
PINK, ORANGE, BLUE = "#F5A9CB", "#F38C75", "#9CC8FF"

# ---------- easing / timing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t
def eo(t): t = clamp(t); return 1 - (1 - t) ** 3            # ease out cubic
def eio(t): t = clamp(t); return 4*t*t*t if t < .5 else 1 - (-2*t+2)**3/2
def back(t):
    t = clamp(t); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3*(t-1)**3 + c1*(t-1)**2
def win(t, a, b): return clamp((t - a) / max(1e-6, b - a))  # 0..1 progress within [a,b]

# ---------- text ----------
@functools.lru_cache(maxsize=256)
def _font(path, size, wght):
    f = ImageFont.truetype(path, size)
    if wght is not None:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f

SUBS = {"⤢": "⊡", "⛶": "⬚", "⏸": "❚❚"}
SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
from fontTools.ttLib import TTFont as _TT
_CMAPS = {}
def _has(path, ch):
    if path not in _CMAPS: _CMAPS[path] = set(_TT(path).getBestCmap())
    return ord(ch) in _CMAPS[path]

def _runs(s, path):
    runs = []
    for ch in s:
        # fallback: Amiri for Arabic signs such as ﷺ (salawat), then DejaVu for symbols
        p = path if (_has(path, ch) or ch == " ") else (AMIRI if _has(AMIRI, ch) else SYM)
        if runs and runs[-1][0] == p: runs[-1][1] += ch
        else: runs.append([p, ch])
    return runs

@functools.lru_cache(maxsize=4096)
def text_surface(s, size, wght=500, color=TXT, path=JAK):
    for k, v in SUBS.items(): s = s.replace(k, v)
    f = _font(path, size, wght)
    asc, desc = f.getmetrics()
    runs = _runs(s or " ", path)
    widths = []
    for p, r in runs:
        ff = f if p == path else _font(p, int(size*(1.0 if p == AMIRI else 0.9)), None)
        widths.append(ff.getlength(r))
    w = max(1, int(sum(widths)) + 6); h = asc + desc + 4
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r_, g, b, _ = hx(color); col = (int(r_*255), int(g*255), int(b*255), 255)
    x = 2
    for (p, r), wd in zip(runs, widths):
        if p == path: d.text((x, 2), r, font=f, fill=col)
        else:
            ff = _font(p, int(size*(1.0 if p == AMIRI else 0.9)), None); a2, _ = ff.getmetrics()
            d.text((x, 2 + asc - a2), r, font=ff, fill=col)
        x += wd
    a = np.asarray(im).astype(np.float32)
    al = a[..., 3:4] / 255.0
    pre = np.concatenate([a[..., 2:3]*al, a[..., 1:2]*al, a[..., 0:1]*al, a[..., 3:4]], axis=2).astype(np.uint8)
    stride = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_ARGB32, w)
    buf = np.zeros((h, stride // 4, 4), np.uint8); buf[:, :w] = pre
    surf = cairo.ImageSurface.create_for_data(memoryview(buf).cast('B'), cairo.FORMAT_ARGB32, w, h, stride)
    return surf, w, h, asc, buf

def text_w(s, size, wght=500, path=JAK):
    return text_surface(s, size, wght, TXT, path)[1] - 4

def text(c, s, x, y, size, wght=500, color=TXT, anchor="l", alpha=1.0, path=JAK):
    """y is the top of the text box. anchor l/c/r."""
    if alpha <= 0.001 or not s: return 0
    surf, w, h, asc, _ = text_surface(s, size, wght, color, path)
    if anchor == "c": x -= (w - 4) / 2
    elif anchor == "r": x -= (w - 4)
    c.save(); c.set_source_surface(surf, round(x) - 2, round(y) - 2); c.paint_with_alpha(alpha); c.restore()
    return w - 4

def wrap(s, size, maxw, wght=500, path=JAK):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if text_w(t, size, wght, path) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def para(c, s, x, y, size, maxw, wght=500, color=TXT, anchor="l", lh=1.32, alpha=1.0):
    ls = wrap(s, size, maxw, wght)
    for i, l in enumerate(ls):
        text(c, l, x, y + i*size*lh, size, wght, color, anchor, alpha)
    return len(ls) * size * lh

# ---------- shapes ----------
def rrect(c, x, y, w, h, r):
    r = min(r, w/2, h/2)
    c.new_sub_path()
    c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    c.close_path()

def fill(c, col, a=1.0):
    r, g, b, aa = hx(col) if isinstance(col, str) else col
    c.set_source_rgba(r, g, b, aa*a)

def shadow(c, x, y, w, h, r, strength=0.45, spread=26, dy=14):
    for i in range(8, 0, -1):
        k = i / 8
        c.set_source_rgba(0, 0, 0, strength * (1-k) * 0.18)
        rrect(c, x - spread*k*0.6, y + dy*k - spread*k*0.3, w + spread*k*1.2, h + spread*k*0.6, r + spread*k); c.fill()

def panel(c, x, y, w, h, r=30, col=SURF, border=LINE, a=1.0, sh=True):
    if a <= 0: return
    c.save()
    if sh: c.push_group()
    if sh: shadow(c, x, y, w, h, r)
    rrect(c, x, y, w, h, r); fill(c, col); c.fill_preserve()
    c.set_line_width(2); fill(c, border); c.stroke()
    if sh: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()

def line(c, pts, col, lw=3, a=1.0, dash=None, prog=1.0, cap=cairo.LINE_CAP_ROUND):
    if prog <= 0 or a <= 0: return
    c.save(); fill(c, col, a); c.set_line_width(lw); c.set_line_cap(cap)
    if dash: c.set_dash(dash)
    # partial polyline by length
    segs = [(pts[i], pts[i+1]) for i in range(len(pts)-1)]
    L = sum(math.dist(a_, b_) for a_, b_ in segs); goal = L * clamp(prog); acc = 0
    c.move_to(*pts[0])
    for a_, b_ in segs:
        d = math.dist(a_, b_)
        if acc + d >= goal:
            t = (goal - acc) / d if d else 0
            c.line_to(lerp(a_[0], b_[0], t), lerp(a_[1], b_[1], t)); break
        c.line_to(*b_); acc += d
    c.stroke(); c.restore()

def curve(c, p0, p1, col, lw=3, a=1.0, dash=None, prog=1.0, n=28, vertical=True):
    """Elbow-like smooth S curve from p0 to p1, sampled for partial drawing."""
    pts = []
    for i in range(n+1):
        t = i / n
        if vertical:
            my = (p0[1]+p1[1])/2
            # cubic bezier p0 -> (p0x,my) -> (p1x,my) -> p1
            x = (1-t)**3*p0[0] + 3*(1-t)**2*t*p0[0] + 3*(1-t)*t**2*p1[0] + t**3*p1[0]
            y = (1-t)**3*p0[1] + 3*(1-t)**2*t*my + 3*(1-t)*t**2*my + t**3*p1[1]
        else:
            mx = (p0[0]+p1[0])/2
            x = (1-t)**3*p0[0] + 3*(1-t)**2*t*mx + 3*(1-t)*t**2*mx + t**3*p1[0]
            y = (1-t)**3*p0[1] + 3*(1-t)**2*t*p0[1] + 3*(1-t)*t**2*p1[1] + t**3*p1[1]
        pts.append((x, y))
    line(c, pts, col, lw, a, dash, prog)

def circle(c, x, y, r, col, a=1.0, stroke=None, lw=2):
    c.arc(x, y, r, 0, 2*math.pi)
    if col: fill(c, col, a); c.fill_preserve() if stroke else c.fill()
    if stroke: fill(c, stroke, a); c.set_line_width(lw); c.stroke()

def glow(c, x, y, r, col, a=0.35):
    rr, g, b, _ = hx(col)
    p = cairo.RadialGradient(x, y, 0, x, y, r)
    p.add_color_stop_rgba(0, rr, g, b, a); p.add_color_stop_rgba(1, rr, g, b, 0)
    c.set_source(p); c.arc(x, y, r, 0, 2*math.pi); c.fill()

# ---------- logo ----------
_logo = None
_KEEP = []
def logo(c, x, y, size, a=1.0):
    global _logo
    if _logo is None:
        im = Image.open(LOGO).convert("RGBA"); arr = np.asarray(im).astype(np.float32)
        al = arr[..., 3:4]/255
        pre = np.concatenate([arr[..., 2:3]*al, arr[..., 1:2]*al, arr[..., 0:1]*al, arr[..., 3:4]], 2).astype(np.uint8).copy()
        s = cairo.ImageSurface.create_for_data(memoryview(pre).cast('B'), cairo.FORMAT_ARGB32, im.width, im.height, im.width*4)
        _logo = s; _KEEP.append(pre)
    c.save(); c.translate(x, y); sc = size / _logo.get_width(); c.scale(sc, sc)
    c.set_source_surface(_logo, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint_with_alpha(a); c.restore()

# ---------- 3D button ----------
def button3d(c, x, y, w, h, label, press=0.0, accent=False, a=1.0, size=None, icon=None,
             depth=11, r=None, active=False, wght=700, col=None, tcol=None):
    """Pill button with visible depth. press 0..1 pushes the top face down."""
    if a <= 0: return
    r = h/2 if r is None else r
    size = size or int(h*0.40)
    top = col or (LIME if (accent or active) else SURF2)
    side = "#8E9A5E" if (accent or active) and not col else "#141A22"
    tcol = tcol or (ONLIME if (accent or active) and not col else TXT)
    off = depth * clamp(press)
    c.save(); c.push_group()
    shadow(c, x, y + depth*0.6, w, h, r, 0.55*(1-press*0.5), 18, 10)
    rrect(c, x, y + depth, w, h, r); fill(c, side); c.fill()
    rrect(c, x, y + depth, w, h, r); fill(c, "#000000", 0.25); c.fill()
    ty = y + off
    rrect(c, x, ty, w, h, r)
    rr, g, b, _ = hx(top)
    grad = cairo.LinearGradient(0, ty, 0, ty + h)
    grad.add_color_stop_rgba(0, min(1, rr*1.10+0.04), min(1, g*1.10+0.04), min(1, b*1.10+0.04), 1)
    grad.add_color_stop_rgba(1, rr*0.92, g*0.92, b*0.92, 1)
    c.set_source(grad); c.fill_preserve()
    c.set_line_width(2); fill(c, "#FFFFFF", 0.10 if not (accent or active) else 0.35); c.stroke()
    # top highlight
    rrect(c, x + 6, ty + 4, w - 12, h*0.42, r*0.8); fill(c, "#FFFFFF", 0.06); c.fill()
    lab = label
    tx = x + w/2
    if icon:
        iw = text_w(icon, size, 700)
        lw_ = text_w(lab, size, wght) if lab else 0
        gap = 12 if lab else 0
        sx = tx - (iw + gap + lw_)/2
        text(c, icon, sx, ty + (h - size*1.32)/2, size, 700, tcol)
        if lab: text(c, lab, sx + iw + gap, ty + (h - size*1.32)/2, size, wght, tcol)
    else:
        text(c, lab, tx, ty + (h - size*1.32)/2, size, wght, tcol, "c")
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def press_curve(t, t0, dur=0.32):
    """0 -> 1 -> 0 press shape starting at t0."""
    u = (t - t0) / dur
    if u < 0 or u > 1: return 0.0
    return math.sin(u * math.pi)

# ---------- pointer (finger dot) ----------
def pointer(c, x, y, t, taps=(), a=1.0, drag=False):
    """Soft white touch indicator; ripple after each tap time in taps."""
    if a <= 0: return
    pressing = any(0 <= t - tt < 0.22 for tt in taps) or drag
    rad = 26 if pressing else 32
    for tt in taps:
        u = (t - tt) / 0.7
        if 0 <= u <= 1:
            c.set_line_width(4); c.set_source_rgba(*hx(LIME)[:3], 0.8*(1-u)*a)
            c.arc(x, y, 34 + 70*eo(u), 0, 2*math.pi); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.22*a); c.arc(x, y, rad + 10, 0, 2*math.pi); c.fill()
    c.set_source_rgba(1, 1, 1, 0.85*a); c.arc(x, y, rad*0.62, 0, 2*math.pi); c.fill()
    c.set_source_rgba(0, 0, 0, 0.18*a); c.set_line_width(2); c.arc(x, y, rad*0.62, 0, 2*math.pi); c.stroke()

def path_pos(t, keys):
    """keys: list of (time, (x,y)); eased interpolation."""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, p0), (t1, p1) in zip(keys, keys[1:]):
        if t <= t1:
            u = eio((t - t0) / max(1e-6, t1 - t0))
            return (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u))
    return keys[-1][1]

# ---------- composite widgets ----------
def callout(c, x, y, label, a=1.0, anchor="l", accent=True, size=30, target=None):
    """Pill tag: lime dot + label. Optional thin leader line to target point."""
    if a <= 0: return
    w = text_w(label, size, 650) + 70; h = size + 34
    if anchor == "c": x -= w/2
    elif anchor == "r": x -= w
    if target:
        line(c, [(x + (w if target[0] > x + w else 0), y + h/2), target], LIME, 2.5, a*0.9, dash=[6, 7])
        circle(c, target[0], target[1], 7, LIME, a)
    c.save(); c.push_group()
    rrect(c, x, y, w, h, h/2); fill(c, HERO); c.fill_preserve()
    c.set_line_width(2); fill(c, LIME if accent else LINE, 0.9); c.stroke()
    circle(c, x + 28, y + h/2, 7, LIME)
    text(c, label, x + 46, y + (h - size*1.32)/2 + 1, size, 650, TXT)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    return w

def search_bar(c, x, y, w, h, placeholder, typed="", t=0.0, a=1.0, focus=False):
    if a <= 0: return
    c.save(); c.push_group()
    rrect(c, x, y, w, h, h/2); fill(c, SURF2); c.fill_preserve()
    c.set_line_width(3 if focus else 2); fill(c, LIME if focus else LINE); c.stroke()
    # magnifier
    cx, cy = x + 46, y + h/2
    c.set_line_width(4); fill(c, MUTED); c.arc(cx - 3, cy - 3, 12, 0, 2*math.pi); c.stroke()
    c.move_to(cx + 6, cy + 6); c.line_to(cx + 16, cy + 16); c.stroke()
    s = int(h*0.36)
    if typed:
        tw = text(c, typed, x + 82, y + (h - s*1.32)/2, s, 600, TXT)
        if focus and (t*2) % 1 < 0.6:
            fill(c, LIME); c.rectangle(x + 86 + tw, y + h*0.25, 3, h*0.5); c.fill()
    else:
        text(c, placeholder, x + 82, y + (h - s*1.32)/2, s, 500, MUTED)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def chip(c, x, y, label, col=SURF2, tcol=TXT, size=26, a=1.0, border=None, dot=None, h=None, wght=600):
    h = h or size + 26
    w = text_w(label, size, wght) + 44 + (26 if dot else 0)
    if a > 0:
        c.save(); c.push_group()
        rrect(c, x, y, w, h, h/2); fill(c, col); c.fill_preserve()
        if border: c.set_line_width(2); fill(c, border); c.stroke()
        else: c.new_path()
        tx = x + 22
        if dot: circle(c, tx + 7, y + h/2, 7, dot); tx += 26
        text(c, label, tx, y + (h - size*1.32)/2 + 1, size, wght, tcol)
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    return w

def node(c, x, y, label, kind="quran", a=1.0, hi=0.0, size=28, sel=False, w=None, h=64, fold=None):
    """Tree node pill. kind sets border style per source legend. Centered at (x,y)."""
    if a <= 0: return
    w = w or text_w(label, size, 650) + 52
    X, Y = x - w/2, y - h/2
    c.save(); c.push_group()
    if hi > 0: glow(c, x, y, w*0.9, LIME, 0.28*hi)
    rrect(c, X, Y, w, h, 18)
    if kind == "nabi" or sel: fill(c, LIME); c.fill_preserve(); tcol = ONLIME
    else: fill(c, SURF); c.fill_preserve(); tcol = TXT
    col = {"quran": LIME, "hadis": GREEN, "riwayat": PURPLE, "legenda": AMBER, "nabi": LIME}.get(kind, LINE)
    dash = {"riwayat": [10, 7], "legenda": [3, 7]}.get(kind)
    c.set_line_width(3); fill(c, col)
    if dash: c.set_dash(dash)
    c.stroke(); c.set_dash([])
    text(c, label, x, y - size*0.66, size, 650, tcol, "c")
    if fold is not None:
        fx = X + w + 6
        rrect(c, fx, y - 20, 40, 40, 12); fill(c, SURF2); c.fill_preserve(); c.set_line_width(2); fill(c, LINE); c.stroke()
        text(c, fold, fx + 20, y - 21, 30, 700, LIME, "c")
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    return w

def slider(c, x, y, w, v, a=1.0, label=None):
    if a <= 0: return
    c.save(); c.push_group()
    rrect(c, x, y - 5, w, 10, 5); fill(c, SURF2); c.fill()
    rrect(c, x, y - 5, w*v, 10, 5); fill(c, LIME); c.fill()
    kx = x + w*v
    shadow(c, kx - 18, y - 18, 36, 36, 18, 0.5, 10, 6)
    circle(c, kx, y, 20, TXT); circle(c, kx, y, 9, LIME)
    if label: text(c, label, kx, y - 74, 34, 700, LIME, "c")
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def checkbox(c, x, y, on, label, a=1.0, size=28):
    if a <= 0: return
    c.save(); c.push_group()
    rrect(c, x, y, 40, 40, 10); fill(c, LIME if on else SURF2); c.fill_preserve(); c.set_line_width(2); fill(c, LIME if on else LINE); c.stroke()
    if on:
        c.set_line_width(5); fill(c, ONLIME); c.move_to(x + 10, y + 21); c.line_to(x + 17, y + 29); c.line_to(x + 31, y + 12); c.stroke()
    text(c, label, x + 56, y + 2, size, 600, TXT2)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def skeleton(c, x, y, w, h=16, a=1.0, col=SURF2):
    if a <= 0: return
    rrect(c, x, y, w, h, h/2); fill(c, col, a); c.fill()
