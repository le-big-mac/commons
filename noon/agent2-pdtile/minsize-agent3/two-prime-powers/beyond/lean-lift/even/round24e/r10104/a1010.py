"""R10104: the case list of Lemma A1010 (two classes of ten: the pairs outside "both bad at e") as numbers, and the
exact analysis of one pair (X, Y) against it.  TAB: for each 3-split of ten elements with a split level the numbers
(o*, M, m): |O*| <= o* (R10's Statement O10+, as R1066's Lemma L10 lists it), |Z_>=| <= M (T22's Lemma M10 (b), the
numbers as returned there, not those of its Lemma M10'), |III| <= m (the product of the numbers of bad signings of the
classes; 0 with a class of one element)."""
import numpy as np
import r10lib as L

TAB = {(9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 28, 56), (6, 4): (12, 120, 132), (5, 5): (32, 34, 64),
       (8, 1, 1): (26, 26, 0), (7, 2, 1): (0, 0, 0), (6, 3, 1): (24, 24, 0), (5, 4, 1): (20, 0, 0), (6, 2, 2): (38, 80, 88),
       (5, 3, 2): (28, 24, 32), (4, 4, 2): (32, 72, 72), (4, 3, 3): (36, 36, 24)}
NB = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96}
for sp, (o, M, m) in TAB.items():
    p = 1
    for c in sp: p *= NB[c]
    assert p == m, sp
INF = 99


def k1(spX, spY):
    """equal finite split levels"""
    oX, MX, _ = TAB[spX]; oY, MY, _ = TAB[spY]
    return oX * oY + oX * MY + oY * MX


def k2(spU, spV, sub, nV):
    """U splits first (j_U < j_V; spV = (10,) if V has no split level); sub: None, or 'i', 'ii', 'iii' for U = (6,2,2);
    nV = |N'(V)|"""
    oU, MU, mU = TAB[spU]
    oV, MV, _ = TAB[spV] if spV != (10,) else (0, 0, 0)
    if spU != (6, 2, 2):
        return 252 * oU + oV * mU + nV * (oU + MU)
    if sub == 'i': return 252 * 30 + 80 * oV + nV * (30 + 80)
    if sub == 'ii': return 252 * 38 + 32 * oV + nV * (38 + 80)
    if sub == 'iii':
        assert spV != (10,)
        return 252 * 30 + 8 * MV + 88 * oV + nV * (38 + 80)
    raise ValueError(sub)


