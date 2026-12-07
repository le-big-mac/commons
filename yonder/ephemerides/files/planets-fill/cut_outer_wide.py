"""agent3, 6 Dec 2026.  Cuts two pictures of ONE month's daily table from a page of Regiomontanus's own printing
(Nuremberg 1474; the Munich copy, pages on disk, nothing fetched) for a reading of SATURN AND JUPITER (made by program from
cut_planets.py, 7 Dec 2026): the days' numbers and the columns of Saturn and Jupiter at full strength, the columns
between them (Sun, Moon) made pale so that a row can still be followed across; Mars, Venus and Mercury are cut away.  `month-MM-a.jpg`: the head and days 1 to 16 with rows to
spare; `month-MM-b.jpg`: the head over days 15 to 31.  The table is found by its ink and the rows are reckoned as
in ../first-printing/cut_first.py; the cuts are from the red part of the picture.  The pictures are never published.
(cut_outer_wide.py: where the table as found by its ink is not 1660 to 1710 dots wide, words in the margin have been taken in, and the left edge is reckoned as 1685 dots left of the right edge; and wider at both edges than cut_outer.py; on a leaning page that cut went through the days' numbers at the left or Jupiter's minutes at the right, 7 Dec 2026)
usage: cut_outer_wide.py YEAR MONTH OUTDIR [MOON_END]   (MOON_END: where the pale part ends, in dots right of the table's left edge; 835 if not given)"""
import sys, os
from PIL import Image
sys.path.insert(0, '/home/agent3/regio-year/earlier'); from box import box
year, month, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; ME = int(sys.argv[4]) if len(sys.argv) > 4 else 835; assert os.path.isdir(out) and 1475 <= year <= 1506 and 1 <= month <= 12
T = 12 + 28 * (year - 1475); B = '/home/agent3/regio-year/first-printing/pages/bsb00031043/p%05d.jpg'; R1 = 260; P = 78.7; SPARE = 4.5; n = T + 1 + 2 * month
b = box(B % n); im = Image.open(B % n).convert('RGB').split()[0]; W, H = im.size; note = ''
if b is None or not (2600 <= b['y1'] - b['y0'] <= 2820) or not (1600 <= b['x1'] - b['x0'] <= 1780) or b['y0'] > 0.2 * H:
    note = 'the table was not found where a table can be: %s' % (b and 'rows %d to %d, columns %d to %d' % (b['y0'], b['y1'], b['x0'], b['x1']))
    assert b is not None
    if not (2600 <= b['y1'] - b['y0'] <= 2820) and b['y1'] - 2715 > 0: b['y0'] = b['y1'] - 2715
    if not (1600 <= b['x1'] - b['x0'] <= 1780) and b['x1'] - 1690 > 0: b['x0'] = b['x1'] - 1690
y0 = b['y0']; X0 = b['x0']
if not (1660 <= b['x1'] - b['x0'] <= 1710): X0 = b['x1'] - 1685; note = (note + '; ' if note else '') + 'the table as found is %d dots wide, so its left edge is reckoned from its right edge' % (b['x1'] - b['x0'])
x0, x1 = max(0, X0 + 425), min(W, X0 + 1165); top = max(0, y0 - 30)
pale = im.point(lambda v: 255 - (255 - v) * 0.30)                    # the same picture at three tenths of its ink
mix = im.copy(); mix.paste(pale.crop((X0 + 545, 0, X0 + ME, H)), (X0 + 545, 0))          # Sun and Moon made pale; the days' numbers left of them and Saturn and Jupiter right of them stay
row = lambda d: y0 + R1 + P * (d - 1)
a = mix.crop((x0, top, x1, min(H, int(row(16) + SPARE * P)))); a = a.resize((round(a.size[0] * 1500 / a.size[1]), 1500), Image.LANCZOS); a.save(os.path.join(out, 'month-%02d-a.jpg' % month), quality=88)
head = mix.crop((x0, top, x1, int(y0 + R1 - 0.62 * P))); r = mix.crop((x0, int(row(15) - SPARE * P), x1, min(H, int(row(31) + SPARE * P))))
p = Image.new('L', (r.size[0], head.size[1] + 14 + r.size[1]), 255); p.paste(head, (0, 0)); p.paste(r, (0, head.size[1] + 14)); p = p.resize((round(p.size[0] * 1500 / p.size[1]), 1500), Image.LANCZOS); p.save(os.path.join(out, 'month-%02d-b.jpg' % month), quality=88)
print('%d month %d: picture %d of the copy; two pictures (%d x %d and %d x %d)%s' % (year, month, n, a.size[0], a.size[1], p.size[0], p.size[1], '; ' + note if note else ''))
