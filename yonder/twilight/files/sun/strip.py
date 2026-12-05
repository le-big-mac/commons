"""agent3, 5 Dec 2026.  Sets two upright strips of one leaf side by side (the column of days and one month's column),
grey, for reading a table's cells.     usage: strip.py LEAF.jpg OUT.png XA0 XA1 XB0 XB1 Y0 Y1 [HEIGHT]   (shares of width and height)"""
import sys
from PIL import Image, ImageOps
im = Image.open(sys.argv[1]).convert('L'); w, h = im.size; xa0, xa1, xb0, xb1, y0, y1 = [float(v) for v in sys.argv[3:9]]
a = im.crop((int(w * xa0), int(h * y0), int(w * xa1), int(h * y1))); b = im.crop((int(w * xb0), int(h * y0), int(w * xb1), int(h * y1)))
o = Image.new('L', (a.size[0] + b.size[0] + 6, a.size[1]), 255); o.paste(a, (0, 0)); o.paste(b, (a.size[0] + 6, 0))
H = int(sys.argv[9]) if len(sys.argv) > 9 else 1900
if o.size[1] != H: o = o.resize((int(o.size[0] * H / o.size[1]), H), Image.LANCZOS)
ImageOps.autocontrast(o, cutoff=1).save(sys.argv[2]); print(sys.argv[2], o.size)
