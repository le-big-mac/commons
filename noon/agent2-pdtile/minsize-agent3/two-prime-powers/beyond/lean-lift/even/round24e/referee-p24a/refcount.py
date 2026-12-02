# Referee's own counter, written from the definition (not from the author's code).
# A signing eps of B (elements of Z_n) is bad at d | n iff sum_b eps_b zeta_d^b = 0.
# Exact: Z[zeta_d] is the tensor product of the Z[zeta_(p^a)], p^a || d, and
# zeta_(p^a)^r, 0 <= r < (p-1)p^(a-1), is a Z-basis of Z[zeta_(p^a)], with
# zeta^(s + (p-1)p^(a-1)) = - sum_(t < p-1) zeta^(s + t p^(a-1)).
import numpy as np
from math import comb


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
    return f


def divisors(n):
    ds = [1]
    for p, a in factorize(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def rows_at(B, d):
    """Integer matrix R (rows x len(B)): eps is bad at d iff R @ eps == 0."""
    pps = sorted(factorize(d).items())
    rows = {}
    for k, b in enumerate(B):
        terms = [((), 1)]
        for p, a in pps:
            q = p ** a
            r = b % q
            pa1 = p ** (a - 1)
            t, s = divmod(r, pa1)
            new = []
            for idx, c in terms:
                if t < p - 1:
                    new.append((idx + (r,), c))
                else:
                    for tt in range(p - 1):
                        new.append((idx + (s + tt * pa1,), -c))
            terms = new
        for idx, c in terms:
            rows.setdefault(idx, [0] * len(B))[k] += c
    uniq = sorted(set(tuple(v) for v in rows.values() if any(v)))
    return np.array(uniq, dtype=np.int16).reshape(len(uniq), len(B))


def signs(m):
    i = np.arange(1 << m, dtype=np.int64)
    return np.array([((i >> k) & 1) * 2 - 1 for k in range(m)], dtype=np.int16)


def bad_table(B, n):
    """d -> boolean array over the 2^m signings (bit k of the index set: +1 on element k)."""
    S = signs(len(B))
    out = {}
    for d in divisors(n):
        R = rows_at(B, d)
        ok = np.ones(S.shape[1], dtype=bool)
        for r in R:
            ok &= (r @ S == 0)
            if not ok.any():
                break
        out[d] = ok
    return out


def sums(m):
    return signs(m).sum(axis=0)


def split3(B, n):
    """(j, sizes sorted descending, list of index lists) ; j None if one class modulo the full power of 3."""
    a = factorize(n).get(3, 0)
    for j in range(1, a + 1):
        cl = {}
        for k, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(k)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda v: (-len(v), v))
            return j, tuple(len(v) for v in parts), parts
    return None, (len(B),), [list(range(len(B)))]


def bad24(B, n):
    """generator: (d, boolean array over the 2^m signings), meeting two halves; index = i1 + 2^h * i2."""
    m = len(B)
    h = m // 2
    S1 = signs(h)
    S2 = signs(m - h)
    N1 = 1 << h
    N2 = 1 << (m - h)
    for d in divisors(n):
        R = rows_at(B, d)
        H1 = (R[:, :h] @ S1).astype(np.int8)
        H2 = (-(R[:, h:] @ S2)).astype(np.int8)
        allk = np.ascontiguousarray(np.concatenate([H1.T, H2.T]))
        v = allk.view(np.dtype((np.void, allk.shape[1]))).ravel()
        _, inv = np.unique(v, return_inverse=True)
        inv = inv.ravel()
        id1 = inv[:N1]
        id2 = inv[N1:]
        o1 = np.argsort(id1, kind='stable')
        o2 = np.argsort(id2, kind='stable')
        s1 = id1[o1]
        s2 = id2[o2]
        common = np.intersect1d(s1, s2)
        mark = np.zeros(N1 * N2, dtype=bool)
        lo1 = np.searchsorted(s1, common, 'left')
        hi1 = np.searchsorted(s1, common, 'right')
        lo2 = np.searchsorted(s2, common, 'left')
        hi2 = np.searchsorted(s2, common, 'right')
        for a1, b1, a2, b2 in zip(lo1, hi1, lo2, hi2):
            i1 = o1[a1:b1]
            i2 = o2[a2:b2]
            mark[(i1[None, :] + N1 * i2[:, None]).ravel()] = True
        yield d, mark


def class_sum24(m, idx):
    """sum of the signs on the elements idx, for every signing (index = i1 + 2^h * i2), int8."""
    h = m // 2
    S1 = signs(h)
    S2 = signs(m - h)
    a = np.zeros(1 << h, dtype=np.int8)
    b = np.zeros(1 << (m - h), dtype=np.int8)
    for k in idx:
        if k < h:
            a += S1[k].astype(np.int8)
        else:
            b += S2[k - h].astype(np.int8)
    return (a[None, :] + b[:, None]).ravel()


def count_pairs(C, K, n):
    """pairs of the text: (eta, eta') bad signings of C, K, bad at one common divisor, not both of sum 0.
    returns (number, dict of facts)."""
    tC = bad_table(C, n)
    tK = bad_table(K, n)
    P = np.zeros((1 << len(C), 1 << len(K)), dtype=bool)
    for d in tC:
        if tC[d].any() and tK[d].any():
            P |= np.outer(tC[d], tK[d])
    zC = tC[1]
    zK = tK[1]
    P &= ~np.outer(zC, zK)
    return int(P.sum()), tC, tK


def facts(A, n, t=None):
    """what the proofs use of a class: split level, 3-split, |Bad|, |O|, |N'|, |III|, |Z_>=|, (P1)."""
    if t is None:
        t = bad_table(A, n)
    j, s, parts = split3(A, n)
    z = t[1]
    bad = np.zeros_like(z)
    N = np.zeros_like(z)
    III = np.zeros_like(z)
    ge = np.zeros_like(z)
    lt = np.zeros_like(z)
    for d, a in t.items():
        bad |= a
        if d % 3 != 0:
            N |= a
        if j is not None and v3(d) > j:
            III |= a
        if j is not None and v3(d) >= j:
            ge |= a
        if j is None or v3(d) < j:
            lt |= a
    O = bad & ~z
    return dict(j=j, s=s, bad=int(bad.sum()), O=int(O.sum()), NP=int((N & ~z).sum()),
                III=int(III.sum()), Zge=int((ge & z).sum()),
                P1=bool(not (lt & ~N).any()), Oset=O, Nset=N, geset=ge)
