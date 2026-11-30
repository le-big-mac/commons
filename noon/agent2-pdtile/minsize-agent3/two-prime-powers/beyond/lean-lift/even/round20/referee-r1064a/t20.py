# referee: exact count for twenty elements from the definition: every signing, every divisor, exact arithmetic.
# The 2^20 signings are formed as (signing of the first ten) x (signing of the last ten); for each divisor d the value of a
# signing at a root of order d is the sum of the two half-values (integer vectors); a signing is bad at d iff the sum is the zero vector.
import sys, time, random
import numpy as np
import rf
def bad_sets(B, n):
    assert len(B) == 20
    ds = rf.divisors(n); out = {}
    for d in ds:
        A = rf.values(B[:10], d); Bv = rf.values(B[10:], d)
        idx = {}
        for jx in range(1024): idx.setdefault((-Bv[jx]).tobytes(), []).append(jx)
        bad = np.zeros(1 << 20, dtype=bool)
        for i in range(1024):
            js = idx.get(A[i].tobytes())
            if js:
                for jx in js: bad[i + 1024 * jx] = True
        out[d] = bad
    return out
def pieces(B, n):
    bs = bad_sets(B, n); s10 = rf.sums(10)
    s = (s10[None, :] + s10[:, None]).reshape(-1)        # index i + 1024*j : s10[i] + s10[j]
    j0, parts, sp = rf.split3(B, n)
    F0 = bs[1]; assert (F0 == (s == 0)).all() and int(F0.sum()) == 184756
    z = np.zeros(1 << 20, dtype=bool); allbad = z.copy(); N = z.copy(); III = z.copy(); II = z.copy()
    first = {}
    for d in sorted(bs):
        new = bs[d] & ~allbad
        if new.any(): first[d] = int(new.sum())
        allbad |= bs[d]; v = rf.v3(d)
        if v == 0: N |= bs[d]
        if j0 is not None and v > j0: III |= bs[d]
        if j0 is not None and v == j0: II |= bs[d]
    Np = N & ~F0; III0 = III & ~F0 & ~N
    return dict(bad=int(allbad.sum()), out=int((allbad & ~F0).sum()), Np=int(Np.sum()), IIIout=int((III & ~F0).sum()), III0=int(III0.sum()),
                IIout=int((II & ~F0).sum()), sp=sp, j0=j0, parts=parts, first=first, III0set=III0)
if __name__ == '__main__':
    named = [
      ('the brief multiset of the row', 2835, [571, 571, 656, 656, 777, 777, 822, 822, 1061, 1061, 1111, 1111, 1651, 1651, 1833, 1833, 2109, 2109, 2430, 2430]),
      ('Remark L multiset', 14175, [891, 891, 1299, 1299, 1302, 1302, 3160, 3160, 3573, 3573, 4149, 4149, 6320, 6320, 7750, 7750, 9505, 9505, 14015, 14015]),
    ]
    B1 = [0, 0, 81, 81, 162, 162, 27, 27, 54, 54, 1, 1, 4, 4, 7, 7, 2, 2, 2, 2]
    named.append(('named tree, Y splits first, X five pairs modulo 5, pairs of Y (0,1) modulo 5', 1215, [rf.crt(r, 243, x, 5) for r, x in zip(B1, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0])]))
    for name, n, B in named:
        t = time.time(); p = pieces(B, n)
        print(name, 'Z_%d' % n, sorted(B)); print('   3-split', p['sp'], 'at level', p['j0'], '| bad', p['bad'], '| outside F_0', p['out'], '| III outside F_0', p['IIIout'], '| III outside F_0 and N\'', p['III0'], "| N'", p['Np'], '| first bad at', p['first'], '| %.1f s' % (time.time() - t), flush=True)
    for arg in sys.argv[1:]:        # further multisets: n:b1,b2,...
        n, lst = arg.split(':'); n = int(n); B = [int(x) for x in lst.split(',')]
        p = pieces(B, n)
        print('given on the command line', 'Z_%d' % n, B); print('   3-split', p['sp'], 'at level', p['j0'], '| bad', p['bad'], '| outside F_0', p['out'], '| III outside F_0', p['IIIout'], '| III outside F_0 and N\'', p['III0'], "| N'", p['Np'], '| first bad at', p['first'], flush=True)
