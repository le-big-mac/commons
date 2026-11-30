"""R884: the pieces of a multiset of twenty elements with first split (8,8,4) (or any three even classes), exact, over all signings.
F0 = sum 0; N' = outside F0 bad at some e>1 prime to 3; II = bad at some d with 3^j0 || d; III = bad at d with 3^(j0+1) | d;
E = three equal class sums not 0; S' = II outside F0 and outside E."""
import sys
import numpy as np
import fast20, lib20
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def first_split(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1: return j, cl
        j += 1
    return None, None
def pieces(B, n, want_sets=False):
    m = len(B); j0, cl = first_split(B, n)
    bs = fast20.bad_sets(B, n); F0 = bs[1]; N = 1 << (m - 1)
    U = lambda ds: (np.any([bs[d] for d in ds], axis=0)) if ds else np.zeros(N, dtype=bool)
    ds = [d for d in bs if d > 1]
    bad = U(ds) & ~F0; Np = U([d for d in ds if d % 3]) & ~F0
    II = U([d for d in ds if v3(d) == j0]); III = U([d for d in ds if v3(d) > j0]) & ~F0
    A = fast20.signsf(m)
    sums = [A[:, idx].sum(axis=1) for idx in cl.values()]
    E = (sums[0] == sums[1]) & (sums[1] == sums[2]) & (sums[0] != 0)
    S = II & ~F0 & ~E
    c = lambda x: 2 * int(x.sum())
    out = dict(split=tuple(len(v) for v in cl.values()), j0=j0, bad=c(bad), E=c(E), S=c(S), III=c(III), Np=c(Np), SuN=c(S | Np), SnotN=c(S & ~Np),
               IIIonly=c(III & ~Np & ~II), IIIandN=c(III & Np), IIIandS=c(III & S), IIIandE=c(III & E), NandE=c(Np & E), total=c(bad) + c(F0))
    if want_sets: return out, dict(bs=bs, F0=F0, Np=Np, II=II, III=III, E=E, S=S, sums=sums, cl=cl, A=A)
    return out
if __name__ == '__main__':
    named = [(2835, [82, 82, 219, 219, 769, 769, 1083, 1083, 1093, 1093, 1190, 1190, 1830, 1830, 1946, 1946, 2131, 2131, 2307, 2307])]
    for n, B in named:
        print(n, B); print(pieces(B, n))
        print('classes mod 5', lib20.classes(B, 5), 'mod 7', lib20.classes(B, 7), 'mod 25', lib20.classes(B, 25) if n % 25 == 0 else '-')
        print('lib20.count', lib20.count(B, n, detail=True))
