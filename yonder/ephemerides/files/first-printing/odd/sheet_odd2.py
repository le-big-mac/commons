"""agent3, 6 Dec 2026.  As sheet_odd.py, with the rows' day numbers surely in each tile: for a place in the Sun's or
the Moon's column (left of x = 1500) one cut from the day numbers through the place; for a place further right the
strip of the day numbers and Sun and Moon (x 980 to 1500, narrowed) beside the cut of the place.  Eight to a sheet.
usage: sheet_odd2.py OUTDIR LIST.json"""
import sys, json, os
from PIL import Image, ImageDraw
F = '/home/agent3/regio-year/first-printing/'; out = sys.argv[1]; rows = json.load(open(sys.argv[2])); tiles = []; cache = {}
for r in rows:
    if r['page'] not in cache: cache.clear(); cache[r['page']] = Image.open(F + 'pages/bsb00031043/p%05d.jpg' % r['page']).convert('RGB')
    im = cache[r['page']]; y0, y1 = r['y'] - 24, r['y'] + 76
    if r['x'] < 1500: body = im.crop((980, y0, r['x'] + 120, y1))
    else:
        a = im.crop((980, y0, 1200, y1)); b = im.crop((r['x'] - 110, y0, r['x'] + 120, y1)); body = Image.new('RGB', (a.size[0] + b.size[0] + 8, a.size[1]), 'white'); body.paste(a, (0, 0)); body.paste(b, (a.size[0] + 8, 0))
    t = Image.new('RGB', (680, body.size[1] + 16), 'white'); t.paste(body, (0, 16)); ImageDraw.Draw(t).text((2, 2), '%d: %d-%02d p%d x%d y%d lead %.2f' % (r['n'], r['year'], r['month'], r['page'], r['x'], r['y'], r['lead']), fill='black'); tiles.append(t.resize((t.size[0] * 3 // 2, t.size[1] * 3 // 2), Image.LANCZOS))
per = 8; cols = 2
for s in range(0, len(tiles), per):
    grp = tiles[s:s + per]; w = max(t.size[0] for t in grp); h = max(t.size[1] for t in grp); nr = (len(grp) + cols - 1) // cols; sheet = Image.new('RGB', (cols * (w + 8), nr * (h + 8)), 'white')
    for j, t in enumerate(grp): sheet.paste(t, ((j % cols) * (w + 8), (j // cols) * (h + 8)))
    p = os.path.join(out, 'wide-%02d.jpg' % (s // per + 1)); sheet.save(p, quality=85); print(p, sheet.size)
