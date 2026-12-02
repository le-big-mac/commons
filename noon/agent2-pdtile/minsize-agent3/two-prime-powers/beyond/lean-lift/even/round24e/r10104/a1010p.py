"""R10104: Lemma A1010+ (two cases of the list of Lemma A1010, sharper).  analyse_plus(n, X, Y) runs a1010.analyse
(all its assertions) and ASSERTS in addition:
  (1) case (K2), the class that splits first is (7,3), j_3 the split level of its class of three (99 if none):
      if j_3 < j_Y: type B <= 252 |O*(X)|, types A and C <= |N'(Y)| (|O*(X)| + |W(X)|), and |Pi| <= 9072 + 64 |N'(Y)|;
      if j_3 >= j_Y: type B <= |O*(X)| |Z_>=(Y)|, and |Pi| <= 36 M_Y + 56 o*_Y + 64 |N'(Y)|;
  (2) sub-case (iii) with the 3-split (6,2,2) of Y: types A and C <= 80 |O*(Y)| + |N'(Y)| (|O*(X)| + |W(X)|) with the
      exact sets, and |Pi| <= 7560 + 640 + 3040 + 118 |N'(Y)|;
  |Pi| <= 11476.
Returns (case, |Pi|, the number of the case as Lemma A1010+ has it, sizes)."""
import r10lib as L
import a1010 as A

INF = 99


def analyse_plus(n, X, Y):
    case, P, bound, info = A.analyse(n, X, Y)
    plus = bound; nV = info['nV']
    if case.startswith('K2 U=(7, 3)'):
        jX, cX = L.split(X, n); jY, cY = L.split(Y, n)
        jXv = INF if jX is None else jX; jYv = INF if jY is None else jY
        assert jXv != jYv
        U, cU, jV, cV = (X, cX, jYv, cY) if jXv < jYv else (Y, cY, jXv, cX)
        assert tuple(len(c) for c in cU) == (7, 3)
        j3, _ = L.split([U[i] for i in cU[1]], n); j3v = INF if j3 is None else j3
        spV = tuple(len(c) for c in cV)
        oV, MV, _ = A.TAB[spV] if jV < INF else (0, 0, 0)
        if j3v < jV:
            assert info['tB'] <= 252 * info['oU'] and info['tA'] + info['tC'] <= nV * (info['oU'] + info['wU']), ('(7,3), j_3 < j_Y', n, X, Y)
            plus = 252 * 36 + 64 * nV; case += ' j_3 < j_Y'
        else:
            assert info['tB'] <= info['oU'] * info['zV'], ('(7,3), j_3 >= j_Y', n, X, Y)
            plus = 36 * MV + 56 * oV + 64 * nV; case += ' j_3 >= j_Y'
    elif '(iii) V=(6, 2, 2)' in case:
        assert info['tA'] + info['tC'] <= 80 * info['oV'] + nV * (info['oU'] + info['wU']), ('(iii), Y = (6,2,2)', n, X, Y)
        # every signing of O*(Y) is bad at exactly ONE level from j_Y on (Y the class that splits later)
        jX, _ = L.split(X, n); jY, _ = L.split(Y, n)
        V, jV = (Y, jY) if jX < jY else (X, jX)
        ds = L.divisors(n); tV = L.bad_table(V, n, ds); fV = A.facts(V, n, ds, tV)
        assert fV['sp'] == (6, 2, 2) and fV['j'] == jV
        for k in fV['Ostar'].nonzero()[0]:
            lv = set(L.v3(d) for d in ds if L.v3(d) >= jV and tV[d][k])
            assert len(lv) == 1, ('one level', n, V, int(k), lv)
        plus = 7560 + 640 + 3040 + 118 * nV
    assert P <= plus, ('A1010+', case, n, X, Y, P, plus)
    assert P <= 11476, ('LEMMA A1010+', n, X, Y, P)
    return case, P, plus, info


def caselist_plus():
    """the largest number of the list of Lemma A1010 with the two sharper cases"""
    sps = list(A.TAB); nums = [max(A.k1(a, c) for a in sps for c in sps)]
    for sp in sps:
        if sp == (6, 2, 2): continue
        if sp == (7, 3):
            nums.append(max(252 * 36 + 128, max(36 * A.TAB[c][1] + 56 * A.TAB[c][0] + 128 for c in sps)))
        else: nums.append(max(A.k2(sp, c, None, 2) for c in sps))
    for sub in ('i', 'ii'): nums.append(max(A.k2((6, 2, 2), c, sub, 2) for c in sps))
    for c in sps:
        nums.append(7560 + 640 + 3040 + 236 if c == (6, 2, 2) else A.k2((6, 2, 2), c, 'iii', 2))
    return max(nums), sorted(nums)[-4:]


if __name__ == '__main__':
    top, last = caselist_plus()
    assert top == 11476
    print('Lemma A1010+: the number of (K2) for (7,3): %d if j_3 < j_Y, at most %d if j_3 >= j_Y; of (iii) for (6,2,2): %d; the largest number of the list: %d (ASSERTED); the four largest: %s; 6 times the largest: %d' % (
        252 * 36 + 128, max(36 * A.TAB[c][1] + 56 * A.TAB[c][0] + 128 for c in A.TAB), 7560 + 640 + 3040 + 236, top, last, 6 * top))
