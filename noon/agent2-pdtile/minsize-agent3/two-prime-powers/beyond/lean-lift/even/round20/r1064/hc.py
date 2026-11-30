r"""R1064: the finite enumerations of the proofs (no multisets).
(1) the two weight formulas of Lemma B (2), by brute force over the signings with five equal sums 2u;
(2) Lemma C: the vectors a (entries 1..4) of r = 10, 14, 16 elements allowed by the parity rule of (H);
(3) Lemma C, kinds (b1) and (b2): brute force over the signings of X for k_X = (2,2,2,2,2), k_Y = (0,0,2,2,2),
    k_Z = (2,2,0,0,0), with the descriptions of (H);
(4) the numbers of Lemma A: the list of case (C2b), the three numbers of (C2a), |E|, and the sums of the theorem."""
import itertools
from math import comb
def w(tau): return comb(6, (6 + tau) // 2)
def equal_sum_signings(sizes, u):
    """all signings of classes of the given sizes with every class sum 2u, as tuples of tuples"""
    per = [[t for t in itertools.product((1, -1), repeat=r) if sum(t) == 2 * u] for r in sizes]
    return itertools.product(*per)
# (1)
best = 0
for p in range(5):
    for q in range(5 - p):
        tot = 0; cnt = 0; extra = 0
        for u in (1, -1):
            for sg in equal_sum_signings((4, 4, 2, 2, 2), u):
                rest = 4 - p - q                      # the other elements of Z lie in the classes of two (at most 2 in each)
                zs = list(sg[0][:p]) + list(sg[1][:q]) + [x for c in sg[2:] for x in c][:rest]
                tau = -sum(zs); tot += w(tau); cnt += 1
        assert cnt == 32 and tot == 2 * (96 + 36 * (p + q) - 4 * p * q), (p, q, tot)
        best = max(best, tot)
assert best == 480
print('(1) one full group (4,4,2,2,2): 32 signings; weight 2*(96 + 36(p+q) - 4pq) for all p + q <= 4 (asserted); largest 480')
vals = []
for p in range(5):
    tot = 0; cnt = 0
    for u in (1, -1):
        for sg in equal_sum_signings((6, 2, 2, 2, 2), u):
            zs = list(sg[0][:p]) + [x for c in sg[1:] for x in c][:4 - p]
            tot += w(-sum(zs)); cnt += 1
    assert cnt == 30; vals.append(tot)
assert vals == [180, 270, 352, 426, 492]
print('(1) one full group (6,2,2,2,2): 30 signings; weight', vals, 'for 0..4 elements of Z in the class of six (asserted: twice 90, 135, 176, 213, 246)')
assert 14 + 28 * 21 == 602 and 14 + 480 + 32 == 526 and 14 + 492 + 30 == 536 and 14 + 20 * 21 == 434 and 22 * 21 == 462
print('(1) W+(A): 602 (N_5 empty), 526, 536, 434; with Remark N14\': 462, so 536; |S\'| <= 602 + 136 = %d, second road %d' % (602 + 136, 536 + 136))
# (2)
for r in (10, 14, 16):
    ok = []
    for a in itertools.combinations_with_replacement((4, 3, 2, 1), 5):
        if sum(a) != r: continue
        ev = [x for x in a if x % 2 == 0]; od = [x for x in a if x % 2 == 1]
        if ev and od and not all(x + y >= 7 for x in ev for y in od): continue
        if not ev: continue                            # five odd entries: odd sum, excluded by r even
        ok.append(a)
    print('(2) r = %d: vectors allowed by (H): %s' % (r, ok))
    assert ok == {10: [(2, 2, 2, 2, 2)], 14: [(4, 4, 2, 2, 2)], 16: [(4, 4, 4, 2, 2), (4, 3, 3, 3, 3)]}[r]
# (3) classes c_1..c_5; X has two elements in each; Y two in c_3, c_4, c_5; Z two in c_1, c_2
nb1 = nb2 = 0
for wv in (1, -1):
    for ex in itertools.product((1, -1), repeat=10):
        sx = [ex[2 * t] + ex[2 * t + 1] for t in range(5)]
        # (b1): eta' = (eps|X, +w on Z) in N'(A): fourteen equal signs, or five equal sums 2u on A (vector (4,4,2,2,2))
        sa = [sx[0] + 2 * wv, sx[1] + 2 * wv, sx[2], sx[3], sx[4]]
        if all(x == wv for x in ex) or (len(set(sa)) == 1 and abs(sa[0]) == 2): nb1 += 1
        # (b2): s(X) = s(Z) = -4w and theta = (eps|X, -w on Y) with five equal sums -2w on A' (vector (2,2,4,4,4))
        sap = [sx[0], sx[1], sx[2] - 2 * wv, sx[3] - 2 * wv, sx[4] - 2 * wv]
        if sum(ex) == -4 * wv and all(x == -2 * wv for x in sap): nb2 += 1
print('(3) Lemma C: kind (b1): %d signings, kind (b2): %d signings (asserted: 10 and 16)' % (nb1, nb2)); assert (nb1, nb2) == (10, 16)
# (4)
O10 = {(8, 2): 16, (7, 3): 36, (6, 4): 12, (5, 5): 32, (8, 1, 1): 26, (6, 3, 1): 24, (5, 4, 1): 20, (6, 2, 2): 38, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36, (9, 1): 0, (7, 2, 1): 0}
BADN = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96}
lst = {}
for sp, o in O10.items():
    m = 1
    for r in sp: m *= BADN[r]
    lst[sp] = 2 * m + 20 * o
lst[(7, 3)] = max(20 * 36, 8 * 36 + 2 * 56); lst[(6, 2, 2)] = max(600 + 2 * 4 * max(20, 12), 600 + 8 * 20 + 2 * 4 * 8, 600 + 8 * 8 + 2 * 4 * max(20, 10))
print('(4) case (C2b), by the 3-split of the class of ten:', sorted(lst.items(), key=lambda t: -t[1]))
assert lst[(6, 2, 2)] == 824 and max(lst.values()) == 824 and lst[(4, 4, 2)] == 784 and lst[(7, 3)] == 720
c2a = [2 * 254 + z * 40 for z in (8, 0, 2)]; assert c2a == [828, 508, 588] and 2 * 252 + 8 * 38 == 808
E = sum(comb(10, (10 + s) // 2) * comb(6, (6 + s) // 2) * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4)); assert E == 26640
tot = E + 6 * 828 + max(518 + 2178, 738 + 2076); assert tot == 34422 and tot + 184756 == 219178 and 34434 - E - 6 * 828 - 738 == 2088
assert E + 6 * 828 + 672 + 2076 == 34356 and E + 6 * 824 + 738 + 2076 == 34398 and E + 6 * 824 + 672 + 2076 == 34332 and E + 6 * 828 + max(638 + 2178, 738 + 2076) == 34424
print('(4) case (C2a): 828, 508, 588; |E| = %d; the theorem: %d + %d + %d = %d, with 184756: %d; second road 34356; with N\'(X) empty 34398 and 34332; without Fact E16 34424 (all asserted)' % (E, E, 6 * 828, 2814, tot, tot + 184756))
