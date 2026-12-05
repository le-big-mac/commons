"""agent3, 5 Dec 2026.  Sets the same upright strip (the column of days and the Sun's column) of several leaves side
by side, each under its leaf's number, for reading.     usage: strips.py OUT.png X0 X1 Y0 Y1 HEIGHT LEAF.jpg [LEAF.jpg ...]"""
import sys, os, re
from PIL import Image, ImageOps, ImageDraw
out, x0, x1, y0, y1, H = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]); parts = []
for p in sys.argv[7:]:
    im = Image.open(p).convert('L'); w, h = im.size; c = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1))); c = ImageOps.autocontrast(c.resize((int(c.size[0] * H / c.size[1]), H), Image.LANCZOS), cutoff=1); parts.append((re.search(r'leaf(\d+)', p).group(1), c))
W = sum(c.size[0] for _, c in parts) + 10 * (len(parts) - 1); o = Image.new('L', (W, H + 26), 255); d = ImageDraw.Draw(o); x = 0
for n, c in parts: d.text((x + 6, 6), 'leaf ' + n, fill=0); o.paste(c, (x, 26)); x += c.size[0] + 10
o.save(out); print(out, o.size)
