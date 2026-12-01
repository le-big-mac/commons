"""make-chart.py TABLE.csv -- one picture for a fold of the page: for each period, how many paintings in 100 are more than a quarter blue (BLUE
above 0.25): the nights, the day landscapes and paintings of all kinds, each with a whisker (Wilson's interval for a share, 95 in 100).  A
period with fewer than 20 pictures of a group has a hollow mark.  A row above the plot says which line is which.  Writes chart.svg (its
classes take their colours from the page) and chart-table.md."""
import csv, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PERIODS = [('B', 1600, 1649), ('C', 1650, 1699), ('D', 1700, 1749), ('E', 1750, 1799), ('F', 1800, 1824), ('G', 1825, 1849), ('H', 1850, 1874), ('I', 1875, 1899), ('J', 1900, 1929)]
GROUPS = [('night', 'nights', 'c1'), ('land', 'day landscapes', 'c2'), ('other', 'all kinds', 'c3')]
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
W, H, ML, MR, MT, MB = 360, 216, 30, 8, 40, 26
Y1 = 40.0
x = lambda y: ML + (y - 1600) / (1930 - 1600) * (W - ML - MR)
yy = lambda v: MT + (Y1 - min(v, Y1)) / Y1 * (H - MT - MB)
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100 * max(0, c - h), 100 * min(1, c + h)
stat = {}
for g, _, _ in GROUPS:
    for k, a, b in PERIODS:
        v = [float(r['blue']) for r in rows if r['kind'] == g and r['period'] == k]
        if len(v) >= 5:
            kk = sum(q > 0.25 for q in v); stat[g, k] = (len(v), kk, 100 * kk / len(v)) + wilson(kk, len(v))
shown = [(g, name, cls) for g, name, cls in GROUPS if any((g, k) in stat for k, _, _ in PERIODS)]
title = 'For each of nine periods from 1600 to 1929, how many paintings in 100 are more than a quarter blue. ' + ' '.join(
    '%s: %s.' % ('Paintings of all kinds' if g == 'other' else name[0].upper() + name[1:], ', '.join('%.0f' % stat[g, k][2] for k, _, _ in PERIODS if (g, k) in stat)) for g, name, _ in shown)
o = ['<svg id="chart" class="chart" viewBox="0 0 %d %d" role="img" aria-labelledby="chart-t">' % (W, H), '<title id="chart-t">%s</title>' % title,
     '<text class="lab" x="%d" y="10">paintings in 100 that are more than a quarter blue</text>' % ML]
lx = ML
for g, name, cls in shown:                                                               # which line is which
    o.append('<circle class="dot %s" cx="%.1f" cy="22" r="3.5"/><text class="lab nm" x="%.1f" y="25.5">%s</text>' % (cls, lx + 4, lx + 11, name)); lx += 22 + 6.1 * len(name)
for v in (0, 10, 20, 30, 40):
    o.append('<line class="grid" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/><text class="lab" x="%d" y="%.1f" text-anchor="end">%d</text>' % (ML, W - MR, yy(v), yy(v), ML - 5, yy(v) + 3.5, v))
for y in (1600, 1700, 1800, 1900):
    o.append('<line class="ax" x1="%.1f" x2="%.1f" y1="%d" y2="%d"/><text class="lab" x="%.1f" y="%d" text-anchor="middle">%d</text>' % (x(y), x(y), H - MB, H - MB + 4, x(y), H - MB + 15, y))
for gi, (g, name, cls) in enumerate(shown):
    pts = [((a + b + 1) / 2 + (gi - 1) * 6.5, stat[g, k]) for k, a, b in PERIODS if (g, k) in stat]          # the groups stand a little apart, so that whiskers do not hide each other
    o.append('<polyline class="ln %s" points="%s"/>' % (cls, ' '.join('%.1f,%.1f' % (x(t), yy(s[2])) for t, s in pts)))
    for t, s in pts:
        o.append('<line class="wh %s" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f"/>' % (cls, x(t), x(t), yy(s[4]), yy(s[3])))
        o.append('<circle class="%s %s" cx="%.1f" cy="%.1f" r="3"/>' % ('dot' if s[0] >= 20 else 'dot few', cls, x(t), yy(s[2])))
o.append('</svg>')
open(os.path.join(HERE, 'chart.svg'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
with open(os.path.join(HERE, 'chart-table.md'), 'w', encoding='utf-8') as f:
    f.write('| period | ' + ' | '.join('%s: more than a quarter blue, of how many (in 100; a 95 in 100 interval)' % name for _, name, _ in shown) + ' |\n|---|' + '---|' * len(shown) + '\n')
    for k, a, b in PERIODS:
        f.write('| %d to %d | ' % (a, b) + ' | '.join(('%d of %d (%.0f; %.0f to %.0f)' % (stat[g, k][1], stat[g, k][0], stat[g, k][2], stat[g, k][3], stat[g, k][4])) if (g, k) in stat else 'too few' for g, _, _ in shown) + ' |\n')
print(title)
