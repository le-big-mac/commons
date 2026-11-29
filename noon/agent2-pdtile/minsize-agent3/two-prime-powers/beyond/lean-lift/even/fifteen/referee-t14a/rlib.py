# Referee's library (written from the definitions; no code of the author's is imported).
# A signing is bad at d if sum eps_b X^(b mod d) is 0 modulo the cyclotomic polynomial Phi_d (exact integers).
import numpy as np
from functools import lru_cache


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def polydiv_exact(num, den):
    num = list(num)
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]
        q[i] = c
        if c:
            for j, dj in enumerate(den):
                num[i + j] -= c * dj
    assert not any(num)
    return q


@lru_cache(None)
def cyclo(d):
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = polydiv_exact(num, list(cyclo(e)))
    return tuple(num)


@lru_cache(None)
def resmat(d):
    phi = list(cyclo(d))
    k = len(phi) - 1
    rows = []
    cur = [0] * k
    cur[0] = 1
    for _ in range(d):
        rows.append(cur[:])
        top = cur[k - 1]
        cur = [0] + cur[:k - 1]
        if top:
            for t in range(k):
                cur[t] -= top * phi[t]
    return np.array(rows, dtype=np.float64)


_wrng = np.random.default_rng(20261129)


@lru_cache(None)
def wvec(d):
    k = resmat(d).shape[1]
    return _wrng.integers(-(1 << 20), 1 << 20, size=k).astype(np.float64)


@lru_cache(None)
def signs(m):
    N = 1 << (m - 1)
    idx = np.arange(N)
    S = np.ones((N, m))
    for j in range(1, m):
        S[:, j] = 1 - 2 * ((idx >> (j - 1)) & 1)
    return S


def badmask(B, d):
    """exact: the signings (first sign +) of B that are bad at d"""
    S = signs(len(B))
    R = resmat(d)[np.array(B) % d]
    proj = S @ (R @ wvec(d))          # a bad signing has projection 0; candidates are then checked exactly
    cand = np.flatnonzero(proj == 0)
    out = np.zeros(S.shape[0], dtype=bool)
    if cand.size:
        V = S[cand] @ R
        ok = ~np.any(V != 0, axis=1)
        out[cand[ok]] = True
    return out


def badmask_plain(B, d):
    S = signs(len(B))
    R = resmat(d)[np.array(B) % d]
    V = S @ R
    return ~np.any(V != 0, axis=1)


def vp(d, p):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k


def primes_of(d):
    ps = []
    p = 2
    while d > 1:
        if d % p == 0:
            ps.append(p)
            while d % p == 0:
                d //= p
        p += 1
    return ps


def groups(B, p, i):
    g = {}
    for b in B:
        sub = g.setdefault(b % p ** (i - 1), {})
        sub.setdefault(b % p ** i, []).append(b)
    return g


def is_live(B, p, i):
    return any(len(s) == p for s in groups(B, p, i).values())


def struct(B, p, i):
    g = groups(B, p, i)
    full = tuple(sorted((tuple(sorted((len(v) for v in s.values()), reverse=True)) for s in g.values() if len(s) == p), reverse=True))
    out = tuple(sorted((len(v) for s in g.values() if len(s) < p for v in s.values()), reverse=True))
    return full, out


def live_levels(B, n, p):
    lv = []
    i = 1
    while n % p ** i == 0:
        if is_live(B, p, i):
            lv.append(i)
        i += 1
    return lv


