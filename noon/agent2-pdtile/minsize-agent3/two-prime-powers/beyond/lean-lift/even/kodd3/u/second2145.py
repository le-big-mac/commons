# second2145.py -- by all signings (ulib.py): decorations on Z_2145 with one element shared between two primes
import sys, time
from fractions import Fraction
from ulib import K_values
from ushare import K_other as K_formula
L = 2145; FAM = Fraction(21058579, 33554432)
def crt(res):
    x = 0
    for p, t in res.items():
        m = L // p; x += t * m * pow(m, -1, p)
    return x % L
def deco(shared):  # shared: list of dicts {p: t}; the other classes get the family's elements
    D = [crt(e) for e in shared]
    for p in (3, 5, 11, 13):
        for t in range(1, p):
            if not any(e.get(p) == t for e in shared): D.append(crt({p: t}))
    return D
cases = [("one element shared between 11 and 13", [{11: 1, 13: 1}]), ("one element shared between 5 and 11", [{5: 1, 11: 1}]),
         ("one element shared between 3 and 13", [{3: 1, 13: 1}]), ("one element shared between 5 and 13", [{5: 2, 13: 7}]),
         ("one element shared between 3 and 5", [{3: 2, 5: 3}]), ("one element shared between 3 and 11", [{3: 1, 11: 4}]),
         ("two elements shared between 11 and 13", [{11: 1, 13: 1}, {11: 2, 13: 5}]), ("one element shared among 5, 11, 13", [{5: 1, 11: 1, 13: 1}])]
for name, sh in cases:
    D = deco(sh); t0 = time.time()
    types = {}
    for x in D:
        T = tuple(p for p in (3, 5, 11, 13) if x % p); types[T] = types.get(T, 0) + 1
    s, o, ex, fp = K_values(L, D)
    kf = K_formula([3, 5, 11, 13], types)
    print("%s | %d elements | by all signings K_other = %s | family minus it = %s (in units of 2^-25: %s) | formula of U1 gives the same: %s | values at %s | %.0f s"
          % (name, len(D), o, FAM - o, (FAM - o) * 2 ** 25, kf == o, sorted(d for d, p in ex.items() if p), time.time() - t0), flush=True)
