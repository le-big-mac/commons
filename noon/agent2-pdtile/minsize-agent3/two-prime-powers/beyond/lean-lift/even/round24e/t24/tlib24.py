"""T22: helpers of the tests.  Exact tables of bad signings of a class (a multiset of r <= 19 elements) by divisor
(integer vectors, lib22.elem_vecs; a random integer functional first, then the whole vector for the signings that
pass: exact), builders of multisets from random trees of 3-splits (the function `tree` is T20's, test_l1715.py),
the 3-split of a multiset on Z_n."""
import numpy as np
import lib24t as lib22
_S = {}; _rng = np.random.default_rng(22120107)
def signs(r):
    """all 2^r signings as a 2^r x r matrix of +-1 (int64); bit i set = sign -1 on element i"""
    if r not in _S:
        idx = np.arange(1 << r, dtype=np.int64); _S[r] = (1 - 2 * ((idx[:, None] >> np.arange(r)[None, :]) & 1)).astype(np.int64)
    return _S[r]
def bad_table(A, divs):
    """dict d -> boolean vector over all 2^r signings of the class A: bad at d (exact; d = 1: sum 0)"""
    S = signs(len(A)); out = {}
    for d in divs:
        if d == 1: out[1] = S.sum(axis=1) == 0; continue
        V = lib22.elem_vecs(A, d); v = _rng.integers(1, 1 << 30, size=V.shape[1], dtype=np.int64)
        cand = np.nonzero(S @ (V @ v) == 0)[0]; ok = np.zeros(len(S), dtype=bool)
        for c0 in range(0, len(cand), 8192):
            c = cand[c0:c0 + 8192]; ok[c] = ~np.any(S[c] @ V != 0, axis=1)
        out[d] = ok
    return out
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def split3(A, n):
    """(j, sizes sorted, list of index lists) of the first split of A on Z_n; (None, (r,), [all]) if A lies in one class modulo 3^v3(n)"""
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for i, x in enumerate(A): cl.setdefault(x % 3 ** j, []).append(i)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda v: -len(v)); return j, tuple(len(p) for p in parts), parts
        j += 1
    return None, (len(A),), [list(range(len(A)))]
def crt(res):
    x, Mm = 0, 1
    for q, r in res:
        t = ((r - x) * pow(Mm, -1, q)) % q; x += Mm * t; Mm *= q
    return x
def tree(rng, m, level, maxlevel, force=None):
    """m digit strings (lists) for the levels level .. maxlevel-1 of the 3-tree, from random splits"""
    if level >= maxlevel: return [[] for _ in range(m)]
    if force is None and (m <= 1 or rng.random() < (0.15 if m > 5 else 0.4)):
        d = rng.randrange(3)
        return [[d] + t for t in tree(rng, m, level + 1, maxlevel)] if m > 1 and rng.random() < 0.3 else [[d] + [rng.randrange(3) for _ in range(maxlevel - level - 1)]] * m
    if force is not None: parts = force
    else:
        r = rng.random()
        if m >= 3 and r < 0.3: parts = (m - 2, 1, 1)
        elif m >= 4 and r < 0.45: parts = (m - 2, 2)
        elif m >= 3 and r < 0.6: parts = (m - 2 * (m // 3), m // 3, m // 3)
        elif m >= 6 and r < 0.8: parts = (m - 4, 2, 2)
        else:
            a = rng.randint(1, m - 1); c = rng.randint(0, m - a); parts = tuple(x for x in (a, c, m - a - c) if x)
    out = []
    for d, k in zip(rng.sample(range(3), len(parts)), parts): out += [[d] + t for t in tree(rng, k, level + 1, maxlevel)]
    return out
def built_class(rng, n, r, lead=(), force=None, palsize=4, pairs=0.85):
    """a class of r elements on Z_n: 3-adic digits = lead (fixed first digits) then a random tree; other primes by palette,
    equal for elements with one digit string with probability `pairs`"""
    a = v3(n); rest = [q for p, q in lib22.ppfac(n) if q % 3]
    digs = tree(rng, r, len(lead), a, force)
    pal = {q: rng.sample(range(q), rng.randint(1, min(q, palsize))) for q in rest}; memo = {}; A = []
    for dg in digs:
        full = list(lead) + dg; key = tuple(dg) if rng.random() < pairs else (tuple(dg), rng.random())
        if key not in memo: memo[key] = [(q, rng.choice(pal[q])) for q in rest]
        A.append(crt([(3 ** a, sum(d * 3 ** i for i, d in enumerate(full)) % 3 ** a)] + memo[key]))
    return A
