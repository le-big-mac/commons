# Referee, second look: recounts by mycount.py of the counts taken into the text after the reports,
# and the arithmetic of the clauses taken from the other referee's offers (mytable.py).
import time
from math import comb
import numpy as np
import mycount as mc
import mytable as mt

def nprime_sub(B, n, idx):
    """all signings (both signs) of the sub-multiset B[idx] that are bad at some e > 1 prime to 3, outside sum 0:
    returns (codes over the positions of idx, sums by position groups helper)"""
    A = [B[i] for i in idx]; m = len(A)
    bad = np.zeros(1 << (m - 1), dtype=bool)
    for e in mc.divisors(n):
        if e % 3 == 0: continue
        s = mc.bad_at(A, e)
        if len(s): bad[s] = True
    tot = mc.class_sums(m, [list(range(m))])[0]
    keep = bad & (tot != 0)
    allN = bad
    return A, keep, allN

def ab_1842(B, n, r):
    X, Y, Z = r['classes']
    idx = X + Z
    A, keep, _ = nprime_sub(B, n, idx)
    m = len(A)
    sZ = mc.class_sums(m, [list(range(len(X), m))])[0]
    a = 2 * int((keep & (np.abs(sZ) == 2)).sum()); b = 2 * int((keep & (sZ == 0)).sum())
    AX, keepX, _ = nprime_sub(B, n, X)
    return a, b, 2 * int(keepX.sum())

def ii_split(B, n):
    r = mc.pieces(B, n, want_sets=True)
    cl = r['classes']; sums = r['sums']
    odd = [i for i in range(3) if len(cl[i]) % 2 == 1]
    eq = sums[odd[0]] == sums[odd[1]]
    II = r['sets']['II']
    return r, 2 * int((II & eq).sum()), 2 * int((II & ~eq).sum())

t0 = time.time()
# (1) the planner's family and the other referee's with 7
B = [0, 0, 0, 0, 0, 0, 1, 2, 4, 5, 5, 5, 5, 5, 7, 8, 10, 10, 10, 10, 10, 11, 13, 14]
r, e, ne = ii_split(B, 15)
print('(1) Z_15: split', r['split'], '|II| =', r['II'], '=', e, '+', ne, '; all bad', r['bad'], '; N\'', r['Nprime'])
assert r['split'] == (9, 9, 6) and (r['II'], e, ne) == (15184, 8064, 7120)
B = [0, 0, 0, 0, 0, 0, 31, 32, 34, 35, 35, 35, 50, 65, 67, 68, 70, 70, 70, 85, 100, 101, 103, 104]
r, e, ne = ii_split(B, 105)
print('    Z_105: split', r['split'], '|II| =', r['II'], '=', e, '+', ne, '; all bad', r['bad'], '; classes modulo 7 of the two classes of nine:',
      [sorted([sum(1 for i in c if B[i] % 7 == k) for k in range(7)], reverse=True) for c in r['classes'] if len(c) == 9])
assert r['split'] == (9, 9, 6) and (r['II'], e, ne) == (16396, 8736, 7660)
# (2) Remark R1842' (i) as an equality
B = [0, 0, 0, 0, 3, 3, 3, 3, 4, 4, 4, 4, 6, 6, 6, 6, 9, 9, 12, 12, 12, 12, 14, 14]
r = mc.pieces(B, 15)
a, b, nX = ab_1842(B, 15, r)
ov = r['F0'] + r['E'] + r['Sprime'] + r['IIIout'] + r['Nprime'] - r['bad']
print('(2) Z_15: split', r['split'], '; bad', r['bad'], '; E', r['E'], '; S\'', r['Sprime'], '; a', a, 'b', b, '4a + 6b =', 4 * a + 6 * b, '; |N\'(X)|', nX,
      '; III outside F0', r['IIIout'], '; N\'', r['Nprime'], '; pieces overlap by', ov, '; outside F0', r['out'],
      '; X modulo 5:', sorted([sum(1 for i in r['classes'][0] if B[i] % 5 == k) for k in range(5)], reverse=True),
      '; Y, Z modulo 5:', [sorted(set(B[i] % 5 for i in c)) for c in r['classes'][1:]])
assert r['split'] == (18, 4, 2) and r['Sprime'] == 10248 == 4 * a + 6 * b and (a, b) == (1026, 1024) and r['bad'] == 3087052 and r['IIIout'] == 0 and b <= 2 * nX
# (3) the multiset of Remark X24 (ii) (the author's nine pairs)
A0 = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]
B = [9 * x for x in A0] + [1] * 4 + [2] * 2
r = mc.pieces(B, 25515)
a, b, nX = ab_1842(B, 25515, r)
ov = r['F0'] + r['E'] + r['Sprime'] + r['IIIout'] + r['Nprime'] - r['bad']
print('(3) Z_25515: split', r['split'], '; bad', r['bad'], '; E', r['E'], '; S\'', r['Sprime'], '; a', a, 'b', b, '4a + 6b =', 4 * a + 6 * b, '; |N\'(X)|', nX,
      '; III outside F0', r['IIIout'], '(outside N\' too', r['IIIoutN'], '); N\'', r['Nprime'], '; pieces overlap by', ov)
assert (a, b, nX) == (952, 1088, 544) and r['Sprime'] == 6528 and ov == 13056 and r['IIIout'] == 107808 and r['bad'] == 3184180
bad18, s18 = mc.count_all(A0, 2835)
print('    the nine pairs on Z_2835: bad', 2 * int(bad18.sum()))
# (4) the exact form of (b) on the family of Z_105
H = [3, 9, 21, 27, 57, 75] + [32] * 9 + [67] * 9
A, keep, allN = nprime_sub(H, 105, list(range(15)))
sY = mc.class_sums(15, [list(range(6, 15))])[0]
fine = 2 * sum(int((allN & (np.abs(sY) == t)).sum()) * comb(9, (9 + t) // 2) for t in (1, 3, 5, 7, 9))
print('(4) Z_105 family: |N(X u Y)| =', 2 * int(allN.sum()), '; the exact form of (b):', fine)
assert fine == 141120
# arithmetic
rows = mt.table(mt.base())
five = [(13, 7, 4), (11, 9, 4), (11, 7, 6), (10, 7, 7), (9, 8, 7)]
vals = [rows[s]['E'] + rows[s]['R6pp'] + rows[s]['III'] + rows[s]['N'] for s in five]
print('(5) the five other rows with (R6\'\'):', [(mt.nm(s), mt.fmt(v), 'II by (R6\'\') ' + mt.fmt(rows[s]['R6pp']) + ' for ' + mt.fmt(rows[s]['II'])) for s, v in zip(five, vals)])
assert [int(v) for v in vals] == [395096, 371812, 386108, 399952, 380660]
print('(6) (18,4,2) under (ii) alone:', 350064 + 10888 + 107808 + 30928, 'room', 501954 - (350064 + 10888 + 107808 + 30928),
      '; with 12*8558:', 12 * 8558, 350064 + 13068 + 12 * 8558 + 30928, 'room', 501954 - (350064 + 13068 + 12 * 8558 + 30928),
      '; 10888 - 10248 =', 10888 - 10248, '; 4*952 + 6*1088 =', 4 * 952 + 6 * 1088)
print('all asserted; %.0f s' % (time.time() - t0))
