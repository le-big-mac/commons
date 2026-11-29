"""Referee copy B: the product of the chains of pairs of depth 1 for 5 and 11 on Z_55 (28 elements), directly from
the definition (engB, by the sums of the 14 pairs: 3^14 vectors), against the second text's Theorem A."""
import time
from fractions import Fraction as Fr
from engB import analyse
t = time.time()
D = [11 * i for i in (1, 2, 3, 4) for _ in range(2)] + [5 * x for x in range(1, 11) for _ in range(2)]
a = analyse(D, 55, 'sums')
k = lambda p: Fr(2, 4 ** (p - 1))
print(f"{sorted(D)} on Z_55, {a['r']} elements: K_same = {a['K_same']}, K_other = {a['K_other']}; N_d: {a['N']}; C_d: {a['C']}")
print("Theorem A's value (1 + 2/4^4)(1 + 2/4^10) =", (1 + k(5)) * (1 + k(11)), "; equal:", a['K_same'] == (1 + k(5)) * (1 + k(11)), f" ({time.time() - t:.0f} s)")
