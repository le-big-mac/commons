"""U(L') = 1/2 + prod_{p | L'} (1 + f_p) - 1 - (1/2) sum_{p<q | L'} f_p f_q (Statement C2) against the family's value
(cstar.family) for the same primes with 3; exact fractions."""
import itertools
from fractions import Fraction as Fr
from cstar import family
def f(p): return Fr(1, 2**(p - 2))
def U(ps):
    X = Fr(1)
    for p in ps: X *= 1 + f(p)
    return Fr(1, 2) + X - 1 - sum((f(p) * f(q) for p, q in itertools.combinations(ps, 2)), Fr(0)) / 2
for ps in ([5], [7], [5, 7], [5, 11], [5, 7, 11], [5, 7, 13], [5, 7, 11, 13], [5, 7, 11, 13, 17], [5, 7, 11, 13, 17, 19, 23]):
    u = U(ps); k = family([3] + ps)[0]
    print(f"primes of L' = {ps}: U = {u if u.denominator < 10**12 else ''} = {float(u):.12f}; family with 3: {k if k.denominator < 10**12 else ''} = {float(k):.12f}; "
          f"U - family = {float(u - k):.6e}; U > 0.656564: {u > Fr(656564, 10**6)}")
print("2^-23 =", float(Fr(1, 2**23)), " f_23/4 =", float(f(23) / 4), " f_29/4 =", float(f(29) / 4))
