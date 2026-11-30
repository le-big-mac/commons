"""R14a: the arithmetic of Theorem R and Lemma H (no counting).  ASSERTS every number that the proofs quote and prints them."""
from math import comb
from itertools import combinations
# T14's Theorem A14, the columns "II \ F_0" and "III \ F_0" as they stand in its table (for two classes the second column is not added)
T14 = {(14,): (0, 0), (13, 1): (0, 0), (12, 2): (16, 308), (12, 1, 1): (330, 0), (11, 3): (0, 468), (11, 2, 1): (0, 0), (10, 4): (12, 240),
       (10, 3, 1): (276, 0), (10, 2, 2): (436, 160), (9, 5): (52, 570), (9, 4, 1): (254, 0), (9, 3, 2): (176, 252), (8, 6): (0, 316),
       (8, 5, 1): (260, 0), (8, 4, 2): (460, 96), (8, 3, 3): (276, 172), (7, 7): (64, 462), (7, 6, 1): (280, 0), (7, 5, 2): (104, 256),
       (7, 4, 3): (312, 216), (6, 6, 2): (450, 120), (6, 5, 3): (260, 232), (6, 4, 4): (494, 72), (5, 5, 4): (338, 192)}
assert len(T14) == 24 and all(sum(s) == 14 for s in T14)
X = {s: (iii if len(s) <= 2 else ii + iii) for s, (ii, iii) in T14.items()}
big = sorted(X.items(), key=lambda kv: -kv[1])[:5]
print('Lemma W: the numbers X for the 3-splits of C, largest first:', big)
assert X[(10, 2, 2)] == 596 and max(v for s, v in X.items() if s != (10, 2, 2)) == 570
TT = 2 * comb(14, 8); assert TT == 6006
row_other = TT + 136 + 4 * 570 + 544; print('C not of 3-split (10,2,2): 6006 + 136 + 4*570 + 544 =', row_other); assert row_other == 8966
base = TT + 4 * (2 * comb(10, 6) + 4 * 38); print('C of 3-split (10,2,2): 6006 + 4*(420 + 152) =', base, '; so |S| + 4 exc + |N\'| may be', 8984 - base); assert base == 8294 and 8984 - base == 690
EXC = 2 * 8 + 4 * 2; assert EXC == 24
HEAVY = {(4, 4, 4, 4, 2): 544, (6, 4, 4, 2, 2): 512, (6, 6, 2, 2, 2): 482, (8, 4, 2, 2, 2): 480, (10, 2, 2, 2, 2): 484}
def K(s, a):
    m = s[a] - 4; pr = 1
    for t in range(5):
        if t != a: pr *= comb(s[t], (s[t] + 2) // 2)
    return 2 * (comb(m, (m + 4) // 2) + comb(m, m // 2)) * pr
def n5(s):
    pr = 1
    for x in s: pr *= comb(x, (x + 2) // 2)
    return 2 * pr
worst = {}
for s, nb in HEAVY.items():
    lines = []; w = 0
    # (a1) both inside classes of at least four
    for a in range(5):
        if s[a] < 4: continue
        if a > 0 and s[a] == s[a - 1]: continue
        sa = list(s); sa[a] -= 2; nA = n5(sa) + 8; k = K(s, a); bS = min(nA, k + 16, 136)
        Cs = list(s); Cs[a] -= 4; misses = Cs[a] == 0; atmost = max(Cs) <= 9 and sum(1 for x in Cs if x >= 5) <= 1
        exc = 0 if (misses and atmost) else 24
        lines.append(('both in one class of %d' % s[a], 'K = %d' % k, '|S| <= %d' % bS, 'exc <= %d' % exc, bS + 4 * exc)); w = max(w, bS + 4 * exc)
    if sum(1 for x in s if x >= 4) >= 2: lines.append(('inside two different classes', '|S| <= 16', 'exc <= 24', 16 + 96)); w = max(w, 112)
    # (a2') split over two classes: Lemma V (10) unless (5,5,2,2,2) (28)
    for x, y in combinations(range(5), 2):
        A = list(s); A[x] -= 1; A[y] -= 1; v = sorted(A, reverse=True)
        okV = any(A[i] + A[j] in (3, 5) for i, j in combinations(range(5), 2))
        assert okV or v == [5, 5, 2, 2, 2], (s, A)
    lines.append(('P or P\' meets two classes', '|S| <= 28', 'exc <= 24', 28 + 96)); w = max(w, 124)
    # (a2'') a class of two
    Cs = sorted(s, reverse=True); two_exc = 24
    if all(max(s[t] for t in range(5)) <= 9 and sum(1 for x in s if x >= 5) <= 1 for _ in [0]): two_exc = 0
    lines.append(('P or P\' is a class of two', '|S| <= 102', 'exc <= %d' % two_exc, 102 + 4 * two_exc)); w = max(w, 102 + 4 * two_exc)
    worst[s] = w
    print(s, ': |N\'| <=', nb, '; allowed |S| + 4 exc:', 690 - nb, '; largest by Lemma H:', w, '; sum', w + nb)
    for l in lines: print('     ', l)
    assert w + nb <= 690
assert worst == {(4, 4, 4, 4, 2): 136, (6, 4, 4, 2, 2): 176, (6, 6, 2, 2, 2): 198, (8, 4, 2, 2, 2): 168, (10, 2, 2, 2, 2): 198}
assert [K((4, 4, 4, 4, 2), 0), K((6, 4, 4, 2, 2), 0), K((6, 4, 4, 2, 2), 1), K((6, 6, 2, 2, 2), 0), K((8, 4, 2, 2, 2), 0), K((8, 4, 2, 2, 2), 1), K((10, 2, 2, 2, 2), 0)] == [128, 64, 120, 60, 56, 112, 52]
low = 136 + 4 * EXC + 456; mid = 136 + 4 * EXC + 288; print('not heavy: 136 + 96 + 456 =', low, '; 136 + 96 + 288 =', mid); assert low == 688 and mid == 520
tot = base + max(low, mid, max(worst[s] + HEAVY[s] for s in HEAVY)); print('Theorem R: at most', max(tot, row_other), 'bad signings outside F_0; with 48620:', max(tot, row_other) + 48620)
assert max(tot, row_other) == 8982 <= 8984
print('under (4,4,4,4,2):', max(base + worst[(4, 4, 4, 4, 2)] + 544, row_other)); assert max(base + 136 + 544, row_other) == 8974
print('Lemma V\': 10 + 16 + 2 =', 10 + 16 + 2, '; Lemma N16 with N_5 and E_5 empty: 92 + 8 + 2 =', 92 + 8 + 2)
print('all assertions passed')
