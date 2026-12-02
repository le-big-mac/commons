# Referee n24b: test of my Fact P: a signing of 14, 16 or 18 elements that is bad at some e prime to 105 has sum 0.
# Structured random multisets on moduli whose primes are 11, 13, 17; counts from the definition (cntb.py).
import random, sys
import cntb, buildb
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 81)
def lay(p, m, rng):
    mode = rng.random()
    if mode < 0.35 and m >= p:        # one full group with single elements and one or two bigger classes
        extra = m - p
        a = rng.randrange(0, extra + 1)
        sizes = [1 + a, 1 + extra - a] + [1] * (p - 2)
        return buildb.classes(sizes, p, rng)
    if mode < 0.5 and m >= p:         # a full group (1^p) and the others in one or two classes outside: second level
        return [rng.randrange(p) for _ in range(m)]
    if mode < 0.75:
        return [rng.randrange(rng.choice([1, 2, 3])) for _ in range(m)]
    return [rng.randrange(p) for _ in range(m)]
tot = 0; nz = 0
for trial in range(1500):
    m = rng.choice([14, 16, 18])
    mods = rng.choice([[11, 13], [11, 17], [13, 17], [121], [169], [11, 13, 17], [121, 13]])
    res = []
    for q in mods:
        if q in (121, 169):
            p = 11 if q == 121 else 13
            base = lay(p, m, rng)
            res.append([b + p * (rng.randrange(p) if rng.random() < 0.5 else 0) for b in base])
        else:
            res.append(lay(q, m, rng))
    B, n = buildb.combine(res, mods)
    sets, h = cntb.bad_sets(B, n, nonzero_only=False)
    bad_any = sum(len(c) for d, (c, s) in sets.items())
    bad_nz = sum(int((s != 0).sum()) for d, (c, s) in sets.items())
    assert bad_nz == 0, (m, B, n)
    tot += 1
    if bad_any:
        nz += 1
print('Fact P:', tot, 'multisets of 14, 16, 18 elements on moduli with the primes 11, 13, 17;', nz, 'of them have a bad signing at some divisor > 1 (all of sum 0); asserted: no signing outside sum 0 is bad at a divisor > 1: no assertion failed')
