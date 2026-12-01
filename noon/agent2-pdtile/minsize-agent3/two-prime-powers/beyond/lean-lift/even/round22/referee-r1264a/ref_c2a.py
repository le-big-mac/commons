"""Referee: case (C2a) of Lemma A22 / Remark P on moduli 27 * 5 * (further primes): the set of pairs of the proof,
counted from the definition (every signing of X and of Y, every divisor; integer vectors of the elements, formed for the
elements only, so that large moduli are possible).
X (twelve): in one class modulo 3, 3-split (8,2,2) at level 2, X_8 = (4,2,2) at level 3; modulo 5 the four pairs of X_8 in
four classes and the two other pairs in the fifth; all elements congruent modulo the further primes.
Y (six): three pairs split at level 1; all congruent modulo 5; modulo the i-th further prime the pair t is (0,1) or (1,0)
by the i-th pattern of signs."""
import sys, time
import numpy as np
import ref_lib as L

PATTERNS = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]


def vec_of(a, d):
    v = np.ones(1, dtype=np.int32)
    for p, k in L.factorize(d).items():
        w = L.ppvec(p, k)[a % p ** k]
        v = np.multiply.outer(v, w).ravel()
    return v


def badset(A, d, S, chunk=2048):
    V = np.stack([vec_of(a, d) for a in A])
    alive = np.arange(S.shape[0])
    for c0 in range(0, V.shape[1], chunk):
        R = S[alive] @ V[:, c0:c0 + chunk]
        alive = alive[~R.any(axis=1)]
        if alive.size == 0:
            break
    flag = np.zeros(S.shape[0], dtype=bool)
    flag[alive] = True
    return flag


def crtl(res):
    """res: list of (residue, modulus), pairwise coprime moduli"""
    x, n = 0, 1
    for r, m in res:
        t = ((r - x) * pow(n, -1, m)) % m
        x += n * t
        n *= m
    return x % n


def run(primes):
    t0 = time.time()
    n = 27 * 5
    for p in primes:
        n *= p
    x3 = [0, 0, 9, 18, 3, 6]
    x5 = [0, 1, 2, 3, 4, 4]
    X = []
    for r, a in zip(x3, x5):
        X += [crtl([(r, 27), (a, 5)] + [(0, p) for p in primes])] * 2
    Y = []
    for t in range(3):
        for which in (0, 1):
            res = [(t, 27), (0, 5)]
            for i, p in enumerate(primes):
                s = PATTERNS[i][t]
                res.append(((which if s == 1 else 1 - which), p))
            Y.append(crtl(res))
    ds = L.divisors(n)
    SX, SY = L.signs(12), L.signs(6)
    sx, sy = SX.sum(axis=1), SY.sum(axis=1)
    bx = {d: badset(X, d, SX) for d in ds}
    by = {d: badset(Y, d, SY) for d in ds}
    ok = np.zeros((4096, 64), dtype=bool)
    for d in ds:
        if d % 3:
            continue
        e = d // 3 ** L.v3(d)
        ok |= np.outer(bx[d], by[d]) & ~np.outer(bx[e], by[e])
    ok &= (sx[:, None] + sy[None, :]) != 0
    cnt = int(ok.sum())
    # the case, from the definition
    def levels_at(flagdict, i):
        return sorted({L.v3(d) for d in ds if flagdict[d][i]})
    OY = [i for i in range(64) if sy[i] != 0 and any(by[d][i] for d in ds)]
    vY = sorted({v for i in OY for v in levels_at(by, i)})
    # split levels by hand of the definition
    def split_level(C):
        for j in (1, 2, 3):
            if len({c % 3 ** j for c in C}) > 1:
                return j, sorted([sum(1 for c in C if c % 3 ** j == r) for r in {c % 3 ** j for c in C}], reverse=True)
        return None, [len(C)]
    jX, spX = split_level(X)
    jY, spY = split_level(Y)
    Np = sum(1 for i in range(4096) if sx[i] != 0 and any(bx[d][i] for d in ds if d % 3))
    OX = sum(1 for i in range(4096) if sx[i] != 0 and any(bx[d][i] for d in ds))
    Ostar = sum(1 for i in range(4096) if sx[i] != 0 and any(bx[d][i] for d in ds if L.v3(d) >= jX))
    Zge = sum(1 for i in range(64) if sy[i] == 0 and any(by[d][i] for d in ds if L.v3(d) >= jY))
    typeA = int(ok[:, sy != 0].sum())
    typeB = int(ok[:, sy == 0].sum())
    # type B by the kind of eta: in O*(X) or in N'(X) minus O*(X)
    inOstar = np.array([sx[i] != 0 and any(bx[d][i] for d in ds if L.v3(d) >= jX) for i in range(4096)])
    tB_star = int(ok[inOstar][:, sy == 0].sum())
    print('Z_%d (primes beside 3 and 5: %s): X = %s (split level %s, 3-split %s), Y = %s (split level %s, 3-split %s)' % (n, primes, X, jX, spX, Y, jY, spY))
    print('   |O(Y)| = %d at the levels %s (v_Y); |Z>=(Y)| = %d; |N\'(X)| = %d, |O(X)| = %d, |O*(X)| = %d; case (C2a) exactly if v_Y <= j_X: %s'
          % (len(OY), vY, Zge, Np, OX, Ostar, vY and vY[0] <= jX))
    print('   PAIRS of the proof\'s set: %d (type A %d, type B %d, of these with eta in O*(X): %d, with eta in N\'(X) minus O*(X): %d); the formula of (C2a): %d; %.0f s'
          % (cnt, typeA, typeB, tB_star, typeB - tB_star, 2 * (924 + Np) + Zge * OX, time.time() - t0), flush=True)
    return n, X, Y, cnt


if __name__ == '__main__':
    k = int(sys.argv[1])
    for kk in range(0, k + 1):
        run([7, 11, 13, 17][:kk])
