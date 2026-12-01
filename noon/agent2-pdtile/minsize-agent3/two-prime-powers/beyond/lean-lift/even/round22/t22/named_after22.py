"""T22, AFTER THE REPORTS: exact counts of the multisets that the three referees name (their own programs were not run),
with assertions of what the text now says of them.  Twenty-two elements: every signing, every divisor (fast22);
classes: every signing of the class (tlib22.bad_table)."""
import numpy as np
import lib22, tlib22, fast22, tables22 as T, after22
v3 = tlib22.v3
def pieces(B, n):
    j0, s, parts = tlib22.split3(B, n); bs = fast22.bad_sets(B, n); F0 = bs[1]; N = 1 << 21
    U = lambda ds: np.any([bs[d] for d in ds], axis=0) if ds else np.zeros(N, dtype=bool)
    ds = [d for d in bs if d > 1]; bad = U(ds) & ~F0; Np = U([d for d in ds if d % 3]) & ~F0
    II = U([d for d in ds if j0 and v3(d) == j0]); III = U([d for d in ds if j0 and v3(d) > j0]); c = lambda x: 2 * int(x.sum())
    out = {'split': s, 'level': j0, 'bad': c(bad) + c(F0), 'out': c(bad), 'NP': c(Np), 'II': c(II), 'IIIout': c(III & ~F0), 'IIIinNP': c(III & Np), 'E': None, 'Sp': None}
    assert not (bad & ~Np & ~II & ~III).any()
    if len(s) == 3 and all(x % 2 == 0 for x in s):
        A = fast22.signsf(22); sums = [A[:, p].sum(axis=1) for p in parts]
        E = (sums[0] == sums[1]) & (sums[1] == sums[2]) & (sums[0] != 0); out['E'] = c(E); out['Sp'] = c(II & ~F0 & ~E)
    return out
def cls(A, n):
    j, s, parts = tlib22.split3(A, n); divs = lib22.divisors(n); t = tlib22.bad_table(A, divs); S = tlib22.signs(len(A)); sm = S.sum(axis=1)
    U = lambda ds: np.any([t[d] for d in ds], axis=0) if ds else np.zeros(len(S), dtype=bool); J = 99 if j is None else j
    return s, int(U([d for d in divs if d % 3]).sum()), int(U([d for d in divs if v3(d) == J]).sum()), int(U([d for d in divs if d % 3 == 0 and v3(d) > J]).sum()), int((U([d for d in divs if d % 3 == 0 and v3(d) >= J]) & (sm == 0)).sum())
print('--- the second referee: the constants of Lemma S7 (3-split, |N|, |II|, |III|)')
for A, n, want in (([0, 27, 54, 126, 63, 1, 1], 135, ((5, 2), None, 4, 16)), ([96, 24, 57, 69, 9, 63, 60], 105, (None, 8, None, None)), ([0, 1, 2, 3, 7, 9, 11], 15, ((3, 2, 2), None, 2, None))):
    s, nN, nII, nIII, _ = cls(A, n); print('   %s on Z_%d: 3-split %s, |N| = %d, |II| = %d, |III| = %d' % (A, n, s, nN, nII, nIII), flush=True)
    assert all(w is None or w == g for w, g in zip(want, (s, nN, nII, nIII)))
print('--- the third referee: Lemma M10 (b) at (7,3), (5,5), (5,3,2) (3-split, signings of sum 0 bad from the split level on)')
for A, n, want in (([0, 0, 0, 0, 0, 1, 3, 4, 6, 7], 9, ((7, 3), 20)), ([0, 1, 3, 10, 13, 24, 27, 34, 36, 37], 45, ((5, 5), 20)), ([0, 0, 0, 1, 2, 2, 9, 10, 18, 19], 27, ((5, 3, 2), 12))):
    s, nN, nII, nIII, M = cls(A, n); print('   %s on Z_%d: 3-split %s, M = %d (Lemma M10 (b): %d; after the reports: %d)' % (A, n, s, M, T.TEN_M[s], after22.TEN_M2[s]), flush=True)
    assert (s, M) == want == (s, after22.TEN_M2[s])
print('--- the third referee: pairs of classes (pairs bad at one common divisor, not both of sum 0)')
def pairs(C, K, n):
    divs = [d for d in lib22.divisors(n) if d > 1]; tC, tK = tlib22.bad_table(C, divs), tlib22.bad_table(K, divs)
    sC, sK = tlib22.signs(len(C)).sum(axis=1), tlib22.signs(len(K)).sum(axis=1)
    M = (np.array([tC[d] for d in divs]).astype(np.int32).T @ np.array([tK[d] for d in divs]).astype(np.int32)) > 0
    M &= ~((sC == 0)[:, None] & (sK == 0)[None, :]); return int(M.sum())
for name, n, C, K, want, cap in (('P146', 2835, [97, 97, 500, 500, 1072, 1072, 2188, 2188, 2359, 2359, 2371, 2371, 2760, 2760], [0, 0, 945, 945, 1890, 1890], 12536, after22.P146b()[0]),
                                 ('P128', 405, [5, 5, 83, 83, 162, 162, 164, 164, 247, 247, 251, 251], [0, 0, 0, 0, 135, 135, 270, 270], 11548, T.P128()[0]),
                                 ('P1010', 405, [18, 81, 135, 162, 180, 189, 198, 279, 297, 351], [0, 0, 165, 165, 245, 245, 325, 325, 330, 330], 11372, after22.P1010b()[0]),
                                 ('P1010', 405, [6, 27, 45, 54, 60, 63, 66, 93, 117, 369], [83, 83, 198, 198, 298, 298, 298, 298, 333, 333], 11368, after22.P1010b()[0])):
    c = pairs(C, K, n); print('   %s: Z_%d, 3-splits %s and %s: %d pairs (the lemma, with what is added after the reports: at most %d)' % (name, n, tlib22.split3(C, n)[:2], tlib22.split3(K, n)[:2], c, cap), flush=True); assert c == want <= cap
