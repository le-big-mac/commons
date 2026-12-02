# Referee: the arithmetic of the remarks of the report on what stands without the 96 (an argument of the referee's own; read by nobody).
E, III, NP, GOAL = 396162, 57248, 30928, 501954
base = E + III
assert base == 453410
# sixteen elements by T16's Lemma N16 (a), (b), (c), (e) as it stands, without Remark N16' and without T17's Lemma C16:
#   N_5 not empty and not large: 70 + 8 = 78 ; N_5 empty and E_5 empty: 92 + 8 + 2 = 102 ; E_5 not empty (level i_1 one full group (5,5,2,2,2)): 16 + 102 = 118
n_plain, n_fives = max(78, 92 + 8 + 2), 16 + 92 + 8 + 2
assert (n_plain, n_fives) == (102, 118)
s0 = 3 * n_plain * (n_plain // 2)
print('no union large, no union (5,5,2,2,2):', s0, '; the row', base + s0 + NP, '; to spare', GOAL - (base + s0 + NP))
p1 = min(n_fives * (n_plain // 2), n_plain * (n_fives // 2))
s1 = 2 * p1 + n_plain * (n_plain // 2)
print('exactly one union (5,5,2,2,2):', p1, s1, '; the row', base + s1 + NP, '; to spare', GOAL - (base + s1 + NP))
s2 = n_fives * (n_fives // 2) + 2 * p1
print('two unions (5,5,2,2,2):', s2, '; the row', base + s2 + NP, '; above by', (base + s2 + NP) - GOAL, '; N24 (b) numbers that leave it open are those above', GOAL - base - s2)
s3 = 3 * n_fives * (n_fives // 2)
print('three:', s3, '; the row', base + s3 + NP)
print('with a large union, the text\'s tables in the form with 118 (not recomputed by me): 15104 and 14352; the row', base + 15104 + NP, base + 14352 + NP)
assert (s0, base + s0 + NP, GOAL - (base + s0 + NP)) == (15606, 499944, 2010)
assert (p1, s1, base + s1 + NP, GOAL - (base + s1 + NP)) == (6018, 17238, 501576, 378)
assert (s2, base + s2 + NP, GOAL - base - s2) == (18998, 503336, 29546)
assert s3 == 20886 and base + s3 + NP == 505224
# two unions that are one full group (5,5,2,2,2) at one level: all ways k (three rows of sum 8 on five classes)
import itertools
N24B = {(6, 6, 4, 4, 4): 30928, (8, 4, 4, 4, 4): 30784, (10, 4, 4, 4, 2): 29800, (6, 6, 6, 4, 2): 29056, (8, 6, 4, 4, 2): 28936,
        (12, 4, 4, 2, 2): 28552, (10, 6, 4, 2, 2): 28216, (14, 4, 2, 2, 2): 27616, (16, 2, 2, 2, 2): 26984, (8, 6, 6, 2, 2): 27256,
        (8, 8, 4, 2, 2): 27144, (12, 6, 2, 2, 2): 27096, (10, 8, 2, 2, 2): 26696}          # N24's Lemma N24 (b), read in place
N24B_WITHOUT = {(12, 4, 4, 2, 2): 28584, (14, 4, 2, 2, 2): 27904, (16, 2, 2, 2, 2): 27368, (12, 6, 2, 2, 2): 27126}   # without its Propositions T24, P24
NOT_HEAVY = 24868                                                                             # N24's Lemma N24 (c)
LARGE = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]
perms = sorted(set(itertools.permutations((5, 5, 2, 2, 2))))
ways = 0; ways_two = 0; ways_three = 0; worst = 0; worst_at = None; lists3 = set(); heavy_seen = {}
for pa in perms:
    for pb in perms:
        for k1 in itertools.product(*[range(min(pa[c], pb[c]) + 1) for c in range(5)]):
            if sum(k1) != 8:
                continue
            k2 = tuple(pa[c] - k1[c] for c in range(5)); k3 = tuple(pb[c] - k1[c] for c in range(5))
            assert sum(k2) == 8 and sum(k3) == 8
            ways += 1
            s = tuple(sorted((k1[c] + k2[c] + k3[c] for c in range(5)), reverse=True))
            third = tuple(sorted((k2[c] + k3[c] for c in range(5)), reverse=True))
            if third in LARGE:
                continue                      # a large union: the cases (c), (d) of Lemma S888
            if third == (5, 5, 2, 2, 2):
                ways_three += 1; lists3.add(s)
                assert s not in N24B
                continue
            ways_two += 1
            num = max(N24B[s], N24B_WITHOUT.get(s, 0)) if s in N24B else NOT_HEAVY
            if s in N24B:
                heavy_seen[s] = heavy_seen.get(s, 0) + 1
            if num > worst:
                worst = num; worst_at = (k1, k2, k3, s)
print('ways k with k_1 + k_2 and k_1 + k_3 both (5,5,2,2,2) in some order:', ways, '; with the third union not large and not (5,5,2,2,2):', ways_two,
      '; with all three (5,5,2,2,2):', ways_three, 'and then the list of B is', lists3)
print('   the heavy lists that occur with two such unions and no large union:', sorted(heavy_seen.items()))
print('   the largest number for N\'(B) among them (N24 (b), also without its two propositions; 24868 if not heavy):', worst, 'at', worst_at)
assert worst <= GOAL - base - s2 == 29546 and lists3 == {(6, 6, 6, 3, 3)}
print('   so with two such unions: the row at most', base + s2 + worst, '; with three (B not heavy):', base + s3 + NOT_HEAVY)
assert base + s2 + worst <= GOAL and base + s3 + NOT_HEAVY <= GOAL
# Lemma S888 (c) (exactly one union large), its two minima summed, over all 4495 pairs, with 96/48 and with 118/59
from math import comb
def pcount(k, s):
    return comb(k, (k + s) // 2) if (k + s) % 2 == 0 and abs(s) <= k else 0
def a_of(kX, kXp):
    best = 0
    for sig in itertools.product(*[range(-kX[c], kX[c] + 1, 2) for c in range(5)]):
        v = 0
        for u in (1, -1):
            pr = 1
            for c in range(5):
                pr *= pcount(kXp[c], 2 * u - sig[c])
            v += pr
        best = max(best, v)
    return best
N5 = {LARGE[0]: 128, LARGE[1]: 120, LARGE[2]: 112}
g1 = {96: 0, 118: 0}; npairs = 0
for L in LARGE:
    for order in sorted(set(itertools.permutations(L))):
        for k1 in itertools.product(*[range(order[c] + 1) for c in range(5)]):
            if sum(k1) != 8:
                continue
            k2 = tuple(order[c] - k1[c] for c in range(5))
            a = a_of(k1, k2); b = a_of(k2, k1); npairs += 1
            for n in (96, 118):
                v = min(n * (a + 8), (n // 2) * (N5[L] + 8)) + min(n * (b + 8), (n // 2) * (N5[L] + 8))
                g1[n] = max(g1[n], v)
print('Lemma S888 (c): pairs', npairs, '; the largest sum of the two minima: with 96:', g1[96], '(the text: 6624), with 118:', g1[118], '(the text: 8142);',
      'with the third: ', g1[96] + 96 * 48, g1[118] + 118 * 59)
assert npairs == 4495 and g1[96] == 6624 and g1[118] == 8142 and g1[96] + 96 * 48 == 11232 and g1[118] + 118 * 59 == 15104
# with the 96 (Remark N16' or T17's Lemma C16): 78, 70 + 8 + 2 = 80, 16 + 80 = 96
assert max(78, 70 + 8 + 2) == 80 and 16 + 80 == 96
print('with the 96: no union large and no union (5,5,2,2,2): 3*80*40 =', 3 * 80 * 40, '; the row', base + 3 * 80 * 40 + NP)
assert 3 * 96 * 48 == 13824 and base + 13824 + NP == 498162 and GOAL - 498162 == 3792 and 3 * 136 * 68 == 27744
print('ck_arith: every assertion passed')
