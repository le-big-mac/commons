"""agent3, 5 Dec 2026.  Cuts the pictures for one year of the map from the leaves of the Ephemerides for 1489 to
1506 (title leaf of year Y: 451 - 28 * (1504 - Y); month m: the daily table on leaf T + 2m - 1, the aspects on
T + 2m).  For each month: two pictures of the daily table (the page's head over the rows; days 1 to 16 and days 15
to 31, each with three rows to spare above and below, since the rows sit higher or lower from year to year; the
day's number, the Sun, the Moon and the next bodies), and one picture of the aspects (the days' numbers and the
first column; the two halves side by side).     usage: cut_map.py YEAR OUTDIR"""
import sys, os
from PIL import Image
year = int(sys.argv[1]); out = sys.argv[2]; assert os.path.isdir(out); T = 451 - 28 * (1504 - year); B = '/home/agent3/columbus-season/books/ita-bnc-in2-00000948-001/leaf%04d.jpg'
def rows(d0, d1, H): return max(0, int(1471 + 110 * (d0 - 1) - 330)), min(H, int(1471 + 110 * d1 + 330))
for m in range(1, 13):
    im = Image.open(B % (T + 2 * m - 1)).convert('L'); W, H = im.size; x0, x1 = int(0.20 * W), int(0.70 * W); head = im.crop((x0, int(0.100 * H), x1, int(0.212 * H)))
    for name, (d0, d1) in (('a', (1, 16)), ('b', (15, 31))):
        y0, y1 = rows(d0, d1, H); r = im.crop((x0, y0, x1, y1)); p = Image.new('L', (r.size[0], head.size[1] + 30 + r.size[1]), 255); p.paste(head, (0, 0)); p.paste(r, (0, head.size[1] + 30)); s = 1500.0 / p.size[1]; p = p.resize((round(p.size[0] * s), 1500), Image.LANCZOS); f = os.path.join(out, 'month-%02d-%s.jpg' % (m, name)); p.save(f, quality=85)
    im = Image.open(B % (T + 2 * m)).convert('L'); W, H = im.size; parts = []
    for d0, d1 in ((1, 16), (15, 31)):
        y0, y1 = rows(d0, d1, H); r = im.crop((int(0.10 * W), y0, int(0.32 * W), y1)); parts.append(r.resize((560, round(r.size[1] * 560 / r.size[0])), Image.LANCZOS))
    p = Image.new('L', (1140, max(q.size[1] for q in parts)), 255); p.paste(parts[0], (0, 0)); p.paste(parts[1], (580, 0)); f = os.path.join(out, 'aspects-%02d.jpg' % m); p.save(f, quality=85)
n = len(os.listdir(out)); print('%d: title leaf %d; %d files in %s; %.1f MB' % (year, T, n, out, sum(os.path.getsize(os.path.join(out, f)) for f in os.listdir(out)) / 1e6))
