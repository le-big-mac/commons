"""Role R888.  Lemma S888 (c), (d) for EVERY multiset of the row (heavy or not): the two tables.
(G1) exactly one union large (A_12, one full group at a level i with a large list; X_1, X_2 lie in its five classes as k_1, k_2):
     |T_1| + |T_2| <= min(96(a+8), 48(|N_5|+8)) + min(96(b+8), 48(|N_5|+8)),  |T_3| <= 96*48.
(G2) at least two unions large, A_12 and A_13, then at ONE level i (or B is one full group (16,2,2,2,2): in s888.py), and all of B
     lies in the five classes modulo 5^i as k (3 x 5, rows of sum 8, k_1 + k_2 and k_1 + k_3 large lists): W(k) as in s888.py
     (the third union: 'L' if k_2 + k_3 is a large list, 'I' if it lies in one class, 'O' otherwise).
Asserted: every W <= 13824 = 3*96*48."""
import itertools
from s888 import comps, kind, amax, Q, Pbound, LARGE, p, NO, HO
TOP = 3 * NO * HO
ALL = list(comps(8, (8, 8, 8, 8, 8))); assert len(ALL) == 495
PERMS = set()
for s in LARGE:
    for q in itertools.permutations(s): PERMS.add(q)
assert len(PERMS) == 10 + 20 + 5
# (G1)
best = (-1, None); n1 = 0; tab = {}
for s in sorted(PERMS):
    n5 = LARGE[tuple(sorted(s, reverse=True))]
    for k1 in comps(8, s):
        k2 = tuple(a - b for a, b in zip(s, k1)); n1 += 1
        a = amax(k1, k2); b = amax(k2, k1)
        v = min(NO * (a + 8), HO * (n5 + 8)) + min(NO * (b + 8), HO * (n5 + 8))
        key = tuple(sorted(s, reverse=True)); tab[key] = max(tab.get(key, (0, 0, 0)), (v, a, b))
        if v > best[0]: best = (v, (s, k1, k2, a, b))
print('(G1) pairs (k_1, k_2) with a large sum, ordered classes:', n1, '; largest |T_1| + |T_2| bound:', best[0], 'at', best[1], f'; with {NO}*{HO} for T_3:', best[0] + NO * HO)
for key, v in tab.items(): print('     list', key, ': largest bound', v[0], '(a, b) =', v[1:])
assert best[0] + NO * HO <= TOP
G1 = best[0] + NO * HO
# the numbers a: the largest a over all (list, k_1), and the exceptions above 30
big = sorted({(tuple(sorted(s, reverse=True)), amax(k1, tuple(x - y for x, y in zip(s, k1)))) for s in PERMS for k1 in comps(8, s) if amax(k1, tuple(x - y for x, y in zip(s, k1))) > 30})
print('     the values a above 30:', big)
# (G2)
best = (-1, None); n2 = 0; nheavy = 0; bestnh = (-1, None); three = 0
Wvals = {}
for k1 in ALL:
    part2 = [tuple(a - b for a, b in zip(s, k1)) for s in PERMS if all(a >= b for a, b in zip(s, k1))]
    for k2 in part2:
        for k3 in part2:
            n2 += 1
            W = Pbound(k1, k2, k3)[0] + Pbound(k2, k1, k3)[0] + Pbound(k3, k1, k2)[0]
            tot = tuple(a + b + c for a, b, c in zip(k1, k2, k3)); heavy = all(x % 2 == 0 for x in tot)
            if kind(tuple(a + b for a, b in zip(k2, k3))) == 'L': three += 1
            if heavy: nheavy += 1
            elif W > bestnh[0]: bestnh = (W, (k1, k2, k3, tot))
            if W > best[0]: best = (W, (k1, k2, k3, tot))
            assert W <= TOP, (k1, k2, k3, W)
            Wvals[W] = Wvals.get(W, 0) + 1
print('(G2) ways k with A_12 and A_13 large at one level:', n2, '(of them', nheavy, 'with five even sizes, so B heavy;', three, 'with all three unions large); largest W:', best[0], 'at', best[1])
print('     largest W where B is not heavy (an odd size):', bestnh[0], 'at', bestnh[1])
print('     the largest values of W in (G2) (value, ways):', sorted(Wvals.items(), reverse=True)[:4])
print('ASSERTED: (G1) at most', G1, '<=', TOP, '= 3 *', NO, '*', HO, '; (G2) every W <=', TOP)
