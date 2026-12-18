"""Story-video building blocks (the JS014 "Matlamat Jejak Samawi" look, approved 17 Dec 2026).

This is the template for the Generasi Nabi series and any other story / educational video.
Import what you need in a new scenes_<series>.py file:

    from scenes_story import *

Building blocks (all draw inside the 1080x1920 frame, stage area y 260-1560):
  photo_card(c, key, x, y, w, h, t, ...)   licensed photo with slow zoom/pan + on-screen credit
  ayah_card(c, t, y, ar, tr, ref, ...)     Arabic (shaped) + BM translation + source chip + translator line
  quote_card(c, t, y, tr, kind, ref)       BM quote only (hadis, or an ayah where the Arabic is not shown)
  src_chip(c, x, y, kind, ref, a)          source pill: quran / hadis / riwayat / bible / legenda
  big_words(c, t, lines, ...)              kinetic headline, last line lime (hooks, turning points, closers)
  word_grid(c, t, words)                   2x2 emotion / theme tiles
  place_card(c, t, ...)                    photo + mini globe with the modern country tinted
  era_bar(c, t, names, ...)                timeline that fills left to right with labelled dots
  counter(c, t, n, label, sub)             big number counting up
  arabic(c, s, x, y, size, ...)            shaped Arabic text anywhere

Rules baked in: no faces or figures of prophets or people in prophet scenes (use photos of places,
artefacts, manuscripts, maps and drawn abstract scenes); every photo shows its credit; every claim
carries a source chip.
"""
import os, json, functools, math
import numpy as np
from PIL import Image, ImageFont, ImageDraw, ImageOps
from kit import *
from worlds import *
from scenes import heading, appear

PHOTO_DIR = os.environ.get("JS_PHOTOS", os.path.join(ASSETS, "photos"))

def _registry():
    p = os.path.join(PHOTO_DIR, "photos.json")
    return json.load(open(p)) if os.path.exists(p) else {}
PHOTOS = _registry()
CREDIT = "The Met, Open Access (CC0)"

SRC_KINDS = {  # same colours as the website source legend
    "quran":   ("Disebut dalam al-Quran", LIME),
    "hadis":   ("Hadis sahih", GREEN),
    "sirah":   ("Sirah / rekod sejarah", GREEN),
    "riwayat": ("Riwayat", PURPLE),
    "bible":   ("Bible (sokongan)", PURPLE),
    "legenda": ("Legenda / hikayat", AMBER),
}


# ---------- image helpers ----------
def _to_surface(im):
    im = im.convert("RGBA")
    a = np.asarray(im).astype(np.float32)
    al = a[..., 3:4] / 255.0
    pre = np.concatenate([a[..., 2:3]*al, a[..., 1:2]*al, a[..., 0:1]*al, a[..., 3:4]], axis=2).astype(np.uint8).copy()
    s = cairo.ImageSurface.create_for_data(memoryview(pre).cast('B'), cairo.FORMAT_ARGB32, im.width, im.height, im.width*4)
    return s, pre

@functools.lru_cache(maxsize=32)
def photo_surface(key, w, h):
    """Cover-fit a registered photo into w*1.12 x h*1.12 (room for a slow zoom). Faded old prints get autocontrast."""
    im = Image.open(os.path.join(PHOTO_DIR, PHOTOS[key]["file"])).convert("RGB")
    im = ImageOps.autocontrast(im, cutoff=1)
    W2, H2 = int(w*1.12), int(h*1.12)
    sc = max(W2/im.width, H2/im.height)
    im = im.resize((int(im.width*sc)+1, int(im.height*sc)+1), Image.LANCZOS)
    l = (im.width - W2)//2; t = (im.height - H2)//2
    return _to_surface(im.crop((l, t, l+W2, t+H2)))

def photo_credit(key):
    p = PHOTOS[key]
    return f"Foto: {p['credit_bm']} · {CREDIT}"

