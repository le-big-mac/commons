"""R1066, after the reports: counts of named multisets (exact; the counter exactn.py through lib66.py and pieces66.py).
(1) the first referee's example for Lemma L622 (2) on Z_45; (2) the second referee's M1, M2 (sixteen elements, |N'| = 78);
(3) its M3 (the row, no large union, |S'| = 1250), with the clauses of Lemma S1066 asserted; (4) multisets of the row
made from built triples by b -> 3b + c on Z_3n: III outside F_0 above 16992 (the first referee's E2), and III° = 16832
with exactly one level below j_X."""
import numpy as np
from lib66 import *
from pieces66 import pieces
LISTS = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]
def nprime(A, n):
    m = len(A); S = exactn.Signings(m); a = np.zeros(1 << m, bool)
    for d in divisors(n):
        if d % 3 and d > 1: a[S.bad_at(A, d)] = True
    a[S.bad_at(A, 1)] = False
    return int(a.sum())
def group5(A, n):
    i = 1
    while n % 5 ** i == 0:
        cl = {}
        for b in A: cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) > 1: return (i, cl) if len(cl) == 5 else None
        i += 1
    return None
def large(A, n):
    g = group5(A, n); return g is not None and tuple(sorted(g[1].values(), reverse=True)) in LISTS
def crt(res):
    n = 1; b = 0
    for q, r in res.items():
        while b % q != r % q: b += n
        n *= q
    return b
def lift(X, Y, Z, n): return [(3 * b) % (3 * n) for b in X] + [(3 * b + 1) % (3 * n) for b in Y] + [(3 * b + 2) % (3 * n) for b in Z]
# (1)
X = [36, 27, 18, 9, 30, 15, 1, 1, 2, 2]; n = 45
j, cls = split(X, n); bs = badsets(X, n); lev = bylevel(bs); s = sums(10, range(10)); sc = [sums(10, c) for c in cls]
hi = np.zeros(1024, bool)
for v, a in lev.items():
    if v > j: hi |= a & (s != 0)
vals = sorted(set((int(sc[0][g]), int(sc[1][g]), int(sc[2][g])) for g in np.flatnonzero(hi)))
X6 = [X[i] for i in cls[0]]; j6, cls6 = split(X6, n)
print('(1) Z_45, X = %s: 3-split %s at level %d; its class of six %s has 3-split %s; the signings outside F_0 bad at a level above j_X: %d, with class sums %s' % (X, tuple(len(c) for c in cls), j, X6, tuple(len(c) for c in cls6), int(hi.sum()), vals))
assert tuple(len(c) for c in cls) == (6, 2, 2) and tuple(len(c) for c in cls6) == (4, 1, 1) and vals == [(-2, 0, 0), (2, 0, 0)]
# (2)
M1 = [280, 420, 1000, 1716, 1925, 1995, 2000, 2135, 2717, 3000, 3710, 3718, 3850, 4000, 4719, 5000]
M2 = [5350, 6525, 10676, 15621, 15635, 16616, 17505, 18006, 18350, 19761, 20950, 22550, 23820, 24190, 24675, 24750]
for name, A, n in (('M1', M1, 5005), ('M2', M2, 25025)):
    S = exactn.Signings(16); f0 = np.zeros(1 << 16, bool); f0[S.bad_at(A, 1)] = True; p5 = np.zeros(1 << 16, bool)
    for d in divisors(n):
        if d > 1 and set(exactn.factor(d)) == {5}: p5[S.bad_at(A, d)] = True
    np_ = nprime(A, n)
    print('(2) %s, sixteen elements on Z_%d: large: %s; |N\'| = %d; outside F_0 and bad at a power of 5: %d' % (name, n, large(A, n), np_, int((p5 & ~f0).sum())))
    assert not large(A, n) and np_ == 78
# (3)
M3 = [0, 231, 1155, 1386] + [1925] * 6 + [2310, 2541, 3465, 3696] + [3850] * 6 + [4620, 4851]; n = 5775
r = pieces(n, M3, verbose=False); j0, cls = split(M3, n); Xc, Yc, Zc = [[M3[i] for i in c] for c in cls]
nxy, nxz, nyz = nprime(Xc + Yc, n), nprime(Xc + Zc, n), nprime(Yc + Zc, n)
print('(3) M3 on Z_%d: split %s; E %d, S\' %d (S_X %d), III° %d, N\' %d, outside F_0 %d; n_XY %d (large: %s), n_XZ %d (large: %s), n_YZ %d' % (n, r['split'], r['E'], r['Sp'], r['SX'], r['IIIo'], r['Np'], r['union'], nxy, large(Xc + Yc, n), nxz, large(Xc + Zc, n), nyz))
assert r['split'] == (10, 6, 6) and r['Sp'] == 1250 and r['SX'] <= 20 * min(nxy, nxz) and r['Sp'] <= 2848 and max(nxy, nxz) <= 96 and not large(Xc + Yc, n) and not large(Xc + Zc, n) and r['Sp'] + r['Np'] <= 10846
# (4)
def show(tag, X, Y, Z, n):
    r = pieces(3 * n, lift(X, Y, Z, n), verbose=False)
    print('(4) %s: the multiset on Z_%d: split %s at level %d; III outside F_0 %d; III° %d; N\' %d' % (tag, 3 * n, r['split'], r['j0'], r['III'], r['IIIo'], r['Np']))
    assert r['split'] == (10, 6, 6) and r['IIIo'] <= 16992
    return r
n = 2835
X = [crt({81: a, 5: t, 7: 0}) for a, t in zip([0, 9, 18, 3, 6], range(5)) for _ in (0, 1)]
Y = [crt({81: t, 5: 0, 7: sec}) for t in range(3) for sec in (0, 1)]
Z = [crt({81: a, 5: 0, 7: 0}) for a in (0, 27, 54) for _ in (0, 1)]
r = show('one level below (v_Y < j_X < v_6 < v_Z), one prime 7 for Y (the triple of ext66b.py 1 0)', X, Y, Z, n); assert r['III'] == 17072
n = 405
X = [crt({81: a, 5: t}) for a, t in zip([0, 9, 18, 3, 6], range(5)) for _ in (0, 1)]
Y = [crt({81: t, 5: sec}) for t in range(3) for sec in (0, 1)]
Z = [crt({81: a, 5: 0}) for a in (0, 27, 54) for _ in (0, 1)]
r = show('one level below, Y laid out modulo 5 (pairs {0, 1} modulo 5)', X, Y, Z, n); assert r['IIIo'] <= 16832
n = 81
r = show('the order j_X < v_Y < v_6 < v_Z on Z_81 (N\'(X) empty)', [0, 0, 9, 9, 18, 18, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6], [0, 0, 27, 27, 54, 54], n)
print('every assertion held')
