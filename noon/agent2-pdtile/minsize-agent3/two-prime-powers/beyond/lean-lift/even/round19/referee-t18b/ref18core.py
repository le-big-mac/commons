# Referee's own counting library (part: first split (6,6,6)).  Written from the definitions, not from the author's code.
# A signing eps of a multiset B in Z_n (n odd) is "bad at d" (d | n) if sum_b eps_b z^b = 0 for a primitive d-th root z.
# Exact arithmetic: Z[z_d] is the tensor product of the Z[z_(p^k)] over the prime powers p^k || d, and
# 1, X, ..., X^(phi(p^k)-1) is a Z-basis of Z[X]/Phi_(p^k), Phi_(p^k)(X) = sum_(j<p) X^(j p^(k-1)).
# z_d := product of the z_(p^k) is a primitive d-th root, z_d^b = tensor of z_(p^k)^(b mod p^k).  So the sum is 0
# exactly if an integer vector of length phi(d) is 0.  Signings are found by meeting in the middle (two halves),
# rows compared exactly (as byte strings through numpy.unique), no floating point.
import numpy as np
from functools import lru_cache


def factor(n):
    f = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            f.append((p, k))
        p += 1
    if n > 1:
        f.append((n, 1))
    return f


def divisors(n):
    ds = [1]
    for p, k in factor(n):
        ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)


def v_p(d, p):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k


@lru_cache(None)
def ppvec(r, p, k):
    phi = (p - 1) * p ** (k - 1)
    v = np.zeros(phi, dtype=np.int16)
    if r < phi:
        v[r] = 1
    else:
        t = r - phi
        for j in range(p - 1):
            v[j * p ** (k - 1) + t] = -1
    return v


@lru_cache(None)
def vec(r, d):
    v = np.ones(1, dtype=np.int16)
    for p, k in factor(d):
        v = np.kron(v, ppvec(r % p ** k, p, k))
    return v


@lru_cache(None)
def signs(h):
    a = np.arange(1 << h)
    return np.array([1 - 2 * ((a >> t) & 1) for t in range(h)], dtype=np.int16).T.copy()


@lru_cache(None)
def popc(m):
    a = np.arange(1 << m)
    c = np.zeros(1 << m, dtype=np.int16)
    for t in range(m):
        c += (a >> t) & 1
    return c


def bad_at(B, d):
    """boolean array over the 2^m signings (index x: bit t set = sign -1 on element t): bad at d."""
    m = len(B)
    m1 = m // 2
    V = np.array([vec(b % d, d) for b in B], dtype=np.int16)
    L = signs(m1) @ V[:m1]
    R = -(signs(m - m1) @ V[m1:])
    M = np.ascontiguousarray(np.vstack([L, R]))
    vv = M.view(np.dtype((np.void, M.dtype.itemsize * M.shape[1]))).ravel()
    _, inv = np.unique(vv, return_inverse=True)
    la = inv[:1 << m1]
    lb = inv[1 << m1:]
    return (lb[:, None] == la[None, :]).ravel()


def bad_table(B, n, divs=None):
    return {d: bad_at(B, d) for d in (divs if divs is not None else divisors(n))}


def sums_on(m, idx):
    """sum of the signs on the elements with positions idx, for all 2^m signings."""
    mask = 0
    for t in idx:
        mask |= 1 << t
    a = np.arange(1 << m)
    return len(idx) - 2 * popc(m)[a & mask]


def split3(B, n):
    """split level j0 and the classes (lists of positions) modulo 3^j0; (None, [all]) if B never splits."""
    a = v_p(n, 3)
    for j in range(1, a + 1):
        cl = {}
        for t, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(t)
        if len(cl) > 1:
            return j, [cl[r] for r in sorted(cl)]
    return None, [list(range(len(B)))]


def nprime(A, n):
    """|N'(A)|: signings of A outside sum 0 that are bad at some divisor of n prime to 3; also the array."""
    m = len(A)
    s = sums_on(m, list(range(m)))
    acc = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        if d % 3 != 0:
            acc |= bad_at(A, d)
    acc &= (s != 0)
    return int(acc.sum()), acc


def analyse(B, n, want_sets=False):
    """All the sets of the text for a multiset B of Z_n, counted exactly."""
    m = len(B)
    tab = bad_table(B, n)
    s = sums_on(m, list(range(m)))
    F0 = (s == 0)
    assert (tab[1] == F0).all()
    j0, cls = split3(B, n)
    bad = np.zeros(1 << m, dtype=bool)
    N = np.zeros(1 << m, dtype=bool)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    P5 = np.zeros(1 << m, dtype=bool)
    for d, t in tab.items():
        bad |= t
        v = v_p(d, 3)
        if v == 0:
            N |= t
        if j0 is not None:
            if v == j0:
                II |= t
            elif v > j0:
                III |= t
        f = factor(d)
        if len(f) == 1 and f[0][0] == 5:
            P5 |= t
    out = dict(m=m, n=n, j0=j0, split=tuple(sorted((len(c) for c in cls), reverse=True)),
               bad=int(bad.sum()), F0=int(F0.sum()), out=int((bad & ~F0).sum()),
               Np=int((N & ~F0).sum()), II_out=int((II & ~F0).sum()), III_out=int((III & ~F0).sum()),
               N5_out=int((P5 & ~F0).sum()))
    if len(cls) == 3:
        sg = [sums_on(m, c) for c in cls]
        eq = (sg[0] == sg[1]) & (sg[1] == sg[2])
        E = eq & ~F0
        Sp = II & ~F0 & ~eq
        out['E'] = int(E.sum())
        out['E_in_II'] = bool((E & ~II).sum() == 0)
        out['Sp'] = int(Sp.sum())
        out['cover'] = bool(((bad & ~F0) & ~(E | Sp | (III & ~F0) | (N & ~F0))).sum() == 0)
        out['nc'] = []
        for c in range(3):
            A = [B[t] for u in range(3) if u != c for t in cls[u]]
            out['nc'].append(nprime(A, n)[0])
        out['cls'] = cls
        if want_sets:
            out['sets'] = dict(E=E, Sp=Sp, III=III & ~F0, Np=N & ~F0, F0=F0, bad=bad, sg=sg, II=II)
    return out
