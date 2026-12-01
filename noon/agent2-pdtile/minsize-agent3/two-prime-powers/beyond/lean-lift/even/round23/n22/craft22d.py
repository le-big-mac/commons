"""N22, after the referee's report: built multisets, each count asserted.
(1) Z_77: one full group (4,4,4,4,2,2,2) at 7 and (2^11) at 11: |N'| = (a) = 514 (the report's change 1).
(2) the referee's two multisets on Z_1925 (its change 5): |N'| = 7522 under (10,4,4,2,2), 7134 under (10,6,2,2,2).
(3) Z_25: (10,4,4,2,2) and (10,6,2,2,2) with the class of ten (2,2,2,2,2) modulo 25: T(B, i) has 288, 320 signings.
(4) the referee's offer 6: (a) for the five structures of (A7) with (2^11) at 11, on Z_77: 514, 482, 452, 450, 422;
    with (6,4,4,4,4) at 5 on Z_385: 8206, 8174, 8144, 8142, 8114; without 11, on Z_35: 8204, 8172.
(5) the coordinator's two multisets of eleven pairs: all bad signings on Z_8505 and on Z_93555, and |N'|."""
import random
from collections import Counter
import cnt22, build22
rng = random.Random(61)
def cl(B, q): return tuple(sorted(Counter(b % q for b in B).values(), reverse=True))
SEVEN = [(4, 4, 4, 4, 2, 2, 2), (6, 4, 4, 2, 2, 2, 2), (6, 6, 2, 2, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2)]
P7 = [512, 480, 450, 448, 420]
# (1) and (4) on Z_77
for s, p in zip(SEVEN, P7):
    for k in range(3 if s == SEVEN[0] else 2):
        B, n = build22.build([build22.from_sizes(s, 7, rng), build22.from_sizes((2,) * 11, 11, rng)], [7, 11])
        res, bs = cnt22.analyse(B, n); assert res['Nprime'] == res['a'] == p + 2 and res['pure7'] == p, (B, res)
        print('Z_77, 7: %s, 11: (2^11): |N\'| = (a) = %d (asserted)  B = %s' % (s, res['a'], B), flush=True)
# (4) on Z_385 and Z_35
for s, p in zip(SEVEN, P7):
    B, n = build22.build([build22.from_sizes((6, 4, 4, 4, 4), 5, rng), build22.from_sizes(s, 7, rng), build22.from_sizes((2,) * 11, 11, rng)], [5, 7, 11])
    res, bs = cnt22.analyse(B, n); assert res['Nprime'] == 7692 + p + 2, (B, res)
    print('Z_385, 5: (6,4,4,4,4), 7: %s, 11: (2^11): |N\'| = %d (asserted)  B = %s' % (s, res['Nprime'], B), flush=True)
for s, p in zip(SEVEN[:2], P7[:2]):
    B, n = build22.build([build22.from_sizes((6, 4, 4, 4, 4), 5, rng), build22.from_sizes(s, 7, rng)], [5, 7])
    res, bs = cnt22.analyse(B, n); assert res['Nprime'] == 7692 + p, (B, res)
    print('Z_35, 5: (6,4,4,4,4), 7: %s: |N\'| = %d (asserted)  B = %s' % (s, res['Nprime'], B), flush=True)
# (2) the referee's multisets
R1 = [81, 181, 214, 264, 287, 287, 312, 358, 603, 889, 915, 923, 987, 1063, 1088, 1158, 1240, 1514, 1518, 1828, 1843, 1873]
R2 = [21, 92, 124, 207, 299, 390, 507, 590, 702, 917, 946, 990, 1222, 1278, 1290, 1427, 1440, 1490, 1547, 1603, 1612, 1887]
for B, want, lst in ((R1, 7522, (10, 4, 4, 2, 2)), (R2, 7134, (10, 6, 2, 2, 2))):
    res, bs = cnt22.analyse(B, 1925); assert res['Nprime'] == want and cl(B, 5) == lst, (res, cl(B, 5))
    print('the referee\'s multiset on Z_1925, classes modulo 5 %s, modulo 7 %s, modulo 11 %s: |N\'| = %d (asserted), pure5 = %d, (a) = %d  B = %s' % (cl(B, 5), cl(B, 7), cl(B, 11), res['Nprime'], res['pure5'], res['a'], B), flush=True)
# (3) Z_25
ten = [0 + 5 * t for t in range(5) for _ in range(2)]
B = sorted(ten + [1 + 5 * 2] * 4 + [2 + 5 * 1] * 4 + [3 + 5 * 0] * 2 + [4 + 5 * 3] * 2)
res, bs = cnt22.analyse(B, 25); assert res['pure5'] == 6720 + 288 and cl(B, 5) == (10, 4, 4, 2, 2), res
print('Z_25, (10,4,4,2,2) with the class of ten (2,2,2,2,2) modulo 25: 6720 + 288 = %d signings outside sum 0 bad at a power of 5 (asserted)  B = %s' % (res['pure5'], B))
B = sorted(ten + [1 + 5 * 2] * 6 + [2 + 5 * 1] * 2 + [3 + 5 * 0] * 2 + [4 + 5 * 3] * 2)
res, bs = cnt22.analyse(B, 25); assert res['pure5'] == 6300 + 320 and cl(B, 5) == (10, 6, 2, 2, 2), res
print('Z_25, (10,6,2,2,2) with the class of ten (2,2,2,2,2) modulo 25: 6300 + 320 = %d signings outside sum 0 bad at a power of 5 (asserted)  B = %s' % (res['pure5'], B), flush=True)
# (5) the coordinator's multisets
P1 = [866, 2015, 2473, 2891, 4187, 5553, 5765, 6395, 6929, 7997, 8279]
P2 = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
for P, n, want, np_ in ((P1, 8505, 836928, 8204), (P2, 93555, 836930, 8206)):
    B = sorted(P + P); c = cnt22.count_all(B, n); v = cnt22.nprime(B, n)
    assert c == want and v == np_, (c, v)
    print('the coordinator\'s eleven pairs on Z_%d: all bad signings %d (asserted), |N\'| = %d (asserted); classes modulo 5 %s, modulo 7 %s%s  pairs at %s' % (n, c, v, cl(B, 5), cl(B, 7), (', modulo 11 %s' % (cl(B, 11),)) if n % 11 == 0 else '', P), flush=True)
assert sorted(x % 8505 for x in P2) == sorted(P1)
print('the pairs on Z_93555 reduced modulo 8505 are the pairs on Z_8505 (asserted)')
print('all asserted')
