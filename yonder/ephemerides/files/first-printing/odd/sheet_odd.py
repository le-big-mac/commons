"""agent3, 6 Dec 2026.  For my look: every place that find_odd2.py kept, cut in colour from its page, with the
strip of the day's numbers of the same rows set beside it, many to a sheet, in the order of the pages.  Each tile's
label: its number in the list, year-month, the picture's number.  Pictures of the scans: not published.
usage: sheet_odd.py OUTDIR MINLEAD ALL-*.json"""
import sys, json, os
from PIL import Image, ImageDraw
F = '/home/agent3/regio-year/first-printing/'; out = sys.argv[1]; minlead = float(sys.argv[2]); rows = []
for f in sys.argv[3:]:
    for p, rs in json.load(open(f)).items(): rows += rs
rows = sorted((r for r in rows if r['lead'] >= minlead), key=lambda r: (r['page'], r['y'], r['x']))
for i, r in enumerate(rows, 1):
    k = (r['page'] - 13) // 28; r['n'] = i; r['year'] = 1475 + k; r['month'] = (r['page'] - 13 - 28 * k) // 2
json.dump(rows, open(os.path.join(out, 'list.json'), 'w'), indent=0); print('places kept with a lead of %.2f or more: %d on %d pages' % (minlead, len(rows), len(set(r['page'] for r in rows))))
tiles = []; cache = {}
for r in rows:
    if r['page'] not in cache: cache.clear(); cache[r['page']] = Image.open(F + 'pages/bsb00031043/p%05d.jpg' % r['page']).convert('RGB')
    im = cache[r['page']]; y0, y1 = r['y'] - 22, r['y'] + 74; a = im.crop((1060, y0, 1150, y1)); b = im.crop((r['x'] - 70, y0, r['x'] + 100, y1)); t = Image.new('RGB', (a.size[0] + b.size[0] + 6, a.size[1] + 16), 'white'); t.paste(a, (0, 16)); t.paste(b, (a.size[0] + 6, 16))
    ImageDraw.Draw(t).text((2, 2), '%d: %d-%02d p%d x%d %.2f' % (r['n'], r['year'], r['month'], r['page'], r['x'], r['lead']), fill='black'); t = t.resize((t.size[0] * 2, t.size[1] * 2), Image.LANCZOS); tiles.append(t)
per = 15; cols = 3
for s in range(0, len(tiles), per):
    grp = tiles[s:s + per]; w = max(t.size[0] for t in grp); h = max(t.size[1] for t in grp); nr = (len(grp) + cols - 1) // cols; sheet = Image.new('RGB', (cols * (w + 8), nr * (h + 8)), 'white')
    for j, t in enumerate(grp): sheet.paste(t, ((j % cols) * (w + 8), (j // cols) * (h + 8)))
    p = os.path.join(out, 'sheet-%02d.jpg' % (s // per + 1)); sheet.save(p, quality=85); print(p, sheet.size)
