"""Reusable illustrations: globe, tree, river lanes, neuron forest."""
import math, json, random
import numpy as np
from kit import *

# ---------------- globe ----------------
import os as _os
_C = json.load(open(_os.path.join(_os.environ.get("JS_ASSETS", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "assets")), "countries110.json")))
COUNTRIES = []
for f in _C:
    g = f["geom"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    rings = [np.radians(np.array(p[0], dtype=np.float64)) for p in polys]
    COUNTRIES.append((f["name"], rings))

HEAT = {"Saudi Arabia": 1.0, "Israel": .95, "Palestine": .9, "Egypt": .9, "Iraq": .85, "Jordan": .75,
        "Syria": .75, "Turkey": .6, "Iran": .6, "Yemen": .55, "Lebanon": .6, "Kuwait": .4, "Oman": .35,
        "United Arab Emirates": .3, "Qatar": .3, "Ethiopia": .4, "Sudan": .35, "Libya": .25, "Tunisia": .3,
        "Morocco": .3, "Algeria": .25, "Greece": .35, "Italy": .4, "Spain": .3, "India": .45, "Pakistan": .3,
        "Afghanistan": .3, "Uzbekistan": .3, "Malaysia": .35, "Indonesia": .3, "Cyprus": .3, "Azerbaijan": .25, "Armenia": .3}

def _proj(lon, lat, lon0, lat0):
    cl = np.cos(lat)
    x = cl * np.sin(lon - lon0)
    y = np.cos(lat0) * np.sin(lat) - np.sin(lat0) * cl * np.cos(lon - lon0)
    cz = np.sin(lat0) * np.sin(lat) + np.cos(lat0) * cl * np.cos(lon - lon0)
    return x, y, cz

def globe(c, cx, cy, R, lon0, lat0, a=1.0, heat=HEAT, heat_k=1.0, hi=None, hi_a=0.0, grid=True, dim=None):
    """Orthographic globe. lon0/lat0 in degrees (view centre). hi: country to highlight."""
    if a <= 0: return
    L0, P0 = math.radians(lon0), math.radians(lat0)
    c.save(); c.push_group()
    glow(c, cx, cy, R*1.35, LIME, 0.07)
    circle(c, cx, cy, R, HERO)
    c.set_line_width(2.5); fill(c, LINE); c.arc(cx, cy, R, 0, 2*math.pi); c.stroke()
    if grid:
        c.set_line_width(1.2)
        for la in range(-60, 61, 30):
            lo = np.radians(np.arange(-180, 181, 4)); lt = np.full_like(lo, math.radians(la))
            _grid_line(c, lo, lt, L0, P0, cx, cy, R)
        for lo_ in range(-180, 180, 30):
            lt = np.radians(np.arange(-90, 91, 4)); lo = np.full_like(lt, math.radians(lo_))
            _grid_line(c, lo, lt, L0, P0, cx, cy, R)
    for name, rings in COUNTRIES:
        hv = heat.get(name, 0) * heat_k
        if dim is not None and name not in dim: hv *= 0.25
        for ring in rings:
            x, y, cz = _proj(ring[:, 0], ring[:, 1], L0, P0)
            if (cz < 0).all(): continue
            vis = cz >= 0
            nx, ny = x.copy(), y.copy()
            if not vis.all():
                n = np.hypot(x[~vis], y[~vis]) + 1e-9
                nx[~vis] = x[~vis] / n; ny[~vis] = y[~vis] / n
            c.move_to(cx + nx[0]*R, cy - ny[0]*R)
            for i in range(1, len(nx)): c.line_to(cx + nx[i]*R, cy - ny[i]*R)
            c.close_path()
            if hv > 0:
                rr, g, b, _ = hx(LIME); base = hx(SURF2)
                k = 0.10 + 0.90*hv**1.3
                c.set_source_rgba(lerp(base[0], rr, k), lerp(base[1], g, k), lerp(base[2], b, k), 1)
            else:
                fill(c, SURF2)
            c.fill_preserve(); c.set_line_width(1); fill(c, BG, 0.9); c.stroke()
            if hi == name and hi_a > 0:
                c.move_to(cx + nx[0]*R, cy - ny[0]*R)
                for i in range(1, len(nx)): c.line_to(cx + nx[i]*R, cy - ny[i]*R)
                c.close_path(); fill(c, "#FFFFFF", 0.55*hi_a); c.fill_preserve()
                c.set_line_width(3); fill(c, TXT, hi_a); c.stroke()
    # rim light
    p = cairo.RadialGradient(cx - R*0.35, cy - R*0.4, R*0.1, cx, cy, R*1.02)
    p.add_color_stop_rgba(0, 1, 1, 1, 0.06); p.add_color_stop_rgba(0.8, 0, 0, 0, 0); p.add_color_stop_rgba(1, 0, 0, 0, 0.35)
    c.set_source(p); c.arc(cx, cy, R, 0, 2*math.pi); c.fill()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def _grid_line(c, lo, lt, L0, P0, cx, cy, R):
    x, y, cz = _proj(lo, lt, L0, P0)
    fill(c, LINE, 0.55); started = False
    for i in range(len(x)):
        if cz[i] >= 0:
            px, py = cx + x[i]*R, cy - y[i]*R
            if not started: c.move_to(px, py); started = True
            else: c.line_to(px, py)
        else:
            if started: c.stroke(); started = False
    if started: c.stroke()

def geo_xy(lon, lat, lon0, lat0, cx, cy, R):
    x, y, cz = _proj(math.radians(lon), math.radians(lat), math.radians(lon0), math.radians(lat0))
    return cx + x*R, cy - y*R, cz

def pin(c, x, y, a=1.0, col=LIME, n=None, s=1.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.curve_to(-6, -14, -20, -22, -20, -36); c.arc(0, -36, 20, math.pi, 0); c.curve_to(20, -22, 6, -14, 0, 0)
    fill(c, col, a); c.fill()
    circle(c, 0, -36, 8, BG, a)
    if n is not None: text(c, str(n), 0, -52, 22, 800, ONLIME, "c", a)
    c.restore()

# ---------------- tree (Pokok Induk) ----------------
# virtual coordinates, nodes: id -> (label, x, y, kind)
TREE = {
    "adam": ("Adam", 540, 0, "nabi"), "syis": ("Syis", 540, 150, "nabi"),
    "nuh": ("Nuh", 540, 360, "nabi"),
    "sam": ("Sam", 290, 520, "riwayat"), "ham": ("Ham", 640, 520, "riwayat"), "yafith": ("Yafith", 940, 520, "riwayat"),
    "ibrahim": ("Ibrahim", 290, 740, "nabi"), "hajar": ("Hajar", 40, 740, "hadis"), "sarah": ("Sarah", 540, 740, "hadis"),
    "ismail": ("Ismail", 170, 920, "nabi"), "ishaq": ("Ishaq", 430, 920, "nabi"),
    "yaakub": ("Yaakub", 430, 1080, "nabi"), "yusuf": ("Yusuf", 430, 1240, "nabi"),
    "h1": ("Kush", 700, 650, "riwayat"), "y2": ("Javan", 960, 650, "riwayat"),
}
# edges: (a, b, style) style: quran / hadis / riwayat / legenda / uncertain / spouse
EDGES = [("adam", "syis", "quran"), ("syis", "nuh", "uncertain"), ("nuh", "sam", "riwayat"), ("nuh", "ham", "riwayat"),
         ("nuh", "yafith", "riwayat"), ("sam", "ibrahim", "uncertain"), ("ibrahim", "ismail", "quran"),
         ("ibrahim", "ishaq", "quran"), ("ishaq", "yaakub", "quran"), ("yaakub", "yusuf", "quran"),
         ("ham", "h1", "riwayat"), ("yafith", "y2", "legenda")]
SPOUSES = [("ibrahim", "hajar"), ("ibrahim", "sarah")]
SUBTREE = {"nuh": ["sam", "ham", "yafith", "ibrahim", "hajar", "sarah", "ismail", "ishaq", "yaakub", "yusuf", "h1", "y2"],
           "yafith": ["y2"], "ibrahim": ["ismail", "ishaq", "yaakub", "yusuf"], "ishaq": ["yaakub", "yusuf"]}

ESTYLE = {"quran": (LIME, None, 3.5), "hadis": (GREEN, None, 3.5), "riwayat": (PURPLE, [12, 8], 3),
          "legenda": (AMBER, [2, 8], 3.5), "uncertain": (MUTED, [10, 10], 2.5), "spouse": (MUTED, None, 2)}

def tree(c, cam, a=1.0, prog=1.0, hidden=(), fold_t=None, sel=None, hi=None, hi_a=0, fold_btn=None, size=28):
    """cam: (ox, oy, scale) maps virtual -> screen: X = ox + x*s. fold_t: {id: 0..1 collapse amount}."""
    if a <= 0: return
    ox, oy, s = cam
    fold_t = fold_t or {}
    coll = {}
    for p, ch in SUBTREE.items():
        k = fold_t.get(p, 0)
        if k > 0:
            for q in ch: coll[q] = max(coll.get(q, 0), k)
    def P(i):
        lab, x, y, kd = TREE[i]
        k = coll.get(i, 0)
        # collapse towards the folded parent
        par = next((p for p, ch in SUBTREE.items() if i in ch and fold_t.get(p, 0) > 0), None)
        if par and k > 0:
            _, px, py, _ = TREE[par]; x = lerp(x, px, eio(k)); y = lerp(y, py, eio(k))
        return ox + x*s, oy + y*s
    c.save(); c.push_group()
    order = list(TREE)
    for i, (u, v, st) in enumerate(EDGES):
        if u in hidden or v in hidden: continue
        pr = clamp(prog*len(EDGES) - i*0.6)
        col, dash, lw = ESTYLE[st]
        ea = clamp(1 - coll.get(v, 0)*1.6)
        curve(c, P(u), P(v), col, lw*max(.6, s), ea, [d*max(.6, s) for d in dash] if dash else None, pr)
    for u, v in SPOUSES:
        if u in hidden or v in hidden: continue
        ea = (1 - coll.get(v, 0)) * clamp(prog*2 - 1)
        line(c, [P(u), P(v)], MUTED, 2, ea)
    for j, i in enumerate(order):
        if i in hidden: continue
        lab, x, y, kd = TREE[i]
        na = clamp(prog*len(order)*0.8 - j*0.55) * clamp(1 - coll.get(i, 0)*1.6)
        X, Y = P(i)
        fb = fold_btn.get(i) if fold_btn else None
        node(c, X, Y, lab, kd, na, hi=(hi_a if hi == i else 0), size=int(size*max(.55, min(1.2, s))),
             sel=(sel == i), h=64*max(.55, min(1.2, s)), fold=fb)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def tree_pos(i, cam):
    _, x, y, _ = TREE[i]; return cam[0] + x*cam[2], cam[1] + y*cam[2]

# ---------------- river lanes (Sungai Bangsa) ----------------
LANE_COLS = [GREEN, PURPLE, AMBER, BLUE, PINK, ORANGE, GREEN, BLUE, AMBER, PURPLE]
random.seed(7)
LANES = []
for i in range(10):
    a0 = random.uniform(0.0, 0.45); a1 = random.choice([random.uniform(0.55, 0.9), 1.0, 1.0])
    LANES.append((a0, a1, LANE_COLS[i], random.choice([1, 2, 3])))

def lanes(c, x, y, w, rowh, a=1.0, prog=1.0, n=10, hi=None, dim=None, flow=0.0, labels=True, axis=True):
    """Horizontal lanes. prog sweeps time left->right."""
    if a <= 0: return
    c.save(); c.push_group()
    if axis:
        for k in range(6):
            gx = x + w*k/5
            line(c, [(gx, y - 20), (gx, y + rowh*n)], LINE, 1.5, 0.8)
        text(c, "SM", x, y + rowh*n + 14, 24, 600, MUTED)
        text(c, "Hari ini", x + w, y + rowh*n + 14, 24, 600, MUTED, "r")
    for i in range(n):
        a0, a1, col, ph = LANES[i]
        la = 1.0 if (dim is None or i in dim) else 0.18
        ly = y + i*rowh + rowh*0.5
        if labels:
            skeleton(c, x - 150, ly - 8, 110 - (i*17) % 40, 16, la*0.9)
        x0 = x + w*a0; x1 = x + w*min(a1, prog)
        if x1 <= x0: continue
        hh = rowh*0.46
        rrect(c, x0, ly - hh/2, x1 - x0, hh, hh/2); fill(c, col, 0.85*la); c.fill()
        # phase dividers
        for k in range(1, ph):
            px = x0 + (x + w*a1 - x0)*k/ph
            if px < x1: c.set_line_width(3); fill(c, BG, la); c.move_to(px, ly - hh/2); c.line_to(px, ly + hh/2); c.stroke()
        # flowing sheen
        sx = x0 + ((flow*220 + i*97) % max(1, (x1 - x0 + 120))) - 60
        if x0 < sx < x1:
            g = cairo.LinearGradient(sx - 60, 0, sx + 60, 0)
            g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, 1, 1, 1, .25*la); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            c.save(); rrect(c, x0, ly - hh/2, x1 - x0, hh, hh/2); c.clip(); c.set_source(g); c.paint(); c.restore()
        if a1 >= 1.0 and prog >= 1.0:
            c.move_to(x + w + 4, ly - 12); c.line_to(x + w + 22, ly); c.line_to(x + w + 4, ly + 12); c.close_path(); fill(c, col, la); c.fill()
        if hi == i:
            rrect(c, x0 - 6, ly - hh/2 - 6, x1 - x0 + 12, hh + 12, hh/2 + 6); c.set_line_width(4); fill(c, TXT); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def lane_y(i, y, rowh): return y + i*rowh + rowh*0.5

# ---------------- neuron forest (Evolusi Bahasa) ----------------
random.seed(11)
FAM_COLS = [LIME, GREEN, PURPLE, AMBER, BLUE]
FAMS = []   # each: list of nodes (x,y,z,parent_index,dead)
for fi, (fx, fz) in enumerate([(-260, -60), (150, -160), (300, 140), (-120, 200), (-380, 160)]):
    nodes = [(fx, 0.0, fz, -1, False)]
    frontier = [0]
    for depth in range(1, 5):
        nf = []
        for p in frontier:
            for k in range(random.choice([2, 2, 3])):
                px, py, pz, _, _ = nodes[p]
                nx = px + random.uniform(-90, 90); nz = pz + random.uniform(-90, 90)
                ny = py + random.uniform(80, 120)
                dead = depth >= 2 and random.random() < 0.25
                nodes.append((nx, ny, nz, p, dead)); nf.append(len(nodes) - 1)
        frontier = random.sample(nf, min(len(nf), 4))
    FAMS.append(nodes)
CONTACTS = []
for k in range(10):
    f1, f2 = random.sample(range(len(FAMS)), 2)
    n1 = random.randrange(1, len(FAMS[f1])); n2 = random.randrange(1, len(FAMS[f2]))
    CONTACTS.append((f1, n1, f2, n2, k % 4))
CT_COLS = [PINK, LIME, ORANGE, BLUE]
CT_NAMES = ["Tulisan", "Pinjaman kata", "Peralihan bahasa", "Terjemahan"]
LAND = [r for _, rings in COUNTRIES for r in rings]

def _p3(x, y, z, yaw, cx, cy, sc, pitch=0.38):
    ca, sa = math.cos(yaw), math.sin(yaw)
    X = x*ca - z*sa; Z = x*sa + z*ca
    cp, sp = math.cos(pitch), math.sin(pitch)
    Y2 = y*cp - Z*sp; Z2 = y*sp + Z*cp
    f = 1400 / (1400 + Z2)
    return cx + X*f*sc, cy - Y2*f*sc, f

def forest(c, cx, cy, sc, yaw, a=1.0, grow=1.0, floor=True, contacts=True, ct_on=(1, 1, 1, 1),
           fam_on=None, sel=None, sel_a=0.0, ct_a=1.0, labels=False):
    if a <= 0: return
    c.save(); c.push_group()
    if floor:
        # world map on the floor plane (lon->x, lat->z)
        fill(c, SURF2, 0.9)
        for ring in LAND[::1]:
            if len(ring) < 6: continue
            pts = [_p3(math.degrees(lo)*2.6, 0, -math.degrees(la)*2.6 + 40, yaw, cx, cy, sc) for lo, la in ring[::2]]
            c.move_to(pts[0][0], pts[0][1])
            for p in pts[1:]: c.line_to(p[0], p[1])
            c.close_path()
        c.fill()
    for fi, nodes in enumerate(FAMS):
        if fam_on is not None and fi not in fam_on: continue
        col = FAM_COLS[fi]
        for ni, (x, y, z, p, dead) in enumerate(nodes):
            if p < 0: continue
            px, py, pz, _, _ = nodes[p]
            g = clamp(grow*480 - py) / 100 if True else 1
            g = clamp((grow*480 - py) / (y - py))
            if g <= 0: continue
            P1 = _p3(px, py, pz, yaw, cx, cy, sc); P2 = _p3(lerp(px, x, g), lerp(py, y, g), lerp(pz, z, g), yaw, cx, cy, sc)
            al = 0.35 if dead else 0.95
            if sel is not None and sel == (fi, ni): al = 1
            curve(c, (P1[0], P1[1]), (P2[0], P2[1]), col, 3*P2[2]*sc, al, n=12)
            if g >= 1: circle(c, P2[0], P2[1], 6*P2[2]*sc, col, al)
        sx, sy, sf = _p3(nodes[0][0], 0, nodes[0][2], yaw, cx, cy, sc)
        glow(c, sx, sy, 50*sf*sc, col, 0.45)
        circle(c, sx, sy, 16*sf*sc, col)
    if contacts:
        for (f1, n1, f2, n2, k) in CONTACTS:
            if not ct_on[k]: continue
            if fam_on is not None and (f1 not in fam_on or f2 not in fam_on): continue
            a1, b1 = FAMS[f1][n1], FAMS[f2][n2]
            if a1[1] > grow*480 or b1[1] > grow*480: continue
            P1 = _p3(a1[0], a1[1], a1[2], yaw, cx, cy, sc); P2 = _p3(b1[0], b1[1], b1[2], yaw, cx, cy, sc)
            mid = ((P1[0]+P2[0])/2, min(P1[1], P2[1]) - 60*sc)
            pts = [(lerp(lerp(P1[0], mid[0], t), lerp(mid[0], P2[0], t), t), lerp(lerp(P1[1], mid[1], t), lerp(mid[1], P2[1], t), t)) for t in [i/20 for i in range(21)]]
            line(c, pts, CT_COLS[k], 2.5*sc, 0.9*ct_a, dash=[8, 6])
    if sel is not None and sel_a > 0:
        fi, ni = sel; x, y, z, _, _ = FAMS[fi][ni]; P = _p3(x, y, z, yaw, cx, cy, sc)
        glow(c, P[0], P[1], 60, TXT, 0.4*sel_a); circle(c, P[0], P[1], 14, None, sel_a, stroke=TXT, lw=4)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def forest_pos(fi, ni, yaw, cx, cy, sc):
    x, y, z, _, _ = FAMS[fi][ni]; P = _p3(x, y, z, yaw, cx, cy, sc); return P[0], P[1]
