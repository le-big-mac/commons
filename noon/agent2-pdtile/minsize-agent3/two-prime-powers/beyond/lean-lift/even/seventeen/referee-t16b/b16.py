# Theorem B16: the multiset on Z_945, recounted from the definition (rfcore), by divisor, with the pieces of the row (6,6,4).
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc
import numpy as np

B = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
n = 945
t = time.time()
tot, f0, least, each = rc.by_least_divisor(B, n)
print('multiset', B, 'on Z_%d' % n)
print('bad signings of 65536:', tot, '; with sum 0:', f0, '; beyond:', tot - f0)
print('by the least divisor at which bad (outside F_0):', least)
print('bad at each divisor (outside F_0):', each)
r = rc.analyse(B, n, want_masks=True)
mk = r.pop('_masks')
print('pieces:', r)
print('first live level of 5:', rc.first_live(B, n, 5), '; of 7:', rc.first_live(B, n, 7), '; of 3 (split):', r['split'])
# the signings of S'
S = rc.signs()
II, F0 = mk['II'], mk['F0']
sums = mk['sums']
eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
idx = np.nonzero(II & ~F0 & ~eq)[0]
for i in idx:
    where = [d for d in rc.divisors(n) if mk['bad'][d][i]]
    print('S-prime signing (first sign +):', S[i].tolist(), 'class sums (K, K\', D):', [int(s[i]) for s in sums], 'bad at', where)
# pairs for the 336: (eps|K, eps|K') bad at one common d, not both of sum 0, counted from the definition for the two classes alone
cl = mk['classes']
K = [B[i] for i in cl[0]]; K2 = [B[i] for i in cl[1]]; D = [B[i] for i in cl[2]]
print('classes K, K\', D:', K, K2, D)
# rc.signs caches one size; build full sign tables by hand for six elements (all 64 signings)
import itertools
full6 = np.array(list(itertools.product([1, -1], repeat=6)), dtype=np.int64)
def badset(A, d):
    R = rc.remtable(d)[np.array(A) % d] if d > 1 else None
    if d == 1:
        return full6.sum(axis=1) == 0
    return ~(full6 @ R).any(axis=1)
pairs = set()
for d in rc.divisors(n):
    a = np.nonzero(badset(K, d))[0]; b = np.nonzero(badset(K2, d))[0]
    for i in a:
        for j in b:
            if not (full6[i].sum() == 0 and full6[j].sum() == 0):
                pairs.add((int(i), int(j)))
print('pairs (eta, eta\') bad at one common d, not both of sum 0 (all 64 x 64 signings):', len(pairs), '(Remark 66 (b\'): at most 56)')
print('seconds', round(time.time() - t, 1))
