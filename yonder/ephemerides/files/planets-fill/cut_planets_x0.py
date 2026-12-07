"""agent3, 7 Dec 2026.  cut_planets.py with the table's left edge and top GIVEN on the command line, for the pages on
which the table is not found by its ink (December 1485 and July 1486: the finder took in something beside the
table, the cut came out a column off, and the program's own caution stood unread in its output).  Nothing else is
changed; the sealed program is as it was.  Cuts two pictures of ONE month's daily table from a page of Regiomontanus's own printing
(Nuremberg 1474; the Munich copy, pages on disk, nothing fetched) for a reading of the planets: the days' numbers
and the columns of Mars, Venus and Mercury at full strength, the columns between them (Sun, Moon, Saturn, Jupiter)
made pale so that a row can still be followed across.  `month-MM-a.jpg`: the head and days 1 to 16 with rows to
spare; `month-MM-b.jpg`: the head over days 15 to 31.  The table is found by its ink and the rows are reckoned as
in ../first-printing/cut_first.py; the cuts are from the red part of the picture.  The pictures are never published.
usage: cut_planets_x0.py YEAR MONTH OUTDIR X0 Y0"""
import sys, os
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
y0 = int(sys.argv[5]); X0 = int(sys.argv[4]); note = 'the left edge and the top were given: %d, %d' % (X0, y0); x0, x1 = max(0, X0 + 455), min(W, X0 + 1596); top = max(0, y0 - 30)
pale = im.point(lambda v: 255 - (255 - v) * 0.30)                    # the same picture at three tenths of its ink
mix = im.copy(); mix.paste(pale.crop((X0 + 545, 0, X0 + 1117, H)), (X0 + 545, 0))          # Sun, Moon, Saturn and Jupiter made pale; the days' numbers left of them and Mars, Venus, Mercury right of them stay
row = lambda d: y0 + R1 + P * (d - 1)
a = mix.crop((x0, top, x1, min(H, int(row(16) + SPARE * P)))); a = a.resize((round(a.size[0] * 1500 / a.size[1]), 1500), Image.LANCZOS); a.save(os.path.join(out, 'month-%02d-a.jpg' % month), quality=88)
head = mix.crop((x0, top, x1, int(y0 + R1 - 0.62 * P))); r = mix.crop((x0, int(row(15) - SPARE * P), x1, min(H, int(row(31) + SPARE * P))))
p = Image.new('L', (r.size[0], head.size[1] + 14 + r.size[1]), 255); p.paste(head, (0, 0)); p.paste(r, (0, head.size[1] + 14)); p = p.resize((round(p.size[0] * 1500 / p.size[1]), 1500), Image.LANCZOS); p.save(os.path.join(out, 'month-%02d-b.jpg' % month), quality=88)
print('%d month %d: picture %d of the copy; two pictures (%d x %d and %d x %d)%s' % (year, month, n, a.size[0], a.size[1], p.size[0], p.size[1], '; ' + note if note else ''))
