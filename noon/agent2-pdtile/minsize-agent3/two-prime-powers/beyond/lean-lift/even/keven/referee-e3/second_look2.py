# The chains of the hybrid: "at 0 modulo every prime power of P".  With the full power of 5 in L (as the proof needs)
# against a reading with 5^n only (n = 1): hybrid n = 1 over {5}, k' = 1, m' = 1 on Z_225.
from fractions import Fraction as F
from ev import crt
from members import K_pairs
L = 225
top = [crt([(1, 9), (1, 25)]), crt([(2, 9), (1, 25)])] + [crt([(0, 9), (c, 25)]) for c in (2, 3, 4)]
ch5 = [crt([(0, 9), (5 * c, 25)]) for c in (1, 2, 3, 4)]
full = top + [crt([(3, 9), (0, 25)]), crt([(6, 9), (0, 25)])] + ch5
only_n = top + [crt([(3, 9), (5, 25)]), crt([(6, 9), (10, 25)])] + ch5
print("=== chains ===")
print("chain of 3 at 0 modulo 25:", full, K_pairs(L, full)[0], " (recursion: 38221/32768)")
print("chain of 3 at 0 modulo 5 only (5 and 10 modulo 25):", only_n, K_pairs(L, only_n)[0])
