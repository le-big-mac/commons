"""Role O21.  Crude tables by structure for twenty-one elements at divisors prime to 3, the two cases of the first
split (19,1,1) outside the setting M, and the rows of the first splits other than (19,1,1).  Numbers of signings.
The functions partitions, allparts, pure5, level, top, nonzero are T19's (imported from the copy tab19.py; they do
not depend on the number of elements); written here: the numbers for twenty-one, the rule for a full group of 7
without a single element for ALL shapes of at most twenty-one elements (nosingle7_21), the second live level of 7
(UPPER7), and row() with the numbers up to twenty."""
from math import comb
from tab19 import partitions, allparts, pure5, level, top, nonzero
M = 21
# omega at powers of 5: the largest |P5| of u elements.  (8.2) to (8.8); A7, A9, A11 (6, 20, 70); Lemma N (252 + 2);
# N12 (924 + 8); T18's A13 (252); N14 (3432 + 34); A15 = T15's (B5) (924); N16 (12870 + 136)
OM5 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 252, 14: 3466, 15: 924, 16: 13006}
N5 = {r: OM5[r + 1] // 2 for r in range(2, 16)}
# omega at any divisor prime to 3: the largest |N| of u elements.  (8.2) to (8.9), Lemma N, (8.11), N12
OMANY = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932}
NANY = {r: OMANY[r + 1] // 2 for r in range(2, 12)}
def nosingle7_21(s):
    """a full group at a level of 7 without a single element, cofactor a power of 5; all shapes with at most
    twenty-one elements.  c = the number of subclasses of two.  c >= 1: T19's rule (the subclasses of two have one sum
    0, 2 or -2; a subclass T of r >= 3 elements has, given the signs of one subclass of two, at most
    floor(omega(r+2)/2) patterns; sum +-2: 2 * prod; sum 0: 2^c * prod, and none if some subclass has three elements).
    c = 0: the shape is (3^7) (seven sizes of at least 3 with at most 21 elements); two subclasses of three give a
    signing of six elements in P5, which has sum 0, so the seven sums are equal: 2 * 3^7 + 2."""
    assert len(s) == 7 and min(s) >= 2 and sum(s) <= 21
    c = sum(1 for r in s if r == 2)
    if c == 0:
        assert s == (3,) * 7
        return sum(comb(3, (3 + t) // 2) ** 7 for t in (-3, -1, 1, 3))
    w = 1
    for r in s:
        if r >= 3: w *= OM5[r + 2] // 2
    if 3 in s: return 2 * w
    return 2 * w + 2 ** c * w
# a second live level of 7 with signings (Lemma L21): the structure of the first live level and the bound added
UPPER7 = {((9, 2, 2, 2, 2, 2, 2), 0): 384, ((7, 4, 2, 2, 2, 2, 2), 0): 384, ((7, 2, 2, 2, 2, 2, 2), 2): 256, ((2, 2, 2, 2, 2, 2, 2), 7): 256}
T5_21 = pure5(21, False)
T7_21_first = level(7, 21, N5, OM5, nosingle7_21)
T7_21 = dict(T7_21_first)
for k, v in UPPER7.items(): T7_21[k] += v
T11_21 = level(11, 21, NANY, OMANY, None); T13_21 = level(13, 21, NANY, OMANY, None)
T17_21 = level(17, 21, NANY, OMANY, None); T19_21 = level(19, 21, NANY, OMANY, None)
HEAVY5 = (((17, 1, 1, 1, 1),), 0); HEAVY7 = ((15, 1, 1, 1, 1, 1, 1), 0)
MAX5 = max(T5_21.values()); SEC5 = max(v for k, v in T5_21.items() if k != HEAVY5)
MAX7 = max(T7_21.values()); SEC7 = max(v for k, v in T7_21.items() if k != HEAVY7)
MAX11, MAX13, MAX17, MAX19 = (max(t.values()) for t in (T11_21, T13_21, T17_21, T19_21))
N21 = MAX5 + MAX7 + MAX11 + MAX13 + MAX17 + MAX19
X21 = 2 * comb(19, 10)
NP20 = 2178                      # T20's Lemma N20: |N'| of twenty elements
D20_E5 = 932 + 92 + 26 + 2       # T20's Lemma C20 (7), (11), (13), (17), when N_5(D) is empty
CASE_NOT5 = X21 + SEC5 + MAX7 + MAX11 + MAX13 + MAX17 + MAX19 + NP20
CASE_5NOT7 = X21 + MAX5 + SEC7 + MAX11 + MAX13 + MAX17 + MAX19 + D20_E5
S133 = ((13, 3, 1, 1, 1, 1, 1), 0)
THIRD7 = max(v for k, v in T7_21.items() if k not in (HEAVY7, S133))
PURE7_133 = 2 * 3 * comb(13, 7)      # seven equal sums at ((13,3,1^5); 0): exactly N_7(B) when B is heavy at 5 (Lemma C21)
D20_133 = 2 * 126 * 3 + 92 + 26 + 2  # |N'(D)| under ((13,3,1^5); 0), B heavy at 5 (Lemma C21): Tool 2' at ((12,3,1^5); 0), and Lemma C20
CASE_5NOT7_OTHER = X21 + MAX5 + THIRD7 + MAX11 + MAX13 + MAX17 + MAX19 + D20_E5
CASE_5_133 = X21 + MAX5 + PURE7_133 + MAX11 + MAX13 + MAX17 + MAX19 + D20_133
# ---------- the rows by 3-split
BAD = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394, 18: 57604, 19: 65526}
NUP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544, 20: 2178}        # N' of an even number of elements
NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448, 19: 16668}
for r, v in NUP.items(): NU[r] = comb(r, r // 2) + v
def row(split):
    """(N, II outside N, III) for a 3-split other than (19,1,1); bounds (T19's row with the numbers up to twenty)"""
    s = [c for c in split if c > 0]
    if len(s) == 1: return (N21, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (N21, 0, 0)
        return (N21, 0, BAD[a] * BAD[b])
    a, b, c = s
    if c == 1: return (N21, 2 * (NU[a + 1] // 2) * (NU[b + 1] // 2), 0)
    III = BAD[a] * BAD[b] * BAD[c]
    if a % 2 and b % 2 and c % 2:
        Msum = 0
        for t in range(-c, c + 1, 2): Msum += comb(a, (a + t) // 2) * comb(b, (b + t) // 2) * comb(c, (c + t) // 2)
        II = Msum + NUP[a + b] * 2 ** c + NUP[a + c] * 2 ** b + NUP[b + c] * 2 ** a
    else:
        odd = [x for x in s if x % 2][0]; ev = [x for x in s if x % 2 == 0]
        II = min(NU[ev[0] + odd] * 2 ** ev[1], NU[ev[1] + odd] * 2 ** ev[0])
    return (N21, II, III)
SPLITS = [(M,)] + [(a, M - a) for a in range(M - 1, M // 2, -1)] + [(a, b, M - a - b) for a in range(M - 2, 0, -1) for b in range(a, 0, -1) if 0 < M - a - b <= b]
MAIN = (19, 1, 1); TARGET = 248462
if __name__ == '__main__':
    print('twenty-one, pure powers of 5:', top(T5_21, 8))
    print('twenty-one, level of 7 (first live level; with the second level added in four structures):', top(T7_21, 12))
    print('twenty-one, level of 7, the full groups without a single element (first live level alone):', nonzero({k: v for k, v in T7_21_first.items() if 1 not in k[0]}))
    print('twenty-one, the four structures with a second level of 7: first level, added, sum:', [(k, T7_21_first[k], v, T7_21[k]) for k, v in UPPER7.items()])
    print('twenty-one, level of 11:', top(T11_21, 8)); print('twenty-one, level of 13:', top(T13_21, 6))
    print('twenty-one, level of 17:', nonzero(T17_21)); print('twenty-one, level of 19:', nonzero(T19_21))
    print('largest and second: at 5:', MAX5, SEC5, ' at 7:', MAX7, SEC7, '; structures with the largest at 5:', [k for k, v in T5_21.items() if v == MAX5], 'at 7:', [k for k, v in T7_21.items() if v == MAX7])
    print('N21 = %d + %d + %d + %d + %d + %d = %d' % (MAX5, MAX7, MAX11, MAX13, MAX17, MAX19, N21))
    rest = MAX11 + MAX13 + MAX17 + MAX19
    print('X = 2*C(19,10) =', X21, ' rest (11, 13, 17, 19) =', rest)
    print('3-split (19,1,1), not heavy at 5: %d + %d + %d + %d + %d = %d' % (X21, SEC5, MAX7, rest, NP20, CASE_NOT5))
    print('3-split (19,1,1), heavy at 5, not at 7: %d + %d + %d + %d + %d = %d' % (X21, MAX5, SEC7, rest, D20_E5, CASE_5NOT7))
    assert CASE_NOT5 < TARGET and CASE_5NOT7 < TARGET
    print('the three largest at 7:', MAX7, SEC7, THIRD7, '; structures with the third:', [k for k, v in T7_21.items() if v == THIRD7])
    print('3-split (19,1,1), heavy at 5, not at 7, the first live level of 7 not ((13,3,1^5); 0): %d + %d + %d + %d + %d = %d' % (X21, MAX5, THIRD7, rest, D20_E5, CASE_5NOT7_OTHER))
    print('3-split (19,1,1), heavy at 5, the first live level of 7 is ((13,3,1^5); 0): %d + %d + %d + %d + (%d + 92 + 26 + 2 = %d) = %d' % (X21, MAX5, PURE7_133, rest, 2 * 126 * 3, D20_133, CASE_5_133))
    assert CASE_5NOT7_OTHER == 244960 and CASE_5_133 == 245760 and CASE_5_133 <= CASE_5NOT7
    print('| 3-split | N | II outside N | III | total |'); print('|---|---|---|---|---|')
    big = (0, None); nrows = 0
    for s in SPLITS:
        if s == MAIN: print('| (19,1,1) | the two cases above, and the setting M | | | |'); continue
        N, II, III = row(s); print('|', str(s).replace(' ', '').replace(',)', ')'), '|', N, '|', II, '|', III, '|', N + II + III, '|')
        big = max(big, (N + II + III, s)); nrows += 1; assert N + II + III < TARGET
    print('number of 3-splits:', len(SPLITS), ' rows other than (19,1,1):', nrows, ' largest row other than (19,1,1):', big)
    top_out = max(big[0], CASE_NOT5, CASE_5NOT7_OTHER, CASE_5_133)
    print('the largest of all numbers outside the setting M: crude (Lemma B21 alone in the last case):', max(big[0], CASE_NOT5, CASE_5NOT7), ' with Lemma C21:', top_out, ' below', TARGET, 'by', TARGET - top_out)
