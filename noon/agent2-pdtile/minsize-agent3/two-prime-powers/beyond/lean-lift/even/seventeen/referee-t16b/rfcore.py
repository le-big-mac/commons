# Referee's own counting library (row (6,6,4), Lemma E664, row (12,2,2), Theorem B16).
# Written from the definitions of the text, not from the author's code.
# "bad at d": sum_b eps_b zeta^b = 0 for a primitive d-th root zeta, i.e. Phi_d divides sum_b eps_b X^(b mod d).
# Instrument: a float prefilter (|sum| at one complex primitive root < 1e-7; a true zero is ~1e-14, so no bad signing
# is lost), then EVERY candidate is verified by integer remainders modulo Phi_d.  So the result is exact.
# Only the signings with first sign + are kept (2^15); every count is doubled at the end (eps -> -eps keeps "bad at d").
import numpy as np, math
from functools import lru_cache

M = 16
_S = None
def signs(m=M):
    global _S
    if _S is None or _S.shape[1] != m:
        k = np.arange(1 << (m - 1), dtype=np.int64)
        cols = [np.ones(len(k), dtype=np.int64)]
        for i in range(m - 1):
            cols.append(1 - 2 * ((k >> i) & 1))
        _S = np.stack(cols, axis=1)
    return _S
_SF = None
def signsf(m=M):
    global _SF
    if _SF is None or _SF.shape[1] != m:
        _SF = signs(m).astype(np.float64)
    return _SF

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def polydiv_exact(a, b):
    # a, b lists of ints, lowest degree first; b monic; returns quotient, asserts remainder 0
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]
        q[i] = c
        if c:
            for j, bj in enumerate(b):
                a[i + j] -= c * bj
    assert all(x == 0 for x in a)
    return q

@lru_cache(maxsize=None)
def cyclo(d):
    p = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            p = polydiv_exact(p, list(cyclo(e)))
    return tuple(p)

@lru_cache(maxsize=None)
def remtable(d):
    # rows r = 0..d-1: X^r mod Phi_d as integer vector of length phi(d)
    phi = list(cyclo(d))
    deg = len(phi) - 1
    tab = np.zeros((d, deg), dtype=np.int64)
    cur = [0] * deg
    if deg == 0:
        return tab
    cur[0] = 1
    for r in range(d):
        tab[r] = cur
        top = cur[-1]
        nxt = [0] + cur[:-1]
        if top:
            for j in range(deg):
                nxt[j] -= top * phi[j]
        cur = nxt
    return tab

def bad_at(B, d, m=M):
    """boolean array over the 2^(m-1) signings with first sign +: bad at d (exact)."""
    S = signs(m)
    if d == 1:
        return (S.sum(axis=1) == 0)
    SF = signsf(m)
    ang = 2 * math.pi * (np.array(B, dtype=np.int64) % d) / d
    re = SF @ np.cos(ang)
    im = SF @ np.sin(ang)
    cand = np.nonzero(re * re + im * im < 1e-14)[0]
    out = np.zeros(S.shape[0], dtype=bool)
    if len(cand):
        R = remtable(d)[np.array(B, dtype=np.int64) % d]      # m x phi(d)
        V = S[cand] @ R
        ok = ~V.any(axis=1)
        out[cand[ok]] = True
    return out

def v3(d):
    j = 0
    while d % 3 == 0:
        d //= 3; j += 1
    return j

def split3(B, n):
    """split level j0 and the classes (lists of indices) modulo 3^j0; (None, [all]) if B never splits on Z_n."""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % (3 ** j), []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
    return None, [list(range(len(B)))]

