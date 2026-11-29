"""The pattern 45 in type OO: a triple in the class 1 and five single elements in one class modulo 9 inside the class 2."""
from fractions import Fraction as Fr
from kev import *
D, L = [10, 40, 25, 20, 11, 2, 38, 29], 45
r = len(D); S = signs(r); av = all_values(D, L, S); ex, v = av[45]
new = ex & ~(av[15][0] & (av[15][1] == v)) & ~(av[9][0] & (av[9][1] == v))
print(L, D, "residues mod 3:", [b % 3 for b in D], "mod 9:", [b % 9 for b in D], "mod 5:", [b % 5 for b in D])
print("K_same =", K_same(D, L), " P(v_45 exists) =", Fr(int(ex.sum()), 1 << r), " P(v_45 new at 45, parity of r) =", Fr(int((new & ((v - r) % 2 == 0)).sum()), 1 << r),
      " P(v_45 new, = v_1) =", Fr(int((new & (v == av[1][1])).sum()), 1 << r))
