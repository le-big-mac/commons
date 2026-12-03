# The monotone bound tau(m) of Theorem 5 (i) for every even m up to MAX_M: where tau(m) <= 0.035 * c_m holds.
# usage: sbgrid.py MAX_M
import sys
import time
from fractions import Fraction
from functools import lru_cache
import sblib
from sblib import T, omega_base

_c = sblib.c
sblib.c = lru_cache(maxsize=None)(_c)          # the same numbers, kept
c = sblib.c

MAXM = int(sys.argv[1])
LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
REST = (Fraction(14671, 10 ** 6) - sum(omega_base(p) for p in LIST)) / 2
S1A = Fraction(34766, 10 ** 7)
S1B = Fraction(35, 1000)
t0 = time.time()
prev = None
fails_b, fails_a = [], []
largest = (Fraction(0), None)
for m in range(26, MAXM + 1, 2):
    tau = sum(T(m, pat)[0] for pat in LIST) + REST
    if prev is not None:
        assert tau <= prev
    prev = tau
    nu = tau / c(m)
    if nu > S1B:
        fails_b.append(m)
    if tau > S1A:
        fails_a.append(m)
    if m >= 56 and nu > largest[0]:
        largest = (nu, m)
    if m % 100 == 0 or m in (26, 34, 40, 56, 124, 126, 150, 250, 350, 450) or m == MAXM:
        print("m = %5d  tau = %.7f  tau/c_m = %.6f  (rest/c_m = %.6f)   %.0f s" % (m, float(tau), float(nu), float(REST / c(m)), time.time() - t0), flush=True)
print("even m in [26, %d] with tau(m) > 0.035 c_m:" % MAXM, fails_b[:40], "..." if len(fails_b) > 40 else "", "count", len(fails_b))
print("even m in [26, %d] with tau(m) > 0.0034766:" % MAXM, fails_a)
print("largest tau/c_m over even m in [56, %d]: %.6f at m = %d" % (MAXM, float(largest[0]), largest[1]))
