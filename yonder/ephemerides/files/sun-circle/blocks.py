"""agent3, 6 Dec 2026.  After the referee's fourteenth look: the left-overs of neighbouring days go together, so the
fit's own give-or-take and the redrawing of single days are too narrow.  This program fits the circle as sun_circle.py
does (days of equal length), prints how a day's left-over goes with the next day's and with later days', and draws
the days again IN BLOCKS (runs of 10, 20 and 40 days taken with replacement, 300 drawings each, seed 1498), giving the
spread of the greatest equation, the far point and the evenly moving Sun at mid-year.
usage: blocks.py ERRORS.json YEAR OUT.json"""
import sys, json, math
import numpy as np
from scipy.optimize import least_squares
E = json.load(open(sys.argv[1])); YEAR = int(sys.argv[2])
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def wrap(x): return (x + 180.0) % 360.0 - 180.0
def model(p, t):
    L0, n, e, A = p; L = L0 + n * t; a = np.radians(L - A)
    return L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))
rows = [r for r in E['rows'] if r['whole'] and not r['flagged']]; j0 = jdn(YEAR, 1, 1); t = np.array([jdn(YEAR, r['month'], r['day']) - j0 for r in rows], float); book = np.array([r['book_sun'] for r in rows])
def fit(k, p0=(280.0, 0.9856, 0.0378, 91.0)):
    f = lambda p: 60.0 * wrap(model(p, t[k]) - book[k]); return least_squares(f, p0, x_scale=[1, 1e-4, 1e-3, 1]).x
allk = np.arange(len(t)); p = fit(allk); res = 60.0 * wrap(book - model(p, t))
ac = lambda lag: float(np.corrcoef(res[:-lag], res[lag:])[0, 1])
out = {'year': YEAR, 'days': len(t), 'goes_with': {str(l): ac(l) for l in (1, 2, 5, 10, 20)}}
print('%d: a day\'s left-over goes with the next day\'s at %.2f, with the day two on at %.2f, five on at %.2f, ten on at %.2f, twenty on at %.2f' % (YEAR, ac(1), ac(2), ac(5), ac(10), ac(20)))
rng = np.random.default_rng(1498); mid = 182.0
for B in (10, 20, 40):
    got = []
    for _ in range(300):
        starts = rng.integers(0, len(t) - B + 1, size=int(math.ceil(len(t) / B))); k = np.concatenate([np.arange(s, s + B) for s in starts])[:len(t)]; q = fit(k, p)
        got.append((60 * math.degrees(math.asin(q[2])), q[3], 60 * (q[0] + q[1] * mid)))
    g = np.std(np.array(got), axis=0); out['blocks_%d' % B] = {'greatest_equation_arcmin': float(g[0]), 'far_point_deg': float(g[1]), 'even_sun_midyear_arcmin': float(g[2])}
    print('  blocks of %2d days: the greatest equation give or take %.3f minutes of arc; the far point %.3f of a degree; the evenly moving Sun at mid-year %.3f minutes of arc' % (B, g[0], g[1], g[2]))
json.dump(out, open(sys.argv[3], 'w'), indent=1)
