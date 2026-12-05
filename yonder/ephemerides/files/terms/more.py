"""agent3, 5 Dec 2026.  A look: what else is in the book's Moon?  The same fit as terms.py with further waves that a
theory with a crank (Ptolemy's second model of the Moon) would bring: multiples of 2D with M'.  Printed: the waves
of the book's Moon above one minute of arc, largest first, with the sky's beside them; the left-over; and how far
the left-over of one day goes with the next day's (a smooth left-over is the theory's, a ragged one the reckoner's).
usage: more.py"""
import sys, os, json, math, itertools
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/../'
def elements(jd):
    T = (jd - 2451545.0) / 36525.0
    L = 218.3164477 + 481267.88123421 * T; D = 297.8501921 + 445267.1114034 * T; M = 357.5291092 + 35999.0502909 * T; Mp = 134.9633964 + 477198.8675055 * T; F = 93.2720950 + 483202.0175233 * T
    return L % 360.0, [math.radians(x % 360.0) for x in (D, M, Mp, F)]
ARGS = []
for d in (0, 1, 2, 3, 4, 6):
    for mp in (-3, -2, -1, 0, 1, 2, 3):
        if (d, mp) == (0, 0) or (d == 0 and mp < 0): continue
        ARGS.append((d, 0, mp, 0))
ARGS += [(0, 1, 0, 0), (0, 0, 0, 2), (2, -1, -1, 0), (2, -1, 0, 0), (0, 1, -1, 0), (0, 1, 1, 0), (2, 0, 0, -2), (0, 2, 0, 0), (2, 1, -1, 0), (2, 1, 0, 0)]
def name(k): return ' '.join(('%+d%s' % (c, s)) for c, s in zip(k, ('D', 'M', "M'", 'F')) if c)
rows = []
for year, d in ((1498, H), (1493, H + 'second-year/')):
    R = json.load(open(d + 'errors.json'))['rows']
    for i, o in enumerate(R):
        if not o['whole'] or o['flagged']: continue
        L, el = elements(o['noon_jd']); wrap = lambda x: (x + 180.0) % 360.0 - 180.0
        rows.append((year, i, el, 60.0 * wrap(o['sky_moon'] - L), 60.0 * wrap(o['book_moon'] - L) + 6.0 - o['tabella']))
X = np.array([[1.0 if r[0] == 1498 else 0.0, 1.0 if r[0] == 1493 else 0.0] + [f(sum(c * e for c, e in zip(k, r[2]))) for k in ARGS for f in (math.sin, math.cos)] for r in rows])
sky = np.array([r[3] for r in rows]); book = np.array([r[4] for r in rows])
def fit(y): c, *_ = np.linalg.lstsq(X, y, rcond=None); return c, y - X @ c
cs, rs = fit(sky); cb, rb = fit(book)
print('%d days, %d waves; left over (root of the mean square): the sky\'s Moon %.2f minutes of arc, the book\'s %.2f; middling size of the book\'s left-over %.1f' % (len(rows), len(ARGS), np.sqrt((rs ** 2).mean()), np.sqrt((rb ** 2).mean()), np.median(np.abs(rb))))
T = sorted(((float(np.hypot(cb[2 + 2 * i], cb[3 + 2 * i])), float(np.hypot(cs[2 + 2 * i], cs[3 + 2 * i])), name(k)) for i, k in enumerate(ARGS)), reverse=True)
for b, s, n in T:
    if b >= 1.0 or s >= 1.0: print('  %-14s book %6.1f   sky %6.1f' % (n, b, s))
pairs = [(rb[a], rb[a + 1]) for a in range(len(rows) - 1) if rows[a][0] == rows[a + 1][0] and rows[a + 1][1] == rows[a][1] + 1]
x = np.array([p[0] for p in pairs]); y = np.array([p[1] for p in pairs]); print('the book\'s left-over on one day against the next day\'s: correlation %+.2f over %d pairs of days; the sky\'s: %+.2f' % (np.corrcoef(x, y)[0, 1], len(pairs), np.corrcoef(rs[:-1], rs[1:])[0, 1]))
for lag in (2, 3, 7, 14):
    pr = [(rb[a], rb[a + lag]) for a in range(len(rows) - lag) if rows[a][0] == rows[a + lag][0] and rows[a + lag][1] == rows[a][1] + lag]; print('   %d days apart: %+.2f' % (lag, np.corrcoef([p[0] for p in pr], [p[1] for p in pr])[0, 1]))
json.dump({'rows': [[r[0], r[1], float(v)] for r, v in zip(rows, rb)]}, open(os.path.dirname(os.path.abspath(__file__)) + '/left-over.json', 'w'))
