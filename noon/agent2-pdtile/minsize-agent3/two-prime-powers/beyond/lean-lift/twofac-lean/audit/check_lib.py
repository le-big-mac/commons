"""Cross-checks of the three counting functions and of Phi_d (run before the tests).

1. Phi_d against sympy's cyclotomic_poly for d = 1..120 (a second instrument for the polynomial).
2. count_bad_literal (exponents as given, long division over Z) against count_bad_elements (tuples modulo
   Phi_d, residues) against count_bad_classes (multiplicities, meet in the middle), on exponent lists with
   exponents far above d, repeated exponents, and lists built from p-gons so that bad signings exist.
3. For a few lists: the remainder by sympy (rem of the polynomial by cyclotomic_poly), a third instrument.
"""
import random
import sys
from collections import Counter
from itertools import product

import sympy

from twofac_lib import (count_bad_classes, count_bad_elements, count_bad_literal, cyclotomic)

rng = random.Random(20261128)
X = sympy.symbols("X")

# 1
for d in range(1, 121):
    mine = cyclotomic(d)
    theirs = sympy.Poly(sympy.cyclotomic_poly(d, X), X).all_coeffs()[::-1]
    assert [int(c) for c in theirs] == mine, d
print("Phi_d equals sympy's cyclotomic_poly for d = 1..120")


def prime_factors(d):
    out, p, n = [], 2, d
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def structured(d, m):
    """residues: p-gons, doubled elements, singles, a heavy class"""
    res = []
    pf = prime_factors(d) if d > 1 else []
    while len(res) < m:
        kind = rng.random()
        if pf and kind < 0.45:
            p = rng.choice(pf)
            c = rng.randrange(d)
            res += [(c + t * (d // p)) % d for t in range(p)]
        elif kind < 0.7:
            c = rng.randrange(d)
            res += [c] * rng.choice((2, 2, 3, 4))
        else:
            res.append(rng.randrange(d))
    rng.shuffle(res)
    return res[:m]


# 2
n_lists = 0
n_nonzero = 0
max_exp = 0
ds = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 18, 19, 21, 23, 25, 27, 29, 30, 31, 33, 35, 37, 39,
      41, 43, 45]
for d in ds:
    for trial in range(60):
        m = rng.randrange(0, 10)
        res = structured(d, m) if trial % 3 else [rng.randrange(d) for _ in range(m)]
        # the exponents as given: residue plus a multiple of d, up to several hundred
        exps = [r + d * rng.randrange(0, 1 + 300 // d) for r in res]
        c1 = count_bad_literal(d, exps)
        c2 = count_bad_elements(d, exps)
        c3 = count_bad_classes(d, sorted(Counter(e % d for e in exps).items()))
        c4 = count_bad_classes(d, [(e, 1) for e in exps])
        assert c1 == c2 == c3 == c4, (d, exps, c1, c2, c3, c4)
        n_lists += 1
        n_nonzero += c1 > 0
        max_exp = max([max_exp] + exps)
print(f"literal division = tuples modulo Phi_d = classes (two ways): {n_lists} exponent lists, "
      f"d in {ds}, m = 0..9, largest exponent {max_exp}; {n_nonzero} lists with at least one bad signing")

# 3
n3 = 0
for d in (3, 5, 9, 15, 21, 45, 6, 1):
    for trial in range(3):
        m = rng.randrange(2, 7)
        res = structured(d, m)
        exps = [r + d * rng.randrange(0, 4) for r in res]
        cnt = 0
        phi = sympy.Poly(sympy.cyclotomic_poly(d, X), X, domain="ZZ")
        for signs in product((1, -1), repeat=m):
            poly = sympy.Poly(sum(s * X ** e for s, e in zip(signs, exps)), X, domain="ZZ")
            if poly.is_zero or sympy.rem(poly, phi, domain="QQ").is_zero:
                cnt += 1
        assert cnt == count_bad_literal(d, exps), (d, exps)
        n3 += 1
print(f"sympy's remainder agrees on {n3} lists")
sys.stdout.flush()
