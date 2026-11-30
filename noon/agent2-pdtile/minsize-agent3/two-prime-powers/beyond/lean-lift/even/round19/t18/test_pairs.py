"""T18, after the referees' reports: test of Lemma P106 (a class of ten and a class of six bad at one divisor) and of
Lemma P88 (two classes of eight).  Exact (lib18.bad_at), all signings of each class.  For a pair of multisets C, K on
one modulus: the number of pairs (eta, eta') of bad signings, both bad at one common divisor, not both of sum 0.
ASSERTED: at most 976 for (ten, six); at most 816 for (eight, eight).  PRINTED: the largest numbers met (the classes
are built as random 3-trees, by pairs or by single elements, on moduli 3^a and 3^a*5, and improved by a short climb).
usage: test_pairs.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib18
seed, SECS = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
FULL = {}; SUMS = {}
for m in (6, 8, 10):
    a = lib18.signs(m).astype(np.int64); FULL[m] = np.vstack([a, -a]); SUMS[m] = FULL[m].sum(axis=1)
CACHE = {}
def badsets(K, n):
    key = (tuple(sorted(K)), n)
    if key not in CACHE:
        if len(CACHE) > 20000: CACHE.clear()
        out = {}
        for d in lib18.divisors(n):
            h = lib18.bad_at(list(key[0]), d, lib18.signs(len(K))); out[d] = np.concatenate([h, h])
        CACHE[key] = out
    return CACHE[key]
def pairs(C, K, n):
    bc = badsets(C, n); bk = badsets(K, n)
    U = np.zeros((1 << len(C), 1 << len(K)), dtype=bool)
    for d in bc: U |= bc[d][:, None] & bk[d][None, :]
    sc = SUMS[len(C)][np.argsort(np.argsort(np.arange(1 << len(C))))]
    # the order of badsets is that of FULL for the SORTED multiset; sums do not depend on the order of the elements
    not0 = (SUMS[len(C)][:, None] != 0) | (SUMS[len(K)][None, :] != 0)
    return int((U & not0).sum())
def tree(size, n3, depth):
    if size == 0: return []
    if 3 ** depth >= n3 or size == 1 or rng.random() < 0.2: return [0] * size
    opts = [p for k in (1, 2, 3) for p in parts_of(size, k)]
    if size % 2 == 0 and rng.random() < 0.6: opts = [p for p in opts if all(x % 2 == 0 for x in p)] or opts
    p = rng.choice(opts); digs = rng.sample(range(3), len(p)); out = []
    for q, dg in zip(p, digs): out += [dg * 3 ** depth + x for x in tree(q, n3, depth + 1)]
    return out
def parts_of(total, k, cap=None):
    cap = total if cap is None else cap
    if k == 0: return [()] if total == 0 else []
    out = []
    for first in range(min(cap, total - (k - 1)), 0, -1):
        if first * k < total: break
        out += [(first,) + r for r in parts_of(total - first, k - 1, first)]
    return out
def build(size, n):
    n3 = 1
    while n % (3 * n3) == 0: n3 *= 3
    rest = n // n3; t = tree(size, n3, 0)
    if rest == 1: return [x % n for x in t]
    r5 = [rng.randrange(rest) for _ in range(size)] if rng.random() < 0.5 else [0] * size
    u3 = rest * pow(rest, -1, n3) % n; ur = n3 * pow(n3, -1, rest) % n
    return [(u3 * a + ur * b) % n for a, b in zip(t, r5)]
def climb(C, K, n, steps):
    cur = pairs(C, K, n)
    for _ in range(steps):
        which = rng.random() < 0.5; X = list(C if which else K); i = rng.randrange(len(X))
        new = rng.randrange(n) if rng.random() < 0.4 else (X[i] + (n // 3) * rng.randrange(1, 3)) % n if rng.random() < 0.5 else X[rng.randrange(len(X))]
        mates = [j for j in range(len(X)) if j != i and X[j] == X[i]]
        X[i] = new
        if mates and rng.random() < 0.8: X[mates[0]] = new
        c = pairs(X, K, n) if which else pairs(C, X, n)
        if c >= cur:
            cur = c
            if which: C = X
            else: K = X
    return cur, C, K
best = {(10, 6): (0, None), (8, 8): (0, None)}; cnt = {(10, 6): 0, (8, 8): 0}; BOUND = {(10, 6): 976, (8, 8): 816}
NAMED = [((10, 6), 45, [2, 9, 15, 18, 20, 21, 22, 31, 33, 39], [5, 5, 22, 22, 26, 26]),
         ((8, 8), 81, [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 27, 27, 9, 9, 18, 18]),
         ((10, 6), 243, [0, 0, 0, 0, 27, 27, 54, 54, 81, 81], [0, 0, 3, 3, 6, 6]),
         ((10, 6), 243, [0, 0, 0, 0, 3, 3, 3, 3, 6, 6], [0, 0, 81, 81, 162, 162]),
         ((8, 8), 243, [0, 0, 0, 0, 3, 3, 6, 6], [0, 0, 0, 0, 27, 27, 54, 54])]
for kind, n, C, K in NAMED:
    c = pairs(C, K, n); cnt[kind] += 1; assert c <= BOUND[kind], (C, K, n, c)
    print('named pair %s on Z_%d: %s with %s: %d pairs' % (kind, n, C, K, c), flush=True)
    if c > best[kind][0]: best[kind] = (c, (n, C, K))
t0 = time.time()
while time.time() - t0 < SECS:
    kind = rng.choice([(10, 6), (8, 8)]); n = rng.choice([27, 81, 243, 729, 135, 405, 1215])
    C = build(kind[0], n); K = build(kind[1], n)
    c, C, K = climb(C, K, n, rng.choice([0, 0, 15, 40])); cnt[kind] += 1
    assert c <= BOUND[kind], (kind, n, C, K, c)
    if c > best[kind][0]: best[kind] = (c, (n, sorted(C), sorted(K)))
print('seed %d, %.0f seconds; every assertion passed' % (seed, time.time() - t0))
for kind in best:
    print('classes of %d and %d elements: %d starts (each with a climb of 0 to 40 steps, every step counted and asserted); bound %d; largest number of pairs met: %d, on Z_%d: %s with %s' % (kind + (cnt[kind], BOUND[kind], best[kind][0]) + best[kind][1]))
