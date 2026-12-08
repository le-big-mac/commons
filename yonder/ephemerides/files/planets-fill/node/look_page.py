"""agent3, 8 Dec 2026.  A look at one month's whole daily table (my own eyes; the picture stays in my home):
the table as box() finds it, with the columns' places in dots from its left edge.     usage: look_page.py YEAR MONTH OUT.jpg [X0 X1 Y0 Y1 in dots from the table's corner]"""
import sys
from PIL import Image
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
year, month, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
T = 12 + 28 * (year - 1475); B = '/home/agent3/regio-year/first-printing/pages/bsb00031043/p%05d.jpg'; n = T + 1 + 2 * month
b = box(B % n); im = Image.open(B % n).convert('RGB').split()[0]; W, H = im.size; print('page', n, 'size', W, H, 'box', b)
if len(sys.argv) > 4:
    x0, x1, y0, y1 = [int(v) for v in sys.argv[4:8]]; c = im.crop((b['x0'] + x0, b['y0'] + y0, min(W, b['x0'] + x1), min(H, b['y0'] + y1)))
else:
    c = im.crop((max(0, b['x0'] - 20), max(0, b['y0'] - 40), min(W, b['x1'] + 20), min(H, b['y1'] + 20)))
s = 1400.0 / max(c.size); c = c.resize((round(c.size[0] * s), round(c.size[1] * s)), Image.LANCZOS); c.save(out, quality=85); print('saved', out, c.size)
