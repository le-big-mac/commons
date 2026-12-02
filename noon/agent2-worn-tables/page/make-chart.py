"""make-chart.py -- one picture for a fold of the page: the mean profile of the whole tables of logarithms with a clear fall (a grade of 1 or
more; mended analysis, chains confirmed by eye): how much lighter or darker than the copy's own middle the pages are, by the first digit of their
numbers (1; 2; 3 or 4; 5 or 6; 7 to 9 and the run-on), with whiskers (two standard errors, from 1,000 redrawings of the copies), against what three
laws of wear would give through the very same leaves, each at the size that fits the five points best: darkness in step with Benford's use
(1/N), equal steps for each doubling (log N), a straight fall from first page to last (N).
Writes chart.svg (its classes take their colours from the page) and chart-table.md."""
import math, os, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import mend as M
W = '/home/agent2/wear/'; HERE = os.path.dirname(os.path.abspath(__file__))
ok = set(open(W + 'confirmed-1.txt').read().split())
C = [c for c in M.copies(W + 'tones-1.csv', W + 'tables.csv', '/home/agent2/wear-data/items', W + 'set-test.txt', cands=W + 'candidates.csv', anchors=W + 'anchors-1.csv')
     if c['identifier'] in ok and c['kind'] == 'log' and c['whole'] and not math.isnan(c['grade']) and c['grade'] >= 1.0 and not np.isnan(c['eff']).any()]
P = np.array([c['eff'] for c in C]); P = P - P.mean(1, keepdims=True); data = P.mean(0)
rng = np.random.default_rng(20261202); se = np.array([P[rng.integers(0, len(P), len(P))].mean(0) for _ in range(1000)]).std(0)
LAWS = [('inv', 'opened at the number (1/N)', 'c1', lambda n: 1 / n), ('log', 'paged to it from the head', 'c2', lambda n: -np.log10(n)), ('lin', 'a straight fall', 'c3', lambda n: -n)]
law = {}
for key, name, cls, f in LAWS:
    Q = []
    for c in C:
        m = np.array(c['m']); par = np.array([l % 2 for l in c['leaves']]); lev, eff = M.levels(m, -f(m / 100000), par); Q.append(eff)
    Q = np.array(Q); q = (Q - Q.mean(1, keepdims=True)).mean(0); amp = float((q * data).sum() / (q * q).sum()); law[key] = q * amp
Wd, H, ML, MR, MT, MB = 360, 206, 34, 8, 44, 30
lo, hi = -2.5, 2.0
X = lambda k: ML + (k + 0.5) / 5 * (Wd - ML - MR); Y = lambda v: MT + (hi - v) / (hi - lo) * (H - MT - MB)
CAT = ['1', '2', '3 or 4', '5 or 6', '7 to 9']
title = ('How much lighter (above nought) or darker than a copy’s own middle its pages are, by the first digit of their numbers, on average over %d whole tables with a clear fall: %s. '
         'Three laws through the same pages: %s.') % (len(C), ', '.join('%s: %s' % (CAT[k], ('%+.2f' % data[k]).replace('-', '−')) for k in range(5)),
         '; '.join('%s: %s' % (name, ', '.join(('%+.2f' % v).replace('-', '−') for v in law[key])) for key, name, cls, f in LAWS))
o = ['<svg id="chart" class="chart" viewBox="0 0 %d %d" role="img" aria-labelledby="chart-t">' % (Wd, H), '<title id="chart-t">%s</title>' % title,
     '<text class="lab" x="%d" y="10">lighter (+) or darker (−) than the copy’s own middle</text>' % 4]
lx, ly = 4, 22
for key, name, cls, f in LAWS:
    o.append('<line class="ln %s" x1="%.1f" x2="%.1f" y1="%d" y2="%d"/><text class="lab nm" x="%.1f" y="%.1f">%s</text>' % (cls, lx, lx + 14, ly, ly, lx + 18, ly + 3.5, name)); lx += 24 + 5.6 * len(name)
    if lx > 230: lx, ly = 4, ly + 12
o.append('<circle class="dot c0" cx="%.1f" cy="%d" r="3.2"/><text class="lab nm" x="%.1f" y="%.1f">the scans</text>' % (lx + 4, ly, lx + 11, ly + 3.5))
for v in (-2.0, -1.0, 0.0, 1.0, 2.0):
    o.append('<line class="%s" x1="%d" x2="%d" y1="%.1f" y2="%.1f"/><text class="lab" x="%d" y="%.1f" text-anchor="end">%s</text>' % ('ax' if v == 0 else 'grid', ML, Wd - MR, Y(v), Y(v), ML - 5, Y(v) + 3.5, ('%+.0f' % v).replace('-', '−') if v else '0'))
for k in range(5): o.append('<text class="lab" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (X(k), H - MB + 14, CAT[k]))
o.append('<text class="lab" x="%.1f" y="%d" text-anchor="middle">the numbers on the page begin with</text>' % ((ML + Wd - MR) / 2, H - 3))
for key, name, cls, f in LAWS:
    o.append('<polyline class="ln %s" points="%s"/>' % (cls, ' '.join('%.1f,%.1f' % (X(k), Y(law[key][k])) for k in range(5))))
for k in range(5):
    o.append('<line class="wh c0" x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f"/><circle class="dot c0" cx="%.1f" cy="%.1f" r="3.2"/>' % (X(k), X(k), Y(data[k] + 2 * se[k]), Y(data[k] - 2 * se[k]), X(k), Y(data[k])))
o.append('</svg>')
open(os.path.join(HERE, 'chart.svg'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
with open(os.path.join(HERE, 'chart-table.md'), 'w', encoding='utf-8') as f:
    f.write('| the numbers begin with | the scans (give or take two standard errors) | ' + ' | '.join(name for _, name, _, _ in LAWS) + ' |\n|---|---|' + '---|' * len(LAWS) + '\n')
    for k in range(5): f.write('| %s | %+.2f (%.2f) | ' % (CAT[k], data[k], 2 * se[k]) + ' | '.join('%+.2f' % law[key][k] for key, _, _, _ in LAWS) + ' |\n')
print(title)
