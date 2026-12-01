# Referee b: exact counter from the definition.  A signing eps of B is bad at d if sum eps_b zeta^b = 0 for a primitive
# d-th root zeta.  Exact arithmetic: zeta = product of primitive p^a-th roots; Z[zeta_d] = tensor product of the
# Z[zeta_(p^a)], each with the basis 1, x, ..., x^(phi-1); the sum is 0 iff all coordinates are 0.
# The coordinate matrix is cut down to a row basis (chosen modulo a prime, then CERTIFIED exactly by a rational kernel).
import numpy as np
from fractions import Fraction
from math import comb, lcm
from functools import lru_cache

PR = 2147483647

@lru_cache(None)
def factorize(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return tuple(sorted(f.items()))

@lru_cache(None)
def divisors(n):
    ds = [1]
    for p, a in factorize(n):
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return tuple(sorted(ds))

def pp_vec(r, p, a):
    q = p ** (a - 1)
    phi = (p - 1) * q
    r %= p ** a
    if r < phi:
        return {r: 1}
    t = r - phi
    return {t + j * q: -1 for j in range(p - 1)}

@lru_cache(200000)
def zvec(b, d):
    vec = {(): 1}
    for p, a in factorize(d):
        pv = pp_vec(b % p ** a, p, a)
        vec = {k + (i,): c * c2 for k, c in vec.items() for i, c2 in pv.items()}
    return vec

def matrix(B, d):
    cols = [zvec(b % d, d) for b in B]
    keys = sorted(set(k for c in cols for k in c))
    idx = {k: i for i, k in enumerate(keys)}
    M = np.zeros((len(keys), len(B)), dtype=np.int64)
    for j, c in enumerate(cols):
        for k, v in c.items():
            M[idx[k], j] = v
    return M

def int_kernel(A):
    rows = [[Fraction(int(x)) for x in row] for row in A]
    m = len(rows[0])
    pivcols = []
    r = 0
    for c in range(m):
        pr = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = rows[r][c]
        rows[r] = [x / inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        pivcols.append(c)
        r += 1
    K = []
    for fc in range(m):
        if fc in pivcols:
            continue
        v = [Fraction(0)] * m
        v[fc] = Fraction(1)
        for i, pc in enumerate(pivcols):
            v[pc] = -rows[i][fc]
        den = 1
        for x in v:
            den = lcm(den, x.denominator)
        K.append([int(x * den) for x in v])
    return K, r

def row_basis(M):
    Mu = np.unique(M, axis=0)
    Mu = Mu[np.any(Mu != 0, axis=1)]
    Wk = Mu % PR
    R, m = Wk.shape
    used = np.zeros(R, dtype=bool)
    piv = []
    for c in range(m):
        cand = np.nonzero((Wk[:, c] != 0) & ~used)[0]
        if len(cand) == 0:
            continue
        r = int(cand[0])
        used[r] = True
        piv.append(r)
        prow = Wk[r].copy()
        pc = int(prow[c])
        f = Wk[:, c].copy()
        f[r] = 0
        Wk = (Wk * pc - f[:, None] * prow[None, :]) % PR
    S = Mu[piv]
    # certificate: the rational kernel of S kills every row of M
    K, rk = int_kernel(S.tolist())
    assert rk == len(piv)
    if K:
        Ka = np.array(K, dtype=object)
        assert max(abs(int(x)) for row in K for x in row) < 2 ** 40
        Kn = np.array(K, dtype=np.int64)
        chk = Mu @ Kn.T
        assert not chk.any(), "row basis not certified"
    return S

_signs = {}
def signs(k):
    # (2^k) x k matrix: sign of element j in the signing with index s is 1 - 2*bit_j(s)
    if k not in _signs:
        s = np.arange(1 << k, dtype=np.int64)
        _signs[k] = (1 - 2 * ((s[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int64)
    return _signs[k]

def bad_at(B, d, h=None):
    # boolean array over the signings s (flat index: bit k of s set means eps_k = -1): bad at d
    m = len(B)
    if h is None:
        h = m // 2
    S = row_basis(matrix(B, d))
    VR = signs(h) @ S[:, :h].T
    VL = signs(m - h) @ S[:, h:].T
    allv = np.ascontiguousarray(np.vstack([VL, -VR]).astype(np.int16))
    view = allv.view(np.dtype((np.void, allv.dtype.itemsize * allv.shape[1]))).ravel()
    _, inv = np.unique(view, return_inverse=True)
    inv = inv.ravel()
    idL = inv[: 1 << (m - h)]
    idR = inv[1 << (m - h):]
    return (idL[:, None] == idR[None, :]).ravel()

_sg = {}
def sgn(m, k):
    key = (m, k)
    if key not in _sg:
        s = np.arange(1 << m, dtype=np.uint32)
        _sg[key] = (1 - 2 * ((s >> np.uint32(k)) & np.uint32(1)).astype(np.int8)).astype(np.int8)
    return _sg[key]

def ssum(m, X):
    out = np.zeros(1 << m, dtype=np.int8)
    for k in X:
        out += sgn(m, k)
    return out

def classes(B, idxs, q):
    # classes of the elements with indices idxs modulo q: dict residue -> list of indices
    out = {}
    for k in idxs:
        out.setdefault(B[k] % q, []).append(k)
    return out

def live(B, p, i):
    for res, grp in classes(B, range(len(B)), p ** (i - 1)).items():
        if len(classes(B, grp, p ** i)) == p:
            return True
    return False

def one_full_group(B, n, p):
    # (i, sorted sizes) if B is one full group at level i of p (B in one class mod p^(i-1), p classes mod p^i); else
    # (i, sizes) with fewer than p sizes for the first level at which B splits; (None, None) if it never splits
    a = dict(factorize(n)).get(p, 0)
    for i in range(1, a + 1):
        cl = classes(B, range(len(B)), p ** i)
        if len(cl) > 1:
            return i, tuple(sorted((len(v) for v in cl.values()), reverse=True))
    return None, None

def count_bad_float(B, n):
    # slow check from the definition with floating point (small multisets only)
    m = len(B)
    s = np.arange(1 << m)
    sg = 1 - 2 * ((s[:, None] >> np.arange(m)[None, :]) & 1)
    bad = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        z = np.exp(2j * np.pi * (np.array(B) % d) / d)
        bad |= np.abs(sg @ z) < 1e-9
    return int(bad.sum())

def count_bad(B, n):
    m = len(B)
    bad = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        bad |= bad_at(B, d)
    return int(bad.sum())

WTAB = np.array([comb(4, (4 + t) // 2) if t % 2 == 0 else 0 for t in range(-4, 5)], dtype=np.int64)

if __name__ == "__main__":
    import sys, random, time
    rng = random.Random(5)
    t0 = time.time()
    nfl = 0
    for trial in range(60):
        n = rng.choice([15, 21, 35, 45, 63, 75, 105, 135, 147, 175, 225, 245, 315, 385])
        m = rng.choice([6, 7, 8, 9, 10, 11, 12])
        if rng.random() < 0.5:
            pool = [rng.randrange(n) for _ in range(4)]
            B = [rng.choice(pool) + rng.choice([0, n // 3 if n % 3 == 0 else 0, n // 5 if n % 5 == 0 else 0, n // 7 if n % 7 == 0 else 0]) for _ in range(m)]
            B = [b % n for b in B]
        else:
            B = [rng.randrange(n) for _ in range(m)]
        a = count_bad(B, n)
        b = count_bad_float(B, n)
        assert a == b, (B, n, a, b)
        nfl += 1
    print("exact counter = floating-point definition on", nfl, "multisets of six to twelve elements; seconds", round(time.time() - t0, 1))
    P1 = [15, 15, 873, 873, 2967, 2967, 3873, 3873, 5701, 5701, 5701, 5701, 6279, 6279, 6549, 6549, 7512, 7512, 8291, 8291, 8291, 8291]
    t0 = time.time()
    c = count_bad(P1, 8505)
    print("the planner's multiset on Z_8505:", c, "bad signings; seconds", round(time.time() - t0, 1))
    assert c == 835916