def photo_card(c, key, x, y, w, h, t, a=1.0, zoom=(1.0, 1.08), dur=6.0, pan=(0, 0), credit=True, r=34, dim=0.0):
    """Rounded photo card with a slow Ken Burns zoom (and optional pan) over `dur` seconds."""
    if a <= 0: return
    surf, _ = photo_surface(key, w, h)
    z = lerp(zoom[0], zoom[1], clamp(t/dur))
    c.save(); c.push_group()
    shadow(c, x, y, w, h, r)
    c.save()
    rrect(c, x, y, w, h, r); c.clip()
    c.translate(x + w/2 + pan[0]*clamp(t/dur), y + h/2 + pan[1]*clamp(t/dur))
    sc = z / 1.12; c.scale(sc, sc)
    c.set_source_surface(surf, -surf.get_width()/2, -surf.get_height()/2); c.paint()
    c.restore()
    if dim > 0:
        rrect(c, x, y, w, h, r); fill(c, BG, dim); c.fill()
    g = cairo.LinearGradient(0, y + h*0.55, 0, y + h)
    g.add_color_stop_rgba(0, *hx(BG)[:3], 0); g.add_color_stop_rgba(1, *hx(BG)[:3], 0.55)
    rrect(c, x, y, w, h, r); c.set_source(g); c.fill()
    rrect(c, x, y, w, h, r); c.set_line_width(2); fill(c, LINE); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    if credit:
        text(c, photo_credit(key), x + 6, y + h + 16, 21, 500, MUTED, alpha=a*0.95)


# ---------- Arabic ----------
@functools.lru_cache(maxsize=64)
def ar_surface(s, size, color=TXT, maxw=960):
    """Shaped right-to-left Arabic (Amiri via libraqm). Shrinks to fit maxw."""
    f = ImageFont.truetype(AMIRI, size, layout_engine=ImageFont.Layout.RAQM)
    l, t_, r, b = f.getbbox(s, direction="rtl", language="ar")
    w, h = r - l + 12, b - t_ + 12
    if w > maxw:
        return ar_surface(s, int(size*maxw/w), color, maxw)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rr, g, bb, _ = hx(color)
    ImageDraw.Draw(im).text((6 - l, 6 - t_), s, font=f, fill=(int(rr*255), int(g*255), int(bb*255), 255),
                            direction="rtl", language="ar")
    surf, buf = _to_surface(im)
    return surf, w, h, buf

def arabic(c, s, x, y, size, color=TXT, anchor="r", alpha=1.0, maxw=960):
    if alpha <= 0: return 0, 0
    surf, w, h, _ = ar_surface(s, size, color, maxw)
    x0 = x - w if anchor == "r" else (x - w/2 if anchor == "c" else x)
    c.save(); c.set_source_surface(surf, x0, y); c.paint_with_alpha(alpha); c.restore()
    return w, h


# ---------- source cards ----------
def src_chip(c, x, y, kind, ref, a, size=26):
    lab, col = SRC_KINDS[kind]
    cw = chip(c, x, y, lab, HERO, col, size, a, border=col, wght=700)
    text(c, ref, x + cw + 20, y + 12, size + 2, 600, MUTED, alpha=a)
    return cw

def ayah_card(c, t, y, ar, tr, ref, eyebrow="Kata al-Quran", bg=None, title=None,
              translator="Terjemahan: Tafsir Pimpinan ar-Rahman", kind="quran"):
    """Arabic fragment + BM translation + source chip. bg = photo key shown faintly above the card
    (e.g. a manuscript folio); title = heading shown above the card instead of a photo."""
    k = appear(t, .15, .55)
    if bg:
        photo_card(c, bg, 60, 300, 960, 430, t, a=0.55*appear(t, 0), credit=False, dim=0.35)
        text(c, f"Latar: {PHOTOS[bg]['credit_bm']} · {CREDIT}", 66, 746, 21, 500, MUTED, alpha=appear(t, 0)*0.9)
    if title:
        text(c, eyebrow, 60, 300, 28, 700, LIME, alpha=appear(t, 0))
        text(c, title, 60, 344, 60, 800, TXT, alpha=appear(t, 0))
    x, w = 60, 960
    _, sw, sh, _ = ar_surface(ar, 58, TXT, w - 100)
    tl = wrap(tr, 38, w - 100, 500)
    h = 70 + sh + 40 + len(tl)*50 + 60 + 70
    yy = y + 120*(1 - k)
    panel(c, x, yy, w, h, 36, SURF, LINE, k)
    arabic(c, ar, x + w - 50, yy + 50, 58, TXT, "r", k*appear(t, .35), w - 100)
    for i, l in enumerate(tl):
        text(c, l, x + 50, yy + 70 + sh + 30 + i*50, 38, 500, TXT2, alpha=k*appear(t, .8))
    src_chip(c, x + 50, yy + h - 100, kind, ref, k*appear(t, 1.2))
    if translator:
        text(c, translator, x + 50, yy + h + 18, 22, 500, MUTED, alpha=k*appear(t, 1.3))
    return yy + h

