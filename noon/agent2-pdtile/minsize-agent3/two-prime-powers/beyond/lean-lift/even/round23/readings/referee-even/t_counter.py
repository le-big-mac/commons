# test of rfcount against a floating brute force on small random multisets
import random, sys
import rfcount as rc
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
ntest = 0
nbad = 0
for trial in range(120):
    n = rng.choice([6, 8, 9, 12, 15, 18, 20, 24, 30, 36, 45, 60, 63, 72, 90, 105, 120])
    m = rng.randrange(2, 10)
    if rng.random() < 0.5:
        # structured: few classes
        base = [rng.randrange(n) for _ in range(3)]
        B = [rng.choice(base) if rng.random() < 0.5 else (rng.choice(base) + rng.choice(rc.divisors(n))) % n for _ in range(m)]
    else:
        B = [rng.randrange(n) for _ in range(m)]
    sets = rc.bad_sets(B, n, seed=trial)
    mine = set((d, int(s)) for d, arr in sets.items() for s in arr)
    br = rc.brute(B, n)
    ntest += 1
    nbad += len(br)
    assert mine == br, (n, B, len(mine), len(br))
print('multisets tested: %d; pairs (divisor, signing) bad in total: %d; the exact counter and the floating brute force agree on every one' % (ntest, nbad))
