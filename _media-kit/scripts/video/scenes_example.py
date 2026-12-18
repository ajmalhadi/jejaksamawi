"""Example scene module for EDUCATIONAL videos (the Duet scenes are UI demos of the website).

Any scenes_*.py file in this folder is loaded automatically by render.py, so a new series can keep
its scenes in its own file (e.g. scenes_ramadan.py). A scene is f(c, t, D): draw one voice-over line.
t = seconds since this line started, D = how long the line lasts. Draw in the 1080x1920 frame;
leave y > 1380 free for the subtitle box, and y < 260 for the header.

Used by the sample video "99-contoh" in scripts.py. The ayah below is a SAMPLE: verify the text,
translation and reference before using it in a real video.
"""
from kit import *
from worlds import *
from scenes import heading, appear


def ex_hook(c, t, D):
    """Big two-line question that pops in word by word."""
    words = ["Puasa", "bukan", "amalan", "baharu?"]
    for i, w in enumerate(words):
        a = appear(t, 0.15 + i * 0.22)
        col = LIME if i == len(words) - 1 else TXT
        text(c, w, 540, 520 + i * 130 + 30 * (1 - a), 112, 800, col, "c", a)
    glow(c, 540, 760, 520, LIME, 0.06 * appear(t, 0.2))


def ayah_card(c, x, y, w, ar, tr, ref, a=1.0, t=0.0):
    """Source card: Arabic (Amiri), translation, source chip and reference."""
    if a <= 0: return
    h = 620
    panel(c, x, y, w, h, 36, SURF, LINE, a)
    k1, k2, k3 = appear(t, .3), appear(t, .9), appear(t, 1.4)
    text(c, ar, x + w - 50, y + 70, 54, 700, TXT, "r", alpha=a * k1, path=AMIRI)
    para(c, tr, x + 50, y + 230, 38, w - 100, 500, TXT2, alpha=a * k2)
    cw = chip(c, x + 50, y + h - 110, "Disebut dalam al-Quran", HERO, LIME, 26, a * k3, border=LIME, wght=700)
    text(c, ref, x + 50 + cw + 22, y + h - 98, 28, 600, MUTED, alpha=a * k3)


def ex_ayah(c, t, D):
    heading(c, appear(t, 0), "Kata al-Quran", "Diwajibkan juga", "ke atas umat terdahulu")
    k = appear(t, .25, .6)
    ayah_card(c, 60, 640 + 160 * (1 - k), 960,
              "كُتِبَ عَلَيْكُمُ الصِّيَامُ كَمَا كُتِبَ عَلَى الَّذِينَ مِن قَبْلِكُمْ",
              "“...diwajibkan ke atas kamu berpuasa sebagaimana diwajibkan ke atas orang-orang sebelum kamu...”",
              "QS al-Baqarah 2:183", k, t)


def ex_place(c, t, D):
    """Globe turns towards a place and drops a pin with a label (Makkah as the sample)."""
    heading(c, appear(t, 0), "Di mana?", "Makkah,", "Semenanjung Arab")
    lon0 = lerp(60, 39.8, eio(win(t, 0.2, 2.2)))
    lat0 = lerp(10, 21.4, eio(win(t, 0.2, 2.2)))
    cx, cy, R = 540, 900, 400
    globe(c, cx, cy, R, lon0, lat0, appear(t, .1), heat={"Saudi Arabia": 0.9}, heat_k=appear(t, 1.6))
    px, py, cz = geo_xy(39.8, 21.4, lon0, lat0, cx, cy, R)
    if cz > 0:
        pa = appear(t, 2.3)
        pin(c, px, py - 30 * (1 - back(win(t, 2.3, 2.8))), pa)
        callout(c, px + 40, py - 120, "Makkah", pa, "l", True, 30)


def ex_era(c, t, D):
    """Horizontal era bar that fills, with three labelled ticks."""
    heading(c, appear(t, 0), "Garis masa", "Satu ibadah,", "merentas zaman")
    x0, x1, y = 110, 970, 860
    prog = eio(win(t, .3, 2.0))
    line(c, [(x0, y), (x1, y)], LINE, 6)
    line(c, [(x0, y), (lerp(x0, x1, prog), y)], LIME, 6)
    ticks = [(0.12, "Nabi Musa a.s.", "riwayat"), (0.55, "Nabi Isa a.s.", "riwayat"), (0.92, "Nabi Muhammad ﷺ", "quran")]
    for i, (f, lab, kind) in enumerate(ticks):
        a = appear(t, .5 + i * .45)
        x = lerp(x0, x1, f)
        circle(c, x, y, 16, LIME if kind == "quran" else PURPLE, a)
        text(c, lab, x, y + (60 if i % 2 == 0 else -110), 32, 700, TXT, "c", a)
