"""agent3, 6 Dec 2026.  For the sheet expectations-venice-cells.md: cuts, for every cell in which the Munich copy's
figure is altered, a band of rows around its day from the leaf of Ratdolt's Venice printing of 1484 (the Kraków
copy's scan; the leaf found as T + 2m - 1 with the year's first picture T taken from the scan's own text), and for
the planets' cells also from his Augsburg printing of 1488; across the whole table, enlarged.  The bands are named
band-NN.jpg in OUT with no word of what is sought; key.json (written beside OUT, not in it) says which cell each
is, which body's numbers are asked for, and the figure the Munich copy now has.  Pictures of scans: not published.
usage: venice_cells.py OUT KEY.json"""
import sys, os, json
from PIL import Image
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
out, keyp = sys.argv[1], sys.argv[2]; assert os.path.isdir(out) and not os.listdir(out)
VB = '/home/agent3/regio-year/earlier/books/jbc.bj.uj.edu.pl.NDIGSTDR101711/leaf%04d.jpg'; AB = '/home/agent3/columbus-season/books/ita-bnc-in2-00000948-001/leaf%04d.jpg'
VT = {1485: 46, 1486: 72, 1489: 124, 1490: 150, 1491: 176, 1492: 200, 1493: 226, 1494: 252, 1495: 278, 1499: 378, 1500: 402, 1501: 426, 1502: 452, 1503: 478, 1504: 504}
MOON = [(1489, 4, 6, 'degrees', 24), (1489, 11, 2, 'degrees', 14), (1490, 12, 5, 'minutes', 54), (1491, 6, 26, 'degrees', 14), (1492, 4, 19, 'degrees', 4), (1492, 10, 27, 'minutes', 48), (1492, 12, 28, 'degrees', 14), (1493, 4, 3, 'minutes', 42), (1493, 5, 9, 'degrees', 4), (1493, 6, 29, 'degrees', 14),
        (1494, 10, 1, 'minutes', 49), (1499, 11, 20, 'degrees', 4), (1503, 2, 7, 'degrees', 14), (1503, 7, 18, 'minutes', 40), (1504, 1, 11, 'minutes', 54), (1504, 3, 13, 'degrees', 24)]
JAN = [(1502, 1, 3, 'minutes', 56), (1502, 1, 4, 'minutes', 46)]          # as the Augsburg printing has them
PLANETS = [(1485, 3, 28, 5, 'minutes', 48), (1486, 11, 25, 4, 'minutes', 44), (1486, 11, 26, 4, 'degrees', 14), (1489, 8, 7, 6, 'minutes', 40), (1490, 7, 23, 5, 'degrees', 24), (1493, 2, 5, 4, 'minutes', 41), (1493, 9, 29, 5, 'degrees', 14), (1493, 10, 5, 8, 'minutes', 46), (1495, 4, 1, 7, 'minutes', 46), (1500, 2, 17, 7, 'minutes', 46), (1501, 11, 27, 5, 'minutes', 48)]
assert (len(MOON), len(JAN), len(PLANETS)) == (16, 2, 11)
jobs = [('venice', y, m, d, 2, part, v, 'moon') for y, m, d, part, v in MOON] + [('venice', 1502, 1, 3, 2, 'minutes', 56, 'january 1502'), ('venice', 1502, 1, 4, 2, 'minutes', 46, 'january 1502')] + [('venice', y, m, d, k, part, v, 'planets') for y, m, d, k, part, v in PLANETS] + [('augsburg', y, m, d, k, part, v, 'planets') for y, m, d, k, part, v in PLANETS if y >= 1489]
DIM = lambda y, m: 31 if m in (1, 3, 5, 7, 8, 10, 12) else 30 if m != 2 else 29 if y % 4 == 0 else 28
key = {}; n = 0          # two cells of one body on neighbouring days of one leaf share a band (January 1502; November 1486)
for pr, y, m, d, k, part, v, kind in jobs:
    leaf = (VT[y] if pr == 'venice' else 451 - 28 * (1504 - y)) + 2 * m - 1
    days = [x for x in (d - 1, d, d + 1) if 1 <= x <= DIM(y, m)]
    same = [b for b, e in key.items() if e['printing'] == pr and e['leaf'] == leaf and abs(e['cells'][0]['day'] - d) <= 1 and e['body'] == k]
    if same:
        e = key[same[0]]; e['cells'].append({'year': y, 'month': m, 'day': d, 'part': part, 'munich_now': v, 'kind': kind}); e['days'] = sorted(set(e['days']) | set(days)); continue
    p = (VB if pr == 'venice' else AB) % leaf
    if not os.path.exists(p): n += 1; key['%02d' % n] = {'printing': pr, 'leaf': leaf, 'body': k, 'days': days, 'cells': [{'year': y, 'month': m, 'day': d, 'part': part, 'munich_now': v, 'kind': kind}], 'cut': None, 'why': 'the leaf is not on disk'}; print('band %02d: %s leaf %d NOT ON DISK' % (n, pr, leaf)); continue
    im = Image.open(p).convert('L'); W, H = im.size; why = None
    if pr == 'venice':
        b = box(p)
        if b is None or not (1640 <= b['y1'] - b['y0'] <= 1900) or b['y0'] > 0.2 * H: why = 'the table was not found where a table can be: %s' % (b,); y0, x0, x1 = 0.105 * H, 0.14 * W, 0.92 * W
        else: y0, x0, x1 = b['y0'], b['x0'], b['x1']
        mid = lambda r: y0 + 226 + 49.6 * (r - 1); c = im.crop((int(max(0, x0 - 30)), int(max(0, mid(d - 3) - 25)), int(min(W, x1 + 30)), int(min(H, mid(d + 3) + 25)))); s = 1.3
    else:
        c = im.crop((int(0.16 * W), int(max(0, 1471 + 110 * (d - 5))), int(0.985 * W), int(min(H, 1471 + 110 * (d + 4))))); s = 0.5
    c = c.resize((int(c.size[0] * s), int(c.size[1] * s)), Image.LANCZOS); n += 1; f = 'band-%02d.jpg' % n; c.save(os.path.join(out, f), quality=88)
    key['%02d' % n] = {'printing': pr, 'leaf': leaf, 'body': k, 'days': days, 'cells': [{'year': y, 'month': m, 'day': d, 'part': part, 'munich_now': v, 'kind': kind}], 'cut': f, 'why': why}
    print('band %02d: %s %d-%02d leaf %d, days %s, body %d; %dx%d%s' % (n, pr, y, m, leaf, days, k, c.size[0], c.size[1], '' if not why else '; ' + why))
json.dump(key, open(keyp, 'w'), indent=1); print('bands: %d; cells: %d' % (len(key), sum(len(e['cells']) for e in key.values())))
