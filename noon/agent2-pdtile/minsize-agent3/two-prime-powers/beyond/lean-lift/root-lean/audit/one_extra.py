# A few shaped cases that the random runs of one.py did not reach: M = 8 and M = 10 with a bad signing, primes 11 and 13.
# For each: every d in Dstar e n, statement 3; and statement 2 for each prime p of d with i = v_p(d), cofactor d / p^i.
from fractions import Fraction
from math import comb
from core import *
cases = [
    ("25: full cell one each, four pairs", [0, 5, 10, 15, 20, 1, 1, 2, 2, 3, 3, 4, 4], 25),
    ("81: chain of full cells, six pairs", [0, 27, 54, 9, 9, 18, 18, 3, 3, 6, 6, 1, 1, 2, 2], 81),
    ("11: one each", list(range(11)), 11),
    ("13: one each", list(range(13)), 13),
    ("11: one each and a pair in class 0", list(range(11)) + [0, 0], 11),
    ("33: residues 0..10 and 11, 22", list(range(11)) + [11, 22], 33),
    ("75: 25-shape with exponents above n", [75, 5, 160, 15, 20, 1, 76, 2, 152, 3, 3, 4, 229], 75),
]
for name, e, n in cases:
    m = len(e)
    for d in Dstar(e, n):
        M = mu(flat(e, d)); b = int(bad_mask(e, d).sum())
        ok3 = b * b * m * 4 ** (M - 1) <= (M + 1) * 4 ** m
        r3 = Fraction(b * b * m * 4 ** (M - 1), (M + 1) * 4 ** m)
        out = []
        for p, i in factorization(d).items():
            K = len(set(x % p ** (i - 1) for x in e)); N = K + p - 1; s = -(-m // N)
            ok2 = b * 2 ** (N - 2) <= comb(s, s // 2) * 2 ** (m - s)
            out.append((p, i, d // p ** i, K, N, s, ok2, str(Fraction(b * 2 ** (N - 2), comb(s, s // 2) * 2 ** (m - s)))))
        print(name, "| n", n, "m", m, "d", d, "flat", flat(e, d), "M", M, "b", b, "| statement 3:", ok3, "ratio", r3,
              "| statement 2 (p, i, cofactor, K, N, s*, holds, ratio):", out)
