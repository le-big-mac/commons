# Reader, fourth look: the small reckonings of the third addendum's closing paragraph.
from fractions import Fraction as Fr
import itertools
# the tiling's shifts in the cube of side 10 (and its turned and mirrored forms)
best = 0
for coef in itertools.product((1, 2, 3, -1, -2, -3), repeat=3):
    if len(set(abs(c) for c in coef)) < 3: continue
    for s in range(7):
        n = sum(1 for x in range(10) for y in range(10) for z in range(10) if (coef[0] * x + coef[1] * y + coef[2] * z + s) % 7 == 0)
        best = max(best, n)
print("the cube of side 10: the best shift of the tiling, turned and mirrored forms too:", best, "; a seventh of 1000 rounded up:", -(-1000 // 7))
print("the cube of side 10: mn(h+2)/7 =", Fr(100 * 12, 7), "-> at most", 100 * 12 // 7, "; Theorem 8:", Fr(1000, 7) + 268, "-> at most", (1000 + 7 * 268) // 7,
      "; the plain count:", Fr(1000 + 600, 7), "-> at most", 1600 // 7, "; Theorem 6:", float(Fr(1000, 7) + Fr(4, 21) * 30 + 159), "; Theorem 7:", float(Fr(1000, 7) + Fr(4, 175) * 30 + 228))
print("worth at most", 100 * 12 // 7 - 143, "cells more than the tiling's best shift in the cube of side 10")
# for cubes: up to which side is 2a^2/7 the least of the bounds?
def upto(f):
    return max(a for a in range(10, 400) if Fr(2 * a * a, 7) < f(a))
print("cubes: 2a^2/7 is less than Theorem 6's surplus up to side", upto(lambda a: Fr(4, 21) * 3 * a + 159), "; than Theorem 7's up to", upto(lambda a: Fr(4, 175) * 3 * a + 228),
      "; than Theorem 8's 268 up to", upto(lambda a: Fr(268)), "; than the plain count's always (2/7 against 6/7 of a^2)")
# a seventh of the beams of 10 by 10
for L in (3, 4, 5, 6, 7, 8): print("beam 10 by 10, period", L, ": a seventh", round(100 * L / 7, 1))
print("6 by 6, period 52: a seventh", round(36 * 52 / 7, 2), "; known 268")
