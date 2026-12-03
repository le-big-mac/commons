# Test of the lift: B on Z_n, p a prime not dividing n, p != 3, m/2 <= p <= m; B' on Z_(n*p): element i gets class i mod p.
# Asserted by plain counts over all signings: N'(B') >= N'(B); N'(B') = count(B) + new_at_prime(n, p, B');
# every class of B' modulo L*(B') has at most 2 elements (L* by the definition).
# usage: python -B test_lift.py SEED COUNT
import sys, random
import nlib

rng = random.Random(int(sys.argv[1]))
count = int(sys.argv[2])
tot = nz = more = 0
bigclass = 0
while tot < count:
    n = rng.choice([5, 7, 25, 35, 35, 55])
    m = rng.choice([10, 12, 14, 16])
    ps = sorted(nlib.prime_factors(n))
    q = rng.choice(ps)
    if m >= 2 * q and rng.random() < 0.8:
        sizes = [2] * q
        for _ in range((m - 2 * q) // 2):
            sizes[rng.randrange(q)] += 2
        B = [c + q * rng.randrange(n // q) for c in range(q) for _ in range(sizes[c])]
    else:
        B = [rng.randrange(n) for _ in range(m)]
    B.sort()
    cands = [p for p in range((m + 1) // 2, m + 1) if p != 3 and all(p % t for t in range(2, p)) and n % p]
    if not cands:
        continue
    p = rng.choice(cands)
    B2 = [nlib.crt([b, i % p], [n, p]) for i, b in enumerate(B)]
    v0 = nlib.brute(n, B)
    v1 = nlib.brute(n * p, B2)
    res, mult = nlib.to_resmult(B, n)
    r2, m2 = nlib.to_resmult(B2, n * p)
    add = nlib.new_at_prime(n, p, r2, m2)
    Ls, big = nlib.lstar(n * p, r2, m2)
    Ls0, big0 = nlib.lstar(n, res, mult)
    assert v1 >= v0, (n, p, B)
    assert v1 == nlib.count(n, res, mult) + add, (n, p, B, v1, add)
    assert big <= 2 and Ls % p == 0, (n, p, B, Ls, big)
    tot += 1
    nz += (v0 != 0)
    more += (v1 > v0)
    bigclass = max(bigclass, big0)
print('lift test: %d multisets of 10 to 16 elements on Z_5, Z_7, Z_25, Z_35, Z_55 lifted by a prime p in [m/2, m]: all three assertions hold; %d with N\' != 0; in %d the lift has more signings; the largest class modulo L* before the lift was up to %d, after it at most 2' % (tot, nz, more, bigclass))
