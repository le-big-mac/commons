# Referee's counter, written from the definition (not from the author's rlib.py / frame24.py).
# A signing eps of a multiset B in Z_n is bad at d (d | n) iff Phi_d(x) divides F(x) = sum eps_b x^(b mod d),
# iff F(x) * prod_{p | d} (1 - x^(d/p)) == 0 modulo x^d - 1   (x^d - 1 is squarefree; every Phi_k, k | d, k < d,
# divides some x^(d/p) - 1, and Phi_d is prime to each of them).
# So eps is bad at d iff eps @ G == 0 for an integer matrix G with one row per element; exact integer arithmetic.
# The bad set at d is found over ALL signings by meeting two halves with an exact (lexicographic) grouping of rows.
import numpy as np
from itertools import combinations


def prime_factors(d):
    ps = []
    p = 2
    while p * p <= d:
        if d % p == 0:
            ps.append(p)
            while d % p == 0:
                d //= p
        p += 1
    if d > 1:
        ps.append(d)
    return ps


def divisors(n):
    ds = [1]
    for p in prime_factors(n):
        k = 0
        m = n
        while m % p == 0:
            m //= p
            k += 1
        ds = [x * p ** j for x in ds for j in range(k + 1)]
    return sorted(ds)


def gmat(elems, d):
    ps = prime_factors(d)
    shifts = []
    for r in range(len(ps) + 1):
        for S in combinations(ps, r):
            shifts.append((sum(d // p for p in S) % d, (-1) ** r))
    cols = {}
    rows = []
    for b in elems:
        r = {}
        for s, sg in shifts:
            c = (b + s) % d
            r[c] = r.get(c, 0) + sg
        rows.append(r)
        for c in r:
            if c not in cols:
                cols[c] = len(cols)
    G = np.zeros((len(elems), len(cols)), dtype=np.int16)
    for i, r in enumerate(rows):
        for c, v in r.items():
            G[i, cols[c]] = v
    keep = np.any(G != 0, axis=0)
    G = G[:, keep]
    if G.shape[1] == 0:
        G = np.zeros((len(elems), 1), dtype=np.int16)
    return G


_signs = {}


def signs(h):
    if h not in _signs:
        a = np.arange(1 << h, dtype=np.int64)
        s = np.empty((1 << h, h), dtype=np.int16)
        for k in range(h):
            s[:, k] = 1 - 2 * ((a >> (h - 1 - k)) & 1)
        _signs[h] = s
    return _signs[h]


def badset(elems, d):
    """sorted int64 array of the indices of ALL signings of elems that are bad at d.
    index: element k has sign -1 iff bit (m-1-k) is set."""
    m = len(elems)
    h = m // 2
    G = gmat([b % d for b in elems], d)
    SL = signs(h) @ G[:h]
    SR = signs(m - h) @ G[h:]
    X = np.ascontiguousarray(np.vstack([SL, -SR]).astype(np.int16))
    _, inv = np.unique(X, axis=0, return_inverse=True)
    inv = np.asarray(inv).reshape(-1)
    nl = 1 << h
    gl = inv[:nl]
    gr = inv[nl:]
    ng = int(inv.max()) + 1
    cnt_r = np.bincount(gr, minlength=ng)
    order_r = np.argsort(gr, kind='stable')
    start_r = np.cumsum(cnt_r) - cnt_r
    na = cnt_r[gl]
    tot = int(na.sum())
    if tot == 0:
        return np.zeros(0, dtype=np.int64)
    a_rep = np.repeat(np.arange(nl, dtype=np.int64), na)
    first = np.cumsum(na) - na
    off = np.arange(tot, dtype=np.int64) - np.repeat(first, na)
    b = order_r[np.repeat(start_r[gl], na) + off]
    idx = a_rep * (1 << (m - h)) + b
    idx.sort()
    return idx


def check_direct(elems, d, idx):
    """exact re-check of signings (indices) at d by direct evaluation of eps @ G; returns bool array."""
    m = len(elems)
    G = gmat([b % d for b in elems], d).astype(np.int64)
    idx = np.asarray(idx, dtype=np.int64)
    s = np.empty((len(idx), m), dtype=np.int64)
    for k in range(m):
        s[:, k] = 1 - 2 * ((idx >> (m - 1 - k)) & 1)
    return ~np.any(s @ G, axis=1)


_pc = np.array([bin(i).count('1') for i in range(1 << 12)], dtype=np.int64)


def popcount(x):
    x = np.asarray(x, dtype=np.int64)
    return _pc[x & 4095] + _pc[(x >> 12) & 4095] + _pc[(x >> 24) & 4095]


def sigma(idx, m, lo, hi):
    """sum of the signs of the elements lo..hi-1 (of m) under the signings idx."""
    k = hi - lo
    sh = m - hi
    mask = (1 << k) - 1
    return k - 2 * popcount((np.asarray(idx, dtype=np.int64) >> sh) & mask)


def three_split(B, n):
    """(j0, classes) : the least j with B in more than one class modulo 3^j, the classes by size (largest first)."""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for b in B:
            cl.setdefault(b % 3 ** j, []).append(b)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: -len(c))
        j += 1
    return None, [list(B)]


def classes_mod(B, q):
    cl = {}
    for b in B:
        cl.setdefault(b % q, []).append(b)
    return cl


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def member(sorted_arr, idx):
    """bool: idx in sorted_arr (exact)."""
    idx = np.asarray(idx, dtype=np.int64)
    if len(sorted_arr) == 0:
        return np.zeros(len(idx), dtype=bool)
    pos = np.searchsorted(sorted_arr, idx)
    pos[pos >= len(sorted_arr)] = len(sorted_arr) - 1
    return sorted_arr[pos] == idx


def nprime_data(A, n, restrict=None):
    """for the multiset A on Z_n: the divisors e of n prime to 3; N'(A) (sorted indices); for each signing of N'(A)
    the bool row D (bad at e, over the divisors e > 1 prime to 3); the minimal-member matrix; Exc flags; A(A) flags."""
    E = [e for e in divisors(n) if e % 3 != 0]
    bad = {e: badset(A, e) for e in E}
    F0 = bad[1]
    E1 = [e for e in E if e > 1]
    if E1:
        allb = uniq(np.concatenate([bad[e] for e in E1]))
    else:
        allb = np.zeros(0, dtype=np.int64)
    Np = allb[~member(F0, allb)]
    D = np.zeros((len(Np), len(E1)), dtype=bool)
    for k, e in enumerate(E1):
        D[:, k] = member(bad[e], Np)
    Mn = D.copy()
    for k, e in enumerate(E1):
        for k2, e2 in enumerate(E1):
            if e2 != e and e % e2 == 0:
                Mn[:, k] &= ~D[:, k2]
    exc = Mn.sum(axis=1) >= 2
    p15 = np.array([e % 5 != 0 for e in E1], dtype=bool)
    inA = D[:, p15].any(axis=1) if p15.any() else np.zeros(len(Np), dtype=bool)
    return dict(E=E, E1=E1, bad=bad, F0=F0, Np=Np, D=D, Mn=Mn, exc=exc, inA=inA)


def uniq(x):
    """sorted distinct values (by sorting; exact)."""
    x = np.sort(np.asarray(x, dtype=np.int64))
    if len(x) == 0:
        return x
    keep = np.ones(len(x), dtype=bool)
    keep[1:] = x[1:] != x[:-1]
    return x[keep]
