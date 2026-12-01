"""Referee: the constants of Lemma A22 and Fact II12 formed again from their definitions (T12's two columns as typed from
T12's table; b(r) = beta(r) 2^r from the values of beta)."""
from fractions import Fraction as F
from math import comb
import ref_pairs as RP

beta = {2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128), 9: F(3, 16), 10: F(73, 256), 11: F(43, 256), 12: F(539, 2048)}
b = {r: int(beta[r] * 2 ** r) for r in beta}
assert [b[r] for r in range(2, 12)] == [2, 2, 6, 8, 22, 28, 78, 96, 292, 344], b
b[1] = 0
assert b[12] - comb(12, 6) == 154
plain = {}
for sp, (t2, t3, tall) in RP.T12.items():
    if sp == (12,):
        continue
    m = 1
    for r in sp:
        m *= b[r]
    plain[sp] = 20 * (t2 + t3) + 2 * m
    assert tall == t2 + t3 + 8, sp
print('plain counts 20 a_X + 2 m_X:', sorted(plain.items(), key=lambda kv: -kv[1]))
special = {(8, 2, 2): 3112, (6, 4, 2): 3072, (7, 5): 2992}
for sp, val in RP.C2B.items():
    if sp in special:
        assert plain[sp] > 3215, sp
    else:
        assert plain[sp] == val, (sp, plain[sp], val)
assert plain[(8, 2, 2)] == 2920 + 624 and plain[(6, 4, 2)] == 2880 + 528 and plain[(7, 5)] == 2880 + 448
assert max(t2 + t3 for t2, t3, _ in RP.T12.values()) == 146
# (8,2,2)
for base, vals in ((20 * 114, (2840, 3112, 3096, 2920)), (20 * 112, (2800, 3072, 3056, 2880))):
    got = (base + 2 * 4 * 70, base + 8 * 80 + 8 * 24, base + 8 * 32 + 8 * 70, base + 8 * 40 + 8 * 40)
    assert got == vals, got
assert 2 * comb(8, 5) == 112 and 4 * 208 == 8 * 80 + 8 * 24 and 4 * 204 == 8 * 32 + 8 * 70 and 4 * 140 == 560 and 4 * 160 == 640
# (6,4,2)
assert 20 * 120 + 2 * 12 * max(20, 12) == 2880 and 20 * 120 + 24 * 20 + 2 * 12 * 8 == 3072 and 20 * 120 + 24 * 8 + 2 * 12 * max(20, 10) == 3072
assert 12 * 56 == 3072 - 2400 and 12 * 40 == 480 and 2 * comb(6, 4) * comb(4, 3) * comb(2, 2) == 120
# (7,5)
assert 20 * 16 + 2 * 6 * 28 + 20 * 56 + 8 * 72 == 2352 and 2 * 2 * 28 + 20 * (16 + 128) == 2992
# (C1), (C2a)
assert 20 * 146 == 2920 and 2 * 932 + 8 * 154 == 3096 and 1848 + 8 * 146 == 3016 and 2 * 932 + 2 * 154 == 2172
# Fact II12
N = {2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92}
ii = {(10, 1, 1): N[11] * 2, (9, 2, 1): N[3], (8, 3, 1): N[9] * 8, (7, 4, 1): 2 * 2 ** 7, (6, 5, 1): N[7] * comb(5, 3), (8, 2, 2): N[10] * 2,
      (7, 3, 2): 2 * 2 ** 7, (6, 4, 2): N[8] * 6, (6, 3, 3): N[9] * 8, (5, 5, 2): N[7] * 32, (5, 4, 3): N[7] * 32, (4, 4, 4): 6 ** 3 + 2 * 4 ** 3 + 2}
assert ii == RP.II12, ii
assert max(ii.values()) == 508 <= comb(12, 6) == 924
# the row
E = sum(comb(12, (12 + s) // 2) * comb(6, (6 + s) // 2) * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4))
assert E == 100980 and comb(22, 11) == 705432 and 836930 - 705432 == 131498
assert 100980 + 6 * 3112 + 3400 + 8206 == 131258 and 100980 + 6 * 3112 + 3022 + 8206 == 130880 and 6 * 3152 + 3400 + 8206 == 131498 - 100980 == 6 * 3215 + 3022 + 8206
assert 6 * 3704 == 22224 and 2 * 3112 == 6224 and 6 * 3072 == 18432 and 6 * 3112 == 18672
print('all constants agree')
