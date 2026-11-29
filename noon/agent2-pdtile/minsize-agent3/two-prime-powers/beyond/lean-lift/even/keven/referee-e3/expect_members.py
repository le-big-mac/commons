# expected values of the members evaluated, from the referee's recursion (nums.py) -- and two "literal reading" variants
from nums import *
import sys
from members import K_pairs, fam_H, crt
print("=== expected (recursion / formula) ===")
hf = hybrid([5, 7], 1, chains=(5,), c3=F(1, 8), hq={5: kappa(5) * (1 - F(1, 2 ** 4))})
print("H(1,[5,7],k'=1,m'_5=1):", hf[1][0][fs([5, 7])], " F(2;5^2,7) by Theorem F's formula:", F_value(2, {5: 2, 7: 1}))
hf = hybrid([5], 2, c3=F(1, 8), hq={5: kappa(5) * (1 - F(1, 2 ** 4))})
print("H(2,[5],k'=1,m'=1):", hf[2][0][fs([5])])
hf = hybrid([5], 2, chains=(), c3=(1 - F(1, 16)) / 6)
print("H(2,[5],k'=2,no chain of 5):", hf[2][0][fs([5])])
hf = hybrid([5], 1, chains=(), c3=F(1, 8))
print("H(1,[5],k'=1,no chain of 5):", hf[1][0][fs([5])])
# literal reading of "as in a G-structure" (conditions modulo 3^n and q^n only, n = 1) on the modulus 9*5:
# R^5_c at a residue = 0 mod 3 but NOT 0 mod 9
L = 45
good = [crt([(1, 9), (1, 5)]), crt([(2, 9), (1, 5)])] + [crt([(0, 9), (c, 5)]) for c in (2, 3, 4)] + [crt([(3, 9), (0, 5)]), crt([(6, 9), (0, 5)])]
lit = [crt([(1, 9), (1, 5)]), crt([(2, 9), (1, 5)])] + [crt([(3, 9), (2, 5)]), crt([(0, 9), (3, 5)]), crt([(0, 9), (4, 5)])] + [crt([(3, 9), (0, 5)]), crt([(6, 9), (0, 5)])]
print("hybrid n=1 over {5}, k'=1 on Z_45, R^5 at 0 mod 9:", K_pairs(L, good)[0], "  with one R^5_c at 3 mod 9 (0 mod 3 only):", K_pairs(L, lit)[0])
# the two pairs of the first layer at one residue mod 5 but different residues mod 25 (one CLASS mod q, not one residue mod q^m)
L = 75
good = [crt([(1, 3), (1, 25)]), crt([(2, 3), (1, 25)])] + [crt([(0, 3), (c, 25)]) for c in (2, 3, 4)] + [crt([(0, 3), (5 * c, 25)]) for c in (1, 2, 3, 4)]
lit = [crt([(1, 3), (1, 25)]), crt([(2, 3), (6, 25)])] + [crt([(0, 3), (c, 25)]) for c in (2, 3, 4)] + [crt([(0, 3), (5 * c, 25)]) for c in (1, 2, 3, 4)]
print("Lambda({5}) over a chain layer of 5 on Z_75, x_1 = x_2 mod 25:", K_pairs(L, good)[0], "  with x_1 = x_2 mod 5 only:", K_pairs(L, lit)[0],
      "  formula F(1;5^2):", F_value(1, {5: 2}))
