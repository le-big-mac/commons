r"""R1464: the hand counts of the text, by program (the form of R1264's hc22.py).
(1) |E| for the row (14,6,4).  (2) The list of Lemma P by the 3-split of X (the plain rows from T14's two columns and
the numbers b(r); the five rows of the proof), its largest number.  (3) The weights of Lemma S (2): for A = X u Z of
eighteen elements that is one full group at a level of 5 with one of the five lists of T18's Lemma C18 (5), the sum of
w + 1 over the signings with five equal class sums +-2, for EVERY way to place the four elements of Z in the five
classes; w = the number of signings of six elements with the sum tau = -(the sum on Z).  (4) The sums of the theorem.
usage: hc24.py"""
from math import comb
from itertools import product
def E(a, b, c):
    return sum(comb(a, (a + s) // 2) * comb(b, (b + s) // 2) * comb(c, (c + s) // 2) for s in range(-min(a, b, c), min(a, b, c) + 1, 2) if s != 0)
e = E(14, 6, 4); assert e == 384384 == 2 * (3003 * 15 * 4 + 2002 * 6 * 1)
print('(1) |E| = %d = 2 (C(14,8) C(6,4) C(4,3) + C(14,9) C(6,5) C(4,4)) (asserted)' % e)
T14 = {(14,): (0, 0, 34), (13, 1): (0, 0, 34), (12, 2): (16, 308, 342), (12, 1, 1): (330, 0, 364), (11, 3): (0, 468, 502), (11, 2, 1): (0, 0, 34),
       (10, 4): (12, 240, 274), (10, 3, 1): (276, 0, 310), (10, 2, 2): (436, 160, 614), (9, 5): (52, 570, 604), (9, 4, 1): (254, 0, 288),
       (9, 3, 2): (176, 252, 462), (8, 6): (0, 316, 350), (8, 5, 1): (260, 0, 294), (8, 4, 2): (460, 96, 590), (8, 3, 3): (276, 172, 482),
       (7, 7): (64, 462, 496), (7, 6, 1): (280, 0, 314), (7, 5, 2): (104, 256, 394), (7, 4, 3): (312, 216, 562), (6, 6, 2): (450, 120, 604),
       (6, 5, 3): (260, 232, 526), (6, 4, 4): (494, 72, 600), (5, 5, 4): (338, 192, 564)}
BADN = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 0}
assert max(v[2] for v in T14.values()) == 614
L10 = {(9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 0, 56), (6, 4): (12, 120, 132), (5, 5): (32, 4, 64), (8, 1, 1): (26, 110, 0),
       (7, 2, 1): (0, 110, 0), (6, 3, 1): (24, 110, 0), (5, 4, 1): (20, 110, 0), (6, 2, 2): (38, 110, 88), (5, 3, 2): (28, 110, 32),
       (4, 4, 2): (32, 110, 72), (4, 3, 3): (36, 110, 24)}
print('(2) Lemma P.  (C1) 20 * 580 = %d; (C2a) 2 * (3432 + 34) + 8 * 614 = %d; (C2b) by the 3-split of X:' % (20 * 580, 2 * 3466 + 8 * 614))
assert 2 * 3466 + 8 * 614 == 11844
# the class of ten inside X = (10,2,2): T_10
t10a = 8 * 40 + 2 * 254; assert t10a == 828 and max(v[1] for v in L10.values()) <= 254
T10B = {sp: 20 * v[0] + 2 * v[2] for sp, v in L10.items()}       # 20 for each signing of Z(X_10) (at most o*), 2 m; a signing outside O*(X_10) enters no pair of type B when v_Y > j_10
assert all(v[0] + 2 <= 40 for v in L10.values())
assert T10B[(7, 3)] == 832 and T10B[(6, 2, 2)] == 936
T10B[(7, 3)] = max(8 * 36 + 2 * 56, 20 * 36); assert T10B[(7, 3)] == 720
s622 = {'O(X_6) empty': 20 * 30 + 2 * 80, 'v_Y < j_6': 20 * 30 + 8 * 8 + 2 * 80, 'v_Y >= j_6, not v_6': 20 * 38 + 2 * 32, 'v_Y = v_6': 20 * 30 + 8 * 8 + 2 * 40}
assert s622 == {'O(X_6) empty': 760, 'v_Y < j_6': 824, 'v_Y >= j_6, not v_6': 824, 'v_Y = v_6': 744}
T10B[(6, 2, 2)] = max(s622.values())
t10 = max(t10a, max(T10B.values())); assert t10 == 828 == t10a and max(T10B.values()) == 824
print('    the class of ten of X = (10,2,2): T_10 <= 828 if v_Y <= j_10; if v_Y > j_10, by the 3-split of X_10: ' + ', '.join('%s %d' % (str(sp).replace(' ', ''), T10B[sp]) for sp in sorted(T10B, key=lambda s: -T10B[s])) + '; (6,2,2) by sub-case: %s; so T_10 <= %d' % (s622, t10))
PART3 = {}
for sp in T14:
    if sp == (14,): continue
    m = 1
    for s in sp: m *= BADN[s]
    PART3[sp] = 20 * T14[sp][1] + 2 * m
plain = dict(PART3)
PART3[(10, 2, 2)] = 4 * t10
t8 = max(2 * 70, 8 * 20 + 2 * 24, 8 * 10 + 2 * 70); assert t8 == 220
PART3[(8, 4, 2)] = 12 * t8
t66 = max(2 * 2 * 20 * 20, 20 * 120 + 2 * 2 * 8 * 8, 20 * 80 + 8 * 32 + 2 * 2 * 8 * 20, 8 * 120 + 2 * 2 * 20 * 20); assert t66 == 2656
PART3[(6, 6, 2)] = t66
t6 = max(2 * 20, 2 * 20 + 2 * 8, 2 * 8 + 2 * 20); assert t6 == 56
PART3[(6, 4, 4)] = 36 * t6
PART3[(9, 5)] = 20 * 570 + 2 * 192
def zii(sp): return 0 if len(sp) < 3 else (428 if sp == (10, 2, 2) else T14[sp][0])
CASE = {sp: 20 * zii(sp) + PART3[sp] for sp in PART3}
for sp in sorted(CASE, key=lambda s: -CASE[s]):
    print('    %-9s 20 * %3d + %5d = %5d%s' % (str(sp).replace(' ', ''), zii(sp), PART3[sp], CASE[sp], '' if PART3[sp] == plain[sp] else '   (the plain count, 20 times T14\'s columns + 2 m_X, would be %d)' % (20 * (T14[sp][0] if len(sp) == 3 else 0) + plain[sp])))
top = max(max(CASE.values()), 11600, 11844); assert top == 11896 == CASE[(6, 4, 4)] and CASE[(10, 2, 2)] == 11872 and 20 * 420 + 4 * 824 == 11696
assert 20 * 436 + 4 * t10 == 12032 and 20 * 428 + 4 * (20 * 40 + 2 * 32) == 12016 and 20 * 428 + 4 * (20 * 38 + 8 * 2 + 2 * 32) == 11920 and 20 * 436 + 4 * 864 == 12176     # with T14's 436 for W18's 428; and the cruder counts of the first and third forms of the tests
second = sorted(CASE.values())[-2]; assert second == 11872 == CASE[(10, 2, 2)]
print('    the largest number of Lemma P: %d (X of 3-split (6,4,4)); the next: %d ((10,2,2)); 6 * %d = %d' % (top, second, top, 6 * top))
# Fact II14
sum0 = {}
NN = {2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26}
for sp in T14:
    if len(sp) == 3:
        a, r = sp[0], sp[1] + sp[2]; sum0[sp] = NN[r] * comb(a, a // 2)
assert max(sum0.values()) == 1848 and 1848 + 494 == 2342 <= 3432
print('    Fact II14: for three classes at most %d signings of sum 0 in II(X), and |II(X)| <= %d + 494 = %d (asserted)' % (max(sum0.values()), max(sum0.values()), 2342))
# (3) the weights
def wplus(tau): return comb(6, (6 + tau) // 2) + 1
assert [wplus(t) for t in (0, 2, -2, 4, -4)] == [21, 16, 16, 7, 7]
best = {}
for sizes, extra in (((4, 4, 4, 4, 2), 32), ((6, 4, 4, 2, 2), 32), ((6, 6, 2, 2, 2), 32), ((8, 4, 2, 2, 2), 32), ((10, 2, 2, 2, 2), 64)):
    k = [(s - 2) // 2 for s in sizes]               # the number of signs -u in a class of sum 2u
    npure = 2
    for s, kk in zip(sizes, k): npure *= comb(s, kk)
    res = []
    for z in product(*[range(0, min(4, s) + 1) for s in sizes]):
        if sum(z) != 4: continue
        tot = 0
        for mm in product(*[range(0, min(zc, kc) + 1) for zc, kc in zip(z, k)]):
            ways = 1
            for s, kc, zc, mc in zip(sizes, k, z, mm): ways *= comb(zc, mc) * comb(s - zc, kc - mc)
            tot += ways * wplus(4 - 2 * sum(mm))       # the sum on Z is u (4 - 2m); w depends on |tau| only
        res.append((2 * tot, z))
    res.sort(reverse=True); best[sizes] = (res[0][0], extra, npure)
    print('(3) A one full group %s at 5: %d signings with five equal sums +-2; %d places of Z; the largest sum of w + 1: %d (Z by classes %s), the next %d %s, the least %d; with 21 * %d for the others: W+(A) <= %d'
          % (str(sizes).replace(' ', ''), npure, len(res), res[0][0], res[0][1], res[1][0], res[1][1], res[-1][0], extra, res[0][0] + 21 * extra))
assert [best[s][2] for s in best] == [512, 480, 450, 448, 420]
wheavy = max(v[0] + 21 * v[1] for v in best.values())
wp = max(wheavy, 21 * 456, 21 * 288)
assert wp == 9576 and wheavy == 9024
print('    so W+(A) <= max(%d, 21 * 456 = %d, 21 * 288 = %d) = %d; the Rules have 21 * 544 = %d' % (wheavy, 21 * 456, 21 * 288, wp, 21 * 544))
# (4) the sums
F0 = comb(24, 12); assert F0 == 2704156
goal = 501954; assert 3206110 - F0 == goal
rows = [('Lemma III with Lemma S (1) and the two numbers 544 and 2178 (the Rules\' 13602)', 6 * top, 21 * 544 + 2178, 30928),
        ('THE THEOREM: Lemma III with Lemma S (2)', 6 * top, wp + 2178, 30928),
        ('B not heavy (H24\'s Statement 6), T22\'s Remark P146\' (6 * 14216 for III minus F_0), Lemma S (1)', 6 * 14216, 21 * 544 + 2178, 17440),
        ('B not heavy (H24\'s Statement 6), Lemma S (1)', 6 * top, 21 * 544 + 2178, 17440),
        ('B not heavy, Lemma S (2)', 6 * top, wp + 2178, 17440)]
assert 21 * 544 + 2178 == 13602
for name, iii, sp, npb in rows:
    tot = e + iii + sp + npb
    assert tot <= goal
    print('(4) %-100s %d + %d + %d + %d = %d outside F_0, %d bad signings, %d below 3206110' % (name, e, iii, sp, npb, tot, F0 + tot, goal - tot))
print('    the row stays closed with the Rules\' S\' as long as the pairs number at most %d, and with Lemma S (2) at most %d' % ((goal - e - 13602 - 30928) // 6, (goal - e - wp - 2178 - 30928) // 6))
print('    the best multiset known of the row has 3196396 bad signings, %d outside F_0' % (3196396 - F0))
