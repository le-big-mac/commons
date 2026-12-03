# Referee's run 3: where the induction starts; which sizes above 200 the rows of 201..206 take;
# single numbers of the text's part 0; the factor of the plan's I9; PP and its condition.
import sys, time, itertools
from fractions import Fraction as Fr
from rf_lib import *
from rf_second_splits import splits

t0 = time.time()

# ---- the numbers of T200's final text, typed from its statement (I-circ), against the file as read
assert [TB[r] for r in (18, 20, 22, 24)] == [59092, 224768, 861204, 3297596]
assert (TB[25], TOS[25], TNU[25]) == (3976288, 3039348, 1241204)
assert (TB[26], TNP[26]) == (12826690, 242720)
assert TB[200] == 108671730150846408404540814687934821924589636163552174458740
assert (TB[199], TOS[199], TNU[199]) == (31917129110677627414530722582435937813352848216700705630230,
                                         22585691105841311326952087441248770236932228343645905745718,
                                         8793627330515153883754297941478736660241580334037864883750)
assert (TOS[15], TOS[17]) == (3538, 13072) and TOS[15] <= TB[15] and TOS[17] <= TB[17]
assert [TNP[r] for r in range(2, 25, 2)] == [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]
assert [TNU[r] for r in range(1, 24, 2)] == [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]
assert [TOS[r] for r in range(3, 14, 2)] == [0, 2, 8, 30, 124, 626]
print('the numbers printed in T200 (I-circ) (a), (b) and in its (4), as far as typed here, are those read: asserted')


class Rec(Nums):
    """records which numbers of sizes above 200 are asked for."""
    def __init__(self):
        super().__init__(); self.asked = set()
    def NP(self, r):
        if r > 200: self.asked.add(('NP', r))
        return super().NP(r)
    def NU(self, r):
        if r > 200 and r % 2 == 1: self.asked.add(('NU', r))
        return super().NU(r)
    def O(self, r):
        if r > 200: self.asked.add(('O', r))
        return super().O(r)
    def b(self, r):
        if r > 200 and r % 2 == 1: self.asked.add(('b', r))
        return super().b(r)
    def os(self, r):
        if r > 200: self.asked.add(('os', r))
        return super().os(r)


for m in range(201, 209):
    N = Rec(); Mm = M(m)
    big = None; bigo = None; n = 0
    for cl in splits(m):
        n += 1
        if m % 2 == 0:
            v = row_even(N, cl)
            assert 4 * v <= Mm, (m, cl)
            if big is None or v > big[0]: big = (v, cl)
        else:
            v, w = row_odd(N, cl)
            assert 4 * v <= 3 * Mm and 20 * w <= 11 * Mm and w <= v, (m, cl)
            if big is None or v > big[0]: big = (v, cl)
            if bigo is None or w > bigo[0]: bigo = (w, cl)
    assert all(r <= m for _, r in N.asked)
    own = {('NP', m)} if m % 2 == 0 else {('NU', m)}
    assert all(r < m for k, r in N.asked - own)
    s = 'm = %d: %d first splits, every row within its constant (asserted); largest number %s at %s' % (m, n, dec(Fr(big[0], Mm)), big[1])
    if bigo: s += '; largest (O6) %s at %s' % (dec(Fr(bigo[0], Mm)), bigo[1])
    print(s + '; numbers of sizes above 200 taken: ' + str(sorted(N.asked)))

N = Nums()
# ---- Remark O7 at the row (m-2, 2): the number without the remark
for m in (201, 203, 205, 601):
    v, w = row_odd(N, (m - 2, 2))
    print('row (%d, 2) of %d: number (= its (O6) number without Remark O7) %s; with Remark O7 %s; 11/20 = 0.55' % (m - 2, m, dec(Fr(v, M(m))), dec(Fr(w, M(m)))))

# ---- single numbers of the text's part 0, item 3, and of 3.4
v, w = row_odd(N, (391, 202, 8)); print('(391,202,8) of 601:', dec(Fr(v, M(601))), dec(Fr(w, M(601))))
best = None; cnt = 0
for cl in splits(601):
    if len(cl) == 3 and 1 not in cl and sum(cl[1:]) > 200 and sum(r % 2 for r in cl) == 1:
        cnt += 1
        v, w = row_odd(N, cl)
        if best is None or v > best[0]: best = (v, cl)
print('rows of 601 with one odd and two even classes, not heavy: %d; the largest %s at %s' % (cnt, dec(Fr(best[0], M(601))), best[1]))
v, w = row_odd(N, (9799, 190, 12)); print('(9799,190,12) of 10001:', dec(Fr(v, M(10001))))
v, w = row_odd(N, (99799, 190, 12)); print('(99799,190,12) of 100001:', dec(Fr(v, M(100001))))
for m in (3800, 10000):
    v = row_even(N, (m - 22, 11, 11))
    print('(m-22,11,11) of %d: row %s, F6a %s' % (m, dec(Fr(v, M(m))), dec(F_even('F6a', (11, 11), m))))
print(round(time.time() - t0, 1), 's')

# ---- the plan's I9: the factor (PP(y,z) + O(x)O(y)O(z)/Z(x)) / (M(y)M(z)) with O(x) = Z(x)/4
def factor(y, z):
    return Fr(4 * N.PP(y, z) + N.b(y) * N.b(z), 4 * M(y) * M(z))
over = [(z, dec(factor(201, z))) for z in range(3, 200, 2) if factor(201, z) > Fr(69, 100)]
print('I9: z odd from 3 to 199 with the factor above 0.69 beside y = 201:', over)
tb = [(y, z) for z in range(3, 200, 2) for y in range(z, 200, 2) if y + z >= 202 and factor(y, z) > Fr(69, 100)]
print('I9: pairs of table sizes y >= z, y + z >= 202, with the factor above 0.69:', tb)
mx = max(((factor(y, z), y, z) for z in range(3, 200, 2) for y in (201, 301, 601, 1001)), key=lambda t: t[0])
print('I9: the largest factor for y in 201, 301, 601, 1001 and z odd from 3 to 199:', dec(mx[0]), (mx[1], mx[2]),
      '; the wide constant (W^2 + 2WV - V^2)/2 + U W^2 =', float((WB * WB + 2 * WB * VB - VB * VB) / 2 + UB * WB * WB))

# ---- PP: f = Oa*Oc - (Oa-sa)(Oc-sc)/2 does not fall when the four grow, given s <= O at the larger point
def f(Oa, sa, Oc, sc): return Fr(2 * Oa * Oc - (Oa - sa) * (Oc - sc), 2)
K = 5; bad = 0; tot = 0; bad_nocond = 0
pts = [(Oa, sa, Oc, sc) for Oa in range(K) for sa in range(Oa + 1) for Oc in range(K) for sc in range(Oc + 1)]
for p in pts:
    for q in pts:
        if all(a <= b for a, b in zip(p, q)):
            tot += 1
            if f(*p) > f(*q): bad += 1
allp = [(Oa, sa, Oc, sc) for Oa in range(K) for sa in range(K) for Oc in range(K) for sc in range(K)]
for p in pts:
    for q in allp:
        if all(a <= b for a, b in zip(p, q)) and f(*p) > f(*q): bad_nocond += 1
print('PP: %d ordered pairs of quadruples with s <= O at both: f falls in %d; with s <= O only at the smaller one: f falls in %d cases' % (tot, bad, bad_nocond))
print('done', round(time.time() - t0, 1), 's')
