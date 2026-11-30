"""R16b, after the referee's report: R16a's multisets A_X (eighteen elements on Z_5005) and B_X (twenty on Z_15015), counted
by my own programs (lib18.bad_at at every divisor; pieces20 for B_X).  For A_X: N'(A_X), for every signing of it the set
D of the divisors > 1 prime to 3 at which it is bad, and the signings without a least divisor (no member of D divides all
the others).  For B_X: the pieces, |S|, and the numbers of different eta and eta' on S."""
import numpy as np
from math import gcd
from functools import reduce
import lib18, pieces20
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
BX = [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]
S = lib18.signs(18); s = S.sum(axis=1, dtype=np.int64); masks = {}
for e in lib18.divisors(5005):
    if e > 1: masks[e] = lib18.bad_at(AX, e, S) & (s != 0)
anyb = np.zeros(len(S), dtype=bool)
for b in masks.values(): anyb |= b
idx = np.nonzero(anyb)[0]; noleast = []
for k in idx:
    D = sorted(e for e, b in masks.items() if b[k]); g = reduce(gcd, D)
    if g not in D: noleast.append((int(s[k]), D, ''.join('+' if x > 0 else '-' for x in S[k])))
print('A_X on Z_5005: classes modulo 5, 7, 11, 13:', [lib18.classes(AX, q) for q in (5, 7, 11, 13)])
print("|N'(A_X)| = %d; signings of it without a least divisor: %d (each with its negative; of the half with first sign +: %d)" % (2 * len(idx), 2 * len(noleast), len(noleast)))
for t in noleast: print('   sum %d, bad exactly at %s, signs %s' % t)
want1 = '+' * 12 + '-' * 6; want2 = '+' * 18
assert any(t[1] == [55, 91] and t[2] == want1 and t[0] == 6 for t in noleast) and any(t[1] == [65, 77] and t[2] == want2 for t in noleast)
assert 2 * len(idx) == 30 and 2 * len(noleast) == 4
print('asserted: 30; 4; "+ on the first twelve, - on the last six" (sum 6) is bad exactly at 55 and 91; eighteen equal signs exactly at 65 and 77')
p = pieces20.pieces(BX, 15015)
print('B_X on Z_15015:', {k: p[k] for k in ('T', 'S1', 'S', 'W', 'NP', 'E', 'BAD', 'injS', 'etaS', 'eta2S')}, 'classes', pieces20.struct(BX, 15015))
assert p['S'] == 28 and p['etaS'] == 26 and p['eta2S'] == 28 and not p['injS']
print('asserted: |S| = 28, with 26 different eta and 28 different eta\' (eta is not injective on S; eta\' is)')
