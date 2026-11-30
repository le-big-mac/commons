# rfc.py -- the referee's own exact counter, written from the definition (not from the author's code).
# A signing eps of a multiset B of Z_n is bad at d (d | n) if sum eps_b zeta^b = 0 for a primitive d-th root zeta,
# that is if sum eps_b X^(b mod d) is divisible by the cyclotomic polynomial Phi_d(X).  Exact integer arithmetic:
# X^b mod Phi_d as an integer vector; a random integer functional is used only as a screen, every candidate is
# then checked on the whole vector.
import numpy as np
from functools import lru_cache


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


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


def mobius(n):
    f = factor(n)
    if any(e > 1 for e in f.values()):
        return 0
    return -1 if len(f) % 2 else 1


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def pdivexact(a, b):
    a = list(a)
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1] // b[-1]
        q[i] = c
        if c:
            for j, y in enumerate(b):
                a[i + j] -= c * y
    assert not any(a)
    return q


@lru_cache(maxsize=None)
def cyclo(n):
    num, den = [1], [1]
    for d in divisors(n):
        mu = mobius(n // d)
        if mu == 0:
            continue
        f = [-1] + [0] * (d - 1) + [1]
        if mu == 1:
            num = pmul(num, f)
        else:
            den = pmul(den, f)
    return tuple(pdivexact(num, den))


@lru_cache(maxsize=None)
def powtab(d):
    phi = cyclo(d)
    deg = len(phi) - 1
    rows = np.zeros((d, deg), dtype=np.int64)
    cur = [0] * deg
    cur[0] = 1
    for b in range(d):
        rows[b] = cur
        top = cur[deg - 1]
        cur = [0] + cur[:-1]
        if top:
            for j in range(deg):
                cur[j] -= top * phi[j]
    return rows


@lru_cache(maxsize=None)
def signs(m):
    """all signings of m elements with first sign +, as int64 (2^(m-1), m)"""
    idx = np.arange(1 << (m - 1), dtype=np.int64)
    S = np.ones((1 << (m - 1), m), dtype=np.int64)
    for j in range(1, m):
        S[:, j] = 1 - 2 * ((idx >> (j - 1)) & 1)
    return S


_rng = np.random.default_rng(20261130)


def bad_masks(B, n, divs=None):
    """dict d -> boolean mask over the signings with first sign + : bad at d (exact)"""
    m = len(B)
    S = signs(m)
    Bv = np.array(B, dtype=np.int64)
    out = {}
    for d in (divs if divs is not None else divisors(n)):
        rv = powtab(d)[Bv % d]
        w = _rng.integers(-(1 << 28), 1 << 28, size=rv.shape[1], dtype=np.int64)
        h = rv @ w
        sums = S @ h
        cand = np.nonzero(sums == 0)[0]
        mask = np.zeros(S.shape[0], dtype=bool)
        if len(cand):
            full = S[cand] @ rv
            ok = ~full.any(axis=1)
            mask[cand[ok]] = True
        out[d] = mask
    return out


def v3(d):
    v = 0
    while d % 3 == 0:
        d //= 3
        v += 1
    return v


def three_split(B, n):
    """(j0, classes) : the first level of 3 at which B meets more than one class; classes = lists of indices,
    sorted by size, largest first; (None, None) if there is none"""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % (3 ** j), []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
    return None, None


def pieces(B, n, masks=None):
    """the pieces of Bad(B) for a multiset with a first split of three classes C, Y, Z (numbers of signings of 2^m)"""
    m = len(B)
    S = signs(m)
    if masks is None:
        masks = bad_masks(B, n)
    j0, cls = three_split(B, n)
    F0 = masks[1]
    anyb = np.zeros_like(F0)
    N = np.zeros_like(F0)
    II = np.zeros_like(F0)
    III = np.zeros_like(F0)
    for d, mk in masks.items():
        anyb |= mk
        if d % 3:
            N |= mk
        if j0 is not None:
            if v3(d) == j0:
                II |= mk
            elif v3(d) > j0:
                III |= mk
    res = {'bad': 2 * int(anyb.sum()), 'F0': 2 * int(F0.sum()), 'out': 2 * int((anyb & ~F0).sum()),
           'N1': 2 * int((N & ~F0).sum()), 'j0': j0}
    res['_N1mask'] = N & ~F0
    if j0 is None:
        return res
    res['split'] = tuple(len(c) for c in cls)
    sig = [S[:, c].sum(axis=1) for c in cls]
    alleq = np.ones_like(F0)
    for s in sig[1:]:
        alleq &= (s == sig[0])
    E = alleq & (sig[0] != 0)
    Sp = II & ~F0 & ~alleq
    res['E'] = 2 * int(E.sum())
    res['EinII'] = 2 * int((E & II).sum())
    res['S1'] = 2 * int(Sp.sum())
    res['III'] = 2 * int((III & ~F0).sum())
    res['III-N'] = 2 * int((III & ~F0 & ~N).sum())
    res['S1uN1'] = 2 * int(((Sp | N) & ~F0).sum())
    res['S1nN1'] = 2 * int((Sp & N & ~F0).sum())
    res['cover'] = bool(((anyb & ~F0) <= (E | Sp | (III & ~F0) | (N & ~F0))).all())
    res['_Smask'] = Sp
    res['_cls'] = cls
    return res


def nprime14(A, n):
    """for a multiset A (any size): the signings (first sign +) bad at some d | n prime to 3, outside sum 0;
    returns (mask of N'(A), mask of N°(A) = those without all signs equal)"""
    m = len(A)
    S = signs(m)
    masks = bad_masks(A, n, [d for d in divisors(n) if d % 3])
    N = np.zeros(S.shape[0], dtype=bool)
    for d, mk in masks.items():
        if d > 1:
            N |= mk
    Np = N & ~masks[1]
    alleq = (S.sum(axis=1) == m)
    return Np, Np & ~alleq


def crt(res, mods):
    """the element of Z_(prod mods) with the given residues (mods pairwise coprime)"""
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        k = n // q
        x += r * k * pow(k, -1, q)
    return x % n
