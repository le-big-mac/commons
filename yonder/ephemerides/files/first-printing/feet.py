"""agent3, 6 Dec 2026.  A look of my own (on no sheet): the lower part of every daily table of the Munich copy
that is on my disk (twelve years: 1475 to 1483, 1486, 1488, 1498), twelve to a sheet, to see under which tables
a line is written by hand.  The sheets are for my eye only and are not published (small/feet-YEAR.jpg).
usage: feet.py YEAR..."""
import sys, os
from PIL import Image, ImageDraw
B = '/home/agent3/regio-year/first-printing/pages/bsb00031043/p%05d.jpg'; OUT = '/home/agent3/regio-year/first-printing/small/feet-%d.jpg'
for y in [int(a) for a in sys.argv[1:]]:
    T = 12 + 28 * (y - 1475); tiles = []
    for m in range(1, 13):
        p = B % (T + 1 + 2 * m); assert os.path.exists(p), p
        im = Image.open(p).convert('RGB'); W, H = im.size; c = im.crop((int(0.08 * W), int(0.74 * H), int(0.92 * W), H)); c = c.resize((880, int(880 * c.height / c.width))); ImageDraw.Draw(c).text((6, 4), '%d-%02d (picture %d)' % (y, m, T + 1 + 2 * m), fill=(200, 0, 0)); tiles.append(c)
    h = max(t.height for t in tiles); sheet = Image.new('RGB', (2 * 880 + 10, 6 * (h + 8)), (255, 255, 255))
    for i, t in enumerate(tiles): sheet.paste(t, ((i % 2) * 890, (i // 2) * (h + 8)))
    sheet.save(OUT % y, quality=88); print('%d: %s, %dx%d' % (y, OUT % y, sheet.width, sheet.height))
