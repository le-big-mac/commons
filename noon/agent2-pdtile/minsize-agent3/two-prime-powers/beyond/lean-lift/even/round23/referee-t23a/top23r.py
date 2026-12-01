# The brief's multiset: exact count on Z_111546435 and the comparison with the statements.
import sys, time
import numpy as np
from ex23 import MS
from pred23 import compare
els = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155,
       108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
for primes in ([3, 5, 7, 11, 13, 17, 19, 23], [3, 5, 7, 11, 13, 17, 19]):
    t = time.time()
    B = MS(23, {p: 1 for p in primes}, {p: [x % p for x in els] for p in primes})
    D, X, fails = compare(B)
    print('modulus', B.modulus(), 'exact bad signings', len(X['Bad']), 'predicted', len(D['Bad']), 'W', len(X['W']),
          'Z', {q: len(v) for q, v in X['Z'].items()}, 'info', D['info'], 'divisors with a nonempty set', X['ndiv'],
          'failures', fails, 'seconds %.1f' % (time.time()-t))
