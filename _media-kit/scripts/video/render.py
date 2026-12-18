"""Render a video: python3 render.py <video-key> [--preview t1,t2,...] [--timing timing.json]"""
import sys, os, json, subprocess, math
from multiprocessing import Pool
from kit import *
import scenes as S
from scripts import VIDEOS, est_dur, LEAD_IN, TAIL

ROOT = os.environ.get("JS_VIDEO_OUT", os.getcwd())  # build/, music/, final/ are created here
SRC = os.path.dirname(os.path.abspath(__file__))
ART = {"01-perkenalan": S.art_title_v1, "02-pokok-induk": S.art_title_tree, "03-peta-induk": S.art_title_globe,
       "04-sungai-bangsa": S.art_title_lanes, "05-evolusi-bahasa": S.art_title_forest,
       "06-bukan-kisah-nabi": S.art_title_tree}
import scenes_n as SN
import glob as _glob, importlib as _il
# Any extra scenes_*.py file next to this one is loaded too, so new videos can keep
# their scene functions in their own module (e.g. scenes_ramadan.py).
_MODS = [S, SN] + [_il.import_module(os.path.basename(p)[:-3]) for p in sorted(_glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "scenes_*.py")))
                   if os.path.basename(p) not in ("scenes_n.py",)]

def scene_fn(sid):
    for m in _MODS:
        f = getattr(m, sid, None)
        if f: return f
    raise KeyError(f"No scene function named {sid!r} in scenes*.py")

def art_fn(key):
    v = VIDEOS[key]
    if v.get("art"): return scene_fn(v["art"])
    return ART.get(key, S.art_title_v1)

def timeline(key, timing=None):
    v = VIDEOS[key]
    if timing:  # list of [start, end] of each spoken line, seconds, from the narrator's recording
        starts = [s for s, e in timing]; ends = [e for s, e in timing]
        lead = starts[0]
    else:
        lead = LEAD_IN; starts = []; ends = []; t = lead
        for _, txt in v["lines"]:
            d = est_dur(txt); starts.append(t); ends.append(t + d - 0.9); t += d
    segs = [("title", 0.0, lead, None)]
    for i, (sid, txt) in enumerate(v["lines"]):
        st = starts[i]; en = starts[i + 1] if i + 1 < len(starts) else ends[i] + TAIL
        segs.append((sid, st, en, (txt, starts[i], ends[i] + 0.35)))
    return segs, segs[-1][2]

def header(c, pill, a):
    if a <= 0: return
    logo(c, 56, 132, 84, a)
    text(c, "Jejak Samawi", 160, 148, 38, 800, TXT, alpha=a)
    w = text_w(pill, 28, 700) + 56
    c.save(); c.push_group()
    rrect(c, 1024 - w, 146, w, 54, 27); fill(c, HERO); c.fill_preserve(); c.set_line_width(2); fill(c, LIME); c.stroke()
    text(c, pill, 1024 - w/2, 157, 28, 700, LIME, "c")
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def subtitle(c, txt, a):
    if a <= 0: return
    ls = wrap(txt, 42, 900, 650)
    lh = 58; h = len(ls)*lh + 40; y = 1520 - h
    w = max(text_w(l, 42, 650) for l in ls) + 72
    c.save(); c.push_group()
    rrect(c, 540 - w/2, y, w, h, 28); fill(c, "#0E131A", 0.88); c.fill()
    for i, l in enumerate(ls):
        text(c, l, 540, y + 20 + i*lh, 42, 650, TXT, "c")
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def background(c, t):
    fill(c, BG); c.paint()
    glow(c, 900, 300, 700, LIME, 0.05); glow(c, 150, 1500, 700, PURPLE, 0.035)
    c.set_line_width(1); fill(c, LINE, 0.45)
    off = (t*6) % 60
    for x in range(0, W + 60, 60): c.move_to(x - off, 0); c.line_to(x - off, H); 
    c.stroke()
    for y in range(0, H + 60, 60): c.move_to(0, y + off); c.line_to(W, y + off)
    c.stroke()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hx(BG)[:3], 0.0); g.add_color_stop_rgba(0.7, *hx(BG)[:3], 0.0); g.add_color_stop_rgba(1, *hx(BG)[:3], 0.9)
    c.set_source(g); c.paint()

