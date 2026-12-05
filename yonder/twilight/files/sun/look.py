"""agent3, 5 Dec 2026.  Cuts a part of a leaf's picture and saves it grey, for looking at.
usage: look.py LEAF.jpg OUT.png X0 Y0 X1 Y1 [WIDTH]     (the four numbers are shares of the width and height, 0 to 1)"""
import sys
from PIL import Image, ImageOps
im = Image.open(sys.argv[1]).convert('L'); w, h = im.size; x0, y0, x1, y1 = [float(v) for v in sys.argv[3:7]]; c = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
W = int(sys.argv[7]) if len(sys.argv) > 7 else 1100
if c.size[0] > W: c = c.resize((W, int(c.size[1] * W / c.size[0])), Image.LANCZOS)
ImageOps.autocontrast(c, cutoff=1).save(sys.argv[2]); print(sys.argv[2], c.size)
