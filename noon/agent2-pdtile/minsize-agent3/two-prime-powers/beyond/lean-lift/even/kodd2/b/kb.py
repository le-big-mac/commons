"""Road B library (my own, from the definitions).
A decoration D is a list of residues on Z_L (L odd).  For a signing eps and d | L, v_d exists iff
sum_b eps_b x^(b mod d) + v is divisible by the cyclotomic polynomial Phi_d(x) for an integer v (then v_d = v).
Only the signings with first sign + are listed: eps -> -eps maps v_d to -v_d for every d, keeps existence, 'new at d'
and both parities, so every probability below is the same over this half."""
import numpy as np, itertools
from fractions import Fraction as Fr
from functools import lru_cache

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def primes_of(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: out.append(n)
    return out
def rad(n):
    r = 1
    for p in primes_of(n): r *= p
    return r
def mobius(n):
    m = 1
    for p in primes_of(n):
        if (n // p) % p == 0: return 0
        m = -m
    return m
def pmul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): c[i + j] += x * y
    return c
def pdiv(a, b):
    a = list(a); q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1] // b[-1]
        for j, y in enumerate(b): a[i + j] -= q[i] * y
    assert not any(a), "inexact division"
    return q
@lru_cache(None)
def phi_poly(d):
    num, den = [1], [1]
    for k in divisors(d):
        mu = mobius(d // k)
        f = [-1] + [0] * (k - 1) + [1]
        if mu == 1: num = pmul(num, f)
        elif mu == -1: den = pmul(den, f)
    return tuple(pdiv(num, den))
@lru_cache(None)
def redmat(d):
    """matrix R (deg Phi_d rows, d columns): column j = coefficients of x^j mod Phi_d"""
    ph = phi_poly(d); m = len(ph) - 1
    R = np.zeros((m, d)); cur = [0] * m; cur[0] = 1
    for j in range(d):
        R[:, j] = cur
        top = cur[m - 1]; cur = [0] + cur[:m - 1]
        if top: cur = [c - top * ph[i] for i, c in enumerate(cur)]
    return R
def half_signs(r, lo, hi):
    """rows lo..hi-1 of the 2^(r-1) signings with first sign +"""
    idx = np.arange(lo, hi, dtype=np.int64)
    E = np.ones((hi - lo, r))
    for j in range(1, r):
        E[:, j] = 1.0 - 2.0 * ((idx >> (j - 1)) & 1)
    return E
def values(L, D, ds=None, chunk=1 << 15):
    """dict d -> (exists, v) arrays over the half of the signings"""
    r = len(D); n = 1 << (r - 1)
    if ds is None: ds = divisors(L)
    out = {d: (np.zeros(n, bool), np.zeros(n, np.int64)) for d in ds}
    Ms = {}
    for d in ds:
        M = np.zeros((r, d))
        for i, b in enumerate(D): M[i, b % d] += 1
        Ms[d] = M @ redmat(d).T
    for lo in range(0, n, chunk):
        hi = min(n, lo + chunk); E = half_signs(r, lo, hi)
        for d in ds:
            Rm = E @ Ms[d]
            ex = ~np.any(Rm[:, 1:] != 0, axis=1) if Rm.shape[1] > 1 else np.ones(hi - lo, bool)
            out[d][0][lo:hi] = ex; out[d][1][lo:hi] = np.rint(-Rm[:, 0]).astype(np.int64)
    return out
def new_at(vals, d):
    ex, v = vals[d]; new = ex.copy()
    for p in primes_of(d):
        exq, vq = vals[d // p]; new &= ~(exq & (vq == v))
    return new
def terms(L, D, ds=None, vals=None):
    """for each d > 1 in ds: (P(new at d), P(new, v != r mod 2), P(new, v == r mod 2)) as fractions"""
    r = len(D)
    if vals is None: vals = values(L, D)
    n = len(vals[1][0]); out = {}
    for d in (ds or [d for d in vals if d > 1]):
        nw = new_at(vals, d); v = vals[d][1]
        same = nw & ((v - r) % 2 == 0)
        out[d] = (Fr(int(nw.sum()), n), Fr(int((nw & ~same).sum()), n), Fr(int(same.sum()), n))
    return out
def K_pair(L, D, vals=None):
    """(K_same, K_other): expected numbers of distinct values of each parity"""
    r = len(D)
    if vals is None: vals = values(L, D)
    ds = sorted(vals); n = len(vals[1][0]); tot = [np.zeros(n, np.int64), np.zeros(n, np.int64)]
    for i, d in enumerate(ds):
        ex, v = vals[d]; first = ex.copy()
        for j in range(i):
            exj, vj = vals[ds[j]]; first &= ~(exj & (vj == v))
        par = (v - r) % 2
        tot[0] += first & (par == 0); tot[1] += first & (par == 1)
    return Fr(int(tot[0].sum()), n), Fr(int(tot[1].sum()), n)
def cells(D, d):
    d0 = d // rad(d)
    return len({b % d0 for b in list(D) + [0]})
def live_levels(L, D, p):
    """live levels of p for B = D with 0: level i is live if some class mod p^(i-1) has all p subclasses mod p^i occupied"""
    B = list(D) + [0]; out = []; i = 1
    while L % p**i == 0:
        occ = {}
        for b in B: occ.setdefault(b % p**(i - 1), set()).add(b % p**i)
        if any(len(s) == p for s in occ.values()): out.append(i)
        i += 1
    return out
if __name__ == '__main__':
    print(K_pair(3, [1, 2]), K_pair(15, [3, 5, 6, 9, 10, 12]), K_pair(15, [1, 2, 3, 7, 9, 11]))
    D105 = [35, 70] + [21 * i for i in range(1, 5)] + [15 * i for i in range(1, 7)]
    print(K_pair(105, D105))
    print(K_pair(3, [1, 1, 1, 1, 2, 2, 2, 2]))

# ---- a faster exact count for single divisors: meet in the middle over ALL 2^r signings -------------------------------
def _allsigns(h):
    idx = np.arange(1 << h, dtype=np.int64); E = np.ones((1 << h, h))
    for j in range(h): E[:, j] = 1.0 - 2.0 * ((idx >> j) & 1)
    return E
def _rowmat(D, d):
    M = np.zeros((len(D), d))
    for i, b in enumerate(D): M[i, b % d] += 1
    return M @ redmat(d).T
def signings_with_value(D, e, cap=6_000_000):
    """all signings (rows of +-1) at which v_e exists, with the values: the remainder of the signed mask modulo Phi_e
    is the sum of the remainders of the two halves, and its non-constant part must vanish"""
    r = len(D); h1 = r // 2; h2 = r - h1
    Me = _rowmat(D, e); S1 = _allsigns(h1); S2 = _allsigns(h2)
    H1 = np.rint(S1 @ Me[:h1]).astype(np.int16); H2 = np.rint(S2 @ Me[h1:]).astype(np.int16)
    if H1.shape[1] == 1:
        I = np.repeat(np.arange(1 << h1), 1 << h2); J = np.tile(np.arange(1 << h2), 1 << h1)
    else:
        tab = {}
        A = np.ascontiguousarray(H1[:, 1:]); Bm = np.ascontiguousarray(-H2[:, 1:])
        for i in range(A.shape[0]): tab.setdefault(A[i].tobytes(), []).append(i)
        I, J = [], []
        for j in range(Bm.shape[0]):
            hit = tab.get(Bm[j].tobytes())
            if hit:
                I += hit; J += [j] * len(hit)
                if len(I) > cap: raise MemoryError('too many signings with a value')
        I = np.array(I, dtype=np.int64); J = np.array(J, dtype=np.int64)
    E = np.hstack([S1[I], S2[J]]) if len(I) else np.zeros((0, r))
    v = -(H1[I, 0].astype(np.int64) + H2[J, 0].astype(np.int64)) if len(I) else np.zeros(0, np.int64)
    return E, v
def terms_mitm(D, es):
    """for each e in es: (P(new at e), P(new, v != r mod 2), P(new, v == r mod 2)), exact, over all 2^r signings"""
    r = len(D); out = {}
    for e in es:
        E, v = signings_with_value(D, e)
        new = np.ones(len(v), bool)
        for pp in primes_of(e):
            d = e // pp; Rm = E @ _rowmat(D, d)
            ex = ~np.any(Rm[:, 1:] != 0, axis=1) if Rm.shape[1] > 1 else np.ones(len(v), bool)
            new &= ~(ex & (np.rint(-Rm[:, 0]).astype(np.int64) == v))
        same = new & ((v - r) % 2 == 0)
        out[e] = (Fr(int(new.sum()), 2**r), Fr(int((new & ~same).sum()), 2**r), Fr(int(same.sum()), 2**r))
    return out

# ---- the same count with equal residues grouped: n equal elements have the sum s with weight C(n, (n+s)/2) ------------
from math import comb as _comb
def _states(mults):
    """all vectors of sums for the given multiplicities, with their weights (numbers of signings)"""
    S = np.zeros((1, 0)); w = np.ones(1, dtype=np.int64)
    for n in mults:
        vals = np.arange(-n, n + 1, 2, dtype=np.float64); wt = np.array([_comb(n, k) for k in range(n + 1)], dtype=np.int64)
        S = np.hstack([np.repeat(S, len(vals), axis=0), np.tile(vals, len(S)).reshape(-1, 1)])
        w = np.repeat(w, len(vals)) * np.tile(wt, len(w))
    return S, w
def terms_mult(D, es, cap=3_000_000):
    """as terms_mitm, but the elements are first reduced modulo e and equal residues grouped (v_e, v_(e/p) depend on D mod e
    only, and on the sums of the signs at equal residues only); exact, a count over all 2^r signings"""
    r = len(D); out = {}
    for e in es:
        cnt = {}
        for b in D: cnt[b % e] = cnt.get(b % e, 0) + 1
        res = sorted(cnt); mult = [cnt[x] for x in res]; h1 = len(res) // 2
        Me = _rowmat(res, e); S1, w1 = _states(mult[:h1]); S2, w2 = _states(mult[h1:])
        H1 = np.rint(S1 @ Me[:h1]).astype(np.int16); H2 = np.rint(S2 @ Me[h1:]).astype(np.int16)
        tab = {}
        A = np.ascontiguousarray(H1[:, 1:]); Bm = np.ascontiguousarray(-H2[:, 1:])
        for i in range(A.shape[0]): tab.setdefault(A[i].tobytes(), []).append(i)
        I, J = [], []
        for j in range(Bm.shape[0]):
            hit = tab.get(Bm[j].tobytes())
            if hit:
                I += hit; J += [j] * len(hit)
                if len(I) > cap: raise MemoryError('too many sum vectors with a value')
        I = np.array(I, dtype=np.int64); J = np.array(J, dtype=np.int64)
        if len(I) == 0:
            out[e] = (Fr(0), Fr(0), Fr(0)); continue
        E = np.hstack([S1[I], S2[J]]); wt = w1[I] * w2[J]
        v = -(H1[I, 0].astype(np.int64) + H2[J, 0].astype(np.int64))
        new = np.ones(len(v), bool)
        for pp in primes_of(e):
            d = e // pp; Rm = E @ _rowmat(res, d)
            ex = ~np.any(Rm[:, 1:] != 0, axis=1) if Rm.shape[1] > 1 else np.ones(len(v), bool)
            new &= ~(ex & (np.rint(-Rm[:, 0]).astype(np.int64) == v))
        same = new & ((v - r) % 2 == 0)
        out[e] = (Fr(int(wt[new].sum()), 2**r), Fr(int(wt[new & ~same].sum()), 2**r), Fr(int(wt[same].sum()), 2**r))
    return out
