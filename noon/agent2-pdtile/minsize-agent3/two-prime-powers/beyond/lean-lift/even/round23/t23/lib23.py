"""Role T23: the nineteen-element text's lib19.py as the twenty-one-element text has it (lib21.py), copied; the one change: the table of signs is int8 (twenty-three elements).  The comment below is that text's.
Exact tools for the nineteen-element text (role T19).  A count by slices, in integers.
"Bad at d": the signed sum  sum eps_b zeta^b  at a primitive d-th root zeta is 0.  For a prime p with p^a || d the ring
Z[zeta_d] is Z[zeta_(d/p^a)][X]/(Phi_p(X^(p^(a-1)))), with basis X^(r + p^(a-1) t), r < p^(a-1), t < p-1, over
Z[zeta_(d/p^a)]; so the sum is 0 iff in every class r modulo p^(a-1) (a "group") the p partial sums by the digit t
(the "slices") are equal as elements of Z[zeta_(d/p^a)].  The recursion ends at d = 1 with an integer sum of signs.
All signings with first sign + are carried as a list of indices of survivors (a signing and its negative are bad
together).  Nothing is taken from the programs of the earlier texts; ref17.py (a copy of the seventeen-element
text's lib17.py, which decides "bad at d" by Kronecker products) is used only by check_lib19.py as a second counter."""
import numpy as np
from math import comb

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
_S = {}
def signs(m):
    if m not in _S:
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        A = np.ones((len(idx), m), dtype=np.int8)
        for j in range(m - 1): A[:, 1 + j] = 1 - 2 * ((idx >> j) & 1)
        _S[m] = A
    return _S[m]
EMPTY = np.zeros(0, dtype=np.int64)
def _van(B, A, items, coefs, pps, surv):
    """the survivors at which  sum_k coefs[k] * eps[items[k]] * zeta^(B[items[k]])  vanishes at the primitive roots of
    order prod(p^a for (p, a) in pps)"""
    if surv.size == 0 or len(items) == 0: return surv
    if len(items) == 1: return EMPTY
    if not pps:
        s = A[np.ix_(surv, items)] @ np.array(coefs, dtype=np.int32)
        return surv[s == 0]
    (p, a), rest = pps[0], pps[1:]
    groups = {}
    for it, c in zip(items, coefs):
        r = B[it] % (p ** a)
        groups.setdefault(r % (p ** (a - 1)), {}).setdefault(r, []).append((it, c))
    for g in sorted(groups.values(), key=lambda g: sum(len(s) for s in g.values())):
        subs = sorted(g.values(), key=len)
        if len(subs) < p:                       # an empty slice: every slice is 0
            for s in subs:
                surv = _van(B, A, [it for it, c in s], [c for it, c in s], rest, surv)
                if surv.size == 0: return surv
        else:                                   # p occupied slices: all equal to the first
            base = subs[0]
            for s in subs[1:]:
                surv = _van(B, A, [it for it, c in base] + [it for it, c in s], [c for it, c in base] + [-c for it, c in s], rest, surv)
                if surv.size == 0: return surv
    return surv
def bad_at(B, d, A=None, surv=None):
    """indices (signings with first sign +) bad at d"""
    m = len(B)
    if A is None: A = signs(m)
    if surv is None: surv = np.arange(A.shape[0], dtype=np.int64)
    pps = sorted(factor(d).items(), reverse=True)
    return _van(B, A, list(range(m)), [1] * m, pps, surv)
def first_bad(B, n, divs=None):
    """vector over the signings with first sign +: the least divisor at which bad, 0 if not bad"""
    m = len(B); A = signs(m); first = np.zeros(A.shape[0], dtype=np.int64)
    for d in (divs or divisors(n)):
        ix = bad_at(B, d, A)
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
def badset(B, n, divs=None):
    """boolean vector over the signings with first sign +: bad"""
    return first_bad(B, n, divs) > 0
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
