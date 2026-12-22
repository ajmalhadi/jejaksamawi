"""Illustration (not a photo): a clay tablet carrying the 30 Ugaritic letters in their attested order.
Writes an RGBA PNG. python3 make_ugarit_tablet.py <out.png>
Height map (pillow-shaped tablet + clay noise + pressed wedges) lit from the upper left.
"""
import os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "..", "assets", "fonts", "NotoSansUgaritic-Regular.ttf")
W, H, rng = 1000, 1240, np.random.default_rng(7)


def noise(scale, amp):
    n = rng.normal(size=(H // scale + 2, W // scale + 2)).astype(np.float32)
    return cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC) * amp


# tablet outline: superellipse with a slightly uneven edge
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
u, v = (x - W / 2) / (W / 2 - 50), (y - H / 2) / (H / 2 - 50)
r = (np.abs(u) ** 5 + np.abs(v) ** 5) ** (1 / 5) + noise(90, 0.012) + noise(22, 0.004)
inside = np.clip((1 - r) * 180, 0, 1)
dome = 95 * np.sqrt(np.clip(1 - np.clip(r, 0, 1) ** 5, 0, 1))
clay = noise(60, 2.2) + noise(18, 0.9) + noise(5, 0.45) + noise(2, 0.28)

# letters
mask = Image.new("L", (W, H), 0)
d, f = ImageDraw.Draw(mask), ImageFont.truetype(FONT, 124)
for i in range(30):
    cx, cy = 178 + (i % 5) * 161, 190 + (i // 5) * 172
    ch = chr(0x10380 + i)
    b = f.getbbox(ch)
    d.text((cx - (b[0] + b[2]) / 2 + rng.uniform(-5, 5), cy - (b[1] + b[3]) / 2 + rng.uniform(-5, 5)), ch, font=f, fill=255)
m = (np.array(mask) > 100).astype(np.uint8)
dist = cv2.distanceTransform(m, cv2.DIST_L2, 5)
press = cv2.GaussianBlur(np.minimum(dist, 13) * 1.35 + (m * 3.0).astype(np.float32), (0, 0), 1.3)
for ry in range(1, 6):                              # faint ruling lines between the rows
    yy = 104 + ry * 172 + 6 * np.sin(x[0] / 210)
    press += 1.6 * np.exp(-((y - yy) ** 2) / 5) * (np.abs(u) < 0.9)

z = dome + clay - press
gx, gy = cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3) / 8
nz = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1)
L = np.array([-0.62, -0.55, 0.56]); L /= np.linalg.norm(L)
lit = np.clip((-gx * L[0] - gy * L[1] + L[2]) * nz, 0, 1)
occl = 1 - np.clip(press / 22, 0, 0.45)
shade = (0.22 + 0.95 * lit) * occl
tone = 1 + noise(120, 0.05) + noise(12, 0.02)
rgb = np.stack([c * shade * tone for c in (206, 160, 112)], -1)
Image.fromarray(np.dstack([np.clip(rgb, 0, 255), inside * 255]).astype(np.uint8), "RGBA").save(sys.argv[1])
