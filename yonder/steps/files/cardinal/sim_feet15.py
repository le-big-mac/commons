"""agent3, 4 Dec 2026.  sim_feet.py for fifteen Novembers (2008 to 2022) in place of 26 winters.  How many of them stand on one named foot when there is nothing but noise?  A winter's
standing is its effect less the mean of its two neighbours', so one winter that is high by chance stands on its
foot and puts both neighbours on the same one: the winters are not coin tosses.  Winter effects here are
independent normal draws, 17 of them for 15 standings; the count is of Novembers on the even foot.
usage: sim_feet15.py OUT.json [DRAWS]"""
import sys, json
import numpy as np
n = int(sys.argv[2]) if len(sys.argv) > 2 else 400000; rng = np.random.default_rng(4122026)
g = rng.normal(size=(n, 17)); T = g[:, 1:-1] - (g[:, :-2] + g[:, 2:]) / 2; sign = np.where(np.arange(15) % 2 == 0, 1.0, -1.0); E = ((T * sign) > 0).sum(1)
out = {'draws': n, 'mean': float(E.mean()), 'sd': float(E.std()), 'p_at_least': {str(k): float((E >= k).mean()) for k in (10, 11, 12, 13, 14, 15)}, 'p_at_most': {str(k): float((E <= k).mean()) for k in (5, 3, 1, 0)}, 'p_4_to_11': float(((E >= 4) & (E <= 11)).mean())}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
print('draws %d; mean %.2f; standard deviation %.2f (a coin: 1.94)' % (n, out['mean'], out['sd']))
print('on the even foot in k or more of 15: ' + '; '.join('%s: %.4f (once in %.0f)' % (k, p, 1 / p if p else float('inf')) for k, p in out['p_at_least'].items()))