def facts(T, n, ds, tt):
    """exact sets of a multiset T of ten elements"""
    s = L.sums(len(T))
    j, cls = L.split(T, n); sp = tuple(len(c) for c in cls); jv = INF if j is None else j
    N = np.zeros(len(s), dtype=bool); star = N.copy(); W = N.copy(); III = N.copy(); II = N.copy()
    for d in ds:
        v = L.v3(d)
        if v == 0: N |= tt[d]
        if v >= jv:
            star |= tt[d]; W |= tt[d] & ~tt[d // 3 ** v]
        if v == jv: II |= tt[d]
        if v > jv: III |= tt[d]
    return dict(s=s, j=jv, cls=cls, sp=sp, Np=N & (s != 0), Ostar=star & (s != 0), Zge=star & (s == 0), W=W & (s == 0),
                III=III, II=II)


def analyse(n, X, Y):
    """every inequality of the proof of Lemma A1010, with the exact sets of this pair (ASSERTED), then the number of the
    pair's case (ASSERTED).  Returns (case, |Pi|, the number of the case, dictionary of sizes)."""
    ds = L.divisors(n)
    tx = L.bad_table(X, n, ds); ty = L.bad_table(Y, n, ds)
    fx = facts(X, n, ds, tx); fy = facts(Y, n, ds, ty)
    for f, T in ((fx, X), (fy, Y)):
        assert int(f['Np'].sum()) <= 2, ("N'", n, T)
        if f['j'] < INF:
            o, M, m = TAB[f['sp']]
            assert int(f['Ostar'].sum()) <= o, ('O10+', n, T, f['sp'])
            assert int(f['Zge'].sum()) <= M, ('M10', n, T, f['sp'], int(f['Zge'].sum()))
            assert int(f['III'].sum()) <= m, ('m', n, T, f['sp'])
        else:
            assert not f['Ostar'].any() and not f['Zge'].any()
    acc = L.pairs(X, Y, n, tx, ty)
    P = int(acc.sum())
    if fx['j'] > fy['j']:
        fx, fy, tx, ty, X, Y = fy, fx, ty, tx, Y, X; acc = acc.T
    fU, fV, U, V, tU = fx, fy, X, Y, tx
    sV = fV['s']; sU = fU['s']
    oU = int(fU['Ostar'].sum()); oV = int(fV['Ostar'].sum()); nV = int(fV['Np'].sum()); nU = int(fU['Np'].sum())
    zU = int(fU['Zge'].sum()); zV = int(fV['Zge'].sum()); wU = int(fU['W'].sum())
    tB = int(acc[:, sV == 0].sum()); tAC = int(acc[:, sV != 0].sum())
    tA = int(acc[np.ix_(sU != 0, sV != 0)].sum()); tC = tAC - tA
    info = dict(oU=oU, oV=oV, nU=nU, nV=nV, zU=zU, zV=zV, wU=wU, tA=tA, tB=tB, tC=tC)
    if fU['j'] == INF:
        assert P == 0, ('K0', n, X, Y, P)
        return 'K0 no split level', P, 0, info
    if fU['j'] == fV['j']:
        assert tA <= oU * oV and tB <= oU * zV and tC <= oV * zU, ('K1 types', n, X, Y)
        bound = k1(fU['sp'], fV['sp'])
        assert P <= bound, ('K1', n, X, Y, P, bound)
        return 'K1 equal levels', P, bound, info
    mU = int(fU['III'].sum())
    assert tAC <= oV * mU + nV * (oU + wU), ('K2 types A, C', n, X, Y, tAC)
    sub = None
    if fU['sp'] != (6, 2, 2):
        assert tB <= 252 * oU, ('K2 type B', n, X, Y, tB)
        case = 'K2 U=%s' % (fU['sp'],)
    else:
        U6 = [U[i] for i in fU['cls'][0]]
        t6 = L.bad_table(U6, n, ds); s6 = L.sums(6); j6, _ = L.split(U6, n); j6 = INF if j6 is None else j6
        b6 = np.zeros(64, dtype=bool); z6 = b6.copy()
        for d in ds:
            b6 |= t6[d]
            if L.v3(d) >= j6: z6 |= t6[d] & (s6 == 0)
        O6 = np.flatnonzero(b6 & (s6 != 0))
        assert len(O6) <= 2
        r30 = fU['Ostar'] & fU['II']; r8 = fU['Ostar'] & ~fU['II']
        n30 = int(r30.sum()); n8 = int(r8.sum())
        assert n30 <= 30 and n8 <= 8, ('L622', n, U)
        info['n30'] = n30; info['n8'] = n8
        if len(O6) == 0:
            sub = 'i'
            assert n8 == 0
            assert tB <= 252 * oU and tAC <= 80 * oV + nV * (oU + wU), ('K2 (i)', n, X, Y)
        else:
            l6 = set()
            for k in O6: l6 |= set(L.v3(d) for d in ds if t6[d][k])
            assert len(l6) == 1, ('level of O(U_6)', n, U6, l6)
            assert int(z6.sum()) <= 8, ('K6', n, U6)
            v6 = min(l6)
            assert v6 >= j6 > fU['j']
            if v6 < fV['j']:
                sub = 'ii'
                assert tB <= 252 * oU and tAC <= 32 * oV + nV * (oU + wU), ('K2 (ii)', n, X, Y)
            else:
                sub = 'iii'
                assert tB <= 252 * n30 + n8 * zV and tAC <= 88 * oV + nV * (oU + wU), ('K2 (iii)', n, X, Y)
        case = 'K2 U=(6, 2, 2) (%s)' % sub + (' V=%s' % (fV['sp'],) if sub == 'iii' else '')
    bound = k2(fU['sp'], fV['sp'], sub, nV)
    assert P <= bound, ('K2', case, n, X, Y, P, bound)
    assert P <= 11780, ('LEMMA', n, X, Y, P)
    return case, P, bound, info


def caselist():
    """the list of the numbers of the cases, each at n' = 2 for the class that splits later; returns (largest, lines)"""
    lines = []; top = 0
    sps = list(TAB)
    b, arg = max((k1(a, c), (a, c)) for a in sps for c in sps)
    lines.append('K1 (equal split levels): at most %d, at the 3-splits %s and %s' % (b, arg[0], arg[1])); top = max(top, b)
    for sp in sps:
        if sp == (6, 2, 2): continue
        b = max(k2(sp, c, None, 2) for c in sps)
        assert b == 252 * TAB[sp][0] + 38 * TAB[sp][2] + 2 * (TAB[sp][0] + TAB[sp][1])
        lines.append('K2, the class that splits first is %s: at most %d' % (sp, b)); top = max(top, b)
    for sub in ('i', 'ii'):
        b = max(k2((6, 2, 2), c, sub, 2) for c in sps)
        lines.append('K2, the class that splits first is (6, 2, 2), sub-case (%s): at most %d' % (sub, b)); top = max(top, b)
    for c in sps:
        b = k2((6, 2, 2), c, 'iii', 2)
        lines.append('K2, the class that splits first is (6, 2, 2), sub-case (iii), the other class %s: at most %d' % (c, b)); top = max(top, b)
    return top, lines


if __name__ == '__main__':
    top, lines = caselist()
    for l in lines: print(l)
    assert top == 11780
    print('the largest number of the list: %d (ASSERTED); 6 times it: %d; 11952 - it: %d' % (top, 6 * top, 11952 - top))
