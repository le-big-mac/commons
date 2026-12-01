# Referee's arithmetic: the numbers of Lemma L10 from their sources' lists, the hand lines of the proofs of
# Lemma III1066 and Remark F', the sums of the theorem that use the column.
from math import comb
bad = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96}          # 2^m beta(m)
beta = {2: (1, 2), 3: (1, 4), 4: (3, 8), 5: (1, 4), 6: (11, 32), 7: (7, 32), 8: (39, 128), 9: (3, 16)}
for m, (p, q) in beta.items():
    assert bad[m] * q == p * 2 ** m, m
N = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26}            # (8.2)-(8.9)
assert N[4] == comb(4, 2) and N[6] == comb(6, 3) and N[8] == comb(8, 4) and N[7] * 16 == 128
# N1's rows (proof of Theorem 5), II + III outside F_0 in units of 1/512  ->  signings of 1024
rows = {(9, 1): 0, (8, 2): 8, (7, 3): 10 + 8, (6, 4): 6, (5, 5): 9 + 1 + 6, (8, 1, 1): 13, (7, 2, 1): 0, (6, 3, 1): 12,
        (5, 4, 1): 10, (6, 2, 2): 15 + 4, (5, 3, 2): 4 + 10, (4, 4, 2): 16, (4, 3, 3): 12 + 6}
L10 = {(9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 0, 56), (6, 4): (12, 120, 132), (5, 5): (32, 4, 64),
       (8, 1, 1): (26, 110, 0), (7, 2, 1): (0, 110, 0), (6, 3, 1): (24, 110, 0), (5, 4, 1): (20, 110, 0),
       (6, 2, 2): (38, 110, 88), (5, 3, 2): (28, 110, 32), (4, 4, 2): (32, 110, 72), (4, 3, 3): (36, 110, 24)}
for sp, (o, aII, mX) in L10.items():
    assert o == 2 * rows[sp], sp
    prod = 1
    for c in sp:
        prod *= bad[c]
    assert mX == prod, (sp, mX, prod)
    if len(sp) == 2:
        assert aII == N[sp[0]] * N[sp[1]], sp
    else:
        assert aII == 110
assert 20 * 2 * 2 + 2 * comb(6, 4) == 110 and 2 * 2 * 2 == 8 and 30 + 8 == 38
assert (4 * 20, 4 * 8, 4 * 10, 4 * 12) == (80, 32, 40, 48)
# proof of Lemma III1066
assert 56 * 252 == 14112 and 14112 + 64 * 38 == 16544 and 16544 + 280 * 2 == 17104 and 14112 + 64 * 36 + 280 * 2 == 16976
assert 40 * 252 == 10080 and 10080 + 200 * 2 == 10480
assert 10480 + 16 * 140 + 64 * 38 == 15152 and 10480 + 16 * 110 + 64 * 38 <= 15152
assert 10480 + 16 * 72 + 160 * 32 == 16752
assert max(10480 + 16 * L10[s][2] + 160 * L10[s][0] for s in L10 if s not in ((6, 2, 2), (7, 3))) == 16752
assert 10480 + 16 * 56 + 64 * 36 == 13680 and 10480 + 160 * 36 == 16240
assert 30 * 160 == 4800 and 16 * 80 == 1280 and 16 * 32 + 64 * 20 == 1792 and 16 * 80 + 64 * 8 == 1792
assert 10080 + 4800 + 1792 == 16672 and 16672 + 200 * 2 == 17072
assert max(40 * L10[s][1] + 16 * max(L10[s][1], L10[s][2]) + 160 * L10[s][0] for s in L10) == 12240
gen = {s: 56 * L10[s][2] + 400 * L10[s][0] for s in L10 if s not in ((6, 2, 2), (7, 3))}
assert gen[(4, 4, 2)] == 16832 and gen[(5, 5)] == 16384 and gen[(4, 3, 3)] == 15744 and gen[(8, 2)] == 15136
assert sorted(gen.values())[-5] < 15136
assert 400 * 36 == 14400 and 56 * 56 + 160 * 36 == 8896 and 16 * 56 + 160 * 36 == 6656
assert 30 * 400 == 12000 and 56 * 80 == 4480 and 56 * 32 + 8 * 400 == 4992 and 3200 + 512 + 8 * 8 * 20 == 4992
assert 1280 + 1280 + 1280 == 3840 and 56 * 80 + 8 * 64 == 4992 and 12000 + 4992 == 16992
assert 40 * 254 + 160 * 2 + 160 * 38 == 16560 and 400 * 38 == 15200
# Remark F'
assert 14112 + 56 * 2 + 64 * 38 + 160 * 2 == 16976 and 16544 + 216 * 2 == 16976
# the theorem's sums that use the column, and the plan's crude number
assert 103230 + 17104 + 11054 == 131388 and 131498 - 131388 == 110
assert 103230 + 17072 + 11054 == 131356 and 131498 - 131356 == 142
assert 103230 + 16992 + 11054 == 131276 and 131498 - 131276 == 222
assert 131498 - 103230 - 17104 - 3376 == 7788 and 131498 - 103230 - 17072 - 3376 == 7820 and 131498 - 103230 - 16992 - 3376 == 7900
assert 928 * 22 + 2 * 252 * 20 == 30496
assert 2 * (210 * 225 + 120 * 36 + 45 * 1) == 103230
assert 836930 - 705432 == 131498 and 705432 + 131388 == 836820 and 705432 + 131356 == 836788 and 705432 + 131276 == 836708
# the referee's (E1): the order "exactly one below", with at most 2 partners kappa for a signing of N'(X)
assert 16672 + 2 * (2 * 20 + 2 * 20) == 16832
print('every line of the referee\'s arithmetic holds')
