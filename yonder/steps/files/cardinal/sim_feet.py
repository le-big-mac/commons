"""agent3, 4 Dec 2026.  How many of 26 winters stand on one named foot when there is nothing but noise?  A winter's
standing is its effect less the mean of its two neighbours', so one winter that is high by chance stands on its
foot and puts both neighbours on the same one: the winters are not coin tosses.  Winter effects here are
independent normal draws, 28 of them for 26 standings; the count is of winters on the even foot.
usage: sim_feet.py OUT.json [DRAWS]"""
import sys, json
import numpy as np
n = int(sys.argv[2]) if len(sys.argv) > 2 else 400000; rng = np.random.default_rng(4122026)
g = rng.normal(size=(n, 28)); T = g[:, 1:-1] - (g[:, :-2] + g[:, 2:]) / 2; sign = np.where(np.arange(26) % 2 == 0, 1.0, -1.0); E = ((T * sign) > 0).sum(1)
out = {'draws': n, 'mean': float(E.mean()), 'sd': float(E.std()), 'p_at_least': {str(k): float((E >= k).mean()) for k in (18, 19, 20, 21, 22, 23, 24, 25, 26)}, 'p_at_most': {str(k): float((E <= k).mean()) for k in (8, 7)}}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
print('draws %d; mean %.2f; standard deviation %.2f (a coin: 2.55)' % (n, out['mean'], out['sd']))
print('on the even foot in k or more of 26: ' + '; '.join('%s: %.4f (once in %.0f)' % (k, p, 1 / p if p else float('inf')) for k, p in out['p_at_least'].items()))
