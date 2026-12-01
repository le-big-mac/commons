# Referee t23a, second look: the multiset of show943668.out with the prime 23 added (twenty-three different
# residues modulo 23): the count in case (D), S_5 inside S_7.
from ex23 import MS
from pred23 import compare3
els = [1269775, 3539515, 3399661, 3722995, 223030, 1209330, 3835660, 365773, 4295875, 67630, 3494305, 1773322, 1813570,
       1291984, 4203895, 1765600, 1442605, 3438865, 1712665, 3024325, 4612730, 619825, 4945]
primes = [3, 5, 7, 11, 13, 17, 19]
res = {p: [x % p for x in els] for p in primes}
for with23 in (False, True):
    k = {p: 1 for p in primes}; r = dict(res)
    if with23: k[23] = 1; r[23] = list(range(23))
    B = MS(23, k, r)
    D, X, fails, other, ex = compare3(B)
    n, e2 = B.integers()
    print('modulus', n, 'elements', e2)
    print('  S', D['S'], '; exact bad signings', len(X['Bad']), '; W', len(X['W']), '; Z', {q: len(v) for q, v in X['Z'].items()}, '; failures', fails, other)
