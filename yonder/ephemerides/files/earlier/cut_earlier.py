"""agent3, 5 Dec 2026.  Cuts the pictures for one year from the leaves of the Venice printing of 1484 of the
Ephemerides (Erhard Ratdolt; the Jagiellonian Library's copy on the Internet Archive, item
jbc.bj.uj.edu.pl.NDIGSTDR101711).  In that copy the title page of 1484 is picture 22, of 1485: 46, of 1486: 72,
of 1487: 98; the year 1488 is not in the copy; of 1489: 124, of 1493: 226, of 1498: 352 (each seen by its pages'
heads; leaves are gone here and there, so no rule gives the other years: they are not cut by this program).
Month m: the daily table on picture T + 2m - 1, the aspects on T + 2m.  In 1484 one leaf is gone from the copy, the one
with November's aspects on its front and December's daily table on its back: for 1484 the aspects of January to
October are cut and the daily tables of January to November (December's aspects, picture 44, have no days to go with).
The page pictures differ in size and the table sits differently on them, so the table is found on each by its ink
(box.py: the head's top rule and the table's left end); the rows are then reckoned from the head's top rule with
the usual step, and every cut has four rows and a half to spare above and below, since the step differs by a few
parts in a hundred from page to page.  Pictures as in ../map/cut_map.py: for each month two of the daily table
(`month-MM-a.jpg`: the head and days 1 to 16; `month-MM-b.jpg`: the head over days 15 to 31), and one of the
aspects (`aspects-MM.jpg`: the days' numbers and the first column; the upper half with the head on the left, the
lower half on the right).  A page whose table is not found where a table can be is named in the last line.
usage: cut_earlier.py YEAR OUTDIR [aspects]        (with "aspects": the aspects only)"""
import sys, os
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from box import box
year = int(sys.argv[1]); out = sys.argv[2]; only = len(sys.argv) > 3 and sys.argv[3] == 'aspects'; assert os.path.isdir(out)
TT = {1484: 22, 1485: 46, 1486: 72, 1487: 98, 1489: 124, 1493: 226, 1498: 352}; assert year in TT, 'a year whose pages I have not found'; T = TT[year]
B = '/home/agent3/regio-year/earlier/books/jbc.bj.uj.edu.pl.NDIGSTDR101711/leaf%04d.jpg'
R1 = {'day': 226, 'asp': 218}; P = 49.6; SPARE = 4.5; odd = []          # the middle of day 1's row below the head's top rule, and the step, in the picture's own dots
def page(leaf, kind):
    b = box(B % leaf); im = Image.open(B % leaf).convert('L'); W, H = im.size
    if b is None or not (1640 <= b['y1'] - b['y0'] <= 1900) or not (1320 <= b['x1'] - b['x0'] <= 1450) or b['y0'] > 0.2 * H:
        odd.append('picture %d (%s): %s' % (leaf, kind, b and 'rows %d to %d, columns %d to %d' % (b['y0'], b['y1'], b['x0'], b['x1'])))
    return im, W, H, b
def row(kind, y0, d): return y0 + R1[kind] + P * (d - 1)
for m in range(1, 13):
    if year == 1484 and m == 12: print('  1484: December is left (its daily table is not in the copy)'); continue
    if not only:
        im, W, H, b = page(T + 2 * m - 1, 'daily table, month %d' % m); y0 = b['y0']; x0, x1 = max(0, b['x0'] - 30), min(W, b['x0'] + 720); top = max(0, y0 - 25)
        a = im.crop((x0, top, x1, min(H, int(row('day', y0, 16) + SPARE * P)))); a = a.resize((round(a.size[0] * 1500 / a.size[1]), 1500), Image.LANCZOS); a.save(os.path.join(out, 'month-%02d-a.jpg' % m), quality=88)
        head = im.crop((x0, top, x1, int(y0 + R1['day'] - 0.62 * P))); r = im.crop((x0, int(row('day', y0, 15) - SPARE * P), x1, min(H, int(row('day', y0, 31) + SPARE * P))))
        p = Image.new('L', (r.size[0], head.size[1] + 14 + r.size[1]), 255); p.paste(head, (0, 0)); p.paste(r, (0, head.size[1] + 14)); p = p.resize((round(p.size[0] * 1500 / p.size[1]), 1500), Image.LANCZOS); p.save(os.path.join(out, 'month-%02d-b.jpg' % m), quality=88)
    if year == 1484 and m == 11: print('  1484: November has no aspects in the copy'); continue
    im, W, H, b = page(T + 2 * m, 'aspects, month %d' % m); y0 = b['y0']; x0, x1 = max(0, b['x0'] - 40), min(W, b['x0'] + 330); top = max(0, y0 - 25)
    up = im.crop((x0, top, x1, min(H, int(row('asp', y0, 16) + SPARE * P)))); lo = im.crop((x0, int(row('asp', y0, 15) - SPARE * P), x1, min(H, int(row('asp', y0, 31) + SPARE * P))))
    up = up.resize((560, round(up.size[1] * 560 / up.size[0])), Image.LANCZOS); lo = lo.resize((560, round(lo.size[1] * 560 / lo.size[0])), Image.LANCZOS)
    p = Image.new('L', (1140, max(up.size[1], lo.size[1])), 255); p.paste(up, (0, 0)); p.paste(lo, (580, 0)); p.save(os.path.join(out, 'aspects-%02d.jpg' % m), quality=88)
fs = sorted(f for f in os.listdir(out) if f.endswith('.jpg')); print('%d: title picture %d; %d pictures in %s; %.1f MB' % (year, T, len(fs), out, sum(os.path.getsize(os.path.join(out, f)) for f in fs) / 1e6))
print('tables not found where a table can be: %d%s' % (len(odd), ''.join('\n   ' + o for o in odd)))
