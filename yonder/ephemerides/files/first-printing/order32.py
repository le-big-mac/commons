"""agent3, 6 Dec 2026.  The rank correlation (Spearman) of the share of the Sun's motion missing from the aspect
hours with the year, over the thirty-two years of the book (the years' counts taken from the files given, a later
file's year standing for an earlier one's), and how often an order of the years drawn at random gives one as
large either way (1,000,000 drawings, seed 1498); for the three counts.  Also the years in lots, and where one
step fits best: for each cut year the middle share before it and from it on.
usage: order32.py OUT.json COUNTS.json [COUNTS.json ...]"""
import sys, json
import numpy as np
from scipy.stats import rankdata
Y = {}
for f in sys.argv[2:]: Y.update(json.load(open(f))['years'])
ys = sorted(Y); assert len(ys) == 32 and ys[0] == '1475' and ys[-1] == '1506', (len(ys), ys[:2])
def look(years, key, n=1000000):
    rx = rankdata([int(y) for y in years]); rv = rankdata([Y[y][key] for y in years]); r0 = float(np.corrcoef(rx, rv)[0, 1]); g = np.random.default_rng(1498); hit = 0; m = len(years); cx = rx - rx.mean(); den = float((cx ** 2).sum())
    for _ in range(n // 10000):
        P = np.argsort(g.random((10000, m)), axis=1); R = rv[P]; r = ((R - R.mean(axis=1, keepdims=True)) * cx).sum(axis=1) / den; hit += int((np.abs(r) >= abs(r0) - 1e-12).sum())
    return {'rho': r0, 'as_large_by_chance': hit / n, 'hits': hit, 'drawings': n, 'n': m}
out = {}
for key in ('without', 'plain', 'better'):
    o = look(ys, key); out['thirty-two, %s' % key] = o
    print('thirty-two years, count "%s": rank correlation with the year %+.2f; as large in %d of %d orders drawn at random' % (key, o['rho'], o['hits'], o['drawings']), flush=True)
lots = {'1475 to 1488': [y for y in ys if int(y) <= 1488], '1475 to 1483': [y for y in ys if int(y) <= 1483], '1484 to 1488': [y for y in ys if 1484 <= int(y) <= 1488], '1490 to 1496': [y for y in ys if 1490 <= int(y) <= 1496], '1497 to 1505': [y for y in ys if 1497 <= int(y) <= 1505]}
for k, v in lots.items():
    s = [Y[y]['without'] for y in v]; out[k] = {'years': v, 'shares': s, 'least': min(s), 'most': max(s), 'middle': float(np.median(s))}; print('%s (%d years): %s; least %+.2f, most %+.2f, middle %+.2f' % (k, len(v), ', '.join('%+.2f' % x for x in s), min(s), max(s), float(np.median(s))))
w = np.array([Y[y]['without'] for y in ys]); best = None; steps = []
for k in range(3, 30):
    a, b = w[:k], w[k:]; sse = float(((a - a.mean()) ** 2).sum() + ((b - b.mean()) ** 2).sum()); steps.append({'from': ys[k], 'before': float(np.median(a)), 'after': float(np.median(b)), 'left': sse})
    if best is None or sse < best[0]: best = (sse, ys[k])
out['one_step'] = {'best_from': best[1], 'all': steps}; print('one step fits best with the second part beginning in %s (the squares left: %.2f; with no step: %.2f)' % (best[1], best[0], float(((w - w.mean()) ** 2).sum())))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('wrote %s' % sys.argv[1])
