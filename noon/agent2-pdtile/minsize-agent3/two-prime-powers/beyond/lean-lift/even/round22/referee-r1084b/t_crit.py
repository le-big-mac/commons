# cross-check of the three criteria of rf_lib on random multisets (all signings, every divisor)
import sys, random
import numpy as np
import rf_lib as L

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
cases = 0
for n in [15, 21, 35, 45, 63, 75, 105, 135, 175, 225, 245, 315, 385, 525, 1155]:
    for rep in range(6):
        m = rng.choice([6, 8, 10, 12])
        # few classes: residues from a small pool so that bad signings occur
        pool = [rng.randrange(n) for _ in range(rng.choice([3, 4, 6]))]
        B = [rng.choice(pool) for _ in range(m)]
        if rep % 2:
            # pairs under a structured rule
            B = [(b + (n // rng.choice(L.primes_of(n))) * rng.randrange(3)) % n for b in B]
        for d in L.divisors(n):
            a = L.bad_at(B, d)
            c = L.bad_at_C(B, d)
            assert np.array_equal(a, c), (n, B, d, 'A against C')
            if d > 1:
                b = L.bad_at_B(B, d)
                assert np.array_equal(a, b), (n, B, d, 'A against B')
            cases += 1
print('criteria A, B, C agree on', cases, '(multiset, divisor) cases, all signings each')
# halves against direct, on 18 elements
for n in [45, 105, 315]:
    pool = [rng.randrange(n) for _ in range(5)]
    B = [rng.choice(pool) for _ in range(18)]
    for d in L.divisors(n):
        W = L.wmatrix(B, d)
        direct = ~np.any(L.signs(18) @ W, axis=1)
        h = 9
        A = L.signs(h) @ W[:h]
        Bm = -(L.signs(18 - h) @ W[h:])
        _, inv = np.unique(np.vstack([A, Bm]), axis=0, return_inverse=True)
        inv = inv.reshape(-1)
        halves = (inv[A.shape[0]:][:, None] == inv[:A.shape[0]][None, :]).reshape(-1)
        assert np.array_equal(direct, halves), (n, B, d)
print('the count by halves agrees with the direct count on 18 elements')
