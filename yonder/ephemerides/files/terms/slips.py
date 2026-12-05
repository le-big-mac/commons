"""agent3, 5 Dec 2026.  A look: the book's Moon less Ptolemy's theory, day by day (the theory as in
after_reader_2.py, the circle that fits best, a level for each year).  Where is the book far from its own theory?
Printed: how the left-overs are spread, the days more than 8 minutes of arc out, and whether far days come in runs.
usage: slips.py OUT.json"""
import sys, os, json, math
import numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R0, E0 = 49 + 41 / 60.0, 10 + 19 / 60.0
def eq(D, a, r):
    eta = 2 * D; rho = E0 * np.cos(eta) + np.sqrt(R0 * R0 - (E0 * np.sin(eta)) ** 2); c3 = np.arctan2(-E0 * np.sin(eta), rho + E0 * np.cos(eta)); return np.degrees(np.arctan2(r * np.sin(c3 - a), rho + r * np.cos(c3 - a))) * 60.0
ns = {'__file__': H + 'waves.py'}; src = open(H + 'waves.py', encoding='utf-8').read(); exec(compile(src[:src.index('def design(')], 'waves-head', 'exec'), ns); rows = ns['rows']
keys = []
for year, d in ((1498, H + '../'), (1493, H + '../second-year/')):
    for o in json.load(open(d + 'errors.json'))['rows']:
        if o['whole'] and not o['flagged']: keys.append((year, o['key'], o['tabella']))
assert len(keys) == len(rows)
D = np.array([r[1][0] for r in rows]); Mp = np.array([r[1][2] for r in rows]); y = np.array([r[3] for r in rows]); yr = np.array([r[0] for r in rows])
def resid(p): return y - np.where(yr == 1498, p[2], p[3]) - eq(D, Mp + math.pi + math.radians(p[1]), p[0])
fit = least_squares(resid, [5.2, 0.0, 0.0, 0.0]); res = resid(fit.x)
for lo, hi in ((0, 1), (1, 2), (2, 3), (3, 5), (5, 8), (8, 99)): print('left-over of %d to %d minutes of arc: %d days in 1498, %d in 1493' % (lo, hi, int(((np.abs(res) >= lo) & (np.abs(res) < hi) & (yr == 1498)).sum()), int(((np.abs(res) >= lo) & (np.abs(res) < hi) & (yr == 1493)).sum())))
far = [(keys[i][0], keys[i][1], float(res[i])) for i in range(len(res)) if abs(res[i]) > 8]
print('days more than 8 minutes of arc from the theory: %d' % len(far)); print(' '.join('%d-%s %+.0f' % f for f in far))
c = np.corrcoef(res[:-1][yr[:-1] == yr[1:]], res[1:][yr[:-1] == yr[1:]])[0, 1]; print('one day\'s left-over against the next day\'s: %+.2f' % c)
bym = {}
for (yy, k, _), v in zip(keys, res): bym.setdefault((yy, int(k[:2])), []).append(v)
print('root of the mean square by month: ' + '; '.join('%d: %s' % (yy, ' '.join('%.1f' % math.sqrt(np.mean(np.square(bym[(yy, m)]))) for m in range(1, 13))) for yy in (1498, 1493)))
json.dump({'rows': [[k[0], k[1], float(v)] for k, v in zip(keys, res)]}, open(sys.argv[1], 'w'))
