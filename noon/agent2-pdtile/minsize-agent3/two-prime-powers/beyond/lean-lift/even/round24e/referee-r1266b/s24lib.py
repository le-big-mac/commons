# Referee's analysis of one multiset of the row (12,6,6): the pieces of the cover and every clause of Lemma S1266,
# from the definitions, with rblib (all 2^24 signings as a 4096 x 4096 table: X by Y,Z; every divisor of the modulus).
import numpy as np
from math import comb
from rblib import *
LIST5 = {(4,4,4,4,2): (544, 32), (6,4,4,2,2): (512, 32), (6,6,2,2,2): (482, 32), (8,4,2,2,2): (480, 32), (10,2,2,2,2): (484, 64)}
NB = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936,
      (12,4,4,2,2): 28552, (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (16,2,2,2,2): 26984, (8,6,6,2,2): 27256,
      (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (10,8,2,2,2): 26696}
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def group5(A, n):
    """(i, {residue modulo 5^i: number}) for the first level i of 5 (5^i | n) at which A meets two classes or more"""
    i = 1
    while n % 5**i == 0:
        cl = {}
        for a in A: cl[a % 5**i] = cl.get(a % 5**i, 0) + 1
        if len(cl) > 1: return i, cl
        i += 1
    return None
def large(A, n):
    g = group5(A, n)
    if g is None or len(g[1]) != 5: return None
    l = tuple(sorted(g[1].values(), reverse=True))
    return (g[0], l) if l in LIST5 else None
def split3(B, n):
    j = 1
    while n % 3**j == 0:
        cl = {}
        for b in B: cl.setdefault(b % 3**j, []).append(b)
        if len(cl) > 1: return j, cl
        j += 1
    return None
S12 = sums(12); S6 = sums(6)
J = np.arange(4096)
SXm = S12[:, None]; SYm = S6[J & 63][None, :]; SZm = S6[J >> 6][None, :]
F0 = (SXm + SYm + SZm) == 0
EQ = (SXm == SYm) & (SYm == SZm)
NEG6 = 63 ^ np.arange(64)
def nprime18(A, n, pure_level=None):
    # A = X + K, K of six elements: table [signing of X, signing of K]
    nz = (S12[:, None] + S6[None, :]) != 0
    U = np.zeros((4096, 64), dtype=bool); pure = None
    for e in divisors(n):
        if e == 1 or e % 3 == 0: continue
        M = bad_at(A, e, 12) & nz
        U |= M
        if pure_level is not None and e == 5**pure_level: pure = M
    return U, pure
def nprime12(A, n):
    nz = (S6[:, None] + S6[None, :]) != 0
    U = np.zeros((64, 64), dtype=bool)
    for e in divisors(n):
        if e == 1 or e % 3 == 0: continue
        U |= bad_at(A, e, 6) & nz
    return U
def analyse(X, Y, Z, n, checks=True):
    """returns a dict of the numbers; ASSERTS every clause named in the comments (checks=True)"""
    B = list(X) + list(Y) + list(Z)
    sp = split3(B, n); assert sp is not None
    j0, cl = sp
    assert sorted(map(sorted, cl.values())) == sorted(map(sorted, [list(X), list(Y), list(Z)])), "X, Y, Z are not the classes at the split level"
    bad = np.zeros((4096, 4096), dtype=bool); N = bad.copy(); II = bad.copy(); III = bad.copy()
    for d in divisors(n):
        M = bad_at(B, d, 12); bad |= M; v = v3(d)
        if v == 0: N |= M
        elif v == j0: II |= M
        elif v > j0: III |= M
    Np = N & ~F0
    E = EQ & ~F0                         # three equal class sums other than 0 (by the definition, not cut with II)
    Sp = II & ~F0 & ~EQ
    IIIo = III & ~F0 & ~Np
    out = dict(j0=j0, IIIF0=int((III & ~F0).sum()), IIIF0_Np=int((III & ~F0 & Np).sum()), E=int(E.sum()), S=int(Sp.sum()), IIIo=int(IIIo.sum()), Np=int(Np.sum()),
               tot=int((bad & ~F0).sum()), all=int(bad.sum()))
    SX = Sp & (SYm == SZm); SY = Sp & (SXm == SZm); SZ = Sp & (SXm == SYm)
    D = Sp & (SYm != SZm) & (SXm != SZm) & (SXm != SYm)
    out.update(SX=int(SX.sum()), SY=int(SY.sum()), SZ=int(SZ.sum()), D=int(D.sum()))
    out['E_IIIo'] = int((E & IIIo).sum()); out['E_Np'] = int((E & Np).sum()); out['S_IIIo'] = int((Sp & IIIo).sum()); out['S_Np'] = int((Sp & Np).sum())
    lXY = large(list(X) + list(Y), n); lXZ = large(list(X) + list(Z), n)
    lv = lXY[0] if lXY else (lXZ[0] if lXZ else None)
    UXY, PXY = nprime18(list(X) + list(Y), n, lXY[0] if lXY else None)
    UXZ, PXZ = nprime18(list(X) + list(Z), n, lXZ[0] if lXZ else None)
    UYZ = nprime12(list(Y) + list(Z), n)
    nXY, nXZ, nYZ = int(UXY.sum()), int(UXZ.sum()), int(UYZ.sum())
    out.update(nXY=nXY, nXZ=nXZ, nYZ=nYZ, lXY=lXY, lXZ=lXZ)
    g = group5(B, n)
    s = tuple(sorted(g[1].values(), reverse=True)) if (g and len(g[1]) == 5) else None
    heavy = s in NB; nb = NB[s] if heavy else 17440
    out.update(s=s, heavy=heavy, nb=nb)
    if not checks: return out
    assert out['E'] == 392480
    assert not (E & ~II).any(), "E is not inside II"
    assert ((bad & ~F0) == (E | Sp | IIIo | Np)).all(), "the cover fails as an equality of sets"
    # Statement C's clause that (a) uses: for eps in S' and two classes with different sums, (eps|K_a, -eps|K_b) in N'(K_a u K_b)
    yi = NEG6[J & 63]; zi = NEG6[J >> 6]
    assert not (Sp & (SXm != SYm) & ~UXY[:, yi]).any(), "(eps|X, -eps|Y) not in N'(X u Y)"
    assert not (Sp & (SXm != SZm) & ~UXZ[:, zi]).any(), "(eps|X, -eps|Z) not in N'(X u Z)"
    yz = UYZ[J & 63, zi]                 # (eps|Y, -eps|Z) in N'(Y u Z), by the column index j
    assert not (Sp & (SYm != SZm) & ~yz[None, :]).any(), "(eps|Y, -eps|Z) not in N'(Y u Z)"
    assert nYZ <= 8
    # (a)
    assert out['SX'] <= 20 * min(nXY, nXZ), ("(a) S_X", out)
    assert out['SY'] + out['D'] <= 4 * nXY and out['SZ'] + out['D'] <= 4 * nXZ, ("(a) S_Y u D, S_Z u D", out)
    assert out['S'] == out['SX'] + out['SY'] + out['SZ'] + out['D']
    # (b)
    if not lXY: assert nXY <= 456, ("(b)", out)
    if not lXZ: assert nXZ <= 456, ("(b)", out)
    if not (lXY and lXZ): assert out['S'] <= 13120
    # (c)
    if lXY and lXZ:
        assert lXY[0] == lXZ[0] and g[0] == lXY[0] and len(g[1]) == 5, ("(c) one level, B one full group", out)
        i = lXY[0]; res = sorted(g[1])
        kX = [sum(1 for x in X if x % 5**i == r) for r in res]; kY = [sum(1 for x in Y if x % 5**i == r) for r in res]; kZ = [sum(1 for x in Z if x % 5**i == r) for r in res]
        ff = 0
        for u in (1, -1):
            t = 1
            for c in range(5): t *= sum(p(kX[c], v) * p(kY[c], v - 2 * u) * p(kZ[c], v - 2 * u) for v in range(-12, 13))
            ff += t
        # FF by the definition: (eps|X, -eps|Y) and (eps|X, -eps|Z) are bad at 5^i (counted by rblib) and outside F_0
        ffd = int((PXY.sum(axis=1).astype(np.int64) * PXZ.sum(axis=1).astype(np.int64)).sum())
        assert ffd == ff, ("FF by the definition and by the formula", ffd, ff)
        okf = PXY[:, yi] & PXZ[:, zi]
        assert int(okf.sum()) == ff
        oXY = int((UXY & ~PXY).sum()); oXZ = int((UXZ & ~PXZ).sum())
        xXY = LIST5[lXY[1]][1]; xXZ = LIST5[lXZ[1]][1]
        assert oXY <= xXY and oXZ <= xXZ, ("x_A", oXY, oXZ, out)
        assert nXY <= LIST5[lXY[1]][0] and nXZ <= LIST5[lXZ[1]][0], ("n_A", out)
        assert int(PXY.sum()) == LIST5[lXY[1]][0] - 32 * (1 if xXY == 32 else 2) and int(PXZ.sum()) == LIST5[lXZ[1]][0] - 32 * (1 if xXZ == 32 else 2)   # 512, 480, 450, 448, 420
        sxo = int((SX & ~okf).sum())
        assert sxo <= 20 * (oXY + oXZ), ("S_X outside FF against the signings met", sxo, oXY, oXZ)
        assert out['SX'] <= ff + 20 * (xXY + xXZ)
        bound = ff + 20 * (xXY + xXZ) + 4 * (LIST5[lXY[1]][0] + LIST5[lXZ[1]][0])
        assert out['S'] <= bound <= 13072 and out['S'] + out['Np'] <= bound + nb <= 41128, ("(c) bound", out, bound)
        out.update(ff=ff, sxo=sxo, oXY=oXY, oXZ=oXZ, bound=bound, kX=kX, kY=kY, kZ=kZ)
    assert out['S'] <= 13120 and out['S'] + out['Np'] <= 44048
    # second look: Lemma S1266+ (c), (d) and Theorem R1266+ on multisets of the row
    TOP = {(6,6,4,4,4): (360, 10816), (8,4,4,4,4): (288, 9088)}
    if s in TOP:
        nmax, smax = TOP[s]
        if not lXY: assert nXY <= nmax, ("S1266+ (c)", out)
        if not lXZ: assert nXZ <= nmax, ("S1266+ (c)", out)
        assert out['S'] <= smax, ("S1266+ (d)", out)
        assert out['tot'] <= 392480 + 64096 + smax + nb, ("R1266+", out)
    assert out['tot'] <= 499496, ("R1266+", out)
    assert out['IIIo'] <= 64096
    assert out['Np'] <= nb, ("N24 / H24", out)
    assert out['tot'] <= 392480 + 64096 + 13120 + nb <= 500624
    return out
