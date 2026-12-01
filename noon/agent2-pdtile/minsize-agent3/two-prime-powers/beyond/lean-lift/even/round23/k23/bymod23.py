"""Role K23.  The brief's multiset: the conditions of Theorem 2 read from it, and its exact count reduced modulo
105 * (the product of a set Pi of the primes 11, 13, 17, 19, 23), for all 32 sets Pi (Proposition 4: attained)."""
import sys, time
from itertools import combinations
from math import comb
import lib23, setm23
from setm23 import one_full
B, n = lib23.BRIEF23, lib23.NBRIEF
pr = setm23.predict(B, n); assert pr is not None
S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]; L = pr['live']
print('the brief\'s multiset on Z_%d: in the setting M (levels %s); S_3 = %s, S_5 = %s, S_7 = %s (positions in the list, from 0); pairwise disjoint: %s' % (n, pr['lev'], sorted(S3), sorted(S5), sorted(S7), pr['disjoint']))
T = {q: set(one_full(L[q])[1][0]) for q in (11, 13, 17, 19)}
for q in (11, 13, 17, 19): print('  %d: first live level %d, sizes %s, the large class T_%d = %s' % (q, L[q][0], setm23.shape(L[q]), q, sorted(T[q])))
print('  23: live: %s, sizes %s' % (23 in L, setm23.shape(L[23])[0][0] == (1,) * 23))
k0 = (T[11] - S3 - S5 - S7).pop(); Y = T[11] - S3 - S5; Z = T[13] - S3 - S5; j = len(Z & Y); h = len(T[19] & Y)
print('  (v) S_3, S_5, S_7 in T_11: %s (k_0 = %d); (vi) S_3, S_5 in T_13: %s; (vii) S_3, S_5 in T_17: %s; (ix) k_0 in T_13: %s, j = |T_13 n (S_7 u {k_0})| = %d; (x) S_3 in T_19: %s, h = |T_19 n (S_7 u {k_0})| = %d' % ((S3 | S5 | S7) <= T[11], k0, (S3 | S5) <= T[13], (S3 | S5) <= T[17], k0 in Z, j, S3 <= T[19], h))
pen = comb(j, 2) + comb(j, 3) + 2 * (k0 in Z) + (S3 <= T[19]) + comb(h, 2)
print('  the formula of Theorem 2: 947100 - 2 * %d = %d' % (pen, 947100 - 2 * pen))
TOPV = {11: 3774, 13: 994, 17: 76, 19: 20, 23: 2}; t0 = time.time(); k = 0
for r in range(6):
    for Pi in combinations((11, 13, 17, 19, 23), r):
        mod = 105
        for q in Pi: mod *= q
        Br = [b % mod for b in B]
        cnt = lib23.count(Br, mod)
        f = 942240 + sum(TOPV[q] for q in Pi) - 4 * (11 in Pi and 13 in Pi) - 2 * (11 in Pi and 23 in Pi)
        assert cnt == f, (Pi, cnt, f); k += 1
        print('  Pi = %-20s modulus %-10d count %d = 942240%s%s%s' % (Pi, mod, cnt, ''.join(' + %d' % TOPV[q] for q in Pi), ' - 4' if (11 in Pi and 13 in Pi) else '', ' - 2' if (11 in Pi and 23 in Pi) else ''))
print('ASSERTED for all %d sets Pi: the count of the reduced multiset = 942240 + the sum of 3774, 994, 76, 20, 2 over Pi - 4 [11 and 13 in Pi] - 2 [11 and 23 in Pi]; seconds: %.0f' % (k, time.time() - t0))
