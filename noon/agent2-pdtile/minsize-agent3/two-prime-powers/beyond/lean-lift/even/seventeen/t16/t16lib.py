"""T16 (copied from the T14 library fifteen/t14/t14lib.py, unchanged but for this line).  Exact sets of bad signings of a multiset on Z_n by divisor (the method of fourteen/count14.py: remainders modulo
Phi_d as integer vectors, all signings with first sign +), sorted as in Lemma T: N (bad at a divisor prime to 3),
II (bad at a d with 3^(j_0) || d), III (bad at a d with 3^(j_0+1) | d), low (bad at a d with 3 | d, 3^(j_0) not dividing d)."""
import sys, numpy as np
from collections import Counter
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from count14 import signs, red
def v(p, d):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k
def split3(B, n):
    k = 1
    while n % 3 ** k == 0:
        cl = Counter(b % 3 ** k for b in B)
        if len(cl) > 1: return k, tuple(sorted(cl.values(), reverse=True))
        k += 1
    return None, (len(B),)
def badmasks(B, n):
    r = len(B); A = signs(r); out = {}
    for d in eng.divisors(n):
        M = np.zeros((r, d), dtype=np.float64)
        for i, b in enumerate(B): M[i, b % d] += 1
        out[d] = ~np.any((A @ (M @ red(d))) != 0, axis=1)
    return A, out
def live_levels(B, n, p):
    """levels i >= 1 of p (p^i | n) at which some class modulo p^(i-1) has all p subclasses occupied; with the structure"""
    res = {}; i = 1
    while n % p ** i == 0:
        groups = {}
        for b in B: groups.setdefault(b % p ** (i - 1), Counter())[b % p ** i] += 1
        full = [tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == p]
        if full: res[i] = (sorted(full, reverse=True), len(B) - sum(sum(f) for f in full))
        i += 1
    return res
def analyse(B, n):
    r = len(B); A, bm = badmasks(B, n); s = A.sum(axis=1); F0 = s == 0
    j0, split = split3(B, n); z = np.zeros(A.shape[0], dtype=bool)
    N, II, III, low = z.copy(), z.copy(), z.copy(), z.copy()
    for d, m in bm.items():
        k = v(3, d)
        if k == 0: N |= m
        elif j0 is None or k < j0: low |= m
        elif k == j0: II |= m
        else: III |= m
    bad = N | II | III | low
    cnt = lambda m: 2 * int(m.sum())
    return dict(split=split, j0=j0, total=cnt(bad), F0=cnt(F0), beyond=cnt(bad & ~F0), Np=cnt(N & ~F0), II=cnt(II & ~F0), III=cnt(III & ~F0),
                IIIx=cnt(III & ~F0 & ~N), IIx=cnt(II & ~F0 & ~N), low_outside_N=cnt(low & ~N), masks=(A, s, bm, N, II, III))
