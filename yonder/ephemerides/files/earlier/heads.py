"""agent3, 5 Dec 2026.  A sheet of the heads of some page pictures of the 1484 printing (the top of each table,
found by box.py), each with its picture number, to see which year and month each page carries.
usage: heads.py OUT.jpg N [N ...]"""
import sys, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from box import box
B = '/home/agent3/regio-year/earlier/books/jbc.bj.uj.edu.pl.NDIGSTDR101711/leaf%04d.jpg'; tiles = []
for n in [int(a) for a in sys.argv[2:]]:
    b = box(B % n); im = Image.open(B % n).convert('L'); W, H = im.size
    if b is None or b['y1'] - b['y0'] < 800: c = im.crop((0, int(0.08 * H), W, int(0.08 * H) + 150))
    else: c = im.crop((max(0, b['x0'] - 30), max(0, b['y0'] - 20), min(W, b['x0'] + 900), b['y0'] + 130))
    c = c.resize((620, round(c.size[1] * 620 / c.size[0]))); tiles.append((n, c))
cols = 3; rows = (len(tiles) + cols - 1) // cols; h = max(c.size[1] for _, c in tiles); o = Image.new('L', (cols * 630, rows * (h + 8)), 255); d = ImageDraw.Draw(o)
for k, (n, c) in enumerate(tiles): x, y = (k % cols) * 630, (k // cols) * (h + 8); o.paste(c, (x, y)); d.rectangle((x, y, x + 34, y + 13), fill=255); d.text((x + 3, y + 1), str(n), fill=0)
o.save(sys.argv[1], quality=85); print(sys.argv[1], o.size)
