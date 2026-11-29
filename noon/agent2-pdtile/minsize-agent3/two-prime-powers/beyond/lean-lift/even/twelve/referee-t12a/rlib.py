# Referee's own counting library, written from the definition.
# A signing eps of a multiset B on Z_n is bad at d (d | n) iff sum_b eps_b X^b is divisible by Phi_d,
# i.e. the sum vanishes at the primitive d-th roots of unity.  Exact integer arithmetic throughout.
import numpy as np

_cyc = {}
def cyclo(d):
    """Phi_d as an integer list, lowest degree first (from x^d - 1 divided by Phi_e, e | d, e < d)."""
    if d in _cyc:
        return _cyc[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            den = cyclo(e)
            q = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(q) - 1, -1, -1):
                c = num[i + len(den) - 1]
                q[i] = c
                if c:
                    for j, dj in enumerate(den):
                        num[i + j] -= c * dj
            assert not any(num[:len(den) - 1]), "inexact division"
            num = q
    _cyc[d] = num
    return num

_red = {}
def redrows(d):
    """array (d, phi(d)): row r = coefficients of x^r mod Phi_d."""
    if d in _red:
        return _red[d]
    phi = cyclo(d)
    k = len(phi) - 1
    rows = np.zeros((d, k), dtype=np.int64)
    cur = [0] * k
    cur[0] = 1
    for r in range(d):
        rows[r] = cur
        top = cur[k - 1]
        new = [0] + cur[:k - 1]
        if top:
            for j in range(k):
                new[j] -= top * phi[j]
        cur = new
    assert np.abs(rows).max() < 2 ** 40
    rows = rows.astype(np.float64)  # small integers, exact in float64 (sums of at most 16 of them stay far below 2^53)
    _red[d] = rows
    return rows

_signs = {}
def signs(m):
    if m not in _signs:
        idx = np.arange(1 << m, dtype=np.int64)
        S = np.empty((1 << m, m), dtype=np.float64)  # entries +-1; float64 is exact on these small integers
        for j in range(m):
            S[:, j] = 1 - 2 * ((idx >> j) & 1)
        _signs[m] = S
    return _signs[m]

_divs = {}
def divisors(n):
    if n not in _divs:
        _divs[n] = [d for d in range(1, n + 1) if n % d == 0]
    return _divs[n]

_proj = {}
def proj(d):
    """a fixed integer combination of the columns of redrows(d): a necessary test in one column (exact),
    after which the candidates are verified with all columns."""
    if d not in _proj:
        rng = np.random.RandomState(1000 + d)
        R = redrows(d)
        w = rng.randint(1, 1 << 16, size=R.shape[1]).astype(np.float64)
        v = R @ w
        assert np.abs(v).max() < 2 ** 44
        _proj[d] = v
    return _proj[d]

def bad_at(B, d):
    """boolean mask over all 2^m signings: bad at d (exact)."""
    S = signs(len(B))
    idxs = [b % d for b in B]
    t = S @ proj(d)[idxs]
    mask = (t == 0)
    cand = np.flatnonzero(mask)
    if len(cand):
        M = redrows(d)[idxs]
        ok = ~((S[cand] @ M).any(axis=1))
        if not ok.all():
            mask[cand[~ok]] = False
    return mask

def bad_masks(B, n, divs=None):
    if divs is None:
        divs = divisors(n)
    return {d: bad_at(B, d) for d in divs}

def v3(d):
    j = 0
    while d % 3 == 0:
        d //= 3
        j += 1
    return j

def split3(B, n):
    """(sizes sorted decreasingly, j0, classes as lists of indices) ; j0 = None for the split (m)."""
    a = v3(n)
    for j in range(1, a + 1):
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            cls = sorted(cl.values(), key=lambda c: -len(c))
            return tuple(len(c) for c in cls), j, cls
    return (len(B),), None, [list(range(len(B)))]

def analyse(B, n):
    """exact counts from the definition: dict with bad, F0, N', II\\F0, III\\F0, masks."""
    m = len(B)
    S = signs(m)
    masks = bad_masks(B, n)
    F0 = (S.sum(axis=1) == 0)
    assert (masks[1] == F0).all()
    bad = np.zeros(1 << m, dtype=bool)
    N = np.zeros(1 << m, dtype=bool)
    for d, mk in masks.items():
        bad |= mk
        if d % 3:
            N |= mk
    sizes, j0, cls = split3(B, n)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    if j0 is not None:
        for d, mk in masks.items():
            j = v3(d)
            if j == j0:
                II |= mk
            elif j > j0:
                III |= mk
    return dict(bad=bad, F0=F0, N=N, Np=N & ~F0, II=II, III=III, sizes=sizes, j0=j0, cls=cls, masks=masks, S=S)

def count_bad(B, n):
    m = len(B)
    bad = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        bad |= bad_at(B, d)
    return int(bad.sum())
