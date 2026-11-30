# Referee's own: the pieces of a multiset of twenty elements with 3-split (8,6,6), exact, from the definition.
import sys
import numpy as np
import cyc


def split3(elems, n):
    """split level j0 and the classes modulo 3^j0 (lists of positions), largest first"""
    a = cyc.v_p(n, 3)
    for j in range(1, a + 1):
        cl = {}
        for t, b in enumerate(elems):
            cl.setdefault(b % 3 ** j, []).append(t)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
    return None, [list(range(len(elems)))]


def reorder(elems, n):
    """elements ordered X (eight), Y, Z (six each) by the first split; returns the list and j0"""
    j0, cls = split3(elems, n)
    assert j0 is not None and [len(c) for c in cls] == [8, 6, 6], (j0, [len(c) for c in cls])
    order = cls[0] + cls[1] + cls[2]
    return [elems[t] for t in order], j0


def pieces(elems, n, want_sets=False):
    B, j0 = reorder(elems, n)
    m = 20
    bad = cyc.bad_by_divisor(B, n)
    sig = cyc.bits_sum(m, range(20))
    sX = cyc.bits_sum(m, range(0, 8))
    sY = cyc.bits_sum(m, range(8, 14))
    sZ = cyc.bits_sum(m, range(14, 20))
    F0 = bad[1]
    assert (F0 == (sig == 0)).all() and int(F0.sum()) == 184756
    N = np.zeros(1 << m, dtype=bool)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    low = np.zeros(1 << m, dtype=bool)
    for d, b in bad.items():
        v = cyc.v_p(d, 3)
        if v == 0:
            N |= b
        elif v < j0:
            low |= b
        elif v == j0:
            II |= b
        else:
            III |= b
    assert not (low & ~N).any()            # Lemma T below the split level
    allbad = N | II | III
    eq = (sX == sY) & (sY == sZ)
    E = eq & (sig != 0)
    assert not (E & ~II).any()             # E inside II
    Sp = II & ~F0 & ~eq
    TX = Sp & (sX != sY) & (sX != sZ)
    TY = Sp & (sY != sX) & (sY != sZ)
    TZ = Sp & (sZ != sX) & (sZ != sY)
    assert ((TX | TY | TZ) == Sp).all()
    Np = N & ~F0
    IIIo = III & ~F0
    out = dict(j0=j0, B=B, total=int(allbad.sum()), outside=int((allbad & ~F0).sum()), E=int(E.sum()), Sp=int(Sp.sum()),
               TX=int(TX.sum()), TY=int(TY.sum()), TZ=int(TZ.sum()), III=int(IIIo.sum()), Np=int(Np.sum()),
               SpNp=int((Sp | Np).sum()), cover=int((E | Sp | IIIo | Np).sum()))
    assert out['cover'] == out['outside']  # (R0), (R4): the cover is all of Bad \ F0 (and nothing else: each piece is bad)
    if want_sets:
        out['sets'] = dict(Sp=Sp, TX=TX, TY=TY, TZ=TZ, Np=Np, bad=bad)
    return out


def union_np(B, n, which):
    """N' of the union X u Y ('XY'), X u Z ('XZ'), Y u Z ('YZ') as a multiset of fourteen (twelve) elements.
    returns elems, boolean array N', dict by divisor"""
    X, Y, Z = B[0:8], B[8:14], B[14:20]
    A = {'XY': X + Y, 'XZ': X + Z, 'YZ': Y + Z}[which]
    Np, by = cyc.nprime_small(A, n)
    return A, Np, by


def tx_image_check(sets, B, n):
    """for every signing of T_X: (eps|X, -eps|Y) in N'(X u Y) and (eps|X, -eps|Z) in N'(X u Z)  (asserted);
    returns n_XY, n_XZ, n_YZ and the N' arrays"""
    res = {}
    for w in ('XY', 'XZ', 'YZ'):
        A, Np, by = union_np(B, n, w)
        res[w] = (A, Np, by)
    idx = np.nonzero(sets['TX'])[0]
    x = idx & 255
    y = (idx >> 8) & 63
    z = (idx >> 14) & 63
    # signing (eps|X, -eps|Y): index bits: X as is, Y negated
    eXY = x | ((63 - y) << 8)
    eXZ = x | ((63 - z) << 8)
    assert res['XY'][1][eXY].all() and res['XZ'][1][eXZ].all()
    idx = np.nonzero(sets['TY'])[0]
    x = idx & 255; y = (idx >> 8) & 63; z = (idx >> 14) & 63
    assert res['XY'][1][x | ((63 - y) << 8)].all() and res['YZ'][1][y | ((63 - z) << 6)].all()
    idx = np.nonzero(sets['TZ'])[0]
    x = idx & 255; y = (idx >> 8) & 63; z = (idx >> 14) & 63
    assert res['XZ'][1][x | ((63 - z) << 8)].all() and res['YZ'][1][y | ((63 - z) << 6)].all()
    return res


if __name__ == '__main__':
    import time
    t = time.time()
    n = 2835
    B = [779, 779, 780, 780, 1156, 1156, 1633, 1633, 1940, 1940, 1967, 1967, 2238, 2238, 2307, 2307, 2569, 2569, 2736, 2736]
    p = pieces(B, n)
    print({k: v for k, v in p.items() if k not in ('sets', 'B')}, 'seconds', round(time.time() - t, 1))
    # self-test of the exact criterion against floating point on a small multiset
    import cmath, random
    random.seed(5)
    for trial in range(40):
        nn = random.choice([15, 45, 35, 105, 75, 63])
        A = [random.randrange(nn) for _ in range(8)]
        if trial % 2:
            A = [a for a in A[:4] for _ in (0, 1)]
        for d in cyc.divisors(nn):
            bs = cyc.bad_small(A, d)
            z = cmath.exp(2j * cmath.pi / d)
            for idx in range(256):
                s = sum(e * z ** b for e, b in zip(cyc.signs_of(idx, 8), A))
                assert (abs(s) < 1e-9) == bool(bs[idx]), (nn, A, d, idx)
    print('self-test of the criterion against floating point: passed (40 multisets of eight, every divisor)')
