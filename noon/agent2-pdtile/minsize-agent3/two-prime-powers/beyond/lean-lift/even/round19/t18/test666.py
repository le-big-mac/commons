"""T18: tests of Lemma K6 (a class of six, by its 3-split) and Lemma 666 (three classes of six bad at one divisor).
Exact, from the definition (lib18.bad_at), all 64 signings of each class (lib18 gives the half with first sign +;
the other half is its negative).  usage: test666.py SEED NUMBER_OF_RANDOM_TRIPLES"""
import sys, random, itertools
import numpy as np
import lib18
seed, NR = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
A6 = lib18.signs(6).astype(np.int64); FULL = np.vstack([A6, -A6]); SUM = FULL.sum(axis=1)
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def split_of(K, n):
    """(sorted class sizes at the split level, split level j) ; j = None if all six are congruent modulo every 3^i | n"""
    j = 1
    while n % 3 ** j == 0:
        cl = sorted([sum(1 for b in K if b % 3 ** j == r) for r in set(b % 3 ** j for b in K)], reverse=True)
        if len(cl) > 1: return tuple(cl), j
        j += 1
    return (6,), None
def badsets(K, n):
    """dict d -> boolean vector over the 64 signings (order of FULL)"""
    out = {}
    for d in lib18.divisors(n):
        h = lib18.bad_at(list(K), d, lib18.signs(6)); out[d] = np.concatenate([h, h])
    return out
stats = {}
def check_K6(K, n):
    sp, j = split_of(K, n); bs = badsets(K, n)
    anybad = np.zeros(64, dtype=bool)
    for d in bs: anybad |= bs[d]
    O = anybad & (SUM != 0); nO = int(O.sum())
    assert nO <= 2, (K, n)
    if sp == (6,): assert nO == 0, (K, n); stats[sp] = stats.get(sp, 0) + 1; return
    zge = np.zeros(64, dtype=bool); vs = set()
    for d in bs:
        if v3(d) >= j: zge |= bs[d] & (SUM == 0)
        if (bs[d] & O).any(): vs.add(v3(d))
    nz = int(zge.sum())
    assert all(v >= j for v in vs), (K, n, sp, j, vs)
    if sp in ((5, 1), (3, 2, 1)): assert nO == 0 and nz == 0, (K, n, sp)
    elif sp == (4, 2): assert nO == 0 and nz <= 12, (K, n, sp)
    elif sp == (3, 3): assert all(v > j for v in vs) and nz <= 2, (K, n, sp)
    elif sp == (4, 1, 1): assert all(v == j for v in vs) and nz == 0, (K, n, sp)
    elif sp == (2, 2, 2): assert all(v == j for v in vs) and nz <= 8, (K, n, sp)
    else: raise AssertionError(('a 3-split that is not in the list', sp))
    key = (sp, nO, nz); stats[key] = stats.get(key, 0) + 1
def triples(Ks, n):
    bs = [badsets(K, n) for K in Ks]
    U = np.zeros((64, 64, 64), dtype=bool)
    for d in bs[0]:
        U |= bs[0][d][:, None, None] & bs[1][d][None, :, None] & bs[2][d][None, None, :]
    notall0 = (SUM[:, None, None] != 0) | (SUM[None, :, None] != 0) | (SUM[None, None, :] != 0)
    return int((U & notall0).sum())
def rand_six(n, kind):
    if kind == 0: return [rng.randrange(n) for _ in range(6)]
    if kind == 1:
        P = [rng.randrange(n) for _ in range(3)]; return [x for x in P for _ in range(2)]
    if kind == 2:          # three pairs split at a random level
        j = rng.choice([i for i in range(1, 6) if n % 3 ** i == 0]); a = rng.randrange(n); st = n // 3 ** j * rng.choice([1, 2]) if rng.random() < 0.5 else 3 ** (j - 1) * rng.randrange(1, n)
        P = [a, (a + st) % n, (a + 2 * st) % n]; return [x for x in P for _ in range(2)]
    if kind == 3:          # (3,3) with each three a coset
        a = rng.randrange(n); b = rng.randrange(n); s = n // 3
        return [a, (a + s) % n, (a + 2 * s) % n, b, (b + s) % n, (b + 2 * s) % n]
    a = rng.randrange(n); k = rng.choice([4, 5, 6]); return [a] * k + [rng.randrange(n) for _ in range(6 - k)]
best = 0; cnt = 0; hist = {}
# the three classes of the brief's multiset with 57604, and the classes of the records
NAMED = [([558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381], 2835),
         ([12, 12, 140, 140, 153, 153, 241, 241, 248, 248, 304, 304, 340, 340, 356, 356, 384, 384], 405)]
for B, n in NAMED:
    Ks = [[b for b in B if b % 3 == r] for r in range(3)]; assert all(len(K) == 6 for K in Ks)
    for K in Ks: check_K6(K, n)
    t = triples(Ks, n); print('named multiset on Z_%d: triples %d' % (n, t)); assert t <= 1248
    best = max(best, t)
for K, n in (([6, 12, 3, 9, 10, 5], 15), ([18, 36, 9, 27, 30, 15], 45)):      # a class (4,1,1) with two bad signings outside sum 0, bad at 15
    check_K6(K, n)
assert stats.get(((4, 1, 1), 2, 0), 0) == 2
MODS = [27, 81, 243, 45, 135, 405, 63, 189, 729]
for it in range(NR):
    n = rng.choice(MODS)
    Ks = [[x % n for x in rand_six(n, rng.randrange(5))] for _ in range(3)]
    if it % 3 == 0:        # built: three (2,2,2) classes with split levels chosen at random
        Ks = [rand_six(n, 2) for _ in range(3)]
    for K in Ks: check_K6(K, n)
    t = triples(Ks, n); cnt += 1; assert t <= 1248, (Ks, n, t)
    hist[t] = hist.get(t, 0) + 1; best = max(best, t)
print('seed %d: %d random triples of classes of six on the moduli %s; Lemma K6 asserted for every class, Lemma 666 (at most 1248) for every triple' % (seed, cnt, MODS))
print('largest number of triples met: %d; the five largest values with their numbers of triples of classes: %s' % (best, sorted(hist.items(), reverse=True)[:5]))
print('classes of six by (3-split, |O|, number of signings of sum 0 bad at some d with 3^j | d): ' + '; '.join('%s: %d' % kv for kv in sorted(stats.items(), key=str)))
