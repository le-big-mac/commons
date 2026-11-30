"""R1064: the pieces of the row (10,6,4) for a multiset of twenty elements, by exact sets (fast20.bad_sets).
usage: an.py  (named multisets)   |   import an; an.pieces(B, n)"""
import sys, numpy as np
import lib20, fast20
from collections import Counter
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def split(B, n):
    """(j0, classes as lists of indices, sorted by size descending) at the first level of 3 with more than one class"""
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for idx, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(idx)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: -len(c))
        j += 1
    return None, [list(range(len(B)))]
def tree3(B, n):
    def rec(idx, j):
        if len(idx) == 1: return 1
        if n % (3 ** j) != 0: return len(idx)
        cl = {}
        for i in idx: cl.setdefault(B[i] % 3 ** j, []).append(i)
        if len(cl) == 1: return rec(idx, j + 1)
        return tuple(sorted((rec(c, j + 1) for c in cl.values()), key=lambda t: -flat(t)))
    def flat(t): return t if isinstance(t, int) else sum(flat(u) for u in t)
    return rec(list(range(len(B))), 1)
def signmat(m):
    idx = np.arange(1 << (m - 1), dtype=np.int64)
    A = np.ones((len(idx), m), dtype=np.int8); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
    return A
_S = {}
def pieces(B, n, bs=None, want_sets=False):
    m = len(B)
    if m not in _S: _S[m] = signmat(m)
    A = _S[m]
    bs = fast20.bad_sets(B, n) if bs is None else bs
    j0, cls = split(B, n)
    F0 = bs[1]
    N = np.zeros(len(A), dtype=bool); II = N.copy(); III = N.copy()
    for d, s in bs.items():
        if d % 3 != 0: N |= s
        elif v3(d) == j0: II |= s
        elif v3(d) > j0: III |= s
        else: N |= s   # v3(d) < j0: bad at d iff bad at the part prime to 3 (Lemma T); kept with N
    sums = [A[:, c].sum(axis=1, dtype=np.int64) for c in cls]
    eq = np.ones(len(A), dtype=bool)
    for s in sums[1:]: eq &= (s == sums[0])
    E = eq & ~F0
    Sp = II & ~F0 & ~eq
    Np = N & ~F0
    IIIo = III & ~F0
    III0 = IIIo & ~Np
    allbad = F0 | N | II | III
    out = dict(j0=j0, sizes=tuple(len(c) for c in cls), total=2 * int(allbad.sum()), F0=2 * int(F0.sum()), E=2 * int(E.sum()),
               EinII=bool((E & ~II).sum() == 0), Sp=2 * int(Sp.sum()), IIIo=2 * int(IIIo.sum()), III0=2 * int(III0.sum()),
               Np=2 * int(Np.sum()), SpNp=2 * int((Sp | Np).sum()), Sp_not_Np=2 * int((Sp & ~Np).sum()),
               rest=2 * int(((Sp | Np | IIIo) & ~E).sum()), SpIII0=2 * int((Sp & III0).sum()),
               out=2 * int((allbad & ~F0).sum()))
    if want_sets: out['sets'] = dict(A=A, cls=cls, F0=F0, N=N, II=II, III=III, E=E, Sp=Sp, Np=Np, III0=III0, sums=sums, bs=bs)
    return out
def show(B, n, name=''):
    p = pieces(B, n)
    print(name, 'Z_%d' % n, sorted(B)); 
    print('   total %d  outside F0 %d = E %d + rest %d | S\' %d  III\\F0 %d  III\\(F0+N\') %d  N\' %d  S\'uN\' %d  S\'\\N\' %d  S\'&III0 %d | split %s j0 %d tree %s | mod5 %s mod25 %s mod7 %s' % (
        p['total'], p['out'], p['E'], p['rest'], p['Sp'], p['IIIo'], p['III0'], p['Np'], p['SpNp'], p['Sp_not_Np'], p['SpIII0'], p['sizes'], p['j0'], tree3(B, n),
        lib20.classes(B, 5) if n % 5 == 0 else '-', lib20.classes(B, 25) if n % 25 == 0 else '-', lib20.classes(B, 7) if n % 7 == 0 else '-'), flush=True)
    return p
if __name__ == '__main__':
    best = [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]
    p = show(best, 2835, 'brief best (10,6,4)')
    c2 = lib20.count(best, 2835, detail=True)
    print('   lib20.count:', c2)
    assert p['total'] == c2[0] == 218632
