"""R1264: (1) the weights of Lemma B22 (2) by brute force: for A = sixteen elements that are one full group (4,4,4,2,2),
(6,4,2,2,2), (8,2,2,2,2), the signings with five equal class sums 2u (u = +1, -1), and for every way to place the four
elements of Z in the classes, the sum of w(tau) + 1, tau = minus the sum of the signs on Z, w = C(6, (6 + tau)/2).
(2) the sums of Lemma A22's case list and of Theorem R1264 (asserted)."""
import itertools
from math import comb
W6 = {0: 20, 2: 15, -2: 15, 4: 6, -4: 6}
def weights(sizes):
    best = {}
    cls = []; k = 0
    for s in sizes: cls.append(list(range(k, k + s))); k += s
    per_class = {}
    for u in (1, -1):
        opts = []
        for c in cls:
            # signings of the class with sum 2u: (len + 2u)/2 signs +
            npos = (len(c) + 2 * u) // 2
            opts.append([frozenset(p) for p in itertools.combinations(c, npos)])
        per_class[u] = [dict(zip(range(16), [1 if i in pos else -1 for i in range(16)])) for pos in (frozenset().union(*t) for t in itertools.product(*opts))]
    n_sign = sum(len(v) for v in per_class.values())
    for z in itertools.product(*[range(min(4, s) + 1) for s in sizes]):
        if sum(z) != 4: continue
        Z = [c[i] for c, zt in zip(cls, z) for i in range(zt)]
        tot = 0
        for u in (1, -1):
            for sg in per_class[u]:
                tau = -sum(sg[i] for i in Z); tot += W6[tau] + 1
        best[z] = tot
    return n_sign, best
out = {}
for sizes in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    n_sign, best = weights(sizes)
    top = max(best.values()); arg = [z for z, v in best.items() if v == top]
    out[sizes] = top
    print('one full group %s: %d signings with five equal sums +-2; the largest sum of w + 1 over the %d places of Z is %d, at %s; the least is %d' % (sizes, n_sign, len(best), top, arg, min(best.values())))
assert out[(4, 4, 4, 2, 2)] == 2048 and out[(6, 4, 2, 2, 2)] <= 2310 and out[(8, 2, 2, 2, 2)] <= 2310
m5 = max(out.values())
print('W+(A) at most: N_5 empty: 118 * 21 = %d; one of the three full groups: %d + 8 * 21 = %d; the other structures: 78 * 21 = %d' % (118 * 21, m5, m5 + 168, 78 * 21))
assert max(118 * 21, m5 + 168, 78 * 21) == 2478
print('with Remark N16\' (96 for 118): max(%d, %d) = %d' % (96 * 21, m5 + 168, max(96 * 21, m5 + 168)))
# (2)
E = sum(comb(12, (12 + s) // 2) * comb(6, (6 + s) // 2) * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4))
assert E == 100980 and comb(22, 11) == 705432 and 836930 - 705432 == 131498
T12 = {(11, 1): (0, 0), (10, 2): (4, 80), (9, 3): (0, 126), (8, 4): (0, 48), (7, 5): (16, 128), (6, 6): (0, 84),
       (10, 1, 1): (92, 0), (9, 2, 1): (0, 0), (8, 3, 1): (78, 0), (8, 2, 2): (114, 32), (7, 4, 1): (70, 0), (7, 3, 2): (26, 72),
       (6, 5, 1): (80, 0), (6, 4, 2): (120, 24), (6, 3, 3): (78, 48), (5, 5, 2): (32, 64), (5, 4, 3): (80, 60), (4, 4, 4): (130, 0)}
BADN = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344}
rows = {}
for sp, (a, b) in T12.items():
    m = 1
    for s in sp: m *= BADN[s]
    rows[sp] = (a + b, m, 20 * (a + b) + 2 * m)
special = {(8, 2, 2): max(2280 + 560, 2280 + 640 + 192, 2280 + 256 + 560, 2280 + 320 + 320), (6, 4, 2): max(2400 + 480, 2400 + 480 + 192, 2400 + 192 + 480),
           (7, 5): max(320 + 336 + 20 * 56 + 8 * 72, 20 * 144 + 112)}
assert special == {(8, 2, 2): 3112, (6, 4, 2): 3072, (7, 5): 2992}
print('case (C2b), by the 3-split of X: |O*| at most, m_X, 20 |O*| + 2 m_X, and the number of the lemma:')
for sp, (o, m, c) in rows.items():
    print('  %-10s %4d %5d %5d   %5d' % (sp, o, m, c, special.get(sp, c)))
top2b = max(special.get(sp, c) for sp, (o, m, c) in rows.items())
others = max(c for sp, (o, m, c) in rows.items() if sp not in special)
C1 = 20 * 146; C2a = 2 * (924 + 8) + 8 * 154
print('(C1) %d, (C2a) %d, (C2b) %d (the largest of the fifteen rows by the plain count: %d)' % (C1, C2a, top2b, others))
assert (C1, C2a, top2b, others) == (2920, 3096, 3112, 3032)
P = max(C1, C2a, top2b); assert P == 3112
row = E + 6 * P + (2478 + 544) + 8206
print('Theorem R1264: %d + %d + %d + %d = %d outside F_0, %d bad signings; 836930 - that = %d' % (E, 6 * P, 2478 + 544, 8206, row, row + 705432, 836930 - row - 705432))
assert row == 130880 and 131498 - row == 618
print('with the Rules\' 3400 for S\': %d (to spare: %d); not heavy (7998): %d; with Remark N16\': %d' % (E + 6 * P + 3400 + 8206, 131498 - (E + 6 * P + 3400 + 8206), E + 6 * P + 3022 + 7998, E + 6 * P + max(96 * 21, m5 + 168) + 544 + 8206))
# the Rules' number for S' (T20's (R4) with Remark R4')
NP18, NP16, NP10 = 544, 136, 2
tX = NP18 * NP16 // 2; uX = min(tX, NP18 * 6, NP16 * 20); tY = NP18 * NP10 // 2; uY = min(tY, NP18 * 6, NP10 * 924); tZ = NP16 * NP10 // 2; uZ = min(tZ, NP16 * 20, NP10 * 924)
r4 = min(tX + uY + uZ, tY + uX + uZ, tZ + uX + uY); print('(R4) with Remark R4\' for (12,6,4): %d' % r4); assert r4 == 3400 == 21 * 136 + 544
