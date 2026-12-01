# Referee: pieces of a multiset of twenty-two elements with first split (10,6,6), counted exactly from the definition,
# with the assertions of Lemma S1066 (a), (b), (c), Theorem R1066 and the cover.
import numpy as np
from math import comb
from rcount import *
def split3(B, n):
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % (3 ** j), []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: -len(c))
        j += 1
    return None, None
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def FFval(kx, ky, kz):
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            prod = 1
            for c in range(len(kx)):
                prod *= sum(p(kx[c], sg) * p(ky[c], sg - 2*u) * p(kz[c], sg - 2*u2) for sg in range(-kx[c], kx[c] + 1))
            tot += prod
    return tot
NB22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786,
        (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7144}
def pieces(B, n, check=True):
    m = len(B); assert m == 22
    B = [b % n for b in B]
    j0, cls = split3(B, n)
    assert j0 is not None and [len(c) for c in cls] == [10, 6, 6], ("first split", j0, cls and [len(c) for c in cls])
    X, Y, Z = cls
    N = 1 << m
    low = np.zeros(N, dtype=bool); npr = np.zeros(N, dtype=bool); two = np.zeros(N, dtype=bool); three = np.zeros(N, dtype=bool)
    for d in divisors(n):
        idx = bad_at(B, d)
        v = v3(d)
        if v == 0: npr[idx] = True
        elif v < j0: low[idx] = True
        elif v == j0: two[idx] = True
        else: three[idx] = True
    sx = class_sums(m, X); sy = class_sums(m, Y); sz = class_sums(m, Z)
    tot = sx.astype(np.int16) + sy + sz
    F0 = tot == 0
    out = {}
    bad = npr | low | two | three
    out['bad'] = int(bad.sum()); out['F0'] = int(F0.sum())
    assert out['F0'] == comb(22, 11)
    assert not np.any(F0 & ~npr)          # d = 1 is a divisor prime to 3
    Np = npr & ~F0
    out['Np'] = int(Np.sum())
    assert not np.any(low & ~npr), "Lemma T below the split level fails"
    E = (sx == sy) & (sy == sz) & ~F0
    out['E'] = int(E.sum())
    assert not np.any(E & ~two), "E not inside II"
    Sp = two & ~F0 & ~E
    SX = Sp & (sy == sz); SY = Sp & (sx == sz); SZ = Sp & (sx == sy); D = Sp & (sx != sy) & (sx != sz) & (sy != sz)
    out['Sp'] = int(Sp.sum()); out['SX'] = int(SX.sum()); out['SY'] = int(SY.sum()); out['SZ'] = int(SZ.sum()); out['D'] = int(D.sum())
    assert out['SX'] + out['SY'] + out['SZ'] + out['D'] == out['Sp']
    IIIF = three & ~F0
    IIIo = IIIF & ~Np
    out['III'] = int(IIIF.sum()); out['IIIo'] = int(IIIo.sum())
    union = bad & ~F0
    out['outside'] = int(union.sum())
    cov = E | Sp | IIIo | Np
    assert not np.any(union & ~cov) and not np.any(cov & ~union), "cover fails"
    # disjointness of the four pieces
    out['overlaps'] = int((E & Np).sum()), int((Sp & Np).sum()), int((E & IIIo).sum()), int((Sp & IIIo).sum())
    # the unions
    BX = [B[i] for i in X]; BY = [B[i] for i in Y]; BZ = [B[i] for i in Z]
    nXY, _ = nprime(BX + BY, n); nXZ, _ = nprime(BX + BZ, n); nYZ, _ = nprime(BY + BZ, n)
    lXY = is_large(BX + BY, n); lXZ = is_large(BX + BZ, n)
    out.update(nXY=nXY, nXZ=nXZ, nYZ=nYZ, lXY=lXY, lXZ=lXZ)
    i5, st5 = first_live_level(B, 5, n)
    out['five'] = (i5, st5)
    if check:
        assert out['E'] == 103230
        assert nYZ <= 8 and nXY <= 136 and nXZ <= 136
        assert out['SX'] <= 20 * min(nXY, nXZ), "(a) S_X"
        assert out['SY'] + out['D'] <= 4 * nXY, "(a) S_Y u D"
        assert out['SZ'] + out['D'] <= 4 * nXZ, "(a) S_Z u D"
        if not lXY: assert nXY <= 96, ("not large, more than 96", nXY)
        if not lXZ: assert nXZ <= 96, ("not large, more than 96", nXZ)
        if not (lXY and lXZ):
            assert out['Sp'] <= 2848, "(b)"
        else:
            i = i5
            assert len(st5) == 1 and len(st5[0]) == 5
            cl5 = sorted(set(b % 5 ** i for b in B))
            kx = [sum(1 for b in BX if b % 5 ** i == c) for c in cl5]
            ky = [sum(1 for b in BY if b % 5 ** i == c) for c in cl5]
            kz = [sum(1 for b in BZ if b % 5 ** i == c) for c in cl5]
            ff = FFval(kx, ky, kz)
            s = tuple(sorted((a + b + c for a, b, c in zip(kx, ky, kz)), reverse=True))
            nb = NB22[s] if all(v % 2 == 0 for v in s) else 7998
            out.update(FF=ff, s=s, kx=tuple(kx), ky=tuple(ky), kz=tuple(kz), NB=nb)
            assert out['SX'] <= ff + 320, "(c) S_X"
            assert out['Sp'] <= ff + 1408, "(c) S'"
            assert out['Np'] <= nb, ("N22 number", out['Np'], nb)
            assert out['Sp'] + out['Np'] <= 10450, "(c) sum"
        assert out['Np'] <= 8206
        assert out['Sp'] + out['Np'] <= 11054
        assert out['IIIo'] <= 17104
        assert out['outside'] <= 131388, "Theorem R1066 (i)"
    return out
