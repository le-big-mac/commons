"""R866: the pieces of a multiset of twenty elements with three classes at its first split:
F_0, E (three equal class sums, not 0), S' (II outside F_0 and E), III outside F_0, N' and the union, from the
exact bad sets by divisor (fast20.bad_sets).  Counts over all 2^20 signings (rows with first sign +, doubled)."""
import sys, numpy as np
from collections import Counter
import lib20, fast20
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def split(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = Counter(b % 3 ** j for b in B)
        if len(cl) > 1: return j, cl
        j += 1
    return None, None
def pieces(B, n, want_sets=False):
    m = len(B); j0, cl = split(B, n)
    bs = fast20.bad_sets(B, n); A = fast20.signsf(m)
    F0 = bs[1]
    Np = np.zeros(len(A), dtype=bool); II = Np.copy(); III = Np.copy()
    for d, s in bs.items():
        if d % 3: Np |= s
        elif j0 is not None and v3(d) == j0: II |= s
        elif j0 is not None and v3(d) > j0: III |= s
        else: Np |= s      # v3(d) < j0: by Lemma T these are bad at the part prime to 3 (asserted below)
    if j0 is not None:
        for d, s in bs.items():
            if d % 3 == 0 and v3(d) < j0:
                e = d // 3 ** v3(d); assert not np.any(s & ~bs[e]), 'Lemma T fails'
    Np &= ~F0
    res = j0 is not None and sorted(cl) or []
    sums = [A[:, [i for i in range(m) if B[i] % 3 ** j0 == r]].sum(axis=1) for r in res]
    Eq = np.ones(len(A), dtype=bool)
    for s in sums[1:]: Eq &= (s == sums[0])
    if len(sums) < 3: Eq[:] = False
    E = Eq & ~F0
    assert not np.any(E & ~II), 'E not in II'
    Sp = II & ~F0 & ~E; IIIo = III & ~F0
    U = F0 | Np | II | III
    out = dict(j0=j0, classes=tuple(sorted(cl.values(), reverse=True)), F0=2 * int(F0.sum()), E=2 * int(E.sum()), Sp=2 * int(Sp.sum()),
               III=2 * int(IIIo.sum()), Np=2 * int(Np.sum()), total=2 * int(U.sum()),
               SpNp=2 * int((Sp | Np).sum()), SpIIINp=2 * int((Sp | IIIo | Np).sum()), outside=2 * int((U & ~F0).sum()))
    if want_sets: out['sets'] = dict(F0=F0, E=E, Sp=Sp, III=IIIo, Np=Np, A=A, sums=sums, res=res, bs=bs)
    return out
def struct(B, n):
    s = []
    for p, q in lib20.ppfac(n):
        if p == 3: continue
        k = p
        while n % k == 0:
            s.append('mod %d: %s' % (k, lib20.classes(B, k))); k *= p
    return '; '.join(s)
if __name__ == '__main__':
    n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]
    r = pieces(B, n); print(n, sorted(B)); print(r); print(struct(B, n)); print('lib20.count:', lib20.count(B, n, detail=True))
