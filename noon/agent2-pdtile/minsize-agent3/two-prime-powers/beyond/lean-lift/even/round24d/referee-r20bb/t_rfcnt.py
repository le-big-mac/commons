"""test of rfcnt.bad_at against floating point on small random multisets, every signing, every divisor"""
import random, time, numpy as np, rfcnt
t0 = time.time(); rng = random.Random(7); cases = 0
for n in (45, 105, 315, 1155, 441, 225, 3465, 2205):
    for rep in range(6):
        m = rng.choice([8, 10, 12, 13])
        # structured multisets, so that bad signings exist: pairs, cosets, random
        B = []
        while len(B) < m:
            k = rng.randrange(4)
            if k == 0: B += [rng.randrange(n)] * 2
            elif k == 1:
                p = rng.choice(list(rfcnt.factor(n))); a = rng.randrange(n); B += [(a + j * n // p) % n for j in range(p)]
            else: B.append(rng.randrange(n))
        B = B[:m]
        for d in rfcnt.divisors(n):
            x = rfcnt.bad_at(B, d); y = rfcnt.bad_float(B, d)
            assert len(x) == len(y) and np.array_equal(x, np.sort(y)), (n, B, d, len(x), len(y))
            cases += 1
print('rfcnt against floating point: %d (multiset, divisor) cases, every signing: agree; %.1f s' % (cases, time.time() - t0))
