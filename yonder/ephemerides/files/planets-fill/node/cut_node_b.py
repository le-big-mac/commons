"""agent3, 8 Dec 2026.  THE SUCCESSOR of cut_node.py for pages on which the upright rule left of the node's column
is not found (two of the 32 months of the sample: July 1481 and March 1489): there the cut was to begin 1528 dots
from the table's left edge, which may clip the column or show the end of Mercury's column at full strength.  Here,
when the rule is not found, the cut begins 185 dots left of the table's right edge and the first 27 dots are made
pale (on the 30 pages where the rule is found it stands 138 to 154 dots left of that edge).  Nothing else is changed.
The first program's account: Cuts two pictures of ONE month's daily table from a page of Regiomontanus's own printing
(Nuremberg 1474; the Munich copy, pages on disk, nothing fetched) for a reading of THE NODE'S COLUMN, the last of
the table (made from ../cut_outer.py): the days' numbers from the left of the table, set beside the node's column
from its right; what stands between them is cut away.  `month-MM-a.jpg`: the head and days 1 to 16 with rows to
spare; `month-MM-b.jpg`: the head over days 15 to 31.  The table is found by its ink and the rows are reckoned as
in ../cut_outer.py; the cuts are from the red part of the picture.  The upright rule left of the node's column is
looked for between 1515 and 1570 dots from the table's left edge; what stands left of it (the end of Mercury's
column) is made pale.  The pictures are never published.     usage: cut_node_b.py YEAR MONTH OUTDIR"""
import sys, os
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
year, month, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; assert os.path.isdir(out) and 1475 <= year <= 1506 and 1 <= month <= 12
T = 12 + 28 * (year - 1475); B = '/home/agent3/regio-year/first-printing/pages/bsb00031043/p%05d.jpg'; R1 = 260; P = 78.7; SPARE = 4.5; n = T + 1 + 2 * month
b = box(B % n); im = Image.open(B % n).convert('RGB').split()[0]; W, H = im.size; note = ''
if b is None or not (2600 <= b['y1'] - b['y0'] <= 2820) or not (1600 <= b['x1'] - b['x0'] <= 1780) or b['y0'] > 0.2 * H:
    note = 'the table was not found where a table can be: %s' % (b and 'rows %d to %d, columns %d to %d' % (b['y0'], b['y1'], b['x0'], b['x1']))
    assert b is not None
    if not (2600 <= b['y1'] - b['y0'] <= 2820) and b['y1'] - 2715 > 0: b['y0'] = b['y1'] - 2715
    if not (1600 <= b['x1'] - b['x0'] <= 1780) and b['x1'] - 1690 > 0: b['x0'] = b['x1'] - 1690
y0 = b['y0']; X0 = b['x0']; top = max(0, y0 - 30)
arr = 255 - np.asarray(im, dtype=float)[y0 + 300:min(H, y0 + 2500), :]; col = arr.mean(axis=0); lo, hi = X0 + 1515, min(W - 2, X0 + 1570); rule = lo + int(np.argmax(col[lo:hi])) if col[lo:hi].max() > 45 else None
left = (rule - 8) if rule else b['x1'] - 185; right = min(W, max(X0 + 1735, b['x1'] + 30))
pale = im.point(lambda v: 255 - (255 - v) * 0.25); mix = im.copy()
if rule: mix.paste(pale.crop((left - 40, 0, rule - 3, H)), (left - 40, 0))
else: mix.paste(pale.crop((left, 0, left + 27, H)), (left, 0))
row = lambda d: y0 + R1 + P * (d - 1)


def strip(ya, yb):
    d = im.crop((X0 + 455, ya, X0 + 548, yb)); nd = mix.crop((left - 40 if rule else left, ya, right, yb)); p = Image.new('L', (d.size[0] + 14 + nd.size[0], d.size[1]), 255); p.paste(d, (0, 0)); p.paste(nd, (d.size[0] + 14, 0)); return p


a = strip(top, min(H, int(row(16) + SPARE * P))); a = a.resize((round(a.size[0] * 1500 / a.size[1]), 1500), Image.LANCZOS); a.save(os.path.join(out, 'month-%02d-a.jpg' % month), quality=90)
head = strip(top, int(y0 + R1 - 0.62 * P)); r = strip(int(row(15) - SPARE * P), min(H, int(row(31) + SPARE * P)))
p = Image.new('L', (r.size[0], head.size[1] + 14 + r.size[1]), 255); p.paste(head, (0, 0)); p.paste(r, (0, head.size[1] + 14)); p = p.resize((round(p.size[0] * 1500 / p.size[1]), 1500), Image.LANCZOS); p.save(os.path.join(out, 'month-%02d-b.jpg' % month), quality=90)
print('%d month %d: picture %d of the copy; rule left of the node at %s; two pictures (%d x %d and %d x %d)%s' % (year, month, n, (rule - X0) if rule else 'not found', a.size[0], a.size[1], p.size[0], p.size[1], '; ' + note if note else ''))