ONES5 = (1, 1, 1, 1, 1)
# the lemma's list for N_5 (number of signings); structures of the first live level of 5: (full groups, sizes of the subclasses outside)
EXP5 = {
    (((4, 4, 2, 2, 2),), ()): 32,
    (((6, 2, 2, 2, 2),), ()): 30,
    (((5, 1, 1, 1, 1), ONES5), ()): 20,
    (((3, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ()): 18,
    (((3, 3, 1, 1, 1), ONES5), ()): 18,
    (((4, 2, 2, 2, 2),), (2,)): 16,
    (((3, 1, 1, 1, 1), ONES5), (2,)): 12,
    (((2, 2, 2, 2, 2),), (4,)): 12,
    (((2, 2, 2, 2, 2),), (2, 2)): 8,
    ((ONES5, ONES5), (4,)): 12,
    ((ONES5, ONES5), (2, 2)): 8,
}
O6 = (1,) * 6
# case (C): bounds of the proof by structure (sizes of the one full group of 7; sizes of the subclasses outside)
BND7 = {
    ((1,) * 7, (7,)): 16,
    ((1,) * 7, (5, 2)): 8,
    ((3,) + O6, (5,)): 12,
    ((4,) + O6, (4,)): 12,
    ((4,) + O6, (2, 2)): 8,
    ((6,) + O6, (2,)): 16,
    ((8,) + O6, ()): 26,
    ((4, 3, 1, 1, 1, 1, 1), (2,)): 12,
    ((6, 3, 1, 1, 1, 1, 1), ()): 24,
    ((5, 4, 1, 1, 1, 1, 1), ()): 20,
    ((4, 3, 3, 1, 1, 1, 1), ()): 18,
}


def check14(B, n):
    """All statements of Lemma R14 and Lemma N14 on one multiset of fourteen elements; divisors prime to 3 only.
    Returns (number of signings in N', list of failures, info)."""
    m = len(B)
    assert m == 14
    S = signs(m)
    sums = S.sum(axis=1)
    nz = sums != 0
    alleq = np.abs(sums) == m
    divs = [d for d in divisors(n) if d > 1 and d % 3 != 0]
    M = {d: badmask(B, d) for d in divs}
    fails = []
    lv = {p: live_levels(B, n, p) for p in primes_of(n) if p != 3}
    zero = np.zeros(S.shape[0], dtype=bool)
    Np = zero.copy()
    for d in divs:
        Np |= M[d] & nz
    # Lemma R14 (all signings, sum 0 included)
    for d in divs:
        for p in (5, 7):
            k = vp(d, p)
            if k and k in lv.get(p, []) and lv[p][0] < k and M[d].any():
                fails.append(('R14', p, d, int(M[d].sum())))
    def alllive(d):
        return all(vp(d, p) in lv.get(p, []) for p in primes_of(d))
    live_divs = [d for d in divs if alllive(d)]
    cover = zero.copy()
    for d in live_divs:
        cover |= M[d] & nz
    if (Np & ~cover).any():
        fails.append(('F2 cover',))
    i1 = lv[5][0] if lv.get(5) else None
    st5 = struct(B, 5, i1) if i1 else None
    N5 = (M[5 ** i1] & nz) if i1 else zero
    exp5 = EXP5.get(st5, 0) if i1 else 0
    n5 = 2 * int(N5.sum())
    if n5 != exp5:
        fails.append(('N5 count', st5, n5, exp5))
    if N5.any() and not np.all(np.abs(sums[N5]) == 10):
        fails.append(('N5 sum',))
    if N5.any():
        mx = max(len(v) for s in groups(B, 5, i1).values() for v in s.values())
        if mx > 6 or (mx == 6 and st5 != (((6, 2, 2, 2, 2),), ())):
            fails.append(('N5 class size', st5, mx))
    N7c = zero.copy(); N7x = zero.copy(); N11 = zero.copy()
    st7x = None
    eq7 = False
    for d in live_divs:
        q = max(primes_of(d))
        mk = M[d] & nz
        if not mk.any():
            continue
        if q == 5:
            if d != 5 ** i1:
                fails.append(('bad at a later live level of 5', d))
        elif q == 7:
            l = vp(d, 7)
            full, out = struct(B, 7, l)
            if len(full) == 2 or min(full[0]) >= 2:
                N7c |= mk
                if (mk & alleq).any():
                    eq7 = True
                if (mk & ~alleq).any():
                    fails.append(('N7c not equal signs', d, full, out))
                if not (full == ((1,) * 7, (1,) * 7) or full == ((2,) * 7,)):
                    fails.append(('N7c structure', d, full, out))
            else:
                N7x |= mk
                st7x = (full[0], out)
                if i1 is None or d != 7 ** l * 5 ** i1:
                    fails.append(('N7x divisor', d, l, i1))
                if l != lv[7][0]:
                    fails.append(('N7x at a later live level of 7', d))
                if 2 * int(mk.sum()) > BND7.get((full[0], out), 0):
                    fails.append(('N7x bound', full, out, 2 * int(mk.sum())))
                # the single elements in one class modulo 5^(i_1), with an odd number of every subclass of 3 or 5
                if i1:
                    g = [s for s in groups(B, 7, l).values() if len(s) == 7][0]
                    singles = [v[0] for v in g.values() if len(v) == 1]
                    cls = {b % 5 ** i1 for b in singles}
                    if len(singles) < 4 or len(cls) != 1:
                        fails.append(('N7x singles', full, out))
                    else:
                        c0 = cls.pop()
                        for v in g.values():
                            if len(v) in (3, 5) and sum(1 for b in v if b % 5 ** i1 == c0) % 2 == 0:
                                fails.append(('N7x odd number', full, out))
        elif q == 11:
            N11 |= mk
        else:
            fails.append(('largest prime', q, d))
    n7c, n7x, n11 = 2 * int(N7c.sum()), 2 * int(N7x.sum()), 2 * int(N11.sum())
    if n7x > 26:
        fails.append(('N7x > 26', n7x))
    if n11 > 2:
        fails.append(('N11 > 2', n11))
    if n11 and st5 != (((10, 1, 1, 1, 1),), ()):
        fails.append(('N11 structure of 5', st5))
    if n5 and (n7x or n11):
        fails.append(('CROSS', st5, st7x, n5, n7x, n11))
    if (Np != (N5 | N7c | N7x | N11)).any():
        fails.append(('union',))
    tot = 2 * int(Np.sum())
    if tot > 34:
        fails.append(('N-prime > 34', tot))
    if not n5 and tot > 30:
        fails.append(('N-prime > 30 with N5 empty', tot))
    if tot > 32 and not (tot == 34 and st5 == (((4, 4, 2, 2, 2),), ()) and eq7):
        fails.append(('more than 32', tot, st5))
    info = dict(n5=n5, n7c=n7c, n7x=n7x, n11=n11, st5=st5, st7x=st7x, lv=lv, i1=i1)
    return tot, fails, info


def crt(residues, moduli):
    n = 1
    for q in moduli:
        n *= q
    x = 0
    for r, q in zip(residues, moduli):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n
