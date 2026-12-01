"""Role K23 (copied from the twenty-one-element text K21, its lib21.py, unchanged but for this line and the last two).  Exact tools for twenty-one elements (any number m of elements): "bad at d" by slices, in integers.
The method is that of the nineteen-element text's lib19.py (read; the recursion over the primes of d is copied from it):
for a prime p with p^a || d the ring Z[zeta_d] is free over Z[zeta_(d/p^a)] with the basis X^(r + p^(a-1) t), r < p^(a-1),
t < p-1, so the signed sum is 0 iff in every class r modulo p^(a-1) (a "group") the p partial sums by the digit t (the
"slices") are equal in Z[zeta_(d/p^a)]; the recursion ends at d = 1 with an integer sum of signs.
My own here: the last step.  The signings with first sign + are the indices idx < 2^(m-1) (element j >= 1 has the sign
1 - 2*bit(j-1) of idx); an integer form  sum c_j eps_j  is  c_0 + lo[idx & mask] + hi[idx >> nlo]  with two small tables,
so that a form is evaluated on all signings by one outer sum, and on a list of survivors by two look-ups."""
import numpy as np

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divisors(n):
    ds = [1]
    for p, e in factor(n).items(): ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)
_T = {}
def tables(m):
    if m not in _T:
        nlo = (m - 1) // 2; nhi = m - 1 - nlo
        LB = (1 - 2 * ((np.arange(1 << nlo)[:, None] >> np.arange(nlo)[None, :]) & 1)).astype(np.int8)
        HB = (1 - 2 * ((np.arange(1 << nhi)[:, None] >> np.arange(nhi)[None, :]) & 1)).astype(np.int8)
        _T[m] = (nlo, nhi, LB, HB)
    return _T[m]
def nsign(m): return 1 << (m - 1)
def form(m, items, coefs):
    """(c0, lo, hi) of the integer form sum coefs[k] * eps[items[k]]"""
    nlo, nhi, LB, HB = tables(m)
    c0 = 0; cl = np.zeros(nlo, np.int8); ch = np.zeros(nhi, np.int8)
    for it, c in zip(items, coefs):
        if it == 0: c0 += c
        elif it <= nlo: cl[it - 1] += c
        else: ch[it - 1 - nlo] += c
    return c0, LB @ cl, HB @ ch
def where_form(m, items, coefs, target, surv=None):
    """the indices (among surv; all if None) at which the form equals target"""
    nlo = tables(m)[0]
    c0, lo, hi = form(m, items, coefs)
    if surv is None:
        return np.flatnonzero((hi[:, None] + lo[None, :]).ravel() == target - c0)
    if surv.size == 0: return surv
    return surv[(hi[surv >> nlo] + lo[surv & ((1 << nlo) - 1)]) == target - c0]
def sign_of(m, j, idx):
    """the sign of element j at the indices idx"""
    if j == 0: return np.ones(len(idx), np.int8)
    return (1 - 2 * ((idx >> (j - 1)) & 1)).astype(np.int8)
EMPTY = np.zeros(0, dtype=np.int64)
def _van(B, m, items, coefs, pps, surv):
    """the survivors at which  sum_k coefs[k] * eps[items[k]] * zeta^(B[items[k]])  vanishes at the primitive roots of
    order prod(p^a for (p, a) in pps); surv None = all signings with first sign +"""
    if (surv is not None and surv.size == 0): return surv
    if len(items) == 0: return surv
    if len(items) == 1: return EMPTY
    if not pps:
        return where_form(m, items, coefs, 0, surv)
    (p, a), rest = pps[0], pps[1:]
    groups = {}
    for it, c in zip(items, coefs):
        r = B[it] % (p ** a)
        groups.setdefault(r % (p ** (a - 1)), {}).setdefault(r, []).append((it, c))
    for g in sorted(groups.values(), key=lambda g: sum(len(s) for s in g.values())):
        subs = sorted(g.values(), key=len)
        if len(subs) < p:                       # an empty slice: every slice is 0
            for s in subs:
                surv = _van(B, m, [it for it, c in s], [c for it, c in s], rest, surv)
                if surv is not None and surv.size == 0: return surv
        else:                                   # p occupied slices: all equal to the first
            base = subs[0]
            for s in subs[1:]:
                surv = _van(B, m, [it for it, c in base] + [it for it, c in s], [c for it, c in base] + [-c for it, c in s], rest, surv)
                if surv is not None and surv.size == 0: return surv
    return surv
def bad_at(B, d):
    """indices (signings with first sign +) bad at d"""
    m = len(B)
    pps = sorted(factor(d).items(), reverse=True)
    r = _van(B, m, list(range(m)), [1] * m, pps, None)
    if r is None: r = np.arange(nsign(m), dtype=np.int64)
    return r
def first_bad(B, n, divs=None):
    """vector over the signings with first sign +: the least divisor at which bad, 0 if not bad"""
    m = len(B); first = np.zeros(nsign(m), dtype=np.int64)
    for d in (divs or divisors(n)):
        ix = bad_at(B, d)
        if ix.size:
            ix = ix[first[ix] == 0]; first[ix] = d
    return first
def count(B, n, detail=False, divs=None):
    first = first_bad(B, n, divs); tot = 2 * int((first > 0).sum())
    if detail:
        from collections import Counter
        byd = Counter(first[first > 0].tolist())
        return tot, {d: 2 * c for d, c in sorted(byd.items())}
    return tot
def crt(res, mods):
    x = 0; n = 1
    for r, m in zip(res, mods):
        t = ((r - x) * pow(n, -1, m)) % m
        x += n * t; n *= m
    return x
def classes(B, mod):
    cl = {}
    for i, b in enumerate(B): cl.setdefault(b % mod, []).append(i)
    return cl
def sizes(B, mod): return tuple(sorted((len(c) for c in classes(B, mod).values()), reverse=True))
BRIEF23 = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
NBRIEF = 111546435
