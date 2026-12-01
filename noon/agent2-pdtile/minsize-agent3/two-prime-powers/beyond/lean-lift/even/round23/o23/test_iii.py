"""Role O23.  The column III of the rows of Lemma S23, on multisets in which III(B) is not empty (in the runs of
test_o23.py it was empty in every multiset).  Modulus 9, 45 or 63.  The first split modulo 3 has the sizes of a row
with all classes of at least two elements; each class is then split modulo 9 into three subclasses of one parity
(odd sizes for a class of odd size, even sizes for a class of even size of at least six), or, for an even size,
left in one class modulo 9: then the signings with three equal sums in every class are bad at 9, and III(B) is not
empty.  Exact sets divisor by divisor (lib19).  ASSERTS in every multiset: Bad = N with II and III; count <= the row;
|III| <= the column III; |II| <= the column II (|II outside N| = 0 in the rows of two classes); |N| <= 237866.
usage: test_iii.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib19, setm19, tab23
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time(); m = 23
ROWS = [s for s in tab23.ROWS if len(s) >= 2 and min(s) >= 2]
def three(k):
    """three sizes of one parity that add up to k (k odd, k >= 3: odd sizes; k even, k >= 6: even sizes)"""
    lo = 1 if k % 2 else 2; parts = [lo, lo, lo]
    for _ in range((k - 3 * lo) // 2): parts[rng.randrange(3)] += 2
    return parts
stat = {'all': 0, 'rows': {}, 'iii': 0}; mx = {'III_ratio': (0, None), 'II_ratio': (0, None), 'row_ratio': (0, None), 'III': 0}
while time.time() - t0 < SECS:
    split = rng.choice(ROWS); q = rng.choice([1, 5, 5, 7]); n = 9 * q; order = rng.sample(range(m), m); cls = rng.sample(range(3), 3); r9 = {}; rq = {}; pos = 0
    for c, k in zip(cls, split):
        block = order[pos:pos + k]; pos += k; cq = rng.randrange(q)
        if k % 2 == 0 and (k < 6 or rng.random() < 0.3): sub = [k]
        else: sub = three(k)
        digs = rng.sample(range(3), len(sub)); p2 = 0
        for dg, sz in zip(digs, sub):
            for t in block[p2:p2 + sz]: r9[t] = c + 3 * dg; rq[t] = cq if rng.random() < 0.9 else rng.randrange(q)
            p2 += sz
    B = [lib19.crt([r9[t], rq[t]], [9, q]) if q > 1 else r9[t] for t in range(m)]
    fs = setm19.first_split(B, n, 3); assert fs[0] == 1 and tuple(len(c) for c in fs[1]) == tuple(split), (B, n, split)
    A = lib19.signs(m); Z = np.zeros(A.shape[0], bool); N = Z.copy(); II = Z.copy(); III = Z.copy()
    for d in lib19.divisors(n):
        ix = lib19.bad_at(B, d, A)
        if ix.size == 0: continue
        if d % 9 == 0: III[ix] = True
        elif d % 3 == 0: II[ix] = True
        else: N[ix] = True
    exact = N | II | III; cnt = 2 * int(exact.sum()); nN = 2 * int(N.sum()); nII = 2 * int(II.sum()); nIIo = 2 * int((II & ~N).sum()); nIII = 2 * int(III.sum())
    assert cnt == lib19.count(B, n), ('the count', B, n)
    rN, rII, rIII = tab23.row(split)
    assert nN <= rN and cnt <= rN + rII + rIII and nIII <= rIII and (nIIo <= rII if len(split) == 2 else nII <= rII), ('row', split, B, n, cnt, nN, nII, nIIo, nIII)
    stat['all'] += 1; stat['rows'][split] = stat['rows'].get(split, 0) + 1; stat['iii'] += nIII > 0; mx['III'] = max(mx['III'], nIII)
    if rIII and nIII / rIII > mx['III_ratio'][0]: mx['III_ratio'] = (round(nIII / rIII, 3), split, nIII, rIII)
    if rII and nII / rII > mx['II_ratio'][0]: mx['II_ratio'] = (round(nII / rII, 3), split, nII, rII)
    if cnt / (rN + rII + rIII) > mx['row_ratio'][0]: mx['row_ratio'] = (round(cnt / (rN + rII + rIII), 3), split, cnt, rN + rII + rIII)
print('seed %s, %d s: multisets of twenty-three elements counted exactly: %d, on Z_9, Z_45, Z_63; with III(B) not empty: %d; different rows met: %d of the %d rows with all classes of at least two elements' % (sys.argv[1], int(time.time() - t0), stat['all'], stat['iii'], len(stat['rows']), len(ROWS)))
print('  the largest met: |III| %d; the largest quotients (quotient, 3-split, number met, bound): III by its column %s; II by its column %s; the count by its row %s' % (mx['III'], mx['III_ratio'], mx['II_ratio'], mx['row_ratio']))
print('  ASSERTED in every multiset: Bad = N with II and III (the count by the three sets equals the count by the least divisor); count <= the row; |III| <= the column III; |II| <= the column II (|II outside N| = 0 in the rows of two classes); |N| <= 237866')
