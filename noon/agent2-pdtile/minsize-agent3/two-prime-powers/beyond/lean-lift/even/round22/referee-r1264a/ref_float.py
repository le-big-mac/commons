"""Referee: a second arithmetic for the named numbers of pairs: the sums evaluated at one primitive d-th root of unity
in floating point (threshold 1e-9), for every divisor d; the set of pairs as in ref_lib.pair_count_direct.
(A check of the exact counts, not a count of its own standing.)"""
import cmath, math
import numpy as np
import ref_lib as L
import ref_pairs as RP
import ref_c2a as C2


def badsets(A, ds, S):
    out = {}
    for d in ds:
        z = np.array([cmath.exp(2j * math.pi * (a % d) / d) for a in A])
        out[d] = np.abs(S @ z) < 1e-9
    return out


def pairs_float(X, Y, n):
    ds = L.divisors(n)
    SX, SY = L.signs(len(X)).astype(float), L.signs(len(Y)).astype(float)
    bx, by = badsets(X, ds, SX), badsets(Y, ds, SY)
    sx, sy = SX.sum(axis=1), SY.sum(axis=1)
    ok = np.zeros((len(sx), len(sy)), dtype=bool)
    for d in ds:
        if d % 3:
            continue
        e = d // 3 ** L.v3(d)
        ok |= np.outer(bx[d], by[d]) & ~np.outer(bx[e], by[e])
    ok &= (sx[:, None] + sy[None, :]) != 0
    return int(ok.sum())


crt = RP.crt
x5 = [0, 1, 2, 3, 4, 4]
X = [crt(r, 27, a, 5) for r, a in zip([0, 0, 3, 6, 1, 2], x5) for _ in (0, 1)]
Y = [crt(r, 27, 0, 5) for r in (0, 9, 18) for _ in (0, 1)]
print('Z_135, the pair with 3112:', pairs_float(X, Y, 135))
print('Z_135, the same X with six equal elements (C1):', pairs_float(X, [0] * 6, 135))
X = [crt(r, 27, a, 5) for r, a in zip([0, 0, 9, 18, 1, 2], x5) for _ in (0, 1)]
Y = [crt(r, 27, 0, 5) for r in (0, 3, 6) for _ in (0, 1)]
print('Z_135, (8,2,2) (iii), v_Y < j_8 (3096):', pairs_float(X, Y, 135))
for k in range(5):
    primes = [7, 11, 13, 17][:k]
    n = 135
    for p in primes:
        n *= p
    Xc = []
    for r, a in zip([0, 0, 9, 18, 3, 6], x5):
        Xc += [C2.crtl([(r, 27), (a, 5)] + [(0, p) for p in primes])] * 2
    Yc = []
    for t in range(3):
        for which in (0, 1):
            res = [(t, 27), (0, 5)]
            for i, p in enumerate(primes):
                res.append(((which if C2.PATTERNS[i][t] == 1 else 1 - which), p))
            Yc.append(C2.crtl(res))
    print('Z_%d, case (C2a) with the primes %s:' % (n, primes), pairs_float(Xc, Yc, n))
