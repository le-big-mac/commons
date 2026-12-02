"""T24, AFTER THE REPORTS: recounts of what the two referees drew (their own counts, recounted here from the definition
with fast24) and the counts that their changes ask for.  ASSERTED: every number named in the print lines."""
import numpy as np
from math import comb
import fast24, tlib24, r1842
crt = tlib24.crt
def ii_parts(B, n):
    """(|II|, with equal sums of the two odd classes, with unequal sums, pieces) for a multiset with one even and two odd classes"""
    p = fast24.pieces(B, n, want_sets=True); s = p['sets']; sizes = [len(q) for q in p['parts']]; ix = [i for i in range(3) if sizes[i] % 2 == 0][0]; iy, iz = [i for i in range(3) if i != ix]
    eq = s['cs'][iy] == s['cs'][iz]
    return p['II'], 2 * int((s['II'] & eq).sum()), 2 * int((s['II'] & ~eq).sum()), p
# (1) the second referee's change 3: the planner's family (six congruent elements, two classes (5,1,1,1,1) modulo 5) on Z_15, and with (3,1^6) modulo 7 on Z_105
X = [crt([(3, 0), (5, 0)])] * 6
Y = [crt([(3, 1), (5, 0)])] * 5 + [crt([(3, 1), (5, k)]) for k in (1, 2, 3, 4)]
Z = [crt([(3, 2), (5, 0)])] * 5 + [crt([(3, 2), (5, k)]) for k in (1, 2, 3, 4)]
II, e, ne, p = ii_parts(X + Y + Z, 15)
print('(1) the planner\'s family on Z_15, %s: first split %s; |II| = %d = %d with equal sums of the two classes of nine + %d with unequal sums (of 34816); N\' %d' % (sorted(X + Y + Z), p['split'], II, e, ne, p['Np']))
assert p['split'] == (9, 9, 6) and (II, e, ne) == (15184, 8064, 7120)
X7 = [crt([(3, 0), (5, 0), (7, 0)])] * 6
Y7 = [crt([(3, 1), (5, 0), (7, 0)])] * 3 + [crt([(3, 1), (5, 0), (7, k)]) for k in (1, 2)] + [crt([(3, 1), (5, k), (7, k + 2)]) for k in (1, 2, 3, 4)]
Z7 = [crt([(3, 2), (5, 0), (7, 0)])] * 3 + [crt([(3, 2), (5, 0), (7, k)]) for k in (1, 2)] + [crt([(3, 2), (5, k), (7, k + 2)]) for k in (1, 2, 3, 4)]
II, e, ne, p = ii_parts(X7 + Y7 + Z7, 105)
print('    the same with the classes of nine (3,1,1,1,1,1,1) modulo 7 (the second referee\'s), on Z_105, %s: |II| = %d = %d + %d with unequal sums (of 34816)' % (sorted(X7 + Y7 + Z7), II, e, ne))
assert (II, e, ne) == (16396, 8736, 7660)
# (2) the second referee: Remark R1842' (i) met as an equality: X (4,4,4,4,2) modulo 5, Y and Z in its class of two, on Z_15
r5 = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [4] * 4 + [4] * 2; r3 = [0] * 18 + [1] * 4 + [2] * 2
B = [crt([(3, r3[i]), (5, r5[i])]) for i in range(24)]; p = r1842.check(B, 15)
print('(2) the row (18,4,2), X (4,4,4,4,2) modulo 5 with Y and Z in its class of two, on Z_15: ' + r1842.show(B, 15, p))
assert p['IIrest'] == 10248 == 4 * p['a'] + 6 * p['b'] and (p['a'], p['b']) == (1026, 1024) and p['b'] <= 2 * p['nX'] and 10248 <= 10888
# (3) the second referee: b = 1088 = 2*544 in the multiset of Remark X24 (ii)
A0 = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
B = [9 * a for a in A0] + [1] * 4 + [2] * 2; p = r1842.check(B, 25515)
print('(3) the multiset of Remark X24 (ii) on Z_25515: ' + r1842.show(B, 25515, p))
assert p['b'] == 1088 == 2 * p['nX'] and p['nX'] == 544 and p['IIrest'] == 6528 and p['F0'] + p['E'] + p['IIrest'] + p['IIIF'] + p['Np'] - p['bad'] == 13056
# (4) the second referee: the exact form of Lemma L996 (b) is met on the family of Z_105
H = [3, 9, 21, 27, 57, 75] + [32] * 9 + [67] * 9; pxy = fast24.pieces(H[:15], 105, want_sets=True); sY = fast24.class_sums([list(range(6, 15))], 15)[0]; Nxy = pxy['sets']['Np']
fine = 2 * sum(int((Nxy & (np.abs(sY) == t)).sum()) * comb(9, (9 + t) // 2) for t in (1, 3, 5, 7, 9))
print('(4) the family of Remark L996\' on Z_105: |N(X u Y)| = %d; the exact form of (b) gives %d; |II| = 141120' % (pxy['Np'], fine)); assert fine == 141120
# (5) the first referee's F1: the column III of (22,2): nine times the record of twenty-two with the elements 1, 1, on Z_841995
REC22 = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
B = sorted(9 * x for x in REC22 for _ in (0, 1)) + [1, 1]; p = fast24.pieces(B, 841995)
print('(5) nine times the record of twenty-two with 1, 1 on Z_841995: first split %s; III outside F_0 %d (the column of (R2): 2 O(22) = 262996); N\' %d; all bad %d' % (p['split'], p['IIIF'], p['Np'], p['bad']))
assert p['split'] == (22, 2) and p['IIIF'] == 262996 and p['IIoutN'] == 0
# (6) the second referee: in Lemma L213 (i) the bad signings outside N with a sum other than +-3 reach |N'(D)| = 2050 (a multiset of my own building for its number)
C = [crt([(3, 0), (5, k)]) for k in (0, 1, 2, 3) for _ in range(4)] + [crt([(3, 0), (5, 4)])] * 3; u = [crt([(3, 1), (5, 4)]), crt([(3, 2), (5, 4)])]
B = C + u; p = fast24.pieces(B, 15, want_sets=True); tot = fast24.class_sums([range(21)], 21)[0]; s = p['sets']
other = s['bad'] & (np.abs(tot) != 3); pD = fast24.pieces(C + u[:1], 15)
print('(6) twenty-one elements on Z_15, the class of nineteen (4,4,4,4,3) modulo 5 and the two single elements in its class of three: 3-split %s; bad %d; N %d; bad with a sum other than +-3: %d, of them outside N: %d; |N\'(D)| = %d (of 2178)' % (p['split'], p['bad'], p['Np'], 2 * int(other.sum()), 2 * int((other & ~s['Np']).sum()), pD['Np']))
assert p['split'] == (19, 1, 1) and 2 * int((other & ~s['Np']).sum()) == pD['Np'] == 2050
