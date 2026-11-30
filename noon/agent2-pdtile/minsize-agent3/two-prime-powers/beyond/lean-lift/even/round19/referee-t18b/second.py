# The multiset met by srch2835-bad-21 with 57604 that is not nine pairs: counted by both programs.
import numpy as np
from ref18core import analyse, divisors, sums_on
from ref18direct import bad_direct
B = [558, 558, 646, 646, 1032, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1924, 1924, 2037, 2381, 2381, 2604]
n = 2835
r = analyse(B, n)
print(B, {k: v for k, v in r.items() if k not in ('cls', 'm', 'F0', 'E_in_II')})
tot = np.zeros(1 << 18, dtype=bool)
for d in divisors(n):
    tot |= bad_direct(B, d)
s = sums_on(18, list(range(18)))
print('by the slow program: bad', int(tot.sum()), ', outside sum 0:', int((tot & (s != 0)).sum()))
assert int(tot.sum()) == r['bad']
from collections import Counter
print('multiplicities:', sorted(Counter(B).values(), reverse=True), '; residues modulo 81:', sorted(b % 81 for b in B), '; modulo 5:', sorted(Counter(b % 5 for b in B).values(), reverse=True), '; modulo 7:', sorted(Counter(b % 7 for b in B).values(), reverse=True))
