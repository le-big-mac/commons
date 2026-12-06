"""agent3, 6 Dec 2026.  A LOOK AFTERWARDS (on no sheet): are neighbouring years alike?  For the thirty-two years'
shares (the counts taken from the files given, a later file's year standing for an earlier one's): the rank
correlation of each year's share with the next year's, and how often an order of the years drawn at random gives
as much (1,000,000 drawings, seed 1498, one side: as much or more); and the two largest steps from one year to
the next, each with the two years' ranges.     usage: neighbours.py OUT.json COUNTS.json [COUNTS.json ...]"""
import sys, json
import numpy as np
from scipy.stats import rankdata
Y = {}
for f in sys.argv[2:]: Y.update(json.load(open(f))['years'])
ys = sorted(Y); assert len(ys) == 32 and ys[0] == '1475' and ys[-1] == '1506'; out = {}
for key in ('without', 'plain', 'better'):
    r = rankdata([Y[y][key] for y in ys]); c = r - r.mean(); stat = lambda v: float((v[:-1] * v[1:]).sum() / (v ** 2).sum()); s0 = stat(c); g = np.random.default_rng(1498); hit = 0; n = 1000000
    for _ in range(n // 10000):
        P = c[np.argsort(g.random((10000, 32)), axis=1)]; s = (P[:, :-1] * P[:, 1:]).sum(axis=1) / (c ** 2).sum(); hit += int((s >= s0 - 1e-12).sum())
    out[key] = {'neighbour_correlation': s0, 'as_much_by_chance': hit / n, 'hits': hit, 'drawings': n}
    print('count "%s": rank correlation of a year with the next %+.2f; as much or more in %d of %d orders drawn at random' % (key, s0, hit, n), flush=True)
w = [Y[y]['without'] for y in ys]; steps = sorted(((abs(w[i + 1] - w[i]), ys[i], ys[i + 1]) for i in range(31)), reverse=True)
out['largest_steps'] = [{'from': a, 'to': b, 'step': w[ys.index(b)] - w[ys.index(a)], 'ranges_apart': bool(Y[a]['without_to'] < Y[b]['without_from'] or Y[b]['without_to'] < Y[a]['without_from'])} for _, a, b in steps[:5]]
for s in out['largest_steps']: print('   %s to %s: %+.2f (%s %+.2f, %+.2f to %+.2f; %s %+.2f, %+.2f to %+.2f); the two ranges %s' % (s['from'], s['to'], s['step'], s['from'], Y[s['from']]['without'], Y[s['from']]['without_from'], Y[s['from']]['without_to'], s['to'], Y[s['to']]['without'], Y[s['to']]['without_from'], Y[s['to']]['without_to'], 'stand apart' if s['ranges_apart'] else 'meet'))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
