"""R16a: the arithmetic of the statements (no counting of signings).  Every line is ASSERTED.
 (a) Lemma W20: T16's two columns (typed from the table of its Theorem A16) and T12's (from the table of its Theorem A);
 (b) Fact E20: the structures of a level of 7, 11, 13, 17, 19 for twenty elements, by enumeration of the size lists;
 (c) Fact E18+: the structures of a level of 11 and 13 for eighteen elements with their sums;
 (d) Lemma N20h: the numbers of signings with five equal sums; (e) Theorem R20."""
from math import comb
from itertools import combinations_with_replacement as cwr
def parts(total, k, allowed):
    """multisets of k sizes from `allowed` adding up to total"""
    return [c for c in cwr(sorted(allowed, reverse=True), k) if sum(c) == total]
# (a) T16's table: 3-split: (II outside F0, III outside F0); two classes: II lies in N' (None)
T16 = {(16,): (0, 0), (15, 1): (0, 0), (14, 2): (None, 1228), (13, 3): (0, 1886), (12, 4): (None, 924), (11, 5): (None, 2092), (10, 6): (None, 1384), (9, 7): (None, 2028),
       (8, 8): (None, 1184), (14, 1, 1): (1202, 0), (13, 2, 1): (0, 0), (12, 3, 1): (990, 0), (12, 2, 2): ('1618*', '584*'), (11, 4, 1): (932, 0), (11, 3, 2): (694, 936),
       (10, 5, 1): (920, 0), (10, 4, 2): (1728, 480), (10, 3, 3): (990, 664), (9, 6, 1): (1016, 0), (9, 5, 2): (368, 1140), (9, 4, 3): (1136, 756), (8, 7, 1): (910, 0),
       (8, 6, 2): (1720, 448), (8, 5, 3): (920, 828), (8, 4, 4): (1880, 288), (7, 7, 2): (338, 924), (7, 6, 3): (936, 832), (7, 5, 4): (1038, 768), (6, 6, 4): ('1872 + 18', 336),
       (6, 5, 5): (1012, 768)}
assert len(T16) == 30 and all(sum(k) == 16 for k in T16)
T12 = {(12,): (0, 0), (11, 1): (0, 0), (10, 2): (4, 80), (9, 3): (0, 126), (8, 4): (0, 48), (7, 5): (16, 128), (6, 6): (0, 84), (10, 1, 1): (92, 0), (9, 2, 1): (0, 0), (8, 3, 1): (78, 0),
       (8, 2, 2): (114, 32), (7, 4, 1): (70, 0), (7, 3, 2): (26, 72), (6, 5, 1): (80, 0), (6, 4, 2): (120, 24), (6, 3, 3): (78, 48), (5, 5, 2): (32, 64), (5, 4, 3): (80, 60), (4, 4, 4): (130, 0)}
assert len(T12) == 19 and all(sum(k) == 12 for k in T12)
x12 = max((v[1] if len(k) == 2 else v[0] + v[1]) for k, v in T12.items()); assert x12 == 146
XW = {}
for k, v in T16.items():
    if k == (12, 2, 2): XW[k] = 2 * comb(12, 7) + 34 + 4 * x12
    elif k == (6, 6, 4): XW[k] = 2 * 15 * 15 * 4 + 2 * 6 * 6 + 336          # + s_C
    elif len(k) <= 2: XW[k] = v[1]
    else: XW[k] = v[0] + v[1]
