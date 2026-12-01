# test of rncount.count against the slow reference (polynomial remainders) on random small multisets
import random
import sys
import rncount as rc

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
mods = [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 21, 27, 30, 36, 45, 60, 63, 75, 90, 105, 135, 180, 210, 315]
tests = 0
nonzero = 0
for trial in range(400):
    n = random.choice(mods)
    m = random.randint(1, 9)
    kind = random.random()
    if kind < 0.3:
        B = [random.randrange(n) for _ in range(m)]
    elif kind < 0.6:
        # structured: many elements in few classes so that there are bad signings
        ds = rc.divisors(n)
        d = random.choice(ds)
        B = [(random.randrange(n // d) * d + random.choice([0, 0, 1, 2]) * random.choice(ds)) % n for _ in range(m)]
    else:
        base = [random.randrange(n) for _ in range(3)]
        B = [random.choice(base) + random.choice([0, n // random.choice(rc.divisors(n))]) for _ in range(m)]
        B = [b % n for b in B]
    slow = rc.bad_slow(B, n)
    total, by_least, by_d, least, _ = rc.count(B, n)
    fast = {int(i): int(least[i]) for i in range(1 << m) if least[i]}
    tests += 1
    if slow:
        nonzero += 1
    if slow != fast:
        print("MISMATCH", n, B, len(slow), total)
        sys.exit(1)
print("tests", tests, "with bad signings", nonzero, "all agree (sets and least divisors)")
