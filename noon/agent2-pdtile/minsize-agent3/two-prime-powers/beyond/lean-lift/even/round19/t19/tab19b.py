"""Role T19, after the referees' reports (the third report's section 3 (a), (b)): the tables of the level of 7 again
with n(12) = 126 (T13's (B5): at most 252 signings of thirteen elements bad at a power of 5), and the two sums of
the cases outside the setting M with two levels of 5 for the eighteen elements in place of four."""
from math import comb
import tab19
N5 = dict(tab19.N5POW); N5[12] = 126
T7_18 = tab19.level(7, 18, N5, tab19.OM5POW, tab19.nosingle7_18)
T7_19 = tab19.level(7, 19, N5, tab19.OM5POW, tab19.nosingle7); T7_19[((7, 2, 2, 2, 2, 2, 2), 0)] += 128
print('with n(12) = 126: eighteen, level of 7:', tab19.top(T7_18, 6))
s7 = sorted(set(T7_19.values())); print('with n(12) = 126: nineteen, level of 7, largest and second:', s7[-1], s7[-2])
assert (s7[-1], s7[-2]) == (max(tab19.T7_19.values()), sorted(set(tab19.T7_19.values()))[-2])
y5 = max(tab19.T5_18.values()); y7 = max(T7_18.values()); y11 = max(tab19.T11_18.values()); y13 = max(tab19.T13_18.values())
s5 = sorted(set(tab19.T5_19.values())); X = 2 * comb(17, 9); rest = tab19.MAX11 + tab19.MAX13 + tab19.MAX17 + tab19.MAX19
for name, lev5, yy7 in (('two levels of 5, n(12) = 165', 2, max(tab19.T7_18.values())), ('two levels of 5, n(12) = 126', 2, y7), ('four levels of 5, n(12) = 126', 4, y7)):
    nd = lev5 * y5 + yy7 + y11 + y13
    b1 = X + s5[-2] + tab19.MAX7 + rest + nd
    b2 = X + s5[-1] + s7[-2] + rest + (yy7 + y11 + y13)
    print('%s: the eighteen outside sum 0: %d*%d + %d + %d + %d = %d; (17,1,1) not heavy at 5: %d + %d + %d + %d + %d = %d; heavy at 5 and not at 7: %d + %d + %d + %d + %d = %d' % (name, lev5, y5, yy7, y11, y13, nd, X, s5[-2], tab19.MAX7, rest, nd, b1, X, s5[-1], s7[-2], rest, yy7 + y11 + y13, b2))
