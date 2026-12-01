"""R1444, after the reports: the finite parts and the counts behind the statements ADDED AFTER THE REPORTS.
(A) lists: Tool 2 at 7 for eighteen elements (above 180: seven structures); Tool 1 at one level of 5 for 13, 11, 9, 7, 10, 8, 6, 4 elements;
    Tool B at 7 for twenty-two elements with N22's numbers (3466, 3432, then 2796); Tool 1 for fourteen elements (3432, then 1848).
(B) E2: every structure of a level of 7 of eighteen elements that has a signing with seven equal sums outside F_0; its signings; the largest
    weight over all 3060 positions of Y.  ASSERTED: eleven structures, largest weight 138 at (6,2^6).
(D) counts on named multisets: the first referee's five multisets with a class of one element (Z_0), the second referee's multiset on Z_105 (1162),
    the constant-class equality of the first referee's E1 and its E4, three built multisets of twenty-two elements for the second referee's E4.
usage: t_add.py"""
import itertools, sys
import numpy as np
from math import comb
import lib22, p22
def parts(total, k, mx):
    if k == 0:
        if total == 0: yield ()
        return
    for a in range(min(mx, total - (k - 1)), 0, -1):
        for rest in parts(total - a, k - 1, a): yield (a,) + rest
def parts_any(total, mx=None):
    mx = total if mx is None else mx
    if total == 0: yield (); return
    for a in range(min(mx, total), 0, -1):
        for rest in parts_any(total - a, a): yield (a,) + rest
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def toolB(m, n7, om):
    def gnum(sz):
        pr = 2
        for r in sz:
            if r >= 2: pr *= n7[r]
        return pr
    FULL1 = [(sz, gnum(sz)) for g in range(7, m + 1) for sz in parts(g, 7, m - 6) if sz[-1] == 1]
    Wm = {0: 1}
    for R in range(1, m - 6):
        best = 0
        for u in range(1, R + 1): best = max(best, om[u] * Wm[R - u])
        for sz, num in FULL1:
            if sum(sz) <= R: best = max(best, num * Wm[R - sum(sz)])
        Wm[R] = best
    return sorted(((num * Wm[m - sum(sz)], sz, m - sum(sz)) for sz, num in FULL1), reverse=True)