def draw_frame(key, segs, T, ft):
    v = VIDEOS[key]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    background(c, ft)
    for i, (sid, st, en, sub) in enumerate(segs):
        if not (st - 0.0 <= ft < en + 0.3): continue
        t = ft - st; D = en - st
        fin = eo(t / 0.35) if i > 0 else 1.0
        fout = 1 - eo((ft - en + 0.0) / 0.3) if ft > en else 1.0
        if i < len(segs) - 1 and ft > en: pass
        a = fin * fout
        if a <= 0: continue
        c.save(); c.push_group()
        dy = v.get("stage_dy", 0) if sid not in ("title", "cta") else 0
        c.translate(0, 26*(1 - fin) + dy)
        if sid == "title":
            S.s_title(c, t, D, v["title"], v.get("title_pill") or ("Perkenalan" if key.startswith("01") else "Cara guna"), art_fn(key))
        elif sid == "cta":
            S.s_cta(c, t, D)
        else:
            scene_fn(sid)(c, t, D)
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
        if sub and v.get("subs", True):
            txt, s0, s1 = sub
            sa = eo((ft - s0 + 0.15)/0.25) * (1 - eo((ft - s1)/0.25))
            if sid == "cta": sa *= 1
            subtitle(c, txt.replace(" (jeda)", ""), sa)
    # header: hidden on title and cta
    ha = 1.0
    if ft < segs[1][1] + 0.4: ha = eo((ft - segs[1][1]) / 0.4)
    if ft > segs[-1][1] - 0.1: ha = 1 - eo((ft - segs[-1][1] + 0.1) / 0.3)
    header(c, v["pill"], ha)
    # progress bar
    fill(c, LIME, 0.9*ha); rrect(c, 56, 236, (W - 112)*clamp(ft / T), 5, 2.5); c.fill()
    return surf

def render_chunk(args):
    key, segs, T, f0, f1, out = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        s = draw_frame(key, segs, T, f / FPS)
        p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()
    return out

def render(key, timing=None, workers=4):
    segs, T = timeline(key, timing)
    N = int(math.ceil(T * FPS))
    os.makedirs(f"{ROOT}/build/{key}", exist_ok=True)
    step = math.ceil(N / workers)
    jobs = [(key, segs, T, i, min(N, i + step), f"{ROOT}/build/{key}/part{k}.mp4") for k, i in enumerate(range(0, N, step))]
    with Pool(workers) as pool: parts = pool.map(render_chunk, jobs)
    lst = f"{ROOT}/build/{key}/parts.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    out = f"{ROOT}/build/{key}/silent.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    json.dump({"segs": segs, "T": T}, open(f"{ROOT}/build/{key}/timeline.json", "w"), indent=1)
    return out, T, segs

if __name__ == "__main__":
    key = sys.argv[1]
    timing = None
    if "--timing" in sys.argv: timing = json.load(open(sys.argv[sys.argv.index("--timing") + 1]))
    if "--preview" in sys.argv:
        segs, T = timeline(key, timing)
        ts = sys.argv[sys.argv.index("--preview") + 1]
        if ts == "mid": ts = ",".join(f"{(s + min(e, s + 2.6)) / 1 if False else s + min((e - s)*0.7, 3.0):.2f}" for _, s, e, _ in segs)
        os.makedirs(f"{ROOT}/preview", exist_ok=True)
        for x in ts.split(","):
            draw_frame(key, segs, T, float(x)).write_to_png(f"{ROOT}/preview/{key}_{float(x):06.2f}.png")
        print(T, len(segs))
    else:
        print(render(key, timing)[:2])
