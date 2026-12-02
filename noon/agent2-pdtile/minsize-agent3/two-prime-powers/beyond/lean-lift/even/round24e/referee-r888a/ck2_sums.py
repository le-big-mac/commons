# Second look, referee r888a: every sum of the statements added after the reports, by a program of my own:
# Statement U (i'), (v); Lemma S888 (g), (h); Remark V (V6); Statement O1 with the author's two changes; Remark M; the sums of Remark X (X2).
import itertools, time
from math import comb
t0 = time.time()
E, III, NP, GOAL = 396162, 57248, 30928, 501954
base = E + III
N24B = {(6, 6, 4, 4, 4): 30928, (8, 4, 4, 4, 4): 30784, (10, 4, 4, 4, 2): 29800, (6, 6, 6, 4, 2): 29056, (8, 6, 4, 4, 2): 28936,
        (12, 4, 4, 2, 2): 28552, (10, 6, 4, 2, 2): 28216, (14, 4, 2, 2, 2): 27616, (16, 2, 2, 2, 2): 26984, (8, 6, 6, 2, 2): 27256,
        (8, 8, 4, 2, 2): 27144, (12, 6, 2, 2, 2): 27096, (10, 8, 2, 2, 2): 26696}          # N24's Lemma N24 (b), read in place
WITHOUT = {(12, 4, 4, 2, 2): 28584, (14, 4, 2, 2, 2): 27904, (16, 2, 2, 2, 2): 27368, (12, 6, 2, 2, 2): 27126}   # N24's "Given": without T24, P24
FIRST3 = [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2)]
# what Statement O1 takes of N24 (b): at most 29056 for every heavy list other than the first three, with and without the propositions
rest = [L for L in N24B if L not in FIRST3]
assert len(rest) == 10 and max(max(N24B[L], WITHOUT.get(L, 0)) for L in rest) == 29056
# ---- Statement U (i'), (v)
assert max(70 + 8, 92 + 8 + 2) == 102 and 16 + 92 + 8 + 2 == 118 and max(70 + 8, 70 + 8 + 2) == 80 and 16 + 70 + 8 + 2 == 96

