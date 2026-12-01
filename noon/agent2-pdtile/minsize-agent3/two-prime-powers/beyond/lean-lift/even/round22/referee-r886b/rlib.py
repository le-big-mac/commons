# Referee's exact counter, written from the definition:
# a signing eps of the multiset B (elements of Z_n) is bad at d (d | n) if sum_b eps_b zeta_d^b = 0.
# Exact integer arithmetic: zeta_d^r is written in a Z-basis of Z[zeta_d] (tensor over the prime powers q | d of
# the basis of Z[zeta_q] given by the residues r = r0 + t*q/p with t < p-1; the residue with t = p-1 is minus the
# sum of the p-1 others).  Signings are indexed by s in [0, 2^m): element t has sign +1 if bit t of s is 0, else -1.
# The 2^m sums are formed by halves (low bits = first elements); pairs of half-sums that cancel are found by a
# 64-bit hash and then EVERY candidate pair is compared exactly, coordinate by coordinate.
import numpy as np
from itertools import product

def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

def v_p(d, p):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k

def sparse(r, fac):
    # zeta_d^r as a dict {coordinate tuple: coefficient}
    parts = []
    for p, a in fac:
        q = p ** a
        rr = r % q
        step = q // p
        r0, t = rr % step, rr // step
        if t < p - 1:
            parts.append([((p, r0, t), 1)])
        else:
            parts.append([((p, r0, u), -1) for u in range(p - 1)])
    out = {}
    for combo in product(*parts):
        key = tuple(c[0] for c in combo)
        coef = 1
        for c in combo:
            coef *= c[1]
        out[key] = out.get(key, 0) + coef
    return out

