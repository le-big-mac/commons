# Referee: the brief's multiset, exact counts (rk_lib, every divisor) on Z_111546435 and reduced modulo 105 * prod(Pi)
# for the 32 sets Pi; the conditions of Theorem 2 read from the multiset.
import sys, time
from itertools import combinations
import numpy as np
sys.path.insert(0, '.')
import rk_lib as L
B0 = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
N0 = 111546435
assert len(B0) == 23 and N0 == 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23
t0 = time.time()
def count(B, n, least=False):
    fac = L.factor(n); bad = np.zeros(1 << 22, dtype=bool); by = {}
    ds = []
    for d in L.divisors(fac):
        if not d: continue
        dd = 1
        for p, k in d: dd *= p ** k
        ds.append((dd, d))
    for dd, d in sorted(ds):
        c = L.bad_at(B, d)
        if c.size:
            new = int((~bad[c]).sum())
            if new: by[dd] = 2 * new
            bad[c] = True
    return 2 * int(bad.sum()), by
c, by = count(B0, N0)
print('the brief\'s multiset on Z_%d: bad signings %d; by the least divisor: %s' % (N0, c, by))
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    cl = {}
    for i, b in enumerate(B0): cl.setdefault(b % p, []).append(i)
    print('  classes modulo %d: %s' % (p, sorted((len(v) for v in cl.values()), reverse=True)))
S = {p: L.single_structure(B0, p, 1)[1] for p in (3, 5, 7)}
def big(p):
    cl = {}
    for i, b in enumerate(B0): cl.setdefault(b % p, []).append(i)
    return set(max(cl.values(), key=len))
T11, T13, T17, T19 = big(11), big(13), big(17), big(19)
S3, S5, S7 = set(S[3]), set(S[5]), set(S[7])
k0 = (T11 - S3 - S5 - S7)
print('  S_3 %s S_5 %s S_7 %s pairwise disjoint %s; (v) %s k_0 %s; (vi) %s; (vii) %s; T_19 %s' % (sorted(S3), sorted(S5), sorted(S7), not (S3 & S5 or S3 & S7 or S5 & S7), (S3 | S5 | S7) <= T11, sorted(k0), (S3 | S5) <= T13, (S3 | S5) <= T17, sorted(T19)))
Y = S7 | k0
print('  j = |T_13 n Y| = %d, k_0 in T_13: %s, S_3 inside T_19: %s, h = |T_19 n Y| = %d' % (len(T13 & Y), bool(k0 & T13), S3 <= T19, len(T19 & Y)))
t = {11: 3774, 13: 994, 17: 76, 19: 20, 23: 2}
ok = True
for r in range(6):
    for Pi in combinations((11, 13, 17, 19, 23), r):
        n = 105
        for q in Pi: n *= q
        c, _ = count([b % n for b in B0], n)
        f = 942240 + sum(t[q] for q in Pi) - 4 * (11 in Pi and 13 in Pi) - 2 * (11 in Pi and 23 in Pi)
        print('  Pi = %-22s modulus %-10d count %d formula %d %s' % (Pi, n, c, f, 'EQUAL' if c == f else 'DIFFERENT'))
        ok = ok and c == f
print('all 32 equal:', ok, '; seconds: %.0f' % (time.time() - t0))