def full5(g):
    out = []
    for sz in parts(g, 5, g):
        if len(set(r % 2 for r in sz)) > 1: out.append((sz, {})); continue
        out.append((sz, {s: int(np.prod([comb(r, (r + s) // 2) for r in sz])) for s in range(-sz[-1], sz[-1] + 1, 2)}))
    return out
def tool1(m):
    """one level of 5, m elements, at most two full groups (three need fifteen; asserted m < 15): (number of signings bad at 5^k, structure)"""
    assert m < 15; res = []
    for g in [0] + list(range(5, m + 1)):
        for g2 in [0] + list(range(5, m - g + 1)):
            if (g == 0 and g2) or g2 > g: continue
            G1 = full5(g) if g else [((), {0: 1})]; G2 = full5(g2) if g2 else [((), {0: 1})]
            for sz1, d1 in G1:
                for sz2, d2 in G2:
                    nf = sum(a * b for a in d1.values() for b in d2.values())
                    for p in parts_any(m - g - g2): res.append((nf * int(np.prod([Z(u) for u in p])) if p else nf, (sz1, sz2, p)))
    return sorted(res, reverse=True)
print('(A) the lists')
n18 = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 126}
o18 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70}
t = toolB(18, n18, o18); big = [(a, sz, R) for a, sz, R in t if a > 180]
SEVEN = [(9, 4, 1, 1, 1, 1, 1), (12, 1, 1, 1, 1, 1, 1), (10, 3, 1, 1, 1, 1, 1), (7, 6, 1, 1, 1, 1, 1), (7, 4, 3, 1, 1, 1, 1), (8, 5, 1, 1, 1, 1, 1), (5, 5, 4, 1, 1, 1, 1)]
assert sorted(sz for a, sz, R in big) == sorted(SEVEN) and all(R == 0 for a, sz, R in big) and [a for a, sz, R in big] == [254, 252, 210, 210, 210, 200, 200] and t[7][0] == 180
print('  Tool 2 at 7, eighteen elements: above 180 exactly seven structures, all of A: %s; next %d (asserted)' % (', '.join('%d %s' % (a, sz) for a, sz, R in big), t[7][0]))
def only(m, thr, want):
    tt = tool1(m); got = [x for x in tt if x[0] > thr]; nxt = [x for x in tt if x[0] <= thr][0]
    assert [g[1] for g in got] == want, (m, thr, got); print('  Tool 1, %d elements at one level of 5: above %d only %s; next %d at %s (asserted)' % (m, thr, got, nxt[0], nxt[1])); return tt
only(13, 180, [((9, 1, 1, 1, 1), (), ()), ((7, 3, 1, 1, 1), (), ()), ((5, 5, 1, 1, 1), (), ())])
only(11, 60, [((7, 1, 1, 1, 1), (), ())]); only(9, 18, [((5, 1, 1, 1, 1), (), ())]); only(7, 4, [((3, 1, 1, 1, 1), (), ())])
only(10, 140, [((), (), (10,))]); only(8, 40, [((), (), (8,))]); only(6, 12, [((), (), (6,))]); only(4, 4, [((), (), (4,))]); only(14, 1848, [((), (), (14,))])
n22 = dict(zip(range(2, 17), [0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503, 1716]))
o22 = dict(zip(range(1, 16), [0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924]))
t22 = toolB(22, n22, o22)
assert (t22[0][0], t22[0][1], t22[0][2]) == (3466, (13, 4, 1, 1, 1, 1, 1), 0) and (t22[1][0], t22[1][1], t22[1][2]) == (3432, (16, 1, 1, 1, 1, 1, 1), 0) and t22[2][0] == 2796
print('  Tool B at 7, twenty-two elements, N22\'s numbers: %s (asserted: 3466, 3432, then 2796)' % ', '.join('%d at (%s; %d)' % x for x in t22[:5]))
print('(B) the structures of a level of 7 of eighteen elements with a signing of seven equal sums outside F_0, and the largest weight over Y')
YS = np.array(list(itertools.combinations(range(18), 4))); WTAB = np.zeros(9, dtype=np.int64); WTAB[[0, 2, 4, 6, 8]] = [1, 4, 6, 4, 1]
def patterns(size, s):
    """sign vectors of a class of `size` elements with sum s"""
    out = []
    for neg in itertools.combinations(range(size), (size - s) // 2):
        v = [1] * size
        for i in neg: v[i] = -1
        out.append(v)
    return out
def sevens(m):
    """full groups of 7 with sizes of one parity: one group, or two groups (all sizes; the caller filters)"""
    for g in range(7, m + 1):
        for sz in parts(g, 7, g):
            if len(set(r % 2 for r in sz)) == 1: yield sz
found = []
for G1 in sevens(18):
    for G2 in [()] + [g for g in sevens(18 - sum(G1)) if g <= G1]:
        R = 18 - sum(G1) - sum(G2)
        for rest in parts_any(R):
            if any(u % 2 for u in rest): continue
            groups = [G1] + ([G2] if G2 else []); sigs = []
            for ss in itertools.product(*[range(-g[-1], g[-1] + 1, 2) for g in groups]):
                if sum(ss) == 0: continue                                         # the sum of the signing is 7 times the sum of the common sums
                blocks = [patterns(r, s) for g, s in zip(groups, ss) for r in g] + [patterns(u, 0) for u in rest]
                for combo in itertools.product(*blocks): sigs.append([x for b in combo for x in b])
            if not sigs: continue
            S = np.array(sigs, dtype=np.int64); assert S.shape[1] == 18
            W = np.zeros(len(YS), dtype=np.int64)
            for s0 in range(0, len(S), 256): W += WTAB[S[s0:s0 + 256][:, YS].sum(axis=2) + 4].sum(axis=0)
            found.append((int(W.max()), len(S), groups, rest))
found.sort(key=lambda x: (-x[0], str(x)))
for w, k, groups, rest in found: print('     full groups %s, other subclasses %s: %d signings outside F_0, largest weight %d' % (groups, rest, k, w))
assert len(found) == 11 and found[0][0] == 138 and found[0][2] == [(6, 2, 2, 2, 2, 2, 2)] and max(k for w, k, g, r in found) == 32
print('  eleven structures, at most 32 signings, largest weight 138 at (6,2^6) (asserted)')
print('(D) counts')
for sp, X, want in [((12, 1, 1), [0] * 9 + [6, 12, 3, 4, 14], 252), ((10, 3, 1), [0] * 7 + [6, 12, 3, 4, 4, 4, 14], 210), ((9, 4, 1), [9] * 9 + [10, 1, 7, 13, 14], 252),
                    ((8, 5, 1), [0] * 5 + [6, 12, 3, 4, 4, 4, 4, 4, 14], 200), ((7, 6, 1), [9] * 7 + [10] * 3 + [1, 7, 13, 14], 210)]:
    j, cl = lib22.split3(X, 15); z = int(p22.ZC(X, 15, 0).sum()); assert tuple(len(c) for c in cl) == sp and len(X) == 14 and z == want, (sp, z)
    print('  the first referee\'s multiset on Z_15 with 3-split %s: |Z_0| = %d (asserted equal to the referee\'s number)' % (sp, z))
def row(n, B, name):
    r = p22.pieces(B, n); p22.assert_row(r, B, n); j0, cls = lib22.split3(B, n); C, Y, Zc = cls; XC = [B[i] for i in C]
    full = lib22.bad_sub(XC, lib22.divisors(n)); A = lib22.full_signs(14); F0 = A.sum(axis=1, dtype=np.int64) == 0
    core = int((full & ~F0 & ~p22.Nprime(XC, n)).sum()); z0 = p22.ZC(XC, n, 0); zj = p22.ZC(XC, n, j0)
    assert (z0 == zj).all() and core <= r['ZC'] <= r['Ostar'], ('E1 sandwich', name)
    constY = len(set(B[i] for i in Y)) == 1; constZ = len(set(B[i] for i in Zc)) == 1
    if constY and constZ: assert r['III-N'] == 36 * core, ('E1 equality', name, r['III-N'], core)
    if constY: assert r['S-N'] <= 4 * r['NAY'] <= 2176, ('E4', name)
    if constZ: assert r['S-N'] <= 4 * r['NAZ'] <= 2176, ('E4', name)
    print('  %s: Z_%d: bad %d, out %d = E %d + S\' minus N\' %d + III minus N\' %d + N\' %d; |S\'| %d; |Z(C)| %d = |Z_0(C)|, |Bad(C) minus (F_0 u N\'(C))| %d; five %s; constant classes: Y %s, Z %s'
          % (name, n, r['bad'], r['out'], r['E'], r['S-N'], r['III-N'], r['N'], r['S'], r['ZC'], core, r['five'], constY, constZ), flush=True)
    return r
P = lambda L: sorted(L + L)
r = row(105, P([21, 57, 72, 3, 18, 54, 69, 70, 70, 35, 56]), 'the second referee\'s multiset (E1)'); assert r['five'] == (6, 4, 4, 4, 4) and r['S'] == 1162 and r['s64'] == 'both'
row(8505, P([15, 873, 2967, 3873, 5701, 5701, 6279, 6549, 7512, 8291, 8291]), 'the planner\'s best')
row(8505, P([1206, 1953, 4779, 6387, 6429, 6483, 8196, 8320, 8320, 8390, 8390]), 'the planner\'s second')
T14X = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]
r = row(2835, sorted([3 * x for x in T14X] + [1] * 4 + [2] * 4), 'T14\'s multiset tripled, constant classes'); assert r['III-N'] == 20880
for name, l7, l5 in [('(16,1^6) at 7, (18,1,1,1,1) at 5', [0] * 16 + [1, 2, 3, 4, 5, 6], [0] * 12 + [1, 2, 3, 4] + [0] * 6),
                     ('(16,1^6) at 7, (13,6,1,1,1) at 5', [0] * 16 + [1, 2, 3, 4, 5, 6], [0] * 13 + [2, 3, 4] + [1] * 6),
                     ('(13,4,1^5) at 7, (18,1,1,1,1) at 5', [0] * 13 + [1] * 4 + [2, 3, 4, 5, 6], [0] * 13 + [1, 2, 3, 4] + [0] * 5)]:
    B = [(21 * a + 15 * b) % 35 for a, b in zip(l5, l7)]; assert len(B) == 22
    bs = lib22.bad_sets(B, 35); F0 = bs[1]; n5 = 2 * int((bs[5] & ~F0).sum()); n7 = 2 * int(((bs[7] | bs[35]) & ~F0).sum()); nn = 2 * int(((bs[5] | bs[7] | bs[35]) & ~F0).sum())
    assert n5 == 0 and n7 == 3432 == nn, (name, n5, n7)
    print('  twenty-two elements on Z_35, %s: classes %s, %s: signings at 5 outside F_0: %d; at 7 or 35: %d = |N\'| (asserted 0 and 3432)' % (name, lib22.classes(B, 7), lib22.classes(B, 5), n5, n7))
print('no assertion failed')
