# rc.py -- referee's own exact counter, written from the definition (shares no code with the author's programs).
# A signing eps of the multiset B (elements of Z_n, n odd) is bad at d | n if sum_b eps_b zeta_d^b = 0 for a primitive
# d-th root zeta_d.  Exact arithmetic: Z[zeta_d] is the tensor product of the Z[zeta_(p^k)], p^k || d, and
# Z[zeta_(p^k)] has the Z-basis x^r, 0 <= r < phi(p^k), with x^(phi + s) = - sum_(t=0..p-2) x^(s + t p^(k-1)).
# A random integer functional screens the 2^m signings; every signing that it sends to 0 is then verified with the
# whole integer vector (and counted only if the whole vector is 0).
import numpy as np
from functools import lru_cache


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


@lru_cache(None)
def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(k + 1)]
    return tuple(sorted(ds))


def v3(d):
    j = 0
    while d % 3 == 0:
        d //= 3
        j += 1
    return j


@lru_cache(None)
def ppvec(p, k, r):
    q = p ** k
    ph = q - q // p
    v = np.zeros(ph, dtype=np.int64)
    if r < ph:
        v[r] = 1
    else:
        s = r - ph
        for t in range(p - 1):
            v[s + t * (q // p)] = -1
    return v


_zc = {}
_zsize = [0]


def zvec(d, r):
    # a cache of bounded size (the first run of runrow.py build grew to 1.2 GB with an unbounded one and was stopped)
    v = _zc.get((d, r))
    if v is None:
        v = np.ones(1, dtype=np.int64)
        for p, k in sorted(factor(d).items()):
            v = np.kron(v, ppvec(p, k, r % p ** k))
        if _zsize[0] > 20000000:
            _zc.clear()
            _zsize[0] = 0
        _zc[(d, r)] = v
        _zsize[0] += len(v)
    return v


_rng = np.random.default_rng(20261130)
_w = {}


def wvec(d, ph):
    if d not in _w:
        _w[d] = _rng.integers(-(1 << 38), 1 << 38, size=ph, dtype=np.int64)
    return _w[d]


FALSEPOS = [0]


def bad_table(B, n, divs=None):
    """dict d -> boolean array over all 2^m signings; bit i of the index set = sign + on B[i]."""
    m = len(B)
    out = {}
    ar = np.arange(m)
    for d in (divs if divs is not None else divisors(n)):
        V = np.stack([zvec(d, b % d) for b in B])
        h = V @ wvec(d, V.shape[1])
        S = np.zeros(1, dtype=np.int64)
        for hb in h:
            S = np.concatenate([S - hb, S + hb])
        cand = np.nonzero(S == 0)[0]
        arr = np.zeros(1 << m, dtype=bool)
        ph = V.shape[1]
        step = max(1, 4000000 // (ph * m))
        for a in range(0, len(cand), step):
            cc = cand[a:a + step]
            signs = ((cc[:, None] >> ar) & 1) * 2 - 1
            ok = ~((signs @ V).any(axis=1))
            FALSEPOS[0] += int((~ok).sum())
            arr[cc[ok]] = True
        out[d] = arr
    return out


_pc = {}


def bits(m):
    if m not in _pc:
        idx = np.arange(1 << m, dtype=np.int64)
        _pc[m] = [((idx >> i) & 1).astype(np.int8) for i in range(m)]
    return _pc[m]


def sig(m, pos):
    """array over all signings of m elements: the sum of the signs on the positions pos."""
    bt = bits(m)
    s = np.zeros(1 << m, dtype=np.int8)
    for i in pos:
        s += bt[i]
    return 2 * s - len(pos)


def submask(idx, pos):
    """for signings idx (indices) of a multiset: the index of the restricted signing of the sub-multiset pos."""
    r = np.zeros(len(idx), dtype=np.int64)
    for k, i in enumerate(pos):
        r |= ((idx >> i) & 1) << k
    return r


def split3(B, n):
    """(split level, classes as lists of positions, largest first); (None, [all]) if B never splits."""
    k = v3(n)
    for j in range(1, k + 1):
        cls = {}
        for i, b in enumerate(B):
            cls.setdefault(b % 3 ** j, []).append(i)
        if len(cls) > 1:
            return j, sorted(cls.values(), key=lambda c: (-len(c), c))
    return None, [list(range(len(B)))]


def orr(tab, ds, m):
    a = np.zeros(1 << m, dtype=bool)
    for d in ds:
        a |= tab[d]
    return a


def pieces(B, n, tab=None):
    """F0, N, II, III, BAD as boolean arrays, the split level and the classes."""
    m = len(B)
    if tab is None:
        tab = bad_table(B, n)
    j0, cls = split3(B, n)
    ds = divisors(n)
    F0 = tab[1]
    N = orr(tab, [d for d in ds if d % 3], m)
    if j0 is None:
        II = np.zeros(1 << m, dtype=bool)
        III = np.zeros(1 << m, dtype=bool)
    else:
        II = orr(tab, [d for d in ds if v3(d) == j0], m)
        III = orr(tab, [d for d in ds if v3(d) > j0], m)
    BAD = orr(tab, ds, m)
    return dict(tab=tab, j0=j0, cls=cls, F0=F0, N=N, II=II, III=III, BAD=BAD)


def nprime(B, n):
    """|N'(B)| and the boolean array."""
    m = len(B)
    ds = [d for d in divisors(n) if d % 3]
    tab = bad_table(B, n, ds)
    a = orr(tab, ds, m) & ~tab[1]
    return int(a.sum()), a, tab
