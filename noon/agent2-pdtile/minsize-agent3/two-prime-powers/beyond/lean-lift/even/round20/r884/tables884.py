"""R884: the arithmetic of the text (no counting over signings of a multiset).
(1) the row: E for (8,8,4); the sums of Theorem R884 and of its variants; all asserted to be at most 34434.
(2) Lemma G884, the claim F_X + F_Y <= 80: for the three structures pi of X u Y and every vector kY <= pi with sum 8, the exact
    F_X = max over signings xi of X of the number of signings of Y with five equal sums +-2 of (xi, -upsilon), and F_Y alike.
(3) Lemma Q, Claim 3: for every way to put X (8), Y (8), Z (4) into five classes of four (vectors kX, kY, kZ), the number of
    signings that satisfy the necessary conditions of Claim 2 for a signing of S': at most 72; by kind at most 32, 32, 8, 0.
(4) Lemma P88+: the case list."""
from math import comb
from itertools import product
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
M = lambda r: comb(r, r // 2)
# (1)
E = sum(comb(8, (8 + s) // 2) ** 2 * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4)); assert E == 26656
F0 = comb(20, 10); assert F0 == 184756 and 219190 - F0 == 34434
P88, P88p = 816, 752
III_old, III = 6 * P88, 6 * P88p; assert (III_old, III) == (4896, 4512)
N, Nc, Nb = 2178, 2076, 2048
S_rules, S_g, S_g16, S_three, S_q = 1120, 800, 976, 736, 72
rows = {'Theorem R884 (ii): outside (4,4,4,4,4)': E + III + S_g + Nc, 'Theorem R884 (i): under (4,4,4,4,4)': E + III + S_q + N,
        'variant V1 (Lemma N16 as it stands, 976)': E + III + S_g16 + Nc, 'variant V2 (only |N\'| <= 2178; 976)': E + III + S_g16 + N,
        'variant V2 with Remark N16\' (800)': E + III + S_g + N, 'variant V3 (the Rules\' 1120 outside (4,4,4,4,4))': E + III + S_rules + Nc,
        'variant V4 (T18\'s 816 for the pairs; 800; 2076)': E + III_old + S_g + Nc, 'T20\'s row': E + III_old + S_rules + N}
for k, v in rows.items(): print('%-55s %d  (%d below 34434)' % (k, v, 34434 - v) if v <= 34434 else '%-55s %d  (%d ABOVE 34434)' % (k, v, v - 34434))
print('with the 184756 signings of sum 0: %d and %d bad signings of 1048576' % (F0 + 34044, F0 + 33418)); assert (F0 + 34044, F0 + 33418) == (218800, 218174)
assert rows['Theorem R884 (ii): outside (4,4,4,4,4)'] == 34044 and rows['Theorem R884 (i): under (4,4,4,4,4)'] == 33418
assert all(v <= 34434 for k, v in rows.items() if k != 'T20\'s row') and rows['T20\'s row'] == 34850
assert max(96 * 8 + 32, S_three) == S_g and max(118 * 8 + 32, S_three) == S_g16
# added after the report (the referee's E4 and its section 1): the second form of Theorem R884 (ii); what each lemma gives alone; what is missing
second = E + III + S_g + Nb
print('Theorem R884 (ii), second form (given Remark R1 of the table text: |N\'| <= 2048 outside (4,4,4,4,4)): %d  (%d below 34434; %d in all)' % (second, 34434 - second, F0 + second)); assert second == 34016 and F0 + second == 218772
alone = (E + III + S_rules + N, E + III_old + S_rules + Nc, E + III_old + S_g + N, E + III_old + S_g + Nc - 800 + 976)
print('each lemma alone (with T18\'s 816, the Rules\' 1120, Lemma N20): Lemma P88+ %d; Lemma Q %d outside (4,4,4,4,4); Lemma G884 (ii) %d under it; (V4) without Remark N16\': %d; the table text\'s Theorem R884: %d' % (alone + (E + III + 1056 + N,))); assert alone == (34466, 34748, 34530, 34604) and E + III + 1056 + N == 34402
need = {(6, 4, 4, 4, 2): 2048, (6, 6, 4, 2, 2): 1928, (8, 4, 4, 2, 2): 1920, (8, 6, 2, 2, 2): 1808, (10, 4, 2, 2, 2): 1904, (12, 2, 2, 2, 2): 1840}
print('for 33456 to be the number of the row (|S\'| + |N\'| <= 2288 outside (4,4,4,4,4)): |S\'| at most %s under the six other heavy lists (2288 minus the bound for |N\'|; with 1842 for (12,2,2,2,2): %d); outside the heavy lists |N\'| <= %d beside |S\'| <= 800' % ({k: 2288 - v for k, v in need.items()}, 2288 - 1842, 2288 - 800))
assert [2288 - v for v in need.values()] == [240, 360, 368, 480, 384, 448] and 448 + 1840 == 2288 and 72 + 2178 == 2250
# (2)
def fibre(kA, kB):
    """max over the class sums of a signing of A of the number of signings of B with sA(t) - sB(t) = 2u for all t, u = +-1 (both u added)"""
    best = 0
    for sA in product(*[range(-a, a + 1, 2) for a in kA]):
        tot = 0
        for u in (1, -1):
            p = 1
            for t in range(5):
                sb = sA[t] - 2 * u
                p *= comb(kB[t], (kB[t] + sb) // 2) if abs(sb) <= kB[t] else 0
            tot += p
        best = max(best, tot)
    return best
worst = (0, None)
for pi in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    w = (0, None)
    for kY in product(*[range(p + 1) for p in pi]):
        if sum(kY) != 8: continue
        kX = tuple(p - y for p, y in zip(pi, kY)); fx, fy = fibre(kX, kY), fibre(kY, kX)
        assert fx + fy <= 80, (pi, kY, fx, fy)
        w = max(w, (fx + fy, (fx, fy, kX, kY)))
    print('structure %s of X u Y: the largest F_X + F_Y is %d at (F_X, F_Y, kX, kY) = %s; so |S\'| <= 96 + 8 * %d = %d' % (pi, w[0], w[1], w[0], 96 + 8 * w[0]))
    worst = max(worst, w)
assert 96 + 8 * 80 == S_three
print('Lemma G884: F_X + F_Y <= 80 asserted for every vector; the largest value is %d' % worst[0])
# (3)
def vecs(tot, cap):
    return [k for k in product(*[range(c + 1) for c in cap]) if sum(k) == tot]
def cond12(sP, sQ, kP, kQ):
    """Claim 2 for a union of twelve elements: equal sums, or sizes (4,2,2,2,2) with five equal differences +-2"""
    if sum(sP) == sum(sQ): return True
    a = sorted(p + q for p, q in zip(kP, kQ))
    return a == [2, 2, 2, 2, 4] and len({p - q for p, q in zip(sP, sQ)}) == 1
def cond16(sX, sY, kX, kY, pat):
    """Claim 2 for X u Y: equal sums; or sizes (4,4,4,2,2) with five equal differences; or sizes (3,3,3,3,4) and the signing w on the
    class of four, -w elsewhere (as a signing (eps|X, -eps|Y)): then sX(t) = w kX(t), sY(t) = -w kY(t) on the class of four and the opposite elsewhere"""
    if sum(sX) == sum(sY): return True
    a = [p + q for p, q in zip(kX, kY)]
    if sorted(a) == [2, 2, 4, 4, 4]: return len({p - q for p, q in zip(sX, sY)}) == 1
    if sorted(a) == [3, 3, 3, 3, 4]:
        for w in (1, -1):
            if all((sX[t], sY[t]) == ((w * kX[t], -w * kY[t]) if a[t] == 4 else (-w * kX[t], w * kY[t])) for t in range(5)): return True
    return False
best = {'all': 0, 'X': 0, 'Y': 0, 'Z': 0, 'three sums differ': 0}; nconf = 0; where = None
orbit = {}   # added after the report (its change 3): the triples up to the order of the five classes
for kZ in [(4, 0, 0, 0, 0), (3, 1, 0, 0, 0), (2, 2, 0, 0, 0), (2, 1, 1, 0, 0), (1, 1, 1, 1, 0)]:   # up to the order of the five classes
    for kX in vecs(8, tuple(4 - z for z in kZ)):
        kY = tuple(4 - z - x for z, x in zip(kZ, kX)); nconf += 1
        cnt = {'all': 0, 'X': 0, 'Y': 0, 'Z': 0, 'three sums differ': 0}
        rng = lambda k: product(*[range(-a, a + 1, 2) for a in k])
        w = lambda s, k: __import__('math').prod(comb(a, (a + b) // 2) for a, b in zip(k, s))
        for sX in rng(kX):
            wX = w(sX, kX); SX = sum(sX)
            for sZ in rng(kZ):
                SZ = sum(sZ)
                if not cond12(sX, sZ, kX, kZ): continue
                wZ = w(sZ, kZ)
                for sY in rng(kY):
                    SY = sum(sY)
                    if SX == SY == SZ or SX + SY + SZ == 0: continue
                    if not cond12(sY, sZ, kY, kZ) or not cond16(sX, sY, kX, kY, None): continue
                    c = wX * wZ * w(sY, kY); cnt['all'] += c
                    if SY == SZ: cnt['X'] += c
                    elif SX == SZ: cnt['Y'] += c
                    elif SX == SY: cnt['Z'] += c
                    else: cnt['three sums differ'] += c
        for k in cnt: best[k] = max(best[k], cnt[k])
        orbit[tuple(sorted(zip(kX, kY, kZ)))] = cnt['all']
        if cnt['all'] == 72 and where is None: where = (kX, kY, kZ)
        p2 = lambda k: sorted(k) == [0, 2, 2, 2, 2]; z2 = lambda k: sorted(k) == [0, 0, 0, 2, 2]
        assert cnt['all'] <= 72 and cnt['X'] <= 32 and cnt['Y'] <= 32 and cnt['Z'] <= 8 and cnt['three sums differ'] == 0, (kX, kY, kZ, cnt)
        assert (cnt['X'] == 0 or (p2(kY) and z2(kZ))) and (cnt['Y'] == 0 or (p2(kX) and z2(kZ))) and (cnt['Z'] == 0 or (p2(kX) and p2(kY))), (kX, kY, kZ, cnt)
print('Lemma Q (3): a list of %d triples of vectors (kX, kY, kZ) that covers every triple (kZ in decreasing order, every kX; triples repeat in it); the largest numbers of signings that satisfy the conditions of (2): %s; 72 at (kX, kY, kZ) = %s' % (nconf, best, where))
assert best == {'all': 72, 'X': 32, 'Y': 32, 'Z': 8, 'three sums differ': 0}
ho = {}
for v in orbit.values(): ho[v] = ho.get(v, 0) + 1
print('Lemma Q (3): up to the order of the five classes the list has %d different triples; the values of the count with the numbers of triples: %s' % (len(orbit), sorted(ho.items())))
assert len(orbit) == 149 and sorted(ho.items()) == [(0, 145), (8, 1), (32, 2), (72, 1)]
# (4)
S8 = {(6, 2): (4, 40), (5, 3): (8, 6), (4, 3, 1): (6, 0), (3, 3, 2): (6, 4)}
case = {s: 78 * o + 8 * m for s, (o, m) in S8.items()}; case[(6, 1, 1)] = 78 * 8; case['O_C empty'] = 8 * 70
case['(4,2,2), j_C < j_K'] = 0 + 8 * 24 + 8 * 70; case['(4,2,2), j_C = j_K, O_K not empty'] = 64 + 8 * 24 + 8 * 40; case['(4,2,2), j_C = j_K, O_K empty'] = 8 * 70
print('Lemma P88+ by case:', case); assert max(case.values()) == 752 == P88p and case[(5, 3)] == 672
e1 = {'a class (7,1) or (5,2,1) at the lower or at the same level': 0, 'O_C empty (only kind (b); M <= 40 for every 3-split)': 8 * 40, 'C of 3-split (4,4) at the lower level (M <= 36)': 8 * 36, 'equal levels, an O empty': 8 * 40}
print('Remark P88++ (the referee\'s E1) by case:', e1); assert list(e1.values()) == [0, 320, 288, 320]
corners = {(6, 2): [(4, 40)], (5, 3): [(8, 6)], (6, 1, 1): [(8, 0), (0, 8)], (4, 3, 1): [(6, 0)], (4, 2, 2): [(8, 24)], (3, 3, 2): [(6, 4)]}   # (|O|, M) of Lemma S8, at their largest
eq = max((o1 * o2 + o2 * m1 + o1 * m2, a, b) for a in corners for b in corners for o1, m1 in corners[a] for o2, m2 in corners[b])
print('equal levels, both O non-empty: the largest value of |O_C||O_K| + |O_K| M_C + |O_C| M_K over the list of Lemma S8 is %d (at %s and %s)' % eq); assert eq[0] == 448
