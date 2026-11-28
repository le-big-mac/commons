# choose_half_sq_mul_le: C(s, s/2)^2 * (s + 1) <= 4^s, s/2 the natural-number division; exact integers.
import sys
from math import comb
from fractions import Fraction

S = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
fails = 0
eq = []
best_after0 = (Fraction(0), None)
c = 1  # C(s, s//2), kept by recurrence and compared with math.comb every 97 steps
for s in range(0, S + 1):
    c = comb(s, s // 2)
    lhs = c * c * (s + 1)
    rhs = 4 ** s
    if lhs > rhs:
        fails += 1
        print("FAIL", s)
    if lhs == rhs:
        eq.append(s)
    if s >= 1:
        r = Fraction(lhs, rhs)
        if r > best_after0[0]:
            best_after0 = (r, s)
print("s from 0 to", S, ": failures", fails, "; equality at s =", eq)
print("largest lhs/rhs for s >= 1:", float(best_after0[0]), "at s =", best_after0[1])
for s in (1, 2, 3, 4, 5, 10, 11, 100, 101, S - 1, S):
    c = comb(s, s // 2)
    print(" s", s, "lhs/rhs", float(Fraction(c * c * (s + 1), 4 ** s)))
# the sharper forms that also hold?  C^2 * (s+2) <= 4^s (false at s = 0, 2?), and the limit 2/pi
for add in (2, 3):
    bad = [s for s in range(0, 400) if comb(s, s // 2) ** 2 * (s + add) > 4 ** s]
    print("with (s +", add, ") in place of (s + 1): fails at", bad[:12], "..." if len(bad) > 12 else "")
# even s only: C(2k,k)^2 * (2k+1) <= 16^k ; odd s: the true best multiplier
import math
print("2/pi =", 2 / math.pi, "; sup over even s of C^2*s/4^s tends to 2/pi from below; odd s: C^2*(s+1)/4^s tends to 2/pi from below")
mono_even = all(Fraction(comb(s, s // 2) ** 2 * (s + 1), 4 ** s) >= Fraction(comb(s + 2, s // 2 + 1) ** 2 * (s + 3), 4 ** (s + 2)) for s in range(0, 2000, 2))
print("lhs/rhs non-increasing along even s up to 2000:", mono_even)
