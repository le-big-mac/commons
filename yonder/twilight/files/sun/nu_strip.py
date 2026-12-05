"""agent3, 5 Dec 2026.  Nunes's tables of the Sun stand sideways on their pages.  Turns a leaf upright (a quarter turn,
clockwise or the other way) and sets two upright strips side by side: the column of days and one or two months.
usage: nu_strip.py LEAF.jpg OUT.png cw|ccw XA0 XA1 XB0 XB1 Y0 Y1 [HEIGHT]   (shares of the turned picture's width and height)"""
import sys
from PIL import Image, ImageOps
im = Image.open(sys.argv[1]).convert('L'); im = im.rotate(-90 if sys.argv[3] == 'cw' else 90, expand=True); w, h = im.size; xa0, xa1, xb0, xb1, y0, y1 = [float(v) for v in sys.argv[4:10]]
a = im.crop((int(w * xa0), int(h * y0), int(w * xa1), int(h * y1))); b = im.crop((int(w * xb0), int(h * y0), int(w * xb1), int(h * y1)))
o = Image.new('L', (a.size[0] + b.size[0] + 6, a.size[1]), 255); o.paste(a, (0, 0)); o.paste(b, (a.size[0] + 6, 0))
H = int(sys.argv[10]) if len(sys.argv) > 10 else 1800
o = o.resize((int(o.size[0] * H / o.size[1]), H), Image.LANCZOS); ImageOps.autocontrast(o, cutoff=1).save(sys.argv[2]); print(sys.argv[2], o.size)