print('--- the second referee: two multisets on Z_945 for the rows (17,5) and (15,7)')
for name, C, K, want in (('(17,5)', [1, 190, 136, 1, 271, 406, 631, 541, 379, 316, 568, 676, 757, 1, 811, 1, 1], [378, 567, 756, 630, 504], (42042, 3432, 6006, 44616, 750048)),
                         ('(15,7)', [136, 1, 271, 406, 190, 379, 631, 568, 541, 757, 676, 1, 316, 1, 811], [189, 891, 837, 405, 540, 738, 180], (37344, 3024, 6756, 41076, 746508))):
    r = pieces(C + K, 945); print('   %s: 3-split %s at level %s, classes %s and %s: |III \\ F_0| = %d, of them in N\'(B) %d; N\'(B) = %d; bad outside F_0 = %d; bad in all %d' % (name, r['split'], r['level'], tlib22.split3(C, 945)[:2], tlib22.split3(K, 945)[:2], r['IIIout'], r['IIIinNP'], r['NP'], r['out'], r['bad']), flush=True)
    assert (r['IIIout'], r['IIIinNP'], r['NP'], r['out'], r['bad']) == want
print('--- the first referee: the row (16,4,2)')
P2 = lambda L: [x for x in L for _ in (0, 1)]
r = pieces(P2([65097, 79519, 81479, 111996, 130549, 139806, 191430, 217512, 239463, 240543, 264465]), 280665)
print('   eleven pairs on Z_280665: %s: %d bad signings = 705432 + %d; equal sums %d, the rest of II %d, III outside F_0 %d, N\' %d' % (r['split'], r['bad'], r['out'], r['E'], r['Sp'], r['IIIout'], r['NP']), flush=True)
assert (r['split'], r['bad'], r['E'], r['Sp'], r['IIIout'], r['NP']) == ((16, 4, 2), 833798, 91520, 2176, 26496, 8174) and r['E'] + r['Sp'] + r['IIIout'] + r['NP'] == r['out']
B = [4941, 4941, 4968, 4968, 6399, 6399, 8964, 8964, 10207, 10207, 10207, 10207, 10962, 10962, 14582, 14582, 16740, 16740, 18900, 18900, 24516, 24516]; r = pieces(B, 25515)
print('   Z_25515 (27 times T16\'s best sixteen, four equal elements, two equal elements): %s: %d bad signings; equal sums %d, the rest of II %d (2720 when the class of two is two congruent elements; column 3264), III outside F_0 %d (column 28176), N\' %d' % (r['split'], r['bad'], r['E'], r['Sp'], r['IIIout'], r['NP']), flush=True)
assert (r['split'], r['bad'], r['E'], r['Sp'], r['IIIout'], r['NP']) == ((16, 4, 2), 832200, 91520, 2720, 28176, 7616)
print('--- the first referee: the rows (22), (21,1), (19,2,1) are exact')
REC = P2([19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]); R385 = [x % 385 for x in REC]
r = pieces(R385, 385); print('   the record modulo 385, on Z_385: 3-split %s, bad outside F_0 %d, N\' %d' % (r['split'], r['out'], r['NP']), flush=True); assert (r['split'], r['out'], r['NP']) == ((22,), 8206, 8206)
for res in ([0] * 21 + [1], [0] * 19 + [1, 1, 2]):
    Bl = [tlib22.crt([(3, c3), (385, x)]) for c3, x in zip(res, R385)]; r = pieces(Bl, 1155)
    print('   lifted to Z_1155 with the classes %s modulo 3: 3-split %s, bad outside F_0 %d, N\' %d' % (sorted(set(res)), r['split'], r['out'], r['NP']), flush=True); assert r['split'] in ((21, 1), (19, 2, 1)) and (r['out'], r['NP']) == (8206, 8206)
print('--- the first referee: the column III of (R2) is attained when the small classes have two or four elements')
A20 = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
A18 = [191, 191, 408, 408, 574, 574, 614, 614, 1411, 1411, 1438, 1438, 2022, 2022, 2115, 2115, 2252, 2252]
X16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]; X14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
ROWS = {r[0]: r for r in T.rows22()}
for A0, m, rest in ((A20, 2835, [1, 1]), (A18, 2835, [1] * 4), (A18, 2835, [1, 1, 2, 2]), (X16, 945, [1] * 4 + [2] * 2), (X14, 945, [1] * 4 + [2] * 4)):
    r = pieces([9 * x for x in A0] + rest, 9 * m); col = ROWS[r['split']][3]
    print('   nine times a best multiset of %d elements with %s, on Z_%d: 3-split %s, III outside F_0 %d (column %d), %d bad signings' % (len(A0), rest, 9 * m, r['split'], r['IIIout'], col, r['bad']), flush=True); assert r['IIIout'] == col
print('no assertion failed')
