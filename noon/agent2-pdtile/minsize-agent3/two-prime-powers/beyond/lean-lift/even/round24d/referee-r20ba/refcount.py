"""Referee's counter, written from the definition (imports no other counter).
A signing eps of a list L of elements of Z_n is bad at d (d | n) iff sum_b eps_b zeta^b = 0 for a primitive d-th root zeta.
Z[zeta_d] is the tensor product of the Z[zeta_q], q the prime powers of d; zeta_d^b -> tensor of zeta_q^(b mod q);
zeta_q^r is written in the basis zeta_q^s, s < phi(q) (Phi_q(x) = sum_{j<p} x^(j q/p)).  The signing is bad at d iff every
coordinate (an integer linear form in the signs) vanishes.  An exact row basis of the forms is found by fraction-free
elimination; candidates are found by one random integer combination of the basis forms (meet two halves), and every
candidate is then tested with every basis form in integers: the sets returned are exact."""
import numpy as np
from math import gcd

_rng = np.random.default_rng(20261202)


def factorize(n):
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
    for p, k in factorize(n):
        ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)


def vp(d, p):
    k = 0
    while d % p == 0:
        d //= p
        k += 1
    return k


def zeta_vec(r, p, q):
    phi = q - q // p
    if r < phi:
        return {r: 1}
    s = r - phi
    return {j * (q // p) + s: -1 for j in range(p - 1)}


def form_basis(res, d):
    """res: residues mod d of the elements, in order.  Returns a list of independent integer rows (one entry for each
    element) spanning the row space of all coordinate forms."""
    fac = factorize(d)
    distinct = sorted(set(res))
    col = {r: i for i, r in enumerate(distinct)}
    t = len(distinct)
    rows = {}
    for r in distinct:
        vec = {(): 1}
        for (p, k) in fac:
            q = p ** k
            zv = zeta_vec(r % q, p, q)
            vec = {key + (i,): c * c2 for key, c in vec.items() for i, c2 in zv.items()}
        for key, c in vec.items():
            rows.setdefault(key, [0] * t)[col[r]] = c
    uniq = set()
    for row in rows.values():
        tup = tuple(row)
        first = next(x for x in tup if x != 0)
        if first < 0:
            tup = tuple(-x for x in tup)
        uniq.add(tup)
    basis = []
    for tup in sorted(uniq):
        r = list(tup)
        for pc, br, _ in basis:
            if r[pc]:
                a, b = br[pc], r[pc]
                r = [a * x - b * y for x, y in zip(r, br)]
        if any(r):
            g = 0
            for x in r:
                g = gcd(g, x)
            r = [x // g for x in r]
            pc = next(i for i, x in enumerate(r) if x)
            basis.append((pc, r, tup))
            if len(basis) == t:
                break
    return [[orig[col[b]] for b in res] for (_, _, orig) in basis]


def half_table(h):
    t = np.zeros(1, dtype=np.int64)
    for x in h:
        t = np.concatenate([t - x, t + x])
    return t


def bad_set(L, d):
    """sorted array of the indices s (bit k of s set: sign +1 on element k) of the signings of L that are bad at d"""
    m = len(L)
    res = [b % d for b in L]
    R = np.array(form_basis(res, d), dtype=np.int64)
    w = _rng.integers(1, 1 << 35, size=R.shape[0]).astype(np.int64)
    h = w @ R
    lo = m // 2
    fl = half_table(h[:lo])
    fh = half_table(h[lo:])
    # pairs with fh[j] + fl[i] == 0 ; index j * 2^lo + i
    order = np.argsort(fl, kind='stable')
    fls = fl[order]
    left = np.searchsorted(fls, -fh, side='left')
    right = np.searchsorted(fls, -fh, side='right')
    cnt = right - left
    tot = int(cnt.sum())
    if tot == 0:
        return np.zeros(0, dtype=np.int64)
    js = np.repeat(np.arange(len(fh), dtype=np.int64), cnt)
    start = np.repeat(left, cnt)
    offs = np.arange(tot, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    idx = (js << lo) | order[start + offs]
    if R.shape[0] > 1:
        keep = np.ones(len(idx), dtype=bool)
        ar = np.arange(m, dtype=np.int64)
        RT = R.T.copy()
        step = 1 << 18
        for st in range(0, len(idx), step):
            ch = idx[st:st + step]
            signs = ((ch[:, None] >> ar) & 1) * 2 - 1
            keep[st:st + step] = ~np.any(signs @ RT, axis=1)
        idx = idx[keep]
    idx.sort()
    return idx


def bad_bool(L, d):
    b = np.zeros(1 << len(L), dtype=bool)
    b[bad_set(L, d)] = True
    return b


def crt(residues, moduli):
    x, M = 0, 1
    for r, m in zip(residues, moduli):
        # solve x + M*t = r mod m
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t
        M *= m
    return x % M


def float_check(L, n, d):
    """independent instrument for small cases: floating point over all signings, primitive d-th root"""
    m = len(L)
    z = np.exp(2j * np.pi * (np.array(L) % d) / d)
    t = np.zeros(1, dtype=np.complex128)
    for x in z:
        t = np.concatenate([t - x, t + x])
    return np.flatnonzero(np.abs(t) < 1e-7)
