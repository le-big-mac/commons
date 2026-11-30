"""Role T21.  Proposition 3: the brief's multiset reduced modulo 105 * (the product of a set Pi of the primes 11, 13,
17, 19), for each of the sixteen sets: the exact count (lib21) against 247170 + 994 [11] + 272 [13] + 20 [17] + 6 [19]."""
import itertools, lib21
B = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
ADD = {11: 994, 13: 272, 17: 20, 19: 6}; ok = 0
for size in range(5):
    for Pi in itertools.combinations((11, 13, 17, 19), size):
        n = 105
        for q in Pi: n *= q
        cnt = lib21.count([b % n for b in B], n); want = 247170 + sum(ADD[q] for q in Pi)
        print('Pi = %s, modulus %d: exact count %d, formula %d' % (Pi, n, cnt, want)); assert cnt == want; ok += 1
print('%d sets Pi: the exact count of the reduced multiset equals the formula in every one (asserted)' % ok)
