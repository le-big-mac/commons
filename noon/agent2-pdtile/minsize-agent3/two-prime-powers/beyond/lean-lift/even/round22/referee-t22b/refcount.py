# Referee's own exact counter, written from the definitions of the brief (not from the author's code).
# A signing eps of a multiset B on Z_n (n odd) is bad at d | n if sum_b eps_b zeta_d^b = 0.
# Exact arithmetic: Z[zeta_d] = tensor over the prime powers q | d of Z[zeta_q], with the basis zeta_q^t, t < phi(q),
# and zeta_q^((p-1)p^(k-1)+c) = - sum_{a<p-1} zeta_q^(a p^(k-1)+c).  All entries are integers (int8 / int16).
import numpy as np
from itertools import product
from math import comb


def factor(n):
    f = {}
    p = 3
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 2
    return f


def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(k + 1)]
    return sorted(ds)


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def vec_q(p, k, r):
    q = p ** k
    ph = (p - 1) * p ** (k - 1)
    r %= q
    v = np.zeros(ph, dtype=np.int16)
    a, c = divmod(r, p ** (k - 1))
    if a < p - 1:
        v[r] = 1
    else:
        for a2 in range(p - 1):
            v[a2 * p ** (k - 1) + c] = -1
    return v


def vec_d(d, b):
    v = np.ones(1, dtype=np.int16)
    for p, k in sorted(factor(d).items()):
        v = np.kron(v, vec_q(p, k, b))
    return v


def sign_matrix(r):
    # rows: all 2^r signings; row index i has sign +1 at position t if bit t of i is 0, else -1
    idx = np.arange(1 << r)
    return np.array([1 - 2 * ((idx >> t) & 1) for t in range(r)], dtype=np.int16).T


def bad_direct(B, n):
    """dict d -> boolean array over the 2^r signings (r <= 16), exact."""
    r = len(B)
    S = sign_matrix(r)
    out = {}
    for d in divisors(n):
        V = np.array([vec_d(d, b) for b in B], dtype=np.int16)
        out[d] = ~np.any(S @ V, axis=1)
    return out


def bad_mitm(B, n):
    """dict d -> boolean array over the 2^r signings; index = i + 2^h * j, i a signing of the first h elements, j of the
    others.  Exact: rows of integer vectors are grouped by np.unique on the whole rows."""
    r = len(B)
    h = r // 2
    S1 = sign_matrix(h)
    S2 = sign_matrix(r - h)
    out = {}
    for d in divisors(n):
        V = np.array([vec_d(d, b) for b in B], dtype=np.int16)
        R1 = (S1 @ V[:h]).astype(np.int8)
        R2 = (-(S2 @ V[h:])).astype(np.int8)
        allr = np.vstack([R1, R2])
        _, inv = np.unique(allr, axis=0, return_inverse=True)
        inv = inv.ravel()
        i1 = inv[: 1 << h]
        i2 = inv[1 << h:]
        flag = np.zeros(1 << r, dtype=bool)
        o1 = np.argsort(i1, kind="stable")
        o2 = np.argsort(i2, kind="stable")
        k1 = i1[o1]
        k2 = i2[o2]
        common = np.intersect1d(k1, k2)
        for key in common:
            a = o1[np.searchsorted(k1, key, "left"):np.searchsorted(k1, key, "right")]
            b = o2[np.searchsorted(k2, key, "left"):np.searchsorted(k2, key, "right")]
            flag[(a[:, None] + (b[None, :].astype(np.int64) << h)).ravel()] = True
        out[d] = flag
    return out


def bad_sets(B, n):
    return bad_direct(B, n) if len(B) <= 12 else bad_mitm(B, n)


def sums_of_signings(r):
    idx = np.arange(1 << r)
    pc = np.zeros(1 << r, dtype=np.int16)
    for t in range(r):
        pc += (idx >> t) & 1
    return r - 2 * pc


def split(A, n):
    """(j_A, sizes sorted decreasing, classes as lists of positions) ; j_A = None if no split."""
    a = v3(n)
    for j in range(1, a + 1):
        cl = {}
        for t, b in enumerate(A):
            cl.setdefault(b % 3 ** j, []).append(t)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda c: (-len(c), c))
            return j, tuple(len(c) for c in parts), parts
    return None, (len(A),), [list(range(len(A)))]


def pieces(B, n, bad=None):
    """F0, N, II, III as boolean arrays, the split, and the dict of bad sets."""
    if bad is None:
        bad = bad_sets(B, n)
    r = len(B)
    j0, sizes, parts = split(B, n)
    z = np.zeros(1 << r, dtype=bool)
    F0 = bad[1].copy()
    N = z.copy()
    II = z.copy()
    III = z.copy()
    low = z.copy()
    for d, f in bad.items():
        v = v3(d)
        if v == 0:
            N |= f
        if j0 is None or v < j0:
            low |= f
        elif v == j0:
            II |= f
        else:
            III |= f
    anybad = z.copy()
    for f in bad.values():
        anybad |= f
    return dict(F0=F0, N=N, II=II, III=III, low=low, bad=anybad, j0=j0, sizes=sizes, parts=parts, sets=bad)
