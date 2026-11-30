"""R866, at the last replacements: (1) the multiset on Z_14175 named in the second-look reports, counted by my programs (pieces.py,
fast20.py, caseiv.FF): its pieces, T_X, T_Y, T_Z, the two unions; (2) the pair of Remark L3 that both referees name: [0,0,0,0,1,1,2,2]
with eight equal elements on Z_9: the pairs of bad signings bad at one common divisor, not both of sum 0, and the levels;
(3) the statements of the table text's final form that Theorem R866+ (v), Remark S1 and the Corollary take: asserted to stand there."""
import numpy as np
from collections import Counter
import lib20, fast20, pieces, caseiv
B = [1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877]; n = 14175
r = pieces.pieces(B, n, want_sets=True); S = r['sets']; sX, sY, sZ = S['sums']; Sp = S['Sp']
t = [2 * int((Sp & c).sum()) for c in ((sX != sY) & (sX != sZ), (sY != sX) & (sY != sZ), (sZ != sX) & (sZ != sY))]
print('Z_%d: classes mod 3 %s, split level %d; mod 5 %s, mod 25 %s, mod 7 %s' % (n, r['classes'], r['j0'], lib20.classes(B, 5), lib20.classes(B, 25), lib20.classes(B, 7)))
print('   E %d, S\' %d (T_X %d, T_Y %d, T_Z %d), III %d, N\' %d; outside F_0 %d (sum of the four %d); in all %d; lib20.count %d' % (r['E'], r['Sp'], t[0], t[1], t[2], r['III'], r['Np'], r['outside'], r['E'] + r['Sp'] + r['III'] + r['Np'], r['total'], lib20.count(B, n)))
assert (r['classes'], r['j0'], r['E'], r['Sp'], r['III'], r['Np'], r['outside'], r['total']) == ((8, 6, 6), 1, 27232, 452, 4544, 1840, 34068, 218824)
assert t == [452, 0, 0] and r['E'] + r['Sp'] + r['III'] + r['Np'] == r['outside'] and lib20.count(B, n) == 218824
res = S['res']; X, Y, Z = [[b for b in B if b % 3 == c] for c in res]; assert [len(K) for K in (X, Y, Z)] == [8, 6, 6]
c5 = sorted(set(b % 5 for b in B)); kX, kY, kZ = [tuple(sum(1 for b in K if b % 5 == c) for c in c5) for K in (X, Y, Z)]
ff = caseiv.FF(kX, kY, kZ); print('   class vectors modulo 5: X %s, Y %s, Z %s; FF = %d; T_X = FF + 2: %s' % (kX, kY, kZ, ff, t[0] == ff + 2)); assert ff == 450 and t[0] == ff + 2
m = 175
for name, A in (('X u Y', X + Y), ('X u Z', X + Z)):
    Am = [b % m for b in A]; bs = fast20.bad_sets(Am, m); F0 = bs[1]; N = np.zeros(len(F0), dtype=bool)
    for d, s in bs.items(): N |= s
    N &= ~F0; N5 = bs[5] & ~F0; sg = fast20.signsf(14); const = np.abs(sg.sum(axis=1)) == 14
    where_const = sorted(d for d, s in bs.items() if d > 1 and np.any(s & const)); where_other = sorted(d for d, s in bs.items() if d > 1 and np.any(s & N & ~const))
    print('   %s: classes mod 5 %s; |N_5| %d, |N\'| %d; the constant signings are bad at the divisors %s of 175, the other signings of N\' at %s' % (name, lib20.classes(Am, 5), 2 * int(N5.sum()), 2 * int(N.sum()), where_const, where_other))
    assert lib20.classes(Am, 5) == (6, 2, 2, 2, 2) and 2 * int(N5.sum()) == 30 and 2 * int(N.sum()) == 32
    assert all(d % 5 for d in where_const) and all(d % 5 == 0 for d in where_other)
# (2) the pair of Remark L3
def full(K, nn):
    A = lib20.signs(len(K)); A2 = np.concatenate([A, -A]); bad = {}
    for d in lib20.divisors(nn):
        b = lib20.bad_at(K, d, A); bad[d] = np.concatenate([b, b])
    return A2, bad
C = [0, 0, 0, 0, 1, 1, 2, 2]; C2 = [0] * 8; nn = 9
(A1, b1), (A2, b2) = full(C, nn), full(C2, nn); U = np.zeros((256, 256), dtype=bool)
for d in lib20.divisors(nn): U |= b1[d][:, None] & b2[d][None, :]
U &= ~((A1.sum(axis=1) == 0)[:, None] & (A2.sum(axis=1) == 0)[None, :]); pairs = int(U.sum())
def levels(A, bad):
    out = Counter()
    for i in np.nonzero(A.sum(axis=1) != 0)[0]:
        vs = set((1 if d % 3 == 0 else 0) + (1 if d % 9 == 0 else 0) for d in bad if bad[d][i])
        if vs: assert len(vs) == 1; out[min(vs)] += 1
    return dict(out)
l1, l2 = levels(A1, b1), levels(A2, b2)
print('the pair of Remark L3 on Z_9: %s and %s: %d pairs; levels of the bad signings outside F_0 (level: number): %s and %s' % (C, C2, pairs, l1, l2))
assert pairs == 560 and l1 == {1: 8} and l2 == {}
# (3) what is taken from the table text's final form
T = open('/home/agent3/lean/lift-check/even/round20/t20/result.final.md').read()
for sx in ["(i) **|N′(B)| ≤ 2048 for every B that is not one full group (4,4,4,4,4) at a level of 5", "(iii) |N′(B)| > 1928 only under (4,4,4,4,4) or (6,4,4,4,2).",
           "If B is one full group (12,2,2,2,2) at a level of 5, then |N′(B)| ≤ 1840, and 1840 occurs",
           "the table now stands at 40 rows closed and 4 open: (16,2,2): 35538, (8,6,6): 35380, (10,6,4): 35236, (12,4,4): 34872",
           "**the row (8,8,4) is closed: at most 34402"]:
    assert T.count(sx) == 1, sx
print('the table text\'s final form states Remark R1 (i) (2048 outside (4,4,4,4,4)), Remark R1 (iii) (more than 1928 only under (4,4,4,4,4) or (6,4,4,4,2)), Remark R2 (1840 under (12,2,2,2,2)), "40 rows closed and 4 open: (16,2,2), (8,6,6), (10,6,4), (12,4,4)" and the row (8,8,4) closed at 34402: each stretch stands there once (asserted)')
print('all asserted')
