# Referee's own exact counter, written from the definition (not the author's, not N24's).
# A signing eps of the multiset B (twenty-four elements of Z_n) is bad at d | n  iff  sum_b eps_b zeta^b = 0 for the
# primitive d-th roots zeta  iff  the polynomial sum_b eps_b x^(b mod d) is divisible by the cyclotomic polynomial Phi_d.
# Exact integer arithmetic: x^r is reduced modulo Phi_d (integer vectors of length phi(d)); the two halves of B
# (twelve elements each, 4096 signings each) are met: eps = (a, b) is bad at d iff V1[a] + V2[b] = 0 as integer vectors.
# Signing index: a + 4096*b ; bit j of the index set  <=>  sign +1 on element j of B (in the order given).
import numpy as np
from functools import lru_cache

HALF = 12
_BITS = ((np.arange(1 << HALF)[:, None] >> np.arange(HALF)[None, :]) & 1).astype(np.int64)
_S = _BITS * 2 - 1                      # 4096 x 12 signs
_SUM = _S.sum(1)                        # sums of the half signings


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def _mobius(k):
    mu, p = 1, 2
    while p * p <= k:
        if k % p == 0:
            k //= p
            if k % p == 0:
                return 0
            mu = -mu
        p += 1
    if k > 1:
        mu = -mu
    return mu


def _mul_xm1(p, m):
    q = [0] * (len(p) + m)
    for j, c in enumerate(p):
        q[j + m] += c
        q[j] -= c
    return q


def _div_xm1(p, m):
    L = len(p) - m
    q = [0] * L
    for j in range(L):
        q[j] = (q[j - m] if j >= m else 0) - p[j]
    for j in range(L, len(p)):
        assert p[j] == (q[j - m] if 0 <= j - m < L else 0), "division not exact"
    return q


@lru_cache(None)
def cyclo(d):
    """Coefficients of Phi_d, low to high, exact Python integers: prod over k | d of (x^(d/k) - 1)^mu(k)."""
    p = [1]
    for k in divisors(d):
        if _mobius(k) == 1:
            p = _mul_xm1(p, d // k)
    for k in divisors(d):
        if _mobius(k) == -1:
            p = _div_xm1(p, d // k)
    while p[-1] == 0:
        p.pop()
    assert p[-1] == 1
    return p


@lru_cache(None)
def red_table(d):
    """Row r = coefficients of x^r mod Phi_d (r = 0 .. d-1), int64, shape (d, phi(d))."""
    phi = cyclo(d)
    deg = len(phi) - 1
    low = np.array(phi[:deg], dtype=np.int64)
    tab = np.zeros((d, max(deg, 1)), dtype=np.int64)
    if deg == 0:            # never for d >= 1 (Phi_1 = x - 1 has degree 1)
        return tab
    v = np.zeros(deg, dtype=np.int64)
    v[0] = 1
    for r in range(d):
        tab[r] = v
        top = v[-1]
        w = np.empty_like(v)
        w[1:] = v[:-1]
        w[0] = 0
        w -= top * low
        v = w
    # x^d = 1 modulo Phi_d
    e = np.zeros(deg, dtype=np.int64)
    e[0] = 1
    assert np.array_equal(v, e), "x^d != 1 mod Phi_d"
    return tab


def bad_at(B, d, want_total=False):
    """Signing indices (sorted int64 array) of the signings of B that are bad at d and do NOT have sum 0.
    With want_total also the number of ALL signings bad at d (sum 0 included)."""
    assert len(B) == 2 * HALF
    tab = red_table(d)
    rows = tab[[b % d for b in B]]                       # 24 x phi
    keep = np.any(rows != 0, axis=0)
    rows = rows[:, keep]
    if rows.shape[1] > 1:
        rows = np.unique(rows, axis=1)                   # equal columns carry equal equations
    V1 = _S @ rows[:HALF]
    V2 = -(_S @ rows[HALF:])
    allv = np.vstack([V1, V2])
    _, inv = np.unique(allv, axis=0, return_inverse=True)
    inv = np.asarray(inv).reshape(-1)
    id1, id2 = inv[: 1 << HALF], inv[1 << HALF:]
    # sort the second half by (id, sum)
    order = np.lexsort((_SUM, id2))
    id2s = id2[order]
    key2 = id2s * 64 + (_SUM[order] + 32)
    lo = np.searchsorted(id2s, id1, 'left')
    hi = np.searchsorted(id2s, id1, 'right')
    zkey = id1 * 64 + (-_SUM + 32)
    zlo = np.searchsorted(key2, zkey, 'left')
    zhi = np.searchsorted(key2, zkey, 'right')
    total = int((hi - lo).sum())
    out = []
    for start, cnt in ((lo, zlo - lo), (zhi, hi - zhi)):
        tot = int(cnt.sum())
        if tot == 0:
            continue
        a = np.repeat(np.arange(1 << HALF), cnt)
        offs = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        pos = np.repeat(start, cnt) + offs
        out.append(a + (order[pos].astype(np.int64) << HALF))
    res = np.sort(np.concatenate(out)) if out else np.zeros(0, dtype=np.int64)
    if want_total:
        return res, total
    return res


def bad_sets(B, n):
    """d -> (array of the signings outside 'sum 0' bad at d, number of all signings bad at d), for every divisor d > 1."""
    return {d: bad_at(B, d, want_total=True) for d in divisors(n) if d > 1}


def signs_of(idx, m=2 * HALF):
    """signs (+1/-1) of the signing with index idx, as a list of length m."""
    return [1 if (int(idx) >> j) & 1 else -1 for j in range(m)]


def sign_matrix(idxs, m=2 * HALF):
    idxs = np.asarray(idxs, dtype=np.int64)
    return (((idxs[:, None] >> np.arange(m)[None, :]) & 1) * 2 - 1).astype(np.int64)


def union(*arrs):
    arrs = [a for a in arrs if len(a)]
    if not arrs:
        return np.zeros(0, dtype=np.int64)
    return np.unique(np.concatenate(arrs))
