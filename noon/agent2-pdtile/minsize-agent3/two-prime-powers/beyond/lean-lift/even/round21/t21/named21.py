"""Role T21.  The brief's multiset on Z_4849845: the exact count by lib21 (slices, integers), by the least divisor,
and the comparison with the description of the setting M (setm21.predict)."""
import time, sys
import numpy as np
import lib21, setm21
B = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
n = 4849845
t0 = time.time()
first = lib21.first_bad(B, n)
tot = 2 * int((first > 0).sum())
from collections import Counter
byd = Counter(first[first > 0].tolist())
print('the brief\'s multiset on Z_%d: %d bad signings of %d; by the least divisor: %s; seconds %.1f' % (n, tot, 2 ** len(B), {d: 2 * c for d, c in sorted(byd.items())}, time.time() - t0))
for p in (3, 5, 7, 11, 13, 17, 19): print('  classes modulo %d: %s' % (p, lib21.sizes(B, p)))
pr = setm21.predict(B, n)
bad = first > 0
print('  in the setting M:', pr is not None, ' S_3, S_5, S_7 pairwise disjoint:', pr['disjoint'])
print('  predicted set equals the exact set:', bool((pr['all'] == bad).all()), ' |W| =', 2 * int(pr['W'].sum()), ' |Z_q| =', {q: 2 * int(z.sum()) for q, z in pr['Z'].items()}, ' sizes of the F_q(P):', pr.get('sizes'))
assert tot == 248462 and (pr['all'] == bad).all()
