"""Plan for twenty-two elements: what the 'one size up' row lemmas would give, evaluated.  These are EVALUATIONS of
arguments that are not written out as proofs here (plan22.md says for each what it follows); the inputs are numbers of
earlier texts.
usage: lem22.py"""
from math import comb

b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654,
     16: 15218, 17: 17394, 18: 57604, 19: 65526, 20: 219190}          # 2^r beta(r): all bad signings
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
TARGET = 836930 - comb(22, 11)
NP22 = 8206
print('number to reach outside F_0: %d; for III alone in a row of two classes: %d' % (TARGET, TARGET - NP22))

# (19,3): L173 one size up.  b + 2o with b + o <= 65526 and o <= |N(19)| + |N'(18)| under (17,1,1); otherwise 2 * 57346 (T19's Lemma S19)
l193 = max(65526 + 16668 + 544, 2 * 57346)
print('(19,3): III <= max(65526 + 17212, 2*57346) = %d; row %d; %+d' % (l193, l193 + NP22, l193 + NP22 - TARGET))

# (17,5): L155 for seventeen and five.  III(C) for C of seventeen not (15,1,1): at most the largest product of b over the classes
def parts(m, k, mx=None):
    mx = m if mx is None else mx
    if k == 1:
        if m <= mx: yield (m,)
        return
    for a in range(min(m - k + 1, mx), 0, -1):
        for rest in parts(m - a, k - 1, a): yield (a,) + rest
def IIImax(m, excl):
    best = (0, ())
    for k in (2, 3):
        for sp in parts(m, k):
            if sp in excl: continue
            p = 1
            for r in sp: p *= b[r]
            best = max(best, (p, sp))
    return best
III17, at17 = IIImax(17, {(15, 1, 1)})
III15, at15 = IIImax(15, {(13, 1, 1)})
print('largest product of b over the classes: seventeen not (15,1,1): %d at %s; fifteen not (13,1,1): %d at %s (T20 quotes 2520 for fifteen)' % (III17, at17, III15, at15))
N17, B17, B17o = 4448, 17394, 15344           # |N| (Lemma B17), all (Theorem 1), all if not (15,1,1)
II17 = B17o                                    # crude: II(C) is a set of bad signings of C, C not (15,1,1)
c1 = 8 * N17                                   # K (3,1,1), j_K < j_C
c2 = 2 * N17 + max(3 * 2 * comb(15, 8) + 6 * 136, 6 * II17)   # j_K = j_C
c3 = 2 * B17 + 6 * III17                       # j_K > j_C
c4 = max(2 * B17 + 4 * III17, 2 * N17 + 4 * B17)   # K (3,2)
c5 = 2 * B17
l175 = max(c1, c2, c3, c4, c5)
print('(17,5): cases %d, %d, %d, %d, %d: III <= %d; row %d; %+d' % (c1, c2, c3, c4, c5, l175, l175 + NP22, l175 + NP22 - TARGET))

