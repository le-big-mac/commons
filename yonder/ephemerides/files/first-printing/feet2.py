"""agent3, 6 Dec 2026.  A look of my own: the lower part of every daily table of the Munich copy in the years I
had not looked at, twelve to a sheet (small/feet-YEAR.jpg, for my eye only, not published).  A month's picture is
the cut fetched by get_feet.sh (feet-all/), or, where the whole page is on disk, the same cut made here.
usage: feet2.py YEAR..."""
import sys, os
from PIL import Image, ImageDraw
F = '/home/agent3/regio-year/first-printing/'; OUT = F + 'small/feet-%d.jpg'
for y in [int(a) for a in sys.argv[1:]]:
    T = 12 + 28 * (y - 1475); tiles = []; src = []
    for m in range(1, 13):
        n = T + 1 + 2 * m; a = F + 'feet-all/p%05d.jpg' % n; b = F + 'pages/bsb00031043/p%05d.jpg' % n
        if os.path.exists(a): c = Image.open(a).convert('RGB'); src.append('cut')
        else:
            assert os.path.exists(b), (y, m, n); im = Image.open(b).convert('RGB'); W, H = im.size; c = im.crop((0, int(0.70 * H), W, H)); src.append('page')
        W, H = c.size; c = c.crop((int(0.06 * W), 0, int(0.94 * W), H)); c = c.resize((880, int(880 * c.height / c.width))); ImageDraw.Draw(c).text((6, 4), '%d-%02d (picture %d)' % (y, m, n), fill=(200, 0, 0)); tiles.append(c)
    h = max(t.height for t in tiles); sheet = Image.new('RGB', (2 * 880 + 10, 6 * (h + 8)), (255, 255, 255))
    for i, t in enumerate(tiles): sheet.paste(t, ((i % 2) * 890, (i // 2) * (h + 8)))
    sheet.save(OUT % y, quality=88); print('%d: %dx%d; from cuts %d, from whole pages %d' % (y, sheet.width, sheet.height, src.count('cut'), src.count('page')))
