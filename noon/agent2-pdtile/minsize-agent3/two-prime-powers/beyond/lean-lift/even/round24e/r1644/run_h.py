"""Role R1644, after the reports, test run (h): the statement on the row's largest count and the sharp numbers of
Remark T7 (referee r1644b's), on built multisets in the main placement ((8,4,4,4,4) at 5, Y u Z the class of eight;
the best multiset's 3-parts) with B one full group at 7 with each of the seven lists of seven even sizes and Y, Z laid
on the classes of 7 where the product W is largest (and in the referee's layings), on Z_8505 and, with (4,2^10) laid
at 11, on Z_93555.  cnt1644.analyse (unchanged) counts; ASSERTED here on its results: main placement; |R| <= W of the
laying (or 156); |R| at most 128, 256, 256, 512 for the four lists and equal to the number named for the laying;
|R| + |A(B)| <= 2312; at most 500818 outside sum 0.
Also: Z(C) from its definition for referee r1644a's class of sixteen with the classes (7,7,2) modulo 5 (2212).
usage: run_h.py"""
import sys, collections
import numpy as np
import cnt1644, after1644 as af
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
C0 = [x for x in X for _ in (0, 1)]; Y0 = [3646] * 4; Z0 = [8021] * 4
SHARP = {(4,4,4,4,4,2,2): 128, (6,4,4,4,2,2,2): 256, (6,6,4,2,2,2,2): 256, (8,4,4,2,2,2,2): 512}
CASES = [
 ((4,4,4,4,4,2,2), (0,0,0,2,2,0,0), (0,0,0,2,2,0,0), 128, 'Y and Z two and two in the same two classes of four'),
 ((4,4,4,4,4,2,2), (0,0,2,2,0,0,0), (0,0,0,2,2,0,0), 128, 'Z two and two, Y two with Z and two in a third class of four'),
 ((6,4,4,4,2,2,2), (2,0,0,2,0,0,0), (4,0,0,0,0,0,0), 256, 'Z in the class of six with two of Y, the other two of Y in a class of four'),
 ((6,6,4,2,2,2,2), (2,2,0,0,0,0,0), (4,0,0,0,0,0,0), 256, 'Z in a class of six with two of Y, the other two of Y in the other class of six'),
 ((6,6,4,2,2,2,2), (0,4,0,0,0,0,0), (2,2,0,0,0,0,0), 256, 'Y in a class of six with two of Z, the other two of Z in the other class of six'),
 ((6,6,4,2,2,2,2), (2,0,2,0,0,0,0), (4,0,0,0,0,0,0), 240, 'Z in a class of six with two of Y, the other two of Y in the class of four'),
 ((8,4,4,2,2,2,2), (4,0,0,0,0,0,0), (4,0,0,0,0,0,0), 512, 'Y u Z the class of eight'),
 ((8,6,2,2,2,2,2), (4,0,0,0,0,0,0), (4,0,0,0,0,0,0), 480, 'Y u Z the class of eight'),
 ((10,4,2,2,2,2,2), (4,0,0,0,0,0,0), (4,0,0,0,0,0,0), 264, 'Y and Z in the class of ten'),
 ((12,2,2,2,2,2,2), (4,0,0,0,0,0,0), (4,0,0,0,0,0,0), 232, 'Y and Z in the class of twelve'),
]
n_cases = 0; top = 0
for eleven in (False, True):
    for t7, y7, z7, want, what in CASES:
        left = [t - a - b for t, a, b in zip(t7, y7, z7)]; assert min(left) >= 0
        c7 = [g for g in range(7) for _ in range(left[g])]; yy = [g for g in range(7) for _ in range(y7[g])]; zz = [g for g in range(7) for _ in range(z7[g])]
        if eleven:
            n = 8505 * 11; mods = [1215, 7, 11]
            c11 = [1 + k // 2 for k in range(16)]; y11 = [9, 9, 10, 10]; z11 = [0, 0, 0, 0]
            C = [crt([b % 1215, r, q], mods) for b, r, q in zip(C0, c7, c11)]; Y = [crt([b % 1215, r, q], mods) for b, r, q in zip(Y0, yy, y11)]; Z = [crt([b % 1215, r, q], mods) for b, r, q in zip(Z0, zz, z11)]
            assert sorted(collections.Counter(b % 11 for b in C + Y + Z).values(), reverse=True) == [4] + [2] * 10
        else:
            n = 8505; mods = [1215, 7]
            C = [crt([b % 1215, r], mods) for b, r in zip(C0, c7)]; Y = [crt([b % 1215, r], mods) for b, r in zip(Y0, yy)]; Z = [crt([b % 1215, r], mods) for b, r in zip(Z0, zz)]
        r = cnt1644.analyse(n, C, Y, Z, 'h', verbose=False)
        n_cases += 1
        assert r['main'] and r['seven'] is not None and r['seven'][2] == 0 and tuple(r['seven'][1][0]) == t7
        R = r['S'] - r['S_PP']; W = af.W_laying(t7, y7, z7)
        assert W == want, (t7, y7, z7, W)
        assert R <= max(W, 156), (t7, y7, z7, R, W)
        if t7 != (12,2,2,2,2,2,2): assert R == want, (t7, y7, z7, R, W)
        if t7 in SHARP: assert R <= SHARP[t7]
        assert r['AB'] <= af.A7[t7] + 8 if t7 in SHARP or t7 == (8,6,2,2,2,2,2) else r['AB'] <= 2016
        assert R + r['AB'] == r['trade'] <= 2312 and r['outside'] <= 500818
        assert r['outside'] == 498506 + R + r['AB'], 'the four sets are not disjoint here'
        top = max(top, r['outside'])
        print('%s at 7%s, %s (y = %s, z = %s): |R| = %d, W = %d; |A(B)| = %d; together %d; outside sum 0 %d = %d + %d + %d + %d' % (str(t7).replace(' ', ''), ' and (4,2^10) at 11' if eleven else '', what, ''.join(map(str, y7)), ''.join(map(str, z7)), R, W, r['AB'], r['trade'], r['outside'], r['E'], r['S'], r['IIIo'], r['Np']), flush=True)
print('run (h): %d multisets, every assertion passed; the largest count outside sum 0 is %d' % (n_cases, top))
assert top == 500818
# referee r1644a's class of sixteen with (7,7,2) modulo 5
Cl = [6, 19, 164, 496, 569, 586, 651, 654, 739, 891, 1134, 1136, 1299, 1378, 1378, 1946]; n = 2025
sets = {d: cnt1644.bad_index(Cl, d) for d in exactn.divisors(n)}
ZC = np.zeros(1 << 16, dtype=bool)
for d in sets:
    v = cnt1644.v3(d)
    if v == 0: continue
    m = np.zeros(1 << 16, dtype=bool); m[sets[d]] = True
    for g in exactn.divisors(d // 3 ** v): m[sets[g]] = False
    ZC |= m
print('the class [6, 19, 164, 496, 569, 586, 651, 654, 739, 891, 1134, 1136, 1299, 1378, 1378, 1946] on Z_2025: classes modulo 3: %s, modulo 5: %s, modulo 25: %s; |Z(C)| = %d' % (
    sorted(collections.Counter(c % 3 for c in Cl).values(), reverse=True), sorted(collections.Counter(c % 5 for c in Cl).values(), reverse=True), sorted(collections.Counter(c % 25 for c in Cl).values(), reverse=True), int(ZC.sum())))
assert int(ZC.sum()) == 2212 and sorted(collections.Counter(c % 5 for c in Cl).values(), reverse=True) == [7, 7, 2]
print('run_h.py: every assertion passed')
