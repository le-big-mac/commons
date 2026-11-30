"""Role K21.  The counter lib21 against two counters that are not mine:
(1) the definition: /home/agent3/lean/lift-check/even/sixteen/recount16.py (for each divisor d the cyclotomic
    polynomial by integer division, the powers x^b reduced modulo it as integer vectors; a signing is bad at d when
    its signed sum of these vectors is the zero vector) -- the set of signings bad at d, for EVERY divisor d, on
    multisets of 9 to 15 elements on moduli up to 3465 and of twenty-one elements on Z_105, Z_165, Z_195;
(2) the nineteen-element text's lib19.py (the same recursion over the primes, another last step): the vector of the
    least divisors at which bad, on multisets of twenty-one elements in the setting M (setm21.build).
usage: check_lib21.py SEED SECONDS"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/sixteen'); sys.path.insert(0, '/home/agent3/lean/lift-check/even/round19/t19')
import recount16, lib19
import lib21, setm21
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
def structured(m, n):
    """a multiset with few classes modulo each prime power of n, so that many signings are bad"""
    f = lib21.factor(n); cols = []; mods = []
    for p, a in f.items():
        vals = rng.sample(range(p ** a), min(p ** a, rng.choice([2, 3, p, p + 1, m])))
        if rng.random() < 0.5:      # one heavy class
            col = [vals[0]] * m
            for t in rng.sample(range(m), min(m - 1, len(vals) - 1)): col[t] = vals[1 + rng.randrange(len(vals) - 1)]
        else: col = [rng.choice(vals) for _ in range(m)]
        cols.append(col); mods.append(p ** a)
    return [lib21.crt([c[t] for c in cols], mods) for t in range(m)]
def defn_sets(B, n):
    """for each divisor d: the boolean vector (first sign +) of the signings bad at d, from the definition"""
    m = len(B); idx = np.arange(1 << (m - 1), dtype=np.int64)
    A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
    out = {}
    for d in recount16.divisors(n):
        R = recount16.reduced(d); V = A @ R[np.array(B) % d]
        out[d] = ~np.any(V != 0, axis=1)
    return out
n1 = 0; nd = 0; nbad = 0; by = {}
cases = [(9, 105), (9, 315), (11, 1155), (11, 315), (13, 1155), (13, 525), (15, 1155), (15, 3465), (13, 2145), (15, 735), (21, 105), (21, 165), (21, 195)]
half = SECS * 0.6
while time.time() - t0 < half:
    m, n = cases[n1 % len(cases)]
    if m == 21:
        ps = sorted(lib21.factor(n)); B = None
        for _ in range(100):
            exps = {p: (1 if p in ps else 0) for p in (3, 5, 7, 11, 13, 17, 19)}
            if all(p in ps for p in (3, 5, 7)): B, nn = setm21.build(rng, exps, disjoint=rng.random() < 0.7); assert nn == n
            else: B = structured(m, n)
            break
    else: B = structured(m, n)
    ds = defn_sets(B, n)
    for d, vec in ds.items():
        mine = np.zeros(len(vec), bool); mine[lib21.bad_at(B, d)] = True
        assert (mine == vec).all(), ('lib21 against the definition', B, n, d)
        nd += 1; nbad += int(vec.sum())
    tot = 2 * int(np.any(np.array(list(ds.values())), axis=0).sum()); assert tot == lib21.count(B, n)
    n1 += 1; by[(m, n)] = by.get((m, n), 0) + 1
print('seed %s: (1) against the definition (recount16): %d multisets, %d pairs (multiset, divisor) with the set of signings bad at the divisor EQUAL in every one (ASSERTED), and the totals equal; signings (first sign +) bad at some pair, with multiplicity: %d; by (elements, modulus): %s' % (sys.argv[1], n1, nd, nbad, sorted(by.items())))
n2 = 0; nb2 = 0
while time.time() - t0 < SECS:
    exps = {3: rng.choice([1, 2]), 5: rng.choice([1, 2]), 7: 1, 11: rng.choice([1, 2]), 13: 1, 17: rng.choice([0, 1]), 19: rng.choice([0, 1, 2])}
    B, n = setm21.build(rng, exps, disjoint=rng.random() < 0.7)
    f19 = lib19.first_bad(B, n); f21 = lib21.first_bad(B, n)
    assert (f19 == f21).all(), ('lib21 against lib19', B, n)
    n2 += 1; nb2 += 2 * int((f21 > 0).sum())
print('seed %s: (2) against lib19: %d multisets of twenty-one elements in the setting M, the vector of least divisors EQUAL in every one (ASSERTED); bad signings in all: %d; seconds: %d' % (sys.argv[1], n2, nb2, int(time.time() - t0)))
