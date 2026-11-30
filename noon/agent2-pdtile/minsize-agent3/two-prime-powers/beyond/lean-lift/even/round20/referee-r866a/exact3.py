# exact3.py -- the referee's own exact library (from the definition).
# A signing eps of a multiset B of Z_n is bad at d | n  iff  sum_b eps_b x^(b mod d) == 0 in Z[x]/Phi_d(x).
# All arithmetic is on small integers (held in float64 only for the matrix product; the values are exact integers).
import numpy as np
from functools import lru_cache


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def _divexact(a, b):
    # a, b integer numpy arrays (low to high), b monic; returns a / b, asserts remainder 0
    a = a.copy()
    nb = len(b)
    q = np.zeros(len(a) - nb + 1, dtype=np.int64)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + nb - 1]
        q[i] = c
        if c:
            a[i:i + nb] -= c * b
    assert not a.any()
    return q


@lru_cache(maxsize=None)
def cyclo(d):
    num = np.zeros(d + 1, dtype=np.int64)
    num[0] = -1
    num[d] = 1
    for k in divisors(d):
        if k < d:
            num = _divexact(num, np.array(cyclo(k), dtype=np.int64))
    return tuple(int(c) for c in num)


@lru_cache(maxsize=None)
def powtab(d):
    """T[r] = coefficients of x^r mod Phi_d, r = 0..d-1 (int16)."""
    c = np.array(cyclo(d), dtype=np.int64)
    phi = len(c) - 1
    T = np.zeros((d, phi), dtype=np.int16)
    row = np.zeros(phi, dtype=np.int64)
    row[0] = 1
    for r in range(d):
        assert np.abs(row).max() < 30000
        T[r] = row
        top = row[-1]
        row = np.roll(row, 1)
        row[0] = 0
        if top:
            row = row - top * c[:phi]
    one = np.zeros(phi, dtype=np.int64)
    one[0] = 1
    assert (row == one).all()          # x^d = 1 mod Phi_d
    return T


@lru_cache(maxsize=None)
def signs(m):
    idx = np.arange(1 << m)
    return (1 - 2 * ((idx[:, None] >> np.arange(m)) & 1)).astype(np.float64)


def badmasks(K, n, divs=None):
    """K: list of residues mod n.  Returns (masks, sums, divs): bit i of masks[s] is set iff signing s is bad at divs[i]."""
    m = len(K)
    S = signs(m)
    if divs is None:
        divs = divisors(n)
    masks = np.zeros(1 << m, dtype=np.int64)
    for i, d in enumerate(divs):
        V = powtab(d)[[b % d for b in K]].astype(np.float64)
        tot = S @ V
        bad = ~tot.any(axis=1)
        masks |= bad.astype(np.int64) << i
    sums = S.sum(axis=1).astype(np.int64)
    return masks, sums, divs


def split3(K, n):
    """(j, classes): j = least level at which K meets more than one class modulo 3^j (None if never);
    classes = lists of positions, largest first."""
    k = v3(n)
    for j in range(1, k + 1):
        mod = 3 ** j
        cls = {}
        for i, b in enumerate(K):
            cls.setdefault(b % mod, []).append(i)
        if len(cls) > 1:
            return j, sorted(cls.values(), key=lambda c: (-len(c), c))
    return None, [list(range(len(K)))]


def whole20(B, n):
    """All 2^20 signings of B (twenty residues), every divisor: returns (bad_by_div dict d -> bool (1024,1024), sums (1024,1024)).
    Signing (a, b): a = signs of B[:10], b = signs of B[10:]."""
    assert len(B) == 20
    A, C = B[:10], B[10:]
    S = signs(10)
    out = {}
    for d in divisors(n):
        T = powtab(d)
        SA = np.ascontiguousarray((S @ T[[b % d for b in A]].astype(np.float64)).astype(np.int16))
        SB = np.ascontiguousarray((-(S @ T[[b % d for b in C]].astype(np.float64))).astype(np.int16))
        ids = {}
        ia = np.empty(1024, dtype=np.int64)
        ib = np.empty(1024, dtype=np.int64)
        for t in range(1024):
            ia[t] = ids.setdefault(SA[t].tobytes(), len(ids))
        for t in range(1024):
            ib[t] = ids.get(SB[t].tobytes(), -1)
        out[d] = ia[:, None] == ib[None, :]
    s = S.sum(axis=1).astype(np.int64)
    return out, s[:, None] + s[None, :]


def pieces20(B, n):
    """The pieces of a multiset of twenty elements, from the bad sets by divisor."""
    bad, tot = whole20(B, n)
    j0, cls = split3(B, n)
    F0 = tot == 0
    allbad = np.zeros_like(F0)
    N = np.zeros_like(F0)
    low = np.zeros_like(F0)
    II = np.zeros_like(F0)
    III = np.zeros_like(F0)
    for d, M in bad.items():
        allbad |= M
        v = v3(d)
        if v == 0:
            N |= M
        elif j0 is None or v < j0:
            low |= M
        elif v == j0:
            II |= M
        else:
            III |= M
    assert (bad[1] == F0).all()
    assert not (low & ~N).any()                    # Lemma T below the split level
    S = signs(10)
    # class sums
    csum = []
    for c in cls:
        sa = sum((S[:, i] for i in c if i < 10), np.zeros(1024))
        sb = sum((S[:, i - 10] for i in c if i >= 10), np.zeros(1024))
        csum.append((sa[:, None] + sb[None, :]).astype(np.int64))
    res = dict(j0=j0, split=tuple(len(c) for c in cls), total=int(allbad.sum()), F0=int(F0.sum()),
               outside=int((allbad & ~F0).sum()), Nprime=int((N & ~F0).sum()),
               III=int((III & ~F0).sum()), II=int((II & ~F0).sum()))
    if len(cls) == 3:
        eq = (csum[0] == csum[1]) & (csum[1] == csum[2])
        E = eq & ~F0
        res['E'] = int(E.sum())
        res['E_in_II'] = bool(not (E & ~II).any())
        res['Sprime'] = int((II & ~F0 & ~eq).sum())
        res['III_only'] = int((III & ~F0 & ~II & ~N).sum())
        res['union4'] = int(((E | (II & ~F0 & ~eq) | (III & ~F0) | (N & ~F0))).sum())
    bydiv = {}
    seen = np.zeros_like(F0)
    for d in sorted(bad):
        new = bad[d] & ~seen
        if new.any():
            bydiv[d] = int(new.sum())
        seen |= bad[d]
    res['by_least_divisor'] = bydiv
    return res
