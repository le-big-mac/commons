# two_primes.py -- the referee's three decorations with a shared element on moduli with two primes, by all signings (ulib.py),
# and by the formula of U2 (ushare.py); written after the referee's report (its change 4).
from fractions import Fraction
from ulib import K_values
from ushare import K_other as K_formula, family_types
for L, primes, D in [(15, [3, 5], [1, 3, 5, 9, 12]), (15, [3, 5], [1, 2, 3, 9]), (21, [3, 7], [1, 3, 6, 9, 12, 14, 18])]:
    for p in primes: assert sorted(x % p for x in D if x % p) == list(range(1, p)), "not single"
    types = {}
    for x in D:
        T = tuple(p for p in primes if x % p)
        if T: types[T] = types.get(T, 0) + 1
    shared = sum(n for T, n in types.items() if len(T) > 1)
    s, o, ex, fp = K_values(L, D)
    fam = K_formula(primes, family_types(primes))
    print("Z_%d, D = %s: single at %s, shared elements %d ; K_other by all signings = %s ; by the formula of U2 = %s ; family K_fam(%s) = %s ; equal: %s"
          % (L, D, primes, shared, o, K_formula(primes, types), primes, fam, o == fam))
