"""R16b: the two counts for an odd number of elements at powers of 7 that Lemma E20 uses, from the definition:
every multiset of eleven elements of Z_7 (all 12376 of them) and of nine elements of Z_7 (all 5005), and random
multisets of eleven and nine elements of Z_49 and Z_343, each counted exactly over all signings at every divisor > 1
(lib18.bad_at).  Asserted: at most 20 bad signings for eleven elements (n(10) = 10) and at most 6 for nine (n(8) = 3,
omega(9) = 6); seven elements: at most 2."""
import itertools, random, time
import numpy as np
import lib18
def nbad(B, n):
    A = lib18.signs(len(B)); bad = np.zeros(len(A), dtype=bool)
    for d in lib18.divisors(n):
        if d > 1: bad |= lib18.bad_at(B, d, A)
    return 2 * int(bad.sum())
t0 = time.time(); rnd = random.Random(7)
for m, bound in ((11, 20), (9, 6), (7, 2)):
    best = 0; cnt = 0; arg = None
    for B in itertools.combinations_with_replacement(range(7), m):
        v = nbad(list(B), 7); cnt += 1
        assert v <= bound, (B, v)
        if v > best: best = v; arg = B
    print('%d elements of Z_7: all %d multisets; the largest number of bad signings is %d (bound %d), at %s' % (m, cnt, best, bound, arg), flush=True)
    for n in (49, 343):
        best = 0; cnt = 0
        while cnt < 1500:
            k = rnd.choice([1, 2, 3, 7]); cls = rnd.sample(range(7), k)
            B = [rnd.choice(cls) + 7 * rnd.randrange(n // 7) if rnd.random() < 0.7 else rnd.randrange(n) for _ in range(m)]
            if rnd.random() < 0.5: B = [7 * (b % (n // 7)) + B[0] % 7 for b in B]      # all in one class modulo 7
            v = nbad(B, n); cnt += 1
            assert v <= bound, (B, n, v); best = max(best, v)
        print('%d elements of Z_%d: %d random multisets; the largest number is %d (bound %d)' % (m, n, cnt, best, bound), flush=True)
print('seconds %.0f' % (time.time() - t0))