_signs = {}
def sign_matrix(k):
    if k not in _signs:
        s = np.arange(1 << k, dtype=np.int64)
        _signs[k] = (1 - 2 * ((s[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int32)
    return _signs[k]

_rng = np.random.default_rng(20261201)
_w = _rng.integers(-(1 << 62), 1 << 62, size=200000, dtype=np.int64)

def bad_at(B, d):
    """sorted array of the indices of the signings of the list B that are bad at d"""
    m = len(B)
    if d == 1:
        fac = []
    else:
        fac = sorted(factor(d).items())
    # translate so that the first element is 0 (does not change vanishing)
    b0 = B[0]
    vecs = [sparse((b - b0) % d, fac) for b in B]
    keys = {}
    for v in vecs:
        for k in v:
            if k not in keys:
                keys[k] = len(keys)
    K = len(keys)
    V = np.zeros((m, K), dtype=np.int32)
    for i, v in enumerate(vecs):
        for k, c in v.items():
            V[i, keys[k]] = c
    m2 = m // 2          # low half: elements 0..m2-1
    m1 = m - m2          # high half: elements m2..m-1
    Plo = sign_matrix(m2) @ V[:m2]            # (2^m2, K)
    Phi = -(sign_matrix(m1) @ V[m2:])         # (2^m1, K)
    if K > len(_w):
        raise ValueError("too many coordinates")
    w = _w[:K]
    hlo = Plo.astype(np.int64) @ w
    hhi = Phi.astype(np.int64) @ w
    order = np.argsort(hlo, kind="stable")
    hs = hlo[order]
    left = np.searchsorted(hs, hhi, side="left")
    right = np.searchsorted(hs, hhi, side="right")
    cnt = right - left
    tot = int(cnt.sum())
    if tot == 0:
        return np.zeros(0, dtype=np.int64)
    ii = np.repeat(np.arange(len(hhi), dtype=np.int64), cnt)
    start = np.repeat(left, cnt)
    offs = np.arange(tot, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    jj = order[start + offs]
    # exact comparison of every candidate
    ok = np.ones(tot, dtype=bool)
    chunk = max(1, 4000000 // max(K, 1))
    for a in range(0, tot, chunk):
        ok[a:a + chunk] = (Phi[ii[a:a + chunk]] == Plo[jj[a:a + chunk]]).all(axis=1)
    idx = (ii[ok] << m2) | jj[ok]
    idx.sort()
    return idx

_sums = {}
def sum_of(m, positions=None):
    """array over all signings of m elements: the sum of the signs on the given positions (all if None)"""
    if positions is None:
        positions = range(m)
    key = (m, tuple(positions))
    if key in _sums:
        return _sums[key]          # cached: the callers only read these arrays
    s = np.arange(1 << m, dtype=np.int32)
    tot = np.zeros(1 << m, dtype=np.int8)
    for t in positions:
        tot += (1 - 2 * ((s >> t) & 1)).astype(np.int8)
    _sums[key] = tot
    return tot

def bad_masks(B, n, divs=None):
    """dict d -> boolean mask over the signings (bad at d), for the divisors d of n (or those given)"""
    m = len(B)
    out = {}
    for d in (divs if divs is not None else divisors(n)):
        mk = np.zeros(1 << m, dtype=bool)
        mk[bad_at(B, d)] = True
        out[d] = mk
    return out

def nprime(A, n):
    """N'(A): mask over the signings of A that are bad at some divisor of n prime to 3 and do not have sum 0;
    also the dict of masks by divisor"""
    m = len(A)
    divs = [d for d in divisors(n) if d % 3 != 0]
    bm = bad_masks(A, n, divs)
    N = np.zeros(1 << m, dtype=bool)
    for d in divs:
        N |= bm[d]
    s = sum_of(m)
    return N & (s != 0), bm

# ---------- structure at a prime ----------
def classes(A, q):
    """dict residue modulo q -> list of positions"""
    c = {}
    for i, b in enumerate(A):
        c.setdefault(b % q, []).append(i)
    return c

def live_levels(A, n, p):
    """the live levels i >= 1 of p for the list A on Z_n: some class modulo p^(i-1) meets all p classes modulo p^i"""
    a = v_p(n, p)
    out = []
    for i in range(1, a + 1):
        groups = classes(A, p ** (i - 1))
        for g in groups.values():
            sub = set(A[t] % p ** i for t in g)
            if len(sub) == p:
                out.append(i)
                break
    return out

def one_full_group(A, n, p):
    """if A lies in one class modulo p^(i-1) and has p classes modulo p^i for some i: (i, dict residue -> positions); else None"""
    a = v_p(n, p)
    for i in range(1, a + 1):
        c = classes(A, p ** i)
        if len(c) == 1:
            continue
        if len(c) == p and len(classes(A, p ** (i - 1))) == 1:
            return i, c
        return None
    return None

def self_test():
    # brute force against the definition with complex numbers on small cases is NOT exact; instead test the exact
    # routine against an independent exact routine: polynomial remainder modulo the cyclotomic polynomial.
    import random
    from fractions import Fraction
    def cyclo(d):
        # cyclotomic polynomial as integer list (low degree first), by division
        def polydiv(a, b):
            a = a[:]
            q = [0] * (len(a) - len(b) + 1)
            for i in range(len(a) - len(b), -1, -1):
                q[i] = a[i + len(b) - 1] // b[-1]
                for j in range(len(b)):
                    a[i + j] -= q[i] * b[j]
            assert not any(a)
            return q
        poly = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                poly = polydiv(poly, cyclo(e))
        return poly
    def rem_zero(coef, phi):
        a = coef[:]
        dphi = len(phi) - 1
        for i in range(len(a) - 1, dphi - 1, -1):
            c = a[i]
            if c:
                for j in range(dphi + 1):
                    a[i - dphi + j] -= c * phi[j]
        return not any(a)
    rnd = random.Random(5)
    tests = 0
    for n in (15, 45, 35, 75, 105, 175, 63, 27, 55, 225):
        for rep in range(3):
            m = rnd.choice((6, 7, 8))
            B = [rnd.randrange(n) if rnd.random() < 0.5 else rnd.choice((0, n // 3, n // 5 if n % 5 == 0 else 1, 2 * n // 3, 1)) for _ in range(m)]
            for d in divisors(n):
                phi = cyclo(d)
                got = set(bad_at(B, d).tolist())
                want = set()
                for s in range(1 << m):
                    coef = [0] * d
                    for t in range(m):
                        coef[B[t] % d] += 1 - 2 * ((s >> t) & 1)
                    if rem_zero(coef, phi):
                        want.add(s)
                assert got == want, (n, B, d, len(got), len(want))
                tests += 1
    return tests

if __name__ == "__main__":
    print("self test: divisors compared", self_test())
