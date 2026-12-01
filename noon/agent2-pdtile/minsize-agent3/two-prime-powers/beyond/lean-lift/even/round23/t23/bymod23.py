"""Role T23.  Proposition 3, "attained": the brief's multiset reduced modulo 105 * (a product of primes of 11, 13, 17, 19),
and modulo 23 times that: thirty-two exact counts (lib23, all divisors).  ASSERTED: each count equals
942240 + 3774 [11] + 994 [13] + 76 [17] + 20 [19] - 4 [11 and 13] + 2 [23 and not 11]."""
import time
from itertools import combinations
import lib23
B0 = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
t0 = time.time(); k = 0
for r in range(5):
    for Pi in combinations((11, 13, 17, 19), r):
        for t in (0, 1):
            n = 105 * (23 if t else 1)
            for q in Pi: n *= q
            c = lib23.count([b % n for b in B0], n)
            f = 942240 + 3774 * (11 in Pi) + 994 * (13 in Pi) + 76 * (17 in Pi) + 20 * (19 in Pi) - 4 * (11 in Pi and 13 in Pi) + 2 * (t and 11 not in Pi)
            assert c == f, (Pi, t, c, f); k += 1
            print('primes %s%s: n = %d: %d = formula' % (list(Pi), ' and 23' if t else '', n, c), flush=True)
print('DONE: %d moduli, each count equals the formula (ASSERTED); seconds %.0f' % (k, time.time() - t0))
