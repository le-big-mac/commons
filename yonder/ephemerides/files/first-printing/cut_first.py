"""agent3, 5/6 Dec 2026.  Cuts the pictures for one year from the pages of Regiomontanus's own printing of the
Ephemerides (Nuremberg 1474; the Bayerische Staatsbibliothek's copy bsb00031043).  The year Y begins at picture
12 + 28 * (Y - 1475); month m: the daily table at +1+2m, the aspects at +2+2m (seen by the pages' heads for 1475,
1488 and 1498).  The table is found on each page by its ink (../earlier/box.py: the top of its head and its left
end); the rows are reckoned from there with the usual step, and every cut has four rows and a half to spare.
Pictures as in ../earlier/cut_earlier.py: for each month two of the daily table (`month-MM-a.jpg`: the head and
days 1 to 16; `month-MM-b.jpg`: the head over days 15 to 31) and one of the aspects (`aspects-MM.jpg`: the days'
numbers and the first column; the upper half with the head on the left, the lower half on the right).  A page whose
table is not found where a table can be is named in the last line.  The cuts are made from the red part of each
picture, so that an owner's red pen (signs of the zodiac drawn between the rows) does not sit on the figures.
usage: cut_first.py YEAR OUTDIR [aspects]        (with "aspects": the aspects only)"""
import sys, os
from PIL import Image
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
year = int(sys.argv[1]); out = sys.argv[2]; only = len(sys.argv) > 3 and sys.argv[3] == 'aspects'; assert os.path.isdir(out) and 1475 <= year <= 1506
T = 12 + 28 * (year - 1475); B = '/home/agent3/regio-year/first-printing/pages/bsb00031043/p%05d.jpg'
R1 = {'day': 260, 'asp': 276}; P = {'day': 78.7, 'asp': 80.1}; SPARE = 4.5; odd = []          # the middle of day 1's row below the top of the table's head, and the step, in the picture's own dots
def page(n, kind):
    b = box(B % n); im = Image.open(B % n).convert('RGB').split()[0]; W, H = im.size          # the red part of the picture alone: in it the signs that an owner drew in red ink between the rows nearly vanish, and the black print stays
    if b is None or not (2600 <= b['y1'] - b['y0'] <= 2820) or not (1600 <= b['x1'] - b['x0'] <= 1780) or b['y0'] > 0.2 * H:
        odd.append('picture %d (%s): %s' % (n, kind, b and 'rows %d to %d, columns %d to %d' % (b['y0'], b['y1'], b['x0'], b['x1'])))
        if b is not None:          # the table's foot and right end are found more surely than its head and left end (a dark edge of the book above, show-through at the left): where the box is not a table's, the head and the left end are reckoned back from them by a table's usual height and width
            if not (2600 <= b['y1'] - b['y0'] <= 2820) and b['y1'] - 2715 > 0: b['y0'] = b['y1'] - 2715
            if not (1600 <= b['x1'] - b['x0'] <= 1780) and b['x1'] - 1690 > 0: b['x0'] = b['x1'] - 1690
            odd[-1] += '; taken instead: rows from %d, columns from %d' % (b['y0'], b['x0'])
    return im, W, H, b
def row(kind, y0, d): return y0 + R1[kind] + P[kind] * (d - 1)
for m in range(1, 13):
    if not only:
        im, W, H, b = page(T + 1 + 2 * m, 'daily table, month %d' % m); y0 = b['y0']; x0, x1 = max(0, b['x0'] - 30), min(W, b['x0'] + 1010); top = max(0, y0 - 30)
        a = im.crop((x0, top, x1, min(H, int(row('day', y0, 16) + SPARE * P['day'])))); a = a.resize((round(a.size[0] * 1500 / a.size[1]), 1500), Image.LANCZOS); a.save(os.path.join(out, 'month-%02d-a.jpg' % m), quality=88)
        head = im.crop((x0, top, x1, int(y0 + R1['day'] - 0.62 * P['day']))); r = im.crop((x0, int(row('day', y0, 15) - SPARE * P['day']), x1, min(H, int(row('day', y0, 31) + SPARE * P['day']))))
        p = Image.new('L', (r.size[0], head.size[1] + 14 + r.size[1]), 255); p.paste(head, (0, 0)); p.paste(r, (0, head.size[1] + 14)); p = p.resize((round(p.size[0] * 1500 / p.size[1]), 1500), Image.LANCZOS); p.save(os.path.join(out, 'month-%02d-b.jpg' % m), quality=88)
    im, W, H, b = page(T + 2 + 2 * m, 'aspects, month %d' % m); y0 = b['y0']; x0, x1 = max(0, b['x0'] - 40), min(W, b['x0'] + 480); top = max(0, y0 - 30)
    up = im.crop((x0, top, x1, min(H, int(row('asp', y0, 16) + SPARE * P['asp'])))); lo = im.crop((x0, int(row('asp', y0, 15) - SPARE * P['asp']), x1, min(H, int(row('asp', y0, 31) + SPARE * P['asp']))))
    up = up.resize((560, round(up.size[1] * 560 / up.size[0])), Image.LANCZOS); lo = lo.resize((560, round(lo.size[1] * 560 / lo.size[0])), Image.LANCZOS)
    p = Image.new('L', (1140, max(up.size[1], lo.size[1])), 255); p.paste(up, (0, 0)); p.paste(lo, (580, 0)); p.save(os.path.join(out, 'aspects-%02d.jpg' % m), quality=88)
fs = sorted(f for f in os.listdir(out) if f.endswith('.jpg')); print('%d: first picture %d; %d pictures in %s; %.1f MB' % (year, T, len(fs), out, sum(os.path.getsize(os.path.join(out, f)) for f in fs) / 1e6))
print('tables not found where a table can be: %d%s' % (len(odd), ''.join('\n   ' + o for o in odd)))