def first_live(B, n, p):
    """first live level i of p and its structure (sorted sizes of the full groups, number of elements outside them); None if none."""
    i = 1
    while n % (p ** i) == 0:
        groups = {}
        for b in B:
            groups.setdefault(b % (p ** (i - 1)), {}).setdefault(b % (p ** i), 0)
            groups[b % (p ** (i - 1))][b % (p ** i)] += 1
        full = [tuple(sorted(g.values(), reverse=True)) for g in groups.values() if len(g) == p]
        if full:
            R = len(B) - sum(sum(f) for f in full)
            return i, (tuple(sorted(full, reverse=True)), R)
        i += 1
    return None

def analyse(B, n, m=M, want_masks=False):
    B = list(B)
    S = signs(m)
    divs = divisors(n)
    bad = {d: bad_at(B, d, m) for d in divs}
    F0 = bad[1]
    j0, classes = split3(B, n)
    anybad = np.zeros(S.shape[0], dtype=bool)
    N = np.zeros_like(anybad); II = np.zeros_like(anybad); III = np.zeros_like(anybad); low = np.zeros_like(anybad)
    for d in divs:
        anybad |= bad[d]
        j = v3(d)
        if j == 0:
            N |= bad[d]
        elif j0 is None or j < j0:
            low |= bad[d]
        elif j == j0:
            II |= bad[d]
        else:
            III |= bad[d]
    Np = N & ~F0
    res = dict(n=n, split=tuple(len(c) for c in classes), j0=j0,
               total=2 * int(anybad.sum()), F0=2 * int(F0.sum()), beyond=2 * int((anybad & ~F0).sum()),
               Np=2 * int(Np.sum()), II=2 * int((II & ~F0).sum()), III=2 * int((III & ~F0).sum()),
               lowT=2 * int((low & ~N).sum()))       # Lemma T: must be 0
    sums = [S[:, c].sum(axis=1) for c in classes]
    if len(classes) == 3:
        eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
        res['eq3'] = 2 * int((II & ~F0 & eq).sum())
        Sp = II & ~F0 & ~eq
        res['Sp'] = 2 * int(Sp.sum())
        res['Sp_in_Np'] = 2 * int((Sp & Np).sum())
        res['Sp_in_III'] = 2 * int((Sp & III).sum())
        res['IIIonly'] = 2 * int((III & ~F0 & ~II & ~Np).sum())
        res['union4'] = 2 * int(((II & ~F0 & eq) | Sp | (III & ~F0) | Np).sum())
        res['IIxN'] = 2 * int((II & ~F0 & ~Np).sum())
        res['IIIxN'] = 2 * int((III & ~F0 & ~Np).sum())
        res['SxN'] = 2 * int((Sp & ~Np).sum())
        res['eq3all'] = 2 * int((~F0 & eq).sum())      # all signings with three equal sums outside F_0 (bad or not)
        # the four cases of the proof of Lemma E664 (classes in the order K, K', D for the split (6,6,4))
        if res['split'] == (6, 6, 4):
            s, s2, t = sums[0], sums[1], sums[2]
            res['case_a'] = 2 * int((Sp & (s == s2) & (s != t)).sum())
            res['case_b'] = 2 * int((Sp & (s == t) & (s != s2)).sum())
            res['case_c'] = 2 * int((Sp & (s2 == t) & (s != s2)).sum())
            res['case_d'] = 2 * int((Sp & (s != s2) & (s != t) & (s2 != t)).sum())
    if want_masks:
        res['_masks'] = dict(bad=bad, F0=F0, N=N, II=II, III=III, any=anybad, classes=classes, sums=sums)
    return res

def by_least_divisor(B, n, m=M):
    """numbers of bad signings outside F_0 by the least divisor at which they are bad, and by each divisor."""
    divs = divisors(n)
    S = signs(m)
    F0 = bad_at(B, 1, m)
    seen = F0.copy()
    least = {}; each = {}
    for d in divs[1:]:
        b = bad_at(B, d, m)
        each[d] = 2 * int((b & ~F0).sum())
        new = b & ~seen
        if new.any():
            least[d] = 2 * int(new.sum())
        seen |= b
    return 2 * int(seen.sum()), 2 * int(F0.sum()), least, each