def quote_card(c, t, y, tr, kind, ref, x=90, w=900):
    """Translation / paraphrase card without Arabic (hadis, sirah, or a short ayah quote)."""
    k = appear(t, .4)
    tl = wrap(tr, 44, w - 100, 600)
    h = 70 + len(tl)*58 + 120
    panel(c, x, y + 40*(1-k), w, h, 34, SURF, LINE, k)
    for i, l in enumerate(tl):
        text(c, l, x + 50, y + 60 + i*58 + 40*(1-k), 44, 600, TXT, alpha=k*appear(t, .8))
    src_chip(c, x + 50, y + h - 90 + 40*(1-k), kind, ref, k*appear(t, 1.2))
    return y + h


# ---------- type ----------
def big_words(c, t, lines, y0=560, size=104, gap=128, delay=0.22, lime_last=True):
    for i, ln in enumerate(lines):
        a = appear(t, 0.1 + i*delay)
        col = LIME if (lime_last and i == len(lines) - 1) else TXT
        text(c, ln, 540, y0 + i*gap + 30*(1 - a), size, 800, col, "c", a)

def word_grid(c, t, words, y0=640, delay=0.75):
    """words: list of (label, colour); 2 columns."""
    for i, (w_, col) in enumerate(words):
        a = appear(t, .3 + i*delay)
        x = 60 + (i % 2)*490; y = y0 + (i // 2)*330
        panel(c, x, y + 30*(1-a), 470, 290, 32, SURF, LINE, a)
        glow(c, x + 235, y + 145, 200, col, 0.16*a)
        circle(c, x + 70, y + 80 + 30*(1-a), 18, col, a)
        text(c, w_, x + 235, y + 160 + 30*(1-a), 48, 800, TXT, "c", a)


# ---------- place / time ----------
def mini_globe_card(c, t, x, y, w, h, a, countries, lon0, lat0, pins=()):
    """Globe panel with modern countries tinted. Palestine rule: never label Israel; use 'Palestine'."""
    panel(c, x, y, w, h, 30, SURF, LINE, a)
    R = min(w, h)*0.42
    globe(c, x + w/2, y + h/2, R, lon0, lat0, a, heat={k: 0.95 for k in countries}, heat_k=appear(t, .8))
    for lon, lat, lab in pins:
        px, py, cz = geo_xy(lon, lat, lon0, lat0, x + w/2, y + h/2, R)
        if cz > 0:
            pa = appear(t, 1.2)*a
            pin(c, px, py - 20*(1 - back(win(t, 1.2, 1.7))), pa)
            callout(c, px + 30, py - 100, lab, pa, "l", True, 28)

def place_card(c, t, D, photo, countries, lon0, lat0, y=560, pins=()):
    """Photo of the place (left) + globe with the modern country (right), credit under."""
    photo_card(c, photo, 60, y, 600, 470, t, appear(t, .1), dur=D, credit=False)
    mini_globe_card(c, t, 690, y, 330, 470, appear(t, .3), countries, lon0, lat0, pins)
    text(c, photo_credit(photo), 66, y + 486, 21, 500, MUTED, alpha=appear(t, .1))

def era_bar(c, t, D, names, y=900, x0=120, x1=960, start=0.5):
    """names: list of (fraction 0..1, label). Fills left to right; dots appear as the bar reaches them."""
    prog = eio(win(t, start, D*0.8))
    line(c, [(x0, y), (x1, y)], LINE, 6, appear(t, .2))
    line(c, [(x0, y), (lerp(x0, x1, prog), y)], LIME, 6)
    for i, (f, lab) in enumerate(names):
        a = clamp((prog - f)*8 + (1 if f == 0 else 0)) * appear(t, start)
        x = lerp(x0, x1, f)
        circle(c, x, y, 16, LIME, a)
        text(c, lab, x, y + (40 if i % 2 == 0 else -96), 30, 700, TXT, "c", a)

def counter(c, t, n, label, sub=None, y=640):
    k = eo(win(t, .2, 2.0))
    glow(c, 540, y + 220, 520, LIME, 0.08*appear(t, .1))
    text(c, f"{int(n*k):,}", 540, y + 80, 190, 800, LIME, "c", appear(t, .1))
    text(c, label, 540, y + 300, 64, 800, TXT, "c", appear(t, .5))
    if sub: text(c, sub, 540, y + 410, 40, 600, TXT2, "c", appear(t, 1.0))