def pairs(nf, np_):
    # the bounds of the three P_j by the number of unions that are fives, none large: (n for fives, n for the others), half with a given part
    two = lambda a, b: min(a * (b // 2), b * (a // 2))
    return {0: 3 * two(np_, np_), 1: 2 * two(nf, np_) + two(np_, np_), 2: two(nf, nf) + 2 * two(nf, np_), 3: 3 * two(nf, nf)}
# ---- Lemma S888 (g): with the 96 (fives 96, others 80)
g = pairs(96, 80)
print('Lemma S888 (g): no, one, two, three fives:', g)
assert g == {0: 9600, 1: 10880, 2: 12288, 3: 13824}
# ---- Statement O1: without the 96 (fives 118, others 102)
o = pairs(118, 102)
print('Statement O1, S\' by the number of fives:', o)
assert o == {0: 15606, 1: 17238, 2: 18998, 3: 20886}
for nh in (24868, 24870):       # N24 (c), and its caveat (T15's 1204 for 1202)
    cases = {'O1a': base + o[0] + NP, 'O1b': base + o[1] + NP, 'O1c heavy': base + o[2] + 29056, 'O1c not heavy': base + o[2] + nh,
             'O1d': base + o[3] + nh, 'O1e one large': base + 15104 + NP, 'O1e two or three large': base + 14352 + NP}
    print('Statement O1 with', nh, 'for a multiset that is not heavy:', cases, '; the largest', max(cases.values()), '; to spare', GOAL - max(cases.values()))
    assert max(cases.values()) == 501576 and GOAL - 501576 == 378
    if nh == 24868:
        assert cases == {'O1a': 499944, 'O1b': 501576, 'O1c heavy': 501464, 'O1c not heavy': 497276, 'O1d': 499164,
                         'O1e one large': 499442, 'O1e two or three large': 498690}
# ---- Remark V (V6)
for nh in (24868, 24870):
    v6 = {'a large union': base + 11712 + NP, 'none': base + g[0] + NP, 'one': base + g[1] + NP, 'two, heavy': base + g[2] + 29056,
          'two, not heavy': base + g[2] + nh, 'three': base + g[3] + nh}
    print('Remark V (V6) with', nh, ':', v6, '; the largest', max(v6.values()), '; to spare', GOAL - max(v6.values()))
    assert max(v6.values()) == 496050 and GOAL - 496050 == 5904
    if nh == 24868:
        assert (v6['none'], v6['one'], v6['two, heavy'], v6['three']) == (493938, 495218, 494754, 492102)
# ---- Remark M
assert E + 52640 + 13824 + NP == 493554 and E + 39200 + 13824 + NP == 480114 and GOAL - E - 20886 - NP == 53978 and 52640 <= 53978 and 486666 > 480114
assert (32 * 32 - 24 * 24) * 70 == 31360
# ---- (V1), (V3), (V4) with and without N24's propositions
v1 = [base + 13824 + N24B[L] for L in N24B]
assert v1 == [498162, 498018, 497034, 496290, 496170, 495786, 495450, 494850, 494218, 494490, 494378, 494330, 493930]
assert [base + 13824 + WITHOUT[L] for L in WITHOUT] == [495818, 495138, 494602, 494360]
assert base + 9680 + 26984 == 490074 and base + 9680 + 27368 == 490458
thr = GOAL - base - 20886
assert thr == 27658 and sum(1 for L in N24B if N24B[L] > thr) == 7 and sum(1 for L in N24B if max(N24B[L], WITHOUT.get(L, 0)) > thr) == 8 and thr - 27616 == 42

# ---- the table (G2) of Lemma S888 (d): W(k) over all ways with A_12 and A_13 large at one level; (h); and S5 by heavy list for (X2)
P = [[comb(k, (k + s) // 2) if (k + s) % 2 == 0 and abs(s) <= k else 0 for s in range(-20, 21)] for k in range(17)]
def p(k, s):
    return P[k][s + 20] if -20 <= s <= 20 else 0
LARGE = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]
N5 = {LARGE[0]: 128, LARGE[1]: 120, LARGE[2]: 112}
orders = sorted(set(q for L in LARGE for q in itertools.permutations(L)))
assert len(orders) == 35
_a = {}
def a_of(kX, kXp):
    key = (kX, kXp)
    if key not in _a:
        best = 0
        for sig in itertools.product(*[range(-kX[c], kX[c] + 1, 2) for c in range(5)]):
            v = 0
            for u in (1, -1):
                pr = 1
                for c in range(5):
                    pr *= p(kXp[c], 2 * u - sig[c])
                v += pr
            best = max(best, v)
        _a[key] = best
    return _a[key]
def Q(ka, kb, kc):
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            pr = 1
            for c in range(5):
                x = 0
                for s in range(-ka[c], ka[c] + 1, 2):
                    x += p(ka[c], s) * p(kb[c], s - 2 * u) * p(kc[c], s - 2 * u2)
                pr *= x
                if not pr:
                    break
            tot += pr
    return tot
comps8 = [c for c in itertools.product(range(9), repeat=5) if sum(c) == 8]
ways = 0; kinds = {'L': 0, 'I': 0, 'O': 0}; hist = {}; s5max = {}; heavy_ways = 0; where = {}
for k1 in comps8:
    for pa in orders:
        if any(k1[c] > pa[c] for c in range(5)):
            continue
        k2 = tuple(pa[c] - k1[c] for c in range(5))
        for pb in orders:
            if any(k1[c] > pb[c] for c in range(5)):
                continue
            k3 = tuple(pb[c] - k1[c] for c in range(5))
            third = tuple(k2[c] + k3[c] for c in range(5))
            st = tuple(sorted(third, reverse=True))
            kind = 'L' if st in LARGE else ('I' if 16 in third else 'O')
            ways += 1; kinds[kind] += 1
            q1 = Q(k1, k2, k3)
            P1 = q1 + 8 * min(a_of(k1, k3) + 8, 68) + 8 * a_of(k1, k2)
            n12 = N5[tuple(sorted(pa, reverse=True))]; n13 = N5[tuple(sorted(pb, reverse=True))]
            if kind == 'L':
                q2 = Q(k2, k1, k3); q3 = Q(k3, k1, k2)
                P2 = q2 + 8 * min(a_of(k2, k3) + 8, 68) + 8 * a_of(k2, k1)
                P3 = q3 + 8 * min(a_of(k3, k2) + 8, 68) + 8 * a_of(k3, k1)
            else:
                q2 = q3 = 0
                n, h = (96, 48) if kind == 'O' else (136, 68)
                P2 = min(n * (a_of(k2, k1) + 8), h * (n12 + 8))
                P3 = min(n * (a_of(k3, k1) + 8), h * (n13 + 8))
            W = P1 + P2 + P3
            hist[W] = hist.get(W, 0) + 1
            where.setdefault(W, []).append((k1, k2, k3, kind)) if W >= 7572 else None
            s = tuple(sorted((k1[c] + k2[c] + k3[c] for c in range(5)), reverse=True))
            if s in N24B:
                heavy_ways += 1
                s5max[s] = max(s5max.get(s, 0), q1 + q2 + q3)
top = sorted(hist.items(), reverse=True)[:4]
print('table (G2): ways', ways, kinds, '; of them B heavy:', heavy_ways, '; the largest values of W (value, ways):', top, '  [%.0f s]' % (time.time() - t0))
assert ways == 64295 and kinds == {'L': 18035, 'I': 5, 'O': 46255} and heavy_ways == 13630
assert top[0] == (11712, 5) and top[1] == (9680, 5) and top[2][0] == 7572
assert all(w[0] == (0, 0, 0, 0, 8)[::1] or sorted(w[0]) == [0, 0, 0, 0, 8] for w in where[11712]) and all(w[3] == 'O' and w[1] == w[2] and sorted(w[1]) == [0, 2, 2, 2, 2] for w in where[11712])
assert all(w[3] == 'I' and sorted(w[0]) == [0, 2, 2, 2, 2] and sorted(w[1]) == [0, 0, 0, 0, 8] and w[1] == w[2] for w in where[9680])
print('   11712 at', where[11712][0], '; 9680 at', where[9680][0], '; 7572 at', where[7572][0], '(', len(where[7572]), 'ways )')
# S5 by heavy list (a way with S5 > 0 has two large unions, so it is in this table under some naming) and the sums of (X2)
order13 = list(N24B)
s5 = [s5max.get(L, 0) for L in order13]
print('largest S5 = Q_1 + Q_2 + Q_3 by heavy list:', s5)
assert s5 == [896, 920, 960, 768, 1024, 1800, 1920, 3360, 6272, 1152, 2048, 2700, 2400]
sums = [N24B[L] + x for L, x in zip(order13, s5)]
assert sums == [31824, 31704, 30760, 29824, 29960, 30352, 30136, 30976, 33256, 28408, 29192, 29796, 29096]
sums_wo = {L: WITHOUT[L] + s5max[L] for L in WITHOUT}
assert list(sums_wo.values()) == [30384, 31264, 33640, 29826]
others = max(max(N24B[L], WITHOUT.get(L, 0)) + s5max[L] for L in order13 if L != (16, 2, 2, 2, 2))
print('(X2): the largest |N\'| + S5 over the lists other than (16,2,2,2,2), with and without N24\'s propositions:', others,
      '; for (16,2,2,2,2):', 26984 + 6272, 'and', 27368 + 6272, 'without; with T24 and without P24 (iii) (27240):', 27240 + 6272,
      '; with 2176 for 2048 and t\'\' not added (27112):', 27112 + 6272)
assert others == 31824 and base + 31824 == 485234 and 486674 - 485234 == 1440 and base + 33256 == 486666 and base + 33640 == 487050
assert 22880 + 2048 + 2056 == 26984 and 22880 + 2176 + 256 + 2056 == 27368 and 22880 + 2048 + 256 + 2056 == 27240 and 22880 + 2176 + 2056 == 27112
assert base + 13824 + 17440 == 484674
print('ck2_sums: every assertion passed  [%.0f s]' % (time.time() - t0))
