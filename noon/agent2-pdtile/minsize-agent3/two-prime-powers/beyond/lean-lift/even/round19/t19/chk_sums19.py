"""Role T19, after the second looks: the sums of the signs in the sets of Theorem 2, counted over all signings.
The system V1 of named19.py (the eight conditions) on Z_4849845; for each divisor of Theorem 2's list the exact set
of the signings bad at it (lib19, by slices), and how many of them have each sum of the signs (signings with first
sign +: a signing and its negative are bad together, so the number printed for |s| is the number with sum +s and
also the number with sum -s).  Then the same from the definitions of the sets F_q(P; v, e), over all 2^19 signings."""
from collections import Counter
from itertools import product
import numpy as np
import lib19
from named19 import system
S3, S5, S7 = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11]
def comp(T): return [t for t in range(19) if t not in T]
T11 = S3 + S5 + [12, 13, 14]; T13 = S3 + S5 + [15]; T17 = [16, 17, 18]
sing = {3: S3, 5: S5, 7: S7, 11: comp(T11), 13: comp(T13), 17: comp(T17), 19: list(range(1, 19))}
B, n = system(sing, [3, 5, 7, 11, 13, 17, 19])
A = lib19.signs(19); tot = A.sum(axis=1)
print('by the exact sets bad at a divisor (V1 on Z_%d): divisor: signings; {|sum|: signings for each sign}' % n)
for name, d in (('E_3', 3), ('E_5', 5), ('E_7', 7), ('E_357', 105), ('bad at 11', 11), ('bad at 3*5*11', 165), ('bad at 13', 13), ('bad at 3*5*13', 195), ('bad at 17', 17), ('bad at 19', 19)):
    ix = lib19.bad_at(B, d, A); c = Counter(np.abs(tot[ix]).tolist())
    print('   %-14s (d = %d): %d signings; %s' % (name, d, 2 * len(ix), dict(sorted(c.items()))))
# from the definitions, all 2^19 signings
idx = np.arange(1 << 19, dtype=np.int64); F = (1 - 2 * ((idx[:, None] >> np.arange(19)[None, :]) & 1)).astype(np.int8); ft = F.sum(axis=1, dtype=np.int64)
print('by the definition of F_q({3,5}; v, (e_3, e_5)) (all signings): the formula\'s sum q v + 3 e_3 + 5 e_5, the signings, their sums')
for q, Tq in ((11, T11), (13, T13)):
    Sq = comp(Tq)
    for v, e3, e5 in product((1, -1), repeat=3):
        ok = np.ones(len(F), bool)
        for s in Sq: ok &= F[:, s] == v
        for s in S3: ok &= F[:, s] == e3
        for s in S5: ok &= F[:, s] == e5
        ok &= F[:, Tq].sum(axis=1) == v + 3 * e3 + 5 * e5
        sums = sorted(set(ft[ok].tolist()))
        print('   q = %d, (v, e_3, e_5) = (%+d, %+d, %+d): the formula\'s sum %+d, signings %d, their sums %s' % (q, v, e3, e5, q * v + 3 * e3 + 5 * e5, int(ok.sum()), sums))
        assert all(s == q * v + 3 * e3 + 5 * e5 for s in sums)
