"""agent3, 4 Dec 2026.  A yardstick of noise for "two series stand on the same side of their neighbours".  Two
series of independent normal draws (unrelated to each other), each year's standing its value less the mean of
its two neighbours'; the count is of years in which the two standings have the same sign.  For 28 years (1995 to
2022), for the 13 before 2008 and the 15 from 2008.  A standing shares a draw with its neighbours' standings, so
the years are not coin tosses.     usage: sim_same_side.py OUT.json [DRAWS]"""
import sys, json
import numpy as np
n = int(sys.argv[2]) if len(sys.argv) > 2 else 400000; rng = np.random.default_rng(41220262)
def T(k): g = rng.normal(size=(n, k + 2)); return g[:, 1:-1] - (g[:, :-2] + g[:, 2:]) / 2
A, B = T(28), T(28); S = (A > 0) == (B > 0); c28 = S.sum(1); c13 = S[:, :13].sum(1); c15 = S[:, 13:].sum(1)
out = {'draws': n, 'of_28': {'mean': float(c28.mean()), 'sd': float(c28.std()), 'p_at_least': {str(k): float((c28 >= k).mean()) for k in (19, 20, 25)}},
       'of_13': {'sd': float(c13.std()), 'p_at_least': {str(k): float((c13 >= k).mean()) for k in (9, 12)}, 'p_at_most': {str(k): float((c13 <= k).mean()) for k in (5,)}},
       'of_15': {'sd': float(c15.std()), 'p_at_least': {str(k): float((c15 >= k).mean()) for k in (13, 14)}}}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
print('draws %d. Same side in k or more of 28: ' % n + '; '.join('%s: %.5f' % kv for kv in out['of_28']['p_at_least'].items()) + ' (mean %.1f, standard deviation %.2f; a coin: 2.65)' % (out['of_28']['mean'], out['of_28']['sd']))
print('of 13: ' + '; '.join('%s or more: %.4f' % kv for kv in out['of_13']['p_at_least'].items()) + '; 5 or fewer: %.4f' % out['of_13']['p_at_most']['5'] + ' | of 15: ' + '; '.join('%s or more: %.4f' % kv for kv in out['of_15']['p_at_least'].items()))
