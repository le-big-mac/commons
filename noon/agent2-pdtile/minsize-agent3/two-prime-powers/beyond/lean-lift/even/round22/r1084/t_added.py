"""R1084, after the reports: the first referee's counts E1, E2, E3 made again by programs of mine, and Statement R on the
named pairs.  Counts at the level of the two classes by the sparse criterion r1084s.py; the multiset of twenty-two
elements by t_row.analyse (counter exactn.py, with Pi by r1084lib).  ASSERTED: the numbers of the report."""
import numpy as np
import r1084lib as L, r1084s as S, t_row
# criterion: sparse against dense
import random
rng = random.Random(3); k = 0
for n in (81, 135, 405, 945, 1215, 35, 385, 2835):
    for t in range(6):
        B = [rng.randrange(n) for _ in range(rng.choice([6, 8, 10]))]
        td = L.bad_table(B, n); ts = S.table(B, n)
        for d in td: assert (td[d] == ts[d]).all(), (n, B, d); k += 1
print('sparse criterion against the criterion of r1084lib.py: %d (multiset, divisor) cases, no difference' % k)
# E1
for n, Y, want in ((15015, [2640, 2640, 2640, 7371, 5005, 1, 3290, 11726], 24), (45045, [0, 40041, 2640, 22386, 8295, 1716, 5005, 5005], 16)):
    ty = S.table(Y, n); w = int(S.wset(Y, n, ty).sum()); j, cl = L.split(Y, n)
    print('E1: Z_%d, Y = %s: 3-split %s at level %d, |W(Y)| = %d' % (n, Y, tuple(len(c) for c in cl), j, w)); assert w == want
# E2 and the pairs of E3
def pair(tag, n, X, Y, wantP, wantM):
    tx = S.table(X, n); ty = S.table(Y, n); P, Pm = S.both(X, Y, n, tx, ty)
    npr, ost, jX, spX = S.sets_of(X, n, tx); sy = L.sums(8); jY, clY = L.split(Y, n)
    A = int(P[:, sy != 0].sum()); Bt = int(P[:, sy == 0].sum()); B1 = int(P[npr & ~ost][:, sy == 0].sum())
    print('%s: Z_%d, X = %s, Y = %s: |Pi| = %d (type A %d, type B %d, of them with eta in N\'(X) outside O*(X): %d), |Pi^-| = %d; |N\'(X)| = %d, |W(Y)| = %d, j_Y = %d, j_X = %d, 3-splits %s, %s' % (tag, n, X, Y, int(P.sum()), A, Bt, B1, int(Pm.sum()), int(npr.sum()), int(S.wset(Y, n, ty).sum()), jY, jX, spX, tuple(len(c) for c in clY)))
    assert (int(P.sum()), int(Pm.sum())) == (wantP, wantM)
pair('E2', 2297295, [0, 0, 1072071, 1072071, 2144142, 2144142, 663663, 663663, 2246244, 2246244], [1007370, 1007370, 1007370, 302940, 1446445, 459460, 1458380, 1043120], 2992, 2944)
B22 = [0, 0, 4158, 4158, 8316, 8316, 3654, 3654, 5607, 5607, 7291, 7291, 7291, 5104, 4621, 4, 8026, 5839, 2, 2, 2, 2]
pair('E3, the pair of the multiset with 17712', 8505, B22[:10], B22[10:18], 2952, 2952)
pair('my pair with 2956 (t_pairs-b1-41.out)', 2835, [0, 0, 504, 504, 756, 756, 1512, 1512, 1953, 1953], [7, 652, 1057, 1702, 2107, 2107, 2107, 2437], 2956, 2944)
r = t_row.analyse(8505, B22)
print('E3: Z_8505 %s: %d bad signings; E %d, III° %d, S\' %d, N\' %d; 6 |Pi| = %d' % (B22, r['total'], r['E'], r['IIIo'], r['S'], r['Np'], 6 * r['Pi']))
assert r['IIIo'] == 17712 and r['total'] == 823944
print('all assertions of t_added.py hold')