assert 2 * comb(12, 7) == 1584 and XW[(12, 2, 2)] == 2202 and XW[(6, 6, 4)] == 2208 and XW[(10, 4, 2)] == 2208
top = sorted(XW.items(), key=lambda kv: -kv[1])[:8]
assert max(XW.values()) == 2208 and [k for k in XW if XW[k] == 2208] == [(10, 4, 2), (6, 6, 4)]
print('Lemma W20: the numbers X_W by the 3-split of C, largest first: %s ; (6,6,4) is 2208 + s_C, s_C <= 18' % top)
print('   T12: the largest number for a class of twelve (III for two classes, II + III for three): %d ; (12,2,2): 1584 + 34 + 4*146 = %d' % (x12, XW[(12, 2, 2)]))
# (b) Fact E20, kind 7: structures of a level of 7 with a signing outside F0 bad at 7^l
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
k7 = {}
for g in range(14, 21, 2):                     # one full group of even sizes, common sum +-2, R others of sum 0
    for sz in parts(g, 7, range(2, 9, 2)):
        v = 2 * Z(20 - g)
        for r in sz: v *= comb(r, (r + 2) // 2)
        k7[(sz, 20 - g)] = v
for g1 in range(7, 14, 2):                     # two full groups of odd sizes, common sums +-1 equal, R others
    for g2 in range(7, g1 + 1, 2):
        if g1 + g2 > 20: continue
        for s1 in parts(g1, 7, range(1, 9, 2)):
            for s2 in parts(g2, 7, range(1, 9, 2)):
                v = 2 * Z(20 - g1 - g2)
                for r in s1 + s2: v *= comb(r, (r + 1) // 2)
                k7[(s1, s2, 20 - g1 - g2)] = v
m7 = max(k7.values()); assert m7 == 128 and [k for k in k7 if k7[k] == 128] == [((4, 4, 4, 2, 2, 2, 2), 0)]
assert max(max(k[0]) if len(k) == 2 else max(max(k[0]), max(k[1])) for k in k7) == 8
print('Fact E20, kind 7: %d structures; the largest numbers: %s ; every class of a full group has at most 8 elements' % (len(k7), sorted(k7.items(), key=lambda kv: -kv[1])[:6]))
# kinds 11 and 13 for twenty: subclass sizes r with the number n(r) of patterns of T given v, and the sums of T in units of v
def kinds(m, q, nT, sT, omega, sO, maxR):
    """structures (sizes of G with at least one 1; R outside) with their largest number 2 * prod n(r) * W(R) and their sums"""
    out = {}
    for R in range(0, maxR + 1):
        g = m - R
        if g < q: continue
        if R and R not in omega: continue
        for sz in parts(g, q, [1] + list(nT)):
            if 1 not in sz: continue
            v = 2 * (omega[R] if R else 1)
            for r in sz:
                if r > 1: v *= nT[r]
            sums = {sz.count(1)}
            for r in sz:
                if r > 1: sums = {a + b for a in sums for b in sT[r]}
            sums = {a + b for a in sums for b in (sO[R] if R else (0,))}
            sums = {a for a in sums if a % 2 == 0 and a != 0 and abs(a) <= m}
            if v and sums: out[(sz, R)] = (v, tuple(sorted(sums)))
    return out
# twenty, kind 11 (e'' a power of 7): T of r: r = 3, 5, 7, 9: sum v (3, 10, 35, 126 patterns); 6: -6v (1); 8: 8v or -6v (3); 10: 8v or -6v (11, R10's Fact O)
n11 = {3: 3, 5: 10, 6: 1, 7: 35, 8: 3, 9: 126, 10: 10}; s11 = {3: (1,), 5: (1,), 6: (-6,), 7: (1,), 8: (8, -6), 9: (1,), 10: (8, -6)}
om11 = {2: 2, 4: 6, 6: 20, 8: 70, 7: 2, 9: 6}; so11 = {2: (0,), 4: (0,), 6: (0,), 8: (0,), 7: (7, -7), 9: (7, -7)}
k11 = kinds(20, 11, n11, s11, om11, so11, 9)
assert max(v[0] for v in k11.values()) == 20 and min(k[0].count(1) for k in k11) == 8 and [k for k in k11 if k[0].count(1) == 8] == [((6, 3, 3) + (1,) * 8, 0)]
print('Fact E20, kind 11: %s' % sorted(((k, v) for k, v in k11.items()), key=lambda kv: -kv[1][0]))
n13 = {3: 3, 5: 10, 6: 1, 7: 35, 8: 3}; s13 = {3: (1,), 5: (1,), 6: (-6,), 7: (1,), 8: (8, -6)}
om13 = {2: 2, 4: 6, 6: 20, 7: 2}; so13 = {2: (0,), 4: (0,), 6: (0,), 7: (7, -7)}
k13 = kinds(20, 13, n13, s13, om13, so13, 7)
assert max(v[0] for v in k13.values()) == 6 and min(k[0].count(1) for k in k13) == 11
print('Fact E20, kind 13: %s' % sorted(((k, v) for k, v in k13.items()), key=lambda kv: -kv[1][0]))
assert [32328 + x for x in (2048, 1928, 1920, 1808, 1904, 1842, 2076)] == [34376, 34256, 34248, 34136, 34232, 34170, 34404] and 22880 + 4 * 2160 + 544 + 2178 == 34242 and 22880 + 8832 + 544 == 32256
assert max(128, 20 + 6) == 128 and 4 * 18 + 64 + 2178 <= 2722 and 1680 + 480 == 2160 and 22880 + 8832 + 72 + 518 + 2132 == 34434
# kinds 17 and 19 for twenty: sizes 1 or r >= 3 with r = 3 (sum v), no r = 2, 4; R not 1, 3
k17 = kinds(20, 17, {3: 3}, {3: (1,)}, {2: 2}, {2: (0,)}, 3); k19 = kinds(20, 19, {3: 3}, {3: (1,)}, {}, {}, 1)
assert not k17 and not k19
print('Fact E20, kinds 17 and 19: none (asserted)')
# (c) Fact E18+: eighteen elements, kinds 11 and 13
n11e = {3: 3, 5: 10, 6: 1, 7: 35, 8: 3}; s11e = {3: (1,), 5: (1,), 6: (-6,), 7: (1,), 8: (8, -6)}
k11e = kinds(18, 11, n11e, s11e, {2: 2, 4: 6, 6: 20, 7: 2}, {2: (0,), 4: (0,), 6: (0,), 7: (7, -7)}, 7)
assert set(abs(a) for v in k11e.values() for a in v[1]) == {4, 18}
k13e = kinds(18, 13, {3: 3, 5: 10, 6: 1}, {3: (1,), 5: (1,), 6: (-6,)}, {2: 2, 4: 6}, {2: (0,), 4: (0,)}, 5)
assert list(k13e) == [((6,) + (1,) * 12, 0)] and k13e[((6,) + (1,) * 12, 0)][1] == (6,)
print('Fact E18+: kind 11: %s ; kind 13: %s ; the sums 14 / 4, 18 / 6 are different (asserted)' % (sorted(k11e.items()), sorted(k13e.items())))
# (d) five equal sums
def pure(sz):
    tot = 0
    for s in range(-min(sz), min(sz) + 1):
        if s == 0 or (s - sz[0]) % 2: continue
        v = 1
        for r in sz: v *= comb(r, (r + s) // 2)
        tot += v
    return tot
H8 = [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2), (8, 6, 2, 2, 2)]
assert [pure(s) for s in H8] == [2050, 1920, 1800, 1792, 1680] and [pure(s) + 128 for s in H8] == [2178, 2048, 1928, 1920, 1808]
assert [pure(s) for s in [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]] == [512, 480, 450, 448, 420]
print('Lemma N20h: five equal sums not 0: %s ; with 128: %s' % ([pure(s) for s in H8], [pure(s) + 128 for s in H8]))
# (e) Theorem R20
assert 2 * comb(16, 9) == 22880 and comb(20, 10) == 184756 and 219190 - 184756 == 34434
assert 22880 + 4 * 2208 + 544 + 2178 == 34434 and 4 * 18 + 68 + 2178 <= 544 + 2178 and 22880 + 4 * 2226 + 544 == 32328
assert 22880 + 4 * 2226 + 544 + 2048 == 34376 and 34434 - 32328 == 2106 and 484 + 34 == 518
print('Theorem R20: 22880 + 4*2208 + 544 + 2178 = 34434 ; in general 22880 + 4*2226 + 544 = 32328 plus |N\'(B)| ; closed if |N\'(B)| <= 2106 ; (6,4,4,4,2): 34376')
print('all assertions passed')
