# Referee: what Remark L does not say: the largest F by the number of classes that have signings in O, on one, two, three levels;
# and the arithmetic of the like of R886's Remark M (M2), (M3) for this row.
import itertools
Z, OB, ZB = 70, 8, 24

def F_of(dists, L):
    tot = 0; zs = []
    for o in dists:
        m = next((v for v in range(L) if o[v] > 0), None)
        zs.append([Z if (m is None or v < m) else ZB for v in range(L)])
    for v in range(L):
        a = 1; b = 1
        for t in range(3):
            a *= dists[t][v] + zs[t][v]; b *= zs[t][v]
        tot += a - b
    return tot

for L in (1, 2, 3):
    D = [o for o in itertools.product(range(OB + 1), repeat=L) if sum(o) <= OB]
    best = {0: 0, 1: 0, 2: 0, 3: 0}
    for d1 in D:
        for d2 in D:
            if d2 < d1:
                continue
            for d3 in D:
                if d3 < d2:
                    continue
                k = sum(1 for d in (d1, d2, d3) if any(d))
                f = F_of([d1, d2, d3], L)
                if f > best[k]:
                    best[k] = f
    print(f'L = {L}: largest F over all distributions, by the number of classes with signings in O (1, 2, 3):', best[1], best[2], best[3])
    if L == 1:
        assert (best[1], best[2], best[3]) == (39200, 31360, 18944)
    if L == 2:
        assert (best[1], best[2], best[3]) == (39200, 52640, 49952)
    if L == 3:
        assert (best[1], best[2], best[3]) == (39200, 52640, 57248)
# the same for four and five levels by matrices: one class without O (the zero distribution), two classes without O
import numpy as np
for L in (4, 5):
    D = [o for o in itertools.product(range(OB + 1), repeat=L) if sum(o) <= OB]
    n = len(D)
    A = np.zeros((n, L), dtype=np.int64); Zt = np.zeros((n, L), dtype=np.int64)
    for i, o in enumerate(D):
        m = next((v for v in range(L) if o[v] > 0), None)
        for v in range(L):
            z = Z if (m is None or v < m) else ZB
            Zt[i, v] = z; A[i, v] = o[v] + z
    iz = D.index(tuple([0] * L))
    M = (A * A[iz]) @ A.T - (Zt * Zt[iz]) @ Zt.T          # F(zero, j, k)
    two = int(M[iz].max()); M2 = M.copy(); M2[iz, :] = -1; M2[:, iz] = -1
    one = int(M2.max())
    print(f'L = {L}: one class without O, the two others anything: largest F = {one}; two classes without O: {two}')
    assert one == 52640 and two == 39200
# T16's Remark N16': the largest number of signings of m' = 7, 9, 11 elements that are bad at 5^i for one level i
# ((F1), x = 1: every group at level i has five equal subclass sums), over all structures of the level: 6, 20, 70
from math import comb
from functools import lru_cache
def pp(k, s):
    return comb(k, (k + s) // 2) if (k + s) % 2 == 0 and abs(s) <= k else 0
def tuples(n, k, mx):
    if k == 0:
        if n == 0:
            yield ()
        return
    for a in range(min(n, mx), -1, -1):
        for rest in tuples(n - a, k - 1, a):
            yield (a,) + rest
@lru_cache(None)
def fgroup(g):
    best = 0
    for ks in tuples(g, 5, g):
        v = 0
        for s in range(-g, g + 1):
            pr = 1
            for k in ks:
                pr *= pp(k, s)
            v += pr
        best = max(best, v)
    return best
@lru_cache(None)
def bestm(m, mx):
    if m == 0:
        return 1
    return max((fgroup(g) * bestm(m - g, g) for g in range(min(m, mx), 0, -1)), default=0)
print('largest number of signings of 7, 9, 11 elements bad at 5^i (one level, all structures):', bestm(7, 7), bestm(9, 9), bestm(11, 11))
assert (bestm(7, 7), bestm(9, 9), bestm(11, 11)) == (6, 20, 70)
# the nineteen structures of case (C) of T16's proof of Lemma N16 with the numbers of the remark
tau = {3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 10: 35}; rho = {0: 1, 2: 2, 4: 6, 5: 2, 6: 20, 7: 6, 9: 20}
structs = []
def rec(j, rs, lo):
    G = 7 - j + sum(rs)
    if len(rs) == j:
        R = 16 - G
        if R in rho and all(r in tau for r in rs):
            v = 2 * rho[R]
            for r in rs:
                v *= tau[r]
            structs.append((tuple(sorted(rs, reverse=True)), R, v))
        return
    for r in range(lo, 17):
        if 7 - j + sum(rs) + r + 3 * (j - len(rs) - 1) <= 16:
            rec(j, rs + [r], r)
for j in range(0, 6):
    rec(j, [], 3)
print('case (C): structures (sizes above 1 in the full group of 7; R; number):', len(structs), '; the largest number:', max(v for _, _, v in structs))
print('   ', sorted(structs, key=lambda t: -t[2]))
assert len(structs) == 19 and max(v for _, _, v in structs) == 70
E, NP, GOAL = 396162, 30928, 501954
print('the row with 52640 for III (3^(j_0+3) does not divide n):', E + 52640 + 13824 + NP, '; with 39200 (3^(j_0+2) does not divide n):', E + 39200 + 13824 + NP)
print('without the 96 (S\' at 3*118*59 = %d): closed whenever |III \\ F_0| <=' % (3 * 118 * 59), GOAL - E - 3 * 118 * 59 - NP,
      '; with 52640:', E + 52640 + 3 * 118 * 59 + NP, 'to spare', GOAL - (E + 52640 + 3 * 118 * 59 + NP))
assert E + 52640 + 13824 + NP == 493554 and E + 39200 + 13824 + NP == 480114
assert GOAL - E - 3 * 118 * 59 - NP == 53978 and E + 52640 + 3 * 118 * 59 + NP == 500616
print('with 78 in the place of 96 (not proved): 3*78*39 =', 3 * 78 * 39)
print('ck_const2: every assertion passed')
