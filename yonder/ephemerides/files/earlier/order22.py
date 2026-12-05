"""agent3, 5 Dec 2026.  The rank correlation (Spearman) of the share of the Sun's motion missing from the aspect
hours with the year, over the twenty-two years of twenty-two.json, and how often an order of the years drawn at
random gives one as large either way (1,000,000 drawings, seed 1498); the same for the eighteen years of the 1488
printing alone, and for the three counts.  Also the years in three lots.     usage: order22.py TWENTYTWO.json OUT.json"""
import sys, json
import numpy as np
from scipy.stats import rankdata
A = json.load(open(sys.argv[1])); Y = A['years']; ys = sorted(Y); assert len(ys) == 22
def look(years, key, n=1000000):
    rx = rankdata([int(y) for y in years]); rv = rankdata([Y[y][key] for y in years]); r0 = float(np.corrcoef(rx, rv)[0, 1]); g = np.random.default_rng(1498); hit = 0; m = len(years)
    cx = rx - rx.mean(); den = float((cx ** 2).sum())
    for _ in range(n // 10000):
        P = np.argsort(g.random((10000, m)), axis=1); R = rv[P]; r = ((R - R.mean(axis=1, keepdims=True)) * cx).sum(axis=1) / den; hit += int((np.abs(r) >= abs(r0) - 1e-12).sum())
    return {'rho': r0, 'as_large_by_chance': hit / n, 'hits': hit, 'drawings': n, 'n': m}
out = {}
for tag, years in (('twenty-two', ys), ('eighteen', [y for y in ys if int(y) >= 1489])):
    for key in ('without', 'plain', 'better'):
        o = look(years, key); out['%s, %s' % (tag, key)] = o
        print('%s years, count "%s": rank correlation with the year %+.2f; as large in %d of %d orders drawn at random (%s)' % (tag, key, o['rho'], o['hits'], o['drawings'], 'one in %.0f' % (1 / o['as_large_by_chance']) if o['hits'] else 'none'), flush=True)
lots = {'1484 to 1487': [y for y in ys if int(y) <= 1487], '1490 to 1496': [y for y in ys if 1490 <= int(y) <= 1496], '1497 to 1505': [y for y in ys if 1497 <= int(y) <= 1505]}
for k, v in lots.items():
    s = [Y[y]['without'] for y in v]; out[k] = {'years': v, 'shares': s, 'least': min(s), 'most': max(s), 'middle': float(np.median(s))}; print('%s: %s; least %+.2f, most %+.2f, middle %+.2f' % (k, ', '.join('%+.2f' % x for x in s), min(s), max(s), float(np.median(s))))
json.dump(out, open(sys.argv[2], 'w'), indent=1); print('wrote %s' % sys.argv[2])