# (15,7): crude, by the level; K seven: at most 28 bad signings, 8 in N (8.7), III(K) at most 16 ((5,2): b(5)*b(2))
III7 = IIImax(7, set())[0]
N15, B15, II15, III15q = 1202, 4654, 3466, 2520
d1 = 28 * N15 + III7 * B15                      # j_K < j_C: v <= j_K: eta in N(C); v > j_K: kappa in III(K)
d3 = 8 * B15 + 28 * III15q                      # j_K > j_C: v < j_K: kappa in N(K); v >= j_K: eta in III(C)
d2 = 8 * N15 + 28 * II15 + III7 * III15q        # j_K = j_C, crudest (no pairing by the sum)
print('(15,7): III(K) <= %d; cases j_K < j_C: %d; j_K > j_C: %d; j_K = j_C, crudest: %d (needed: at most %d)' % (III7, d1, d3, d2, TARGET - NP22))
# j_K = j_C with the class of seven by its 3-split: (5,1,1): N 8, II 20 signings of sum +-3, III empty; (5,2): N 8, III 16
d2a = 8 * N15 + max(10 * 2 * comb(13, 7) + 20 * 34, 20 * 2796)     # (5,1,1): C (13,1,1) pairs by the sum; else 20 * |II(C)|
d2b = 8 * N15 + 16 * III15q                                         # (5,2)
print('(15,7): j_K = j_C by the 3-split of the seven (a sketch): (5,1,1): %d; (5,2): %d; so about %d for III, row %d (%+d)' % (d2a, d2b, max(d1, d3, d2a, d2b), max(d1, d3, d2a, d2b) + NP22, max(d1, d3, d2a, d2b) + NP22 - TARGET))
# (14,4,4): what the pieces must do
E1444 = 100100
print('(14,4,4): left after equal sums: %d; with III <= 36*580 = %d and N\' <= 8206, II other may have %d; rule (R4) has 3264, 4*544 = %d' % (TARGET - E1444, 36 * 580, TARGET - E1444 - 36 * 580 - NP22, 4 * 544))
print('(14,4,4): with a trade (II other) + N\' <= 2176 + 7682 = %d the class of fourteen may give up to %d to III; 36*572 + 2176 + 7616 = %d (the configuration of the best count), 36*580 + 9858 = %d' % (2176 + 7682, (TARGET - E1444 - 2176 - 7682) // 36, 36 * 572 + 2176 + 7616, 36 * 580 + 9858))

# what the rows of three even classes need
def Eq(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2) for s in range(-min(x, y, z), min(x, y, z) + 1) if s and (x + s) % 2 == 0)
for sp, S in (((18, 2, 2), 4356), ((16, 4, 2), 3264), ((14, 6, 2), 2720), ((14, 4, 4), 3264), ((12, 8, 2), 4262), ((12, 6, 4), 3400), ((10, 10, 2), 4064), ((10, 8, 4), 4532), ((10, 6, 6), 3808), ((8, 8, 6), 5202)):
    E = Eq(*sp)
    print('%s: E = %d; left for (II other) + III at N\' = 8206: %d; at the II other of rule (R4), %d, for III: %d' % (sp, E, TARGET - E - NP22, S, TARGET - E - NP22 - S))
print('pairs needed: (14,6,2): %d; (12,8,2): %d; (10,10,2): %d (III <= 2 * pairs)' % ((TARGET - Eq(14, 6, 2) - NP22 - 2720) // 2, (TARGET - Eq(12, 8, 2) - NP22 - 4262) // 2, (TARGET - Eq(10, 10, 2) - NP22 - 4064) // 2))
print('rule (R2) for the pairs: (14,6): %d; (12,8): %d; (10,10): %d' % ((Z(14) + 614) * 22 - Z(14) * 20, (Z(12) + 154) * 78 - Z(12) * 70, (252 + 40) ** 2 - 252 ** 2))
print('at twenty: P126 3704 of rule 5236 (%.3f), P108 3504 of rule 5136 (%.3f)' % (3704 / 5236, 3504 / 5136))
# crude triples from the pair lemmas
print('(8,8,6): 752*22 + 2*70*70 = %d; row %d (%+d)' % (752 * 22 + 2 * 4900, Eq(8, 8, 6) + 5202 + 752 * 22 + 9800 + NP22, Eq(8, 8, 6) + 5202 + 752 * 22 + 9800 + NP22 - TARGET))
print('(10,6,6): 928*22 + 2*252*20 = %d; row %d (%+d)' % (928 * 22 + 2 * 5040, Eq(10, 6, 6) + 3808 + 928 * 22 + 10080 + NP22, Eq(10, 6, 6) + 3808 + 928 * 22 + 10080 + NP22 - TARGET))
print('(12,6,4): 6*3704 = %d; row %d (%+d)' % (6 * 3704, Eq(12, 6, 4) + 3400 + 6 * 3704 + NP22, Eq(12, 6, 4) + 3400 + 6 * 3704 + NP22 - TARGET))
print('(10,8,4): 6*3504 = %d; row %d (%+d)' % (6 * 3504, Eq(10, 8, 4) + 4532 + 6 * 3504 + NP22, Eq(10, 8, 4) + 4532 + 6 * 3504 + NP22 - TARGET))
# main row
print('(18,2,2): 87516 + 4*8432 + 2048 + 8206 = %d' % (87516 + 4 * 8432 + 2048 + 8206))
print('(18,2,2): class of eighteen by its 3-split, T, S, W bounds of T18 / R14a / R10 / R8 without N\': (6,6,6): %d; (14,2,2): %d; (10,4,4): %d; (8,6,4): %d' % (7184 + 1248 + 96, 6006 + 4 * 580 + 136, 6960 + 1368 + 170, 7056 + 1248 + 178))
