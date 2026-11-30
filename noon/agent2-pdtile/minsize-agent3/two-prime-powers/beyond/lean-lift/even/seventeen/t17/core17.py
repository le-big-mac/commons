"""Exact analysis of a multiset from the definition (role T17): which signings are bad at which divisor,
and the sets N_q, X, Y_q of result.md.  Uses lib17.badvecs (integer arithmetic; signings with first sign +,
so every count here is HALF the number of signings until doubled by the caller)."""
import numpy as np
from lib17 import badvecs, divisors, factor, vp, classes, split3, live, signs
def lp(e): return max(factor(e))
def all_live(A, n, e):
    for p, a in factor(e).items():
        if a not in live(A, n, p): return False
    return True
def heavy(B, n, q, big):
    """level at which B has the structure ((big,1^(q-1)); 0), with (T, S) as index lists; else None"""
    for i, fulls in live(B, n, q).items():
        for sizes, R, parts in fulls:
            if R == 0 and sizes == (big,) + (1,) * (q - 1):
                return i, parts[0], [c[0] for c in parts[1:]]
    return None
def structure(B, n, q):
    """list over live levels: (level, [(sizes, R), ...])"""
    return [(i, [(s, R) for s, R, _ in fulls]) for i, fulls in sorted(live(B, n, q).items())]
def analyse(B, n, bv=None):
    m = len(B)
    if bv is None: bv = badvecs(B, n)
    Z = np.zeros(1 << (m - 1), bool)
    out = {'bv': bv, 'F0': bv[1].copy()}
    bad = Z.copy()
    for d in bv: bad |= bv[d]
    out['bad'] = bad
    N = Z.copy(); Nq = {}
    for e in bv:
        if e % 3 == 0: continue
        N |= bv[e]
        if e > 1 and all_live(B, n, e):
            q = lp(e); Nq[q] = Nq.get(q, Z.copy()) | bv[e]
    out['N'] = N; out['Nq'] = Nq
    j0, split, parts = split3(B, n)
    out['split'] = split; out['j0'] = j0; out['parts'] = parts
    if j0 is not None:
        II = Z.copy(); III = Z.copy(); low = Z.copy()
        for d in bv:
            j = vp(d, 3)
            if j == j0: II |= bv[d]
            elif j > j0: III |= bv[d]
            elif j > 0: low |= bv[d]
        out['II'] = II; out['III'] = III; out['low3'] = low
    return out
def cnt(v): return 2 * int(v.sum())
def sums_of(v, m):
    """sorted list of the absolute values of the sums of signs on the signings of v"""
    A = signs(m); return sorted({int(abs(t)) for t in A[v].sum(1)})
