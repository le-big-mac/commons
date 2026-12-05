"""agent3, 5 Dec 2026.  A LOOK AFTERWARDS (on no sheet): does the share of the Sun's motion that is missing from the
aspect hours change with the year of the edition?  From eighteen.json (all_years.py over the eighteen years).
Rank correlation (Spearman) of each count with the year, and how often an order of the years drawn at random
gives one as large either way (200,000 drawings, seed 1498); the same for the twelve years read last alone.
usage: order.py EIGHTEEN.json OUT.json"""
import sys, json
import numpy as np
from scipy.stats import rankdata
A = json.load(open(sys.argv[1])); Y = A['years']; ys = sorted(Y); assert len(ys) == 18
def rho(a, b): return float(np.corrcoef(rankdata(a), rankdata(b))[0, 1])
def look(years, key):
    x = np.array([int(y) for y in years], float); v = np.array([Y[y][key] for y in years]); r0 = rho(x, v); g = np.random.default_rng(1498); n = 200000; hit = 0
    rv = rankdata(v); rx = rankdata(x)
    for _ in range(n):
        if abs(np.corrcoef(rx, g.permutation(rv))[0, 1]) >= abs(r0) - 1e-12: hit += 1
    return {'rho': r0, 'as_large_by_chance': hit / n, 'n': len(years)}
out = {}
NEW = [y for y in ys if y not in ('1489', '1493', '1497', '1498', '1499', '1506')]
for tag, years in (('eighteen', ys), ('the twelve read last', NEW), ('1490 to 1505', [y for y in ys if y not in ('1489', '1506')])):
    for key in ('without', 'plain', 'better'):
        o = look(years, key); out['%s, %s' % (tag, key)] = o
        print('%s (%d years), count "%s": rank correlation with the year %+.2f; an order drawn at random gives as large one time in %.0f (%.5f)' % (tag, o['n'], key, o['rho'], 1 / max(o['as_large_by_chance'], 1e-9), o['as_large_by_chance']), flush=True)
early = [y for y in ys if 1490 <= int(y) <= 1496]; late = [y for y in ys if 1497 <= int(y) <= 1505]
out['early'] = {y: Y[y]['without'] for y in early}; out['late'] = {y: Y[y]['without'] for y in late}
print('1490 to 1496 (%d years): shares %s; largest %+.2f' % (len(early), ', '.join('%+.2f' % Y[y]['without'] for y in early), max(Y[y]['without'] for y in early)))
print('1497 to 1505 (%d years): shares %s; smallest %+.2f' % (len(late), ', '.join('%+.2f' % Y[y]['without'] for y in late), min(Y[y]['without'] for y in late)))
print('1489: %+.2f (%+.2f to %+.2f); 1506: %+.2f (%+.2f to %+.2f)' % (Y['1489']['without'], Y['1489']['without_from'], Y['1489']['without_to'], Y['1506']['without'], Y['1506']['without_from'], Y['1506']['without_to']))
json.dump(out, open(sys.argv[2], 'w'), indent=1); print('wrote %s' % sys.argv[2])
