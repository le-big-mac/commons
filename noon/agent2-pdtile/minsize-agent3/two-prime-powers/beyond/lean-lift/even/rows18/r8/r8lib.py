"""Role R8 (the row (8,6,4) of eighteen elements): pieces of a multiset, exact, from the definition.
Uses lib18.py (T18's counter, copied unchanged into this folder) for 'bad at d' as a boolean vector over the signings
with first sign +.  All numbers returned are numbers of whole signings (the half, doubled)."""
import numpy as np
from collections import Counter
import lib18

def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v

def split_level(B, n):
    j = 1
    while n % 3 ** j == 0:
        c = Counter(b % 3 ** j for b in B)
        if len(c) > 1: return j, c
        j += 1
    return None, None

_SUM = {}
def sums_of(m):
    if m not in _SUM: _SUM[m] = lib18.signs(m).sum(axis=1, dtype=np.int64)
    return _SUM[m]

def nprime(Asub, n, want_set=False):
    """|N'(A)|: signings of the multiset A outside sum 0 that are bad at some e | n, e prime to 3"""
    m = len(Asub); A = lib18.signs(m); bad = np.zeros(len(A), dtype=bool)
    for d in lib18.divisors(n):
        if d % 3 and d > 1: bad |= lib18.bad_at(Asub, d, A)
    bad &= sums_of(m) != 0
    if want_set: return bad
    return 2 * int(bad.sum())

def pieces(B, n, masks=False):
    """for B of eighteen elements with three classes X, Y, Z at its split level (sizes 8, 6, 4 or any):
    E, S (= S'), III (outside F_0), N (= N'), BAD (outside F_0), LOWBAD (bad at 0 < v_3 < j0 and not in N: must be 0),
    and the classes (lists of positions, by decreasing size)"""
    m = len(B); A = lib18.signs(m); SUM = sums_of(m); F0 = SUM == 0
    j0, cl = split_level(B, n)
    z = np.zeros(len(A), dtype=bool); Nv = z.copy(); II = z.copy(); III = z.copy(); LOW = z.copy()
    for d in lib18.divisors(n):
        b = lib18.bad_at(B, d, A); v = v3(d)
        if v == 0: Nv |= b
        elif j0 is None or v < j0: LOW |= b
        elif v == j0: II |= b
        else: III |= b
    out = dict(j0=j0)
    cls = []
    if j0 is not None:
        cls = sorted(([k for k in range(m) if B[k] % 3 ** j0 == c] for c in cl), key=lambda c: (-len(c), c))
    out['split'] = tuple(len(c) for c in cls) if cls else (m,)
    out['classes'] = cls
    eq = z.copy()
    if len(cls) == 3:
        s = [A[:, c].sum(axis=1, dtype=np.int64) for c in cls]
        eq = (s[0] == s[1]) & (s[1] == s[2])
    E = II & ~F0 & eq; S = II & ~F0 & ~eq
    out.update(E=2 * int(E.sum()), S=2 * int(S.sum()), III=2 * int((III & ~F0).sum()), N=2 * int((Nv & ~F0).sum()),
               BAD=2 * int(((Nv | II | III | LOW) & ~F0).sum()), LOWBAD=2 * int((LOW & ~Nv).sum()),
               EQALL=2 * int((eq & ~F0).sum()), SN=2 * int(((S | Nv) & ~F0).sum()))
    if masks: out['masks'] = dict(N=Nv & ~F0, S=S, III=III & ~F0, E=E, A=A)
    return out

def crt(parts, mods):
    """the residue modulo prod(mods) with the given residues (mods pairwise coprime)"""
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(parts, mods):
        u = (n // q) * pow(n // q, -1, q) % n if n > q else 1
        x = (x + u * r) % n
    return x
