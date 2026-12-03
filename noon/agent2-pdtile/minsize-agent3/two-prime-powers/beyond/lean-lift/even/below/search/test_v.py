# vanishes() against the reduction modulo Phi_d, and new_at_prime with the large-e path forced (BIG = 1) against the plain count
import sys, random, numpy as np
import nlib
rng = random.Random(int(sys.argv[1]))
tot = zero = 0
for d in [5, 7, 25, 35, 49, 55, 77, 125, 175, 245, 385, 455, 539, 875, 1001, 1225]:
    for it in range(300):
        kind = rng.randrange(3)
        if kind == 0:
            items = [(rng.randrange(d), rng.choice([-2, -1, 1, 2])) for _ in range(rng.randrange(1, 9))]
        else:
            items = []
            for _ in range(rng.randrange(1, 4)):
                p = rng.choice(list(nlib.prime_factors(d)))
                x = rng.randrange(d); c = rng.choice([-2, -1, 1, 1, 2])
                items += [((x + t * (d // p)) % d, c) for t in range(p)]
            if kind == 2 and items:
                items.append((rng.randrange(d), rng.choice([-1, 1])))
        img = sum(c * nlib.redmat(d)[:, b % d] for b, c in items)
        ref = not np.any(img)
        got = nlib.vanishes(d, items)
        tot += 1; zero += ref
        assert ref == got, (d, items, ref, got)
print('vanishes() agrees with the reduction modulo Phi_d on %d signed multisets (%d of them vanish), 16 moduli' % (tot, zero))
nlib.BIG = 1
tot = nz = 0
for n in [35, 55, 385, 455, 175, 1925, 1001]:
    L = nlib.part3(n); ps = sorted(nlib.prime_factors(L))
    for it in range(60):
        m = rng.choice([8, 10, 12, 14, 16])
        B = []
        while len(B) < m - 2:
            p = rng.choice(ps); x = rng.randrange(n)
            B += [(x + t * (n // p)) % n for t in range(p)] * rng.choice([1, 1, 2])
        B = B[:m]
        B += [rng.choice(B) for _ in range(m - len(B))]
        if rng.random() < 0.3:
            B = [rng.randrange(n) for _ in range(m)]
        ref = nlib.brute(n, B)
        res, mult = nlib.to_resmult(B, n)
        got = nlib.count(n, res, mult)
        tot += 1; nz += (ref != 0)
        assert ref == got, (n, B, ref, got)
print('count() with the large-e path forced agrees with the plain count on %d multisets (%d with N\' != 0), 7 moduli' % (tot, nz))
