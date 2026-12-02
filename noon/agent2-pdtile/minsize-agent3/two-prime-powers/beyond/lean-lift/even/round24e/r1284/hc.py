"""R1284: the arithmetic of the proofs, formed again and asserted (no count of signings here).
usage: hc.py"""
from math import comb
from itertools import product

# |E| and the signings of sum 0
E = sum(comb(12, (12 + s) // 2) * comb(8, (8 + s) // 2) * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4))
assert E == 382536 == 2 * (792 * 56 * 4 + 495 * 28 * 1)
F0 = comb(24, 12); assert F0 == 2704156
TARGET = 3206110 - F0; assert TARGET == 501954
print('|E| = %d; C(24,12) = %d; the number to reach outside F_0: %d' % (E, F0, TARGET))

# T12's Theorem A, the two columns
T12 = {(12,): (0, 0), (11, 1): (0, 0), (10, 2): (4, 80), (9, 3): (0, 126), (8, 4): (0, 48), (7, 5): (16, 128), (6, 6): (0, 84),
       (10, 1, 1): (92, 0), (9, 2, 1): (0, 0), (8, 3, 1): (78, 0), (8, 2, 2): (114, 32), (7, 4, 1): (70, 0), (7, 3, 2): (26, 72),
       (6, 5, 1): (80, 0), (6, 4, 2): (120, 24), (6, 3, 3): (78, 48), (5, 5, 2): (32, 64), (5, 4, 3): (80, 60), (4, 4, 4): (130, 0)}
assert len(T12) == 19
aX = {sp: a + b for sp, (a, b) in T12.items()}
assert max(aX.values()) == 146 == aX[(8, 2, 2)]
NB = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344}

# (C1)
assert 70 * 146 == 10220
# (C2): o*924 + z*146, by the 3-split of Y
o = {(4, 2, 2): 8, (6, 2): 4, (5, 3): 8, (4, 3, 1): 6, (3, 3, 2): 6}
z = {(4, 2, 2): 24, (6, 2): 16, (5, 3): 6, (4, 3, 1): 0, (3, 3, 2): 4}
C2 = {sp: o[sp] * 924 + z[sp] * 146 for sp in o}; C2[(6, 1, 1)] = 8 * 924
assert C2 == {(4, 2, 2): 10896, (6, 2): 6032, (5, 3): 8268, (6, 1, 1): 7392, (4, 3, 1): 5544, (3, 3, 2): 6128}
# for (6,1,1): o*924 + M*146 with o + M <= 8 is largest at o = 8
assert max(oo * 924 + (8 - oo) * 146 for oo in range(9)) == 7392
print('(C2):', C2, 'plus 32 n\'')
# (C3): 8 m_X + 70 a_X
C3 = {}
for sp in T12:
    if len(sp) == 1: continue
    m = 1
    for c in sp: m *= NB[c]
    C3[sp] = 8 * m + 70 * aX[sp]
print('(C3), crude 8 m_X + 70 a_X:', dict(sorted(C3.items(), key=lambda kv: -kv[1])))
assert sorted(sp for sp, v in C3.items() if v > 10828) == [(6, 4, 2), (7, 5), (8, 2, 2)]
assert (C3[(8, 2, 2)], C3[(6, 4, 2)], C3[(7, 5)]) == (12716, 12192, 11872)
assert C3[(4, 4, 4)] == 10828 and C3[(5, 4, 3)] == 10568 and C3[(10, 2)] == 10552 and C3[(9, 3)] == 10356 and C3[(6, 6)] == 9752 and C3[(6, 3, 3)] == 9524
assert C3[(7, 3, 2)] == 7756 and C3[(5, 5, 2)] == 7744 and C3[(8, 4)] == 7104 and C3[(10, 1, 1)] == 6440 and C3[(6, 5, 1)] == 5600 and C3[(8, 3, 1)] == 5460 and C3[(7, 4, 1)] == 4900
assert C3[(11, 1)] == 0 and C3[(9, 2, 1)] == 0
MY = {(4, 2, 2): 24, (6, 2): 40, (5, 3): 6, (4, 3, 1): 0, (3, 3, 2): 4}
# (8,2,2)
assert 114 * 70 == 7980 and 7980 + 8 * 4 * 70 == 10220
assert 114 * 70 + 32 * 70 + 8 * 4 * 24 == 10988
s822 = {sp: 7980 + 32 * MY[sp] + o[sp] * 280 for sp in MY}; s822[(6, 1, 1)] = max(7980 + 32 * (8 - oo) + 280 * oo for oo in range(9))
assert s822 == {(4, 2, 2): 10988, (6, 2): 10380, (5, 3): 10412, (6, 1, 1): 10220, (4, 3, 1): 9660, (3, 3, 2): 9788}
# (6,4,2)
assert 120 * 70 == 8400 and 8400 + 8 * 12 * 20 == 10320 and 8400 + 24 * 70 + 8 * 12 * 8 == 10848
s642 = {sp: 8400 + 24 * MY[sp] + o[sp] * 240 for sp in MY}; s642[(6, 1, 1)] = max(8400 + 24 * (8 - oo) + 240 * oo for oo in range(9))
assert s642 == {(4, 2, 2): 10896, (6, 2): 10320, (5, 3): 10464, (6, 1, 1): 10320, (4, 3, 1): 9840, (3, 3, 2): 9936}
# (7,5)
assert (16 + 2 * 28) * 70 + 8 * 2 * 28 == 5488 and 144 * 70 == 10080
s75 = {sp: min(10080, 72 * 70 + 168 * MY[sp]) + 168 * o[sp] for sp in MY}; s75[(6, 1, 1)] = max(5040 + 168 * (8 - oo) + 168 * oo for oo in range(9))
assert s75 == {(4, 2, 2): 10416, (6, 2): 10752, (5, 3): 7392, (6, 1, 1): 6384, (4, 3, 1): 6048, (3, 3, 2): 6720}
print('(8,2,2):', s822); print('(6,4,2):', s642); print('(7,5) (as returned):', s75)
# (C3')
assert 2 * (924 + 8) + 4 * 584 + 4 * 146 + 24 * 8 == 4976
# the lemma
assert max(10220 + 24 * 8, 10896 + 32 * 8, 10988, 4976) == 11152
assert 6 * 11152 == 66912 and 6 * 10988 == 65928 and 6 * 10896 == 65376

# S'
assert 136 * 8 // 2 == 544 and 136 * 70 == 9520 and 8 * 924 == 7392 and 8 * comb(12, 7) == 6336 and 6 * 924 == 5544
assert 544 + 9520 + 7392 == 17456 and 544 + 9520 + 6336 == 16400
# the weights of Lemma S1284+: one full group at the first live level of 5 of X u Z (sixteen elements)
w = {0: 28, 1: 56, 2: 70, 3: 56}


def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r


def weight_of(polys):
    r = [1]
    for p in polys: r = poly_mul(r, p)
    assert len(r) <= 4 or all(c == 0 for c in r[4:])
    return sum(w[m] * c for m, c in enumerate(r) if c)

best = {}
# (4,4,4,2,2): one sign -u in each class of four; p, q, r elements of Z in the classes of four
vals = {}
for p, q, r in product(range(5), repeat=3):
    if p + q + r > 4: continue
    vals[(p, q, r)] = weight_of([[4 - t, t] for t in (p, q, r)])
best['(4,4,4,2,2)'] = max(vals.values()); assert best['(4,4,4,2,2)'] == 3584 == vals[(4, 0, 0)]
assert sum(1 for v in vals.values() if v == 3584) == 3
# (6,4,2,2,2): two signs -u in the class of six, one in the class of four
vals = {}
for p, q in product(range(5), repeat=2):
    if p + q > 4: continue
    vals[(p, q)] = weight_of([[comb(6 - p, 2), p * (6 - p), comb(p, 2)], [4 - q, q]])
best['(6,4,2,2,2)'] = max(vals.values()); assert best['(6,4,2,2,2)'] == 3584 == vals[(4, 0)]
assert sum(1 for v in vals.values() if v == 3584) == 1
# (8,2,2,2,2): three signs -u in the class of eight
vals = {p: weight_of([[comb(p, k) * comb(8 - p, 3 - k) for k in range(4)]]) for p in range(5)}
best['(8,2,2,2,2)'] = max(vals.values()); assert best['(8,2,2,2,2)'] == 3360 == vals[4]
print('weights of N_5 for each sign u, largest over the places of Z:', best)
assert 2 * 3584 + 8 * 70 == 7728 and 2 * 3360 + 560 == 7280 and (70 + 8) * 70 == 5460 and 118 * 70 == 8260 and 96 * 70 == 6720
assert 544 + 8260 + 6336 == 15140 and 544 + 7728 + 6336 == 14608

# the theorem
for name, III, S in (('Theorem R1284', 66912, 16400), ('(V1)', 66912, 17456), ('(V2) N\'(X) empty', 65928, 16400), ('(V4)', 66912, 15140), ('(V4) with Remark N16\'', 66912, 14608)):
    tot = E + III + S + 30928
    assert tot <= TARGET
    print('%s: %d + %d + %d + 30928 = %d outside F_0, %d below %d; in all %d' % (name, E, III, S, tot, TARGET - tot, TARGET, F0 + tot))
assert E + 66912 + 16400 + 30928 == 496776 and E + 66912 + 17456 + 30928 == 497832
assert E + 66912 + 16400 + 17440 == 483288
print('B not heavy (17440): %d' % (E + 66912 + 16400 + 17440))
# the sums of Remark L and of part 6
assert 3187820 - 3186660 == 1160 and 3206110 - 3187820 == 18290 and 3187820 - F0 == 483664 and 3187812 - F0 == 483656 and 3186660 - F0 == 482504
assert 382536 + 65376 + 7200 + 27392 == 482504 and 382536 + 65376 + 7200 + 28552 == 483664
assert 7200 + 28552 == 35752 and 16400 + 30928 == 47328 and 16400 + 28552 == 44952 and 14608 + 28552 == 43160 and 8 * 144 == 1152
assert 382536 + 6 * 11180 + 16400 + 30928 == 496944 and 6 * 11180 == 67080 and 10988 + 192 == 11180
assert 382536 + 66912 + 16400 + 28552 == 494400 and 496776 - 483664 == 13112 and 66912 - 65376 == 1536
assert 7392 + 64 + 3504 + 48 == 11008 and 7392 + 64 + 3504 == 10960 and 7840 + 140 + 768 + 2240 == 10988 and 8400 + 576 + 1920 == 10896
assert E + 66912 + 16400 + 17440 == 483288 < 483664 and 11008 + 3 * 48 == 11152
# ---- after the two referees' reports
assert E + 66912 + 16400 + 28584 == 494432 and 16400 + 28584 == 44984 and 14608 + 28584 == 43192          # without N24's Proposition P24
assert E + 66912 + 17456 + 17440 == 484344 > 483664 and 483664 - 483288 == 376                               # not heavy, with the Rules' S'
assert TARGET - E - 16400 - 30928 == 72090 == 6 * 12015 and 11872 <= 12015 < 12192 and 8 * 224 + 70 * 144 == 11872   # Remark J
assert E + 66912 + 16400 + 30920 == 496768 and E + 66912 + 16400 + 28880 == 494728                         # (V5)
assert F0 + E + 66912 + 32512 == 3186116 and 3186660 - 3186116 == 544                                        # Remark V's sum
assert [3960 + 594 * a for a in range(5)] == [3960, 4554, 5148, 5742, 6336] == [2 * (792 * a + 495 * (4 - a)) for a in range(5)]
assert comb(12, 7) == 792 and comb(12, 8) == 495 and 6 * 924 == 5544 < 5742                                # Remark Y
# the finer count of (7,5): type B at most 1120 + 70 a_N + M_Y a_S with a_N <= 56, a_N + a_S <= 128
for M in (0, 4, 6, 8, 24, 40):
    assert max(1120 + 70 * aN + M * aS for aN in range(57) for aS in range(129 - aN)) == 5040 + 72 * M
s75f = {sp: 5040 + 72 * MY[sp] + 168 * o[sp] for sp in MY}; s75f[(6, 1, 1)] = max(5040 + 72 * (8 - oo) + 168 * oo for oo in range(9))
assert s75f == {(4, 2, 2): 8112, (6, 2): 8592, (5, 3): 6816, (4, 3, 1): 6048, (3, 3, 2): 6336, (6, 1, 1): 6384}
assert max(5488, 10080, max(s75f.values())) == 10080
print('(7,5), the finer count (after the reports):', s75f, 'and 10080 for the 3-split')
assert max(10220 + 24 * 8, 10896 + 32 * 8, 10988, 4976) == 11152          # the lemma's number does not change
assert 6 * (10896 + 64) == 65760 and 11008 - 48 == 10960 == 11152 - 192 and 7456 + 192 + 3504 == 11152 and 7456 == 8 * 932
print("after the reports: without N24's Proposition P24 (V3) reads 494432 and Remark L (3) 44984 and 43192; not heavy with the Rules' S' 484344; 6 * 12015 = 72090; (V5) 496768 and 494728; Remark V's sum 3186116")
# ---- after the second looks
assert 7440 + 48 + 3456 == 10944 and 6 * 10944 == 65664 and 6 * (10896 + 8 * 12) == 65952 > 65928       # the pair (r1); the referee's 65952
assert 11872 - 11839 == 33 and 11872 + 192 == 12064 > 12015 and TARGET - E - 17456 - 30928 == 6 * 11839    # Remark J, the two sentences more
print('after the second looks: (r1) 10944 = 7440 + 48 + 3456, 6 * 10944 = 65664; 6 * (10896 + 8 * 12) = 65952; 11872 - 11839 = 33; 11872 + 192 = 12064')
print('all assertions hold')
