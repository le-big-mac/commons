# The pieces of a multiset of twenty-four elements with first split (10,8,6): F_0, N', E, S' (S_X, S_Y, S_Z, D),
# III \ F_0, III deg = III \ (F_0 u N'), and the cover of Statement C.  Exact: the sets of signings bad at each divisor
# are those of exactn.Signings.bad_at (integer forms; the counter of the reader of section 37, not mine).
# ASSERTS: E lies in II; a signing bad only at levels below j_0 is bad at a divisor prime to 3; E u S' u III deg u N'
# is all of Bad \ F_0; and the numbers of Lemma III1086 (61376 with clause (once)), Lemma S1086 (c) with Statement S15982
# for a union inside one class, N24's number or 17440, and 500376 (Theorem R1086 with both referees' arguments).
# usage: pieces86.py n b1,b2,...,b24 [label]
import sys, time
import numpy as np
from lib86 import *
def pieces(B, n, label='', quiet=False):
    t0 = time.time()
    assert len(B) == 24
    a3 = v3(n)
    j0 = split_level(B, n); assert j0 is not None
    cl = sorted(classes_at(B, j0), key=lambda c: -len(c)); assert [len(c) for c in cl] == [10, 8, 6], [len(c) for c in cl]
    Sg = exactn.Signings(24); NN = 1 << 24
    N = np.zeros(NN, dtype=bool); LOW = np.zeros(NN, dtype=bool); II = np.zeros(NN, dtype=bool); III = np.zeros(NN, dtype=bool)
    first = {}; seen = np.zeros(NN, dtype=bool)
    for d in exactn.divisors(n):
        idx = Sg.bad_at(B, d)
        if len(idx) == 0: continue
        new = int((~seen[idx]).sum())
        if new: first[d] = new
        seen[idx] = True
        v = v3(d)
        (N if v == 0 else LOW if v < j0 else II if v == j0 else III)[idx] = True
    T = np.array([bin(i).count('1') for i in range(4096)], dtype=np.int8)
    idxs = np.arange(NN, dtype=np.int64)
    def csum(members):
        mask = sum(1 << i for i in members)
        x = idxs & mask
        return (len(members) - 2 * (T[x & 4095].astype(np.int16) + T[x >> 12].astype(np.int16))).astype(np.int16)
    sX, sY, sZ = csum(cl[0]), csum(cl[1]), csum(cl[2])
    F0 = (sX + sY + sZ) == 0
    assert (F0 <= N).all()
    assert (LOW <= N).all(), 'a signing bad at a level below j_0 that is not bad at a divisor prime to 3'
    E = (sX == sY) & (sY == sZ) & (sX != 0)
    assert (E <= II).all(), 'E is not inside II'
    Np = N & ~F0
    Sp = II & ~F0 & ~E
    IIIF = III & ~F0
    IIIo = IIIF & ~Np
    bad = N | LOW | II | III
    union = E | Sp | IIIo | Np
    assert ((bad & ~F0) == union).all(), 'the cover fails'
    SXs = Sp & (sY == sZ); SYs = Sp & (sX == sZ); SZs = Sp & (sX == sY); D = Sp & ~SXs & ~SYs & ~SZs
    res = dict(bad=int(bad.sum()), F0=int(F0.sum()), Np=int(Np.sum()), E=int(E.sum()), Sp=int(Sp.sum()), SX=int(SXs.sum()), SY=int(SYs.sum()),
               SZ=int(SZs.sum()), D=int(D.sum()), III=int(IIIF.sum()), IIIo=int(IIIo.sum()), union=int(union.sum()))
    res['SpNp'] = int((Sp & Np).sum()); res['SpIIIo'] = int((Sp & IIIo).sum()); res['ENp'] = int((E & Np).sum()); res['EIII'] = int((E & IIIo).sum())
    assert res['E'] == 393840 and res['F0'] == 2704156
    # N'(X)
    X = [B[i] for i in cl[0]]; Y = [B[i] for i in cl[1]]; Z = [B[i] for i in cl[2]]
    btX = badtable(X, n, [d for d in exactn.divisors(n) if d % 3 != 0]); sm = signs(10).sum(axis=1)
    npX = 0
    bb = np.zeros(1024, dtype=bool)
    for d in btX: bb |= btX[d]
    npX = int((bb & (sm != 0)).sum())
    res['npX'] = npX
    assert res['IIIo'] <= (61376 if npX else 60176), 'Lemma III1086 with clause (once)'
    assert res['SX'] <= 7280 and res['SY'] <= 6390 and res['Sp'] <= 15982, 'Statement S15982'
    # the structure at 5: is B one full group at a level of 5 ?
    heavy = None; k5 = 0; q = n
    while q % 5 == 0: q //= 5; k5 += 1
    for i in range(1, k5 + 1):
        if len(set(b % 5 ** i for b in B)) > 1:
            if len(set(b % 5 ** i for b in B)) == 5:
                cls5 = sorted(set(b % 5 ** i for b in B))
                sizes = [sum(1 for b in B if b % 5 ** i == c) for c in cls5]
                heavy = (i, cls5, sizes)
            break
    res['list5'] = None
    if heavy and all(s % 2 == 0 for s in heavy[2]):
        i, cls5, sizes = heavy
        order = sorted(range(5), key=lambda c: -sizes[c]); s = tuple(sizes[c] for c in order)
        kX = tuple(sum(1 for b in X if b % 5 ** i == cls5[c]) for c in order)
        kY = tuple(sum(1 for b in Y if b % 5 ** i == cls5[c]) for c in order)
        kZ = tuple(sum(1 for b in Z if b % 5 ** i == cls5[c]) for c in order)
        bSX, bSY, bSZ, stx, sty, nxz, nyz = sbound(kX, kY, kZ, wide=True)
        res.update(list5=s, kX=kX, kY=kY, kZ=kZ, bSX=bSX, bSY=bSY, bSZ=bSZ, stXZ=stx, stYZ=sty)
        assert res['SX'] <= bSX and res['SY'] <= bSY and res['SZ'] + res['D'] <= bSZ, 'Lemma S1086 (c)'
        assert res['Np'] <= NB24[s], "N24's number of the list"
        assert res['union'] <= 393840 + (61472 if npX else 60176) + bSX + bSY + bSZ + NB24[s]
    else:
        assert res['Np'] <= 17440, "H24's Statement 6"
        assert res['SX'] <= 9520 and res['SY'] <= 8568 and res['SZ'] + res['D'] <= 2312
    assert res['union'] <= 500376, 'Theorem R1086 with both referees\' arguments'
    res['first'] = first; res['secs'] = round(time.time() - t0)
    if not quiet:
        print('%s Z_%d %s' % (label, n, sorted(B)))
        print('  bad %(bad)d, F0 %(F0)d, Np %(Np)d, E %(E)d, Sp %(Sp)d (SX %(SX)d, SY %(SY)d, SZ %(SZ)d, D %(D)d), III %(III)d, IIIo %(IIIo)d, union %(union)d; N\'(X) has %(npX)d' % res)
        print('  overlaps: Sp&Np %(SpNp)d, Sp&IIIo %(SpIIIo)d, E&Np %(ENp)d, E&IIIo %(EIII)d' % res)
        if res['list5']: print('  heavy: list %(list5)s at 5, k_X %(kX)s k_Y %(kY)s k_Z %(kZ)s (X u Z %(stXZ)s, Y u Z %(stYZ)s); Lemma S1086: SX <= %(bSX)d, SY <= %(bSY)d, SZ + D <= %(bSZ)d' % res)
        else: print('  not heavy')
        print('  first bad at the divisor: ' + ', '.join('%d: %d' % kv for kv in sorted(first.items())) + '; %d s; every assertion held' % res['secs'], flush=True)
    return res
if __name__ == '__main__':
    n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]
    pieces(B, n, sys.argv[3] if len(sys.argv) > 3 else '')
