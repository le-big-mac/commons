# Referee's direct test of the pair statements that close the rows (10,6,2) and (8,8,2):
#   P(a, k): C of a elements, K of k elements on one odd modulus; the pairs (eta, eta') of bad signings, both bad at one
#   common divisor d, not both of sum 0.  Claimed: P(10,6) <= 976, P(8,8) <= 816; known: P(8,6) <= 208 (attained).
# Exact (rcount with the whole integer vectors).  Random and structured classes, then hill climbing on the count.
# usage: rpairs.py A K SECONDS SEED
import sys, time, random
import numpy as np
from rcount import Counter

a, k, secs, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
LIMIT = {(10, 6): 976, (8, 8): 816, (8, 6): 208}[(a, k)]
rnd = random.Random(seed)
cnts = {}


def counter(n):
    if n not in cnts:
        cnts[n] = Counter(n, seed=seed)
    return cnts[n]


def pairs(n, C, K):
    c = counter(n)
    sC = c.allsums([1] * len(C)) == 0
    sK = c.allsums([1] * len(K)) == 0
    tot = np.zeros((len(sC), len(sK)), dtype=bool)
    for d in c.divs:
        x = c.bad_at(C, d)
        if not x.any():
            continue
        y = c.bad_at(K, d)
        if not y.any():
            continue
        tot |= np.outer(x, y)
    tot &= ~np.outer(sC, sK)
    return 4 * int(tot.sum())


def rand_class(n, size, f3):
    """a class: random 3-adic tree with repeated elements, residues at the other primes from few values"""
    P3 = 3 ** f3
    rest = n // P3
    vals = [rnd.randrange(rest) for _ in range(rnd.choice([1, 1, 2, 3, 5]))]
    out = []
    while len(out) < size:
        r3 = 0
        for l in range(f3):
            r3 += 3 ** l * rnd.choice([0, 0, 0, 1, 2])
        rv = rnd.choice(vals)
        x = (r3 * rest * pow(rest, -1, P3) + rv * P3 * pow(P3, -1, rest)) % n if rest > 1 else r3
        out += [x] * min(rnd.choice([1, 2, 2, 2, 4]), size - len(out))
    return out


def mutate(n, X, f3):
    X = X[:]
    i = rnd.randrange(len(X))
    P3 = 3 ** f3
    r = rnd.random()
    if r < 0.4:
        X[i] = X[rnd.randrange(len(X))]
    elif r < 0.8:
        l = rnd.randrange(f3)
        X[i] = (X[i] + (n // 3 ** (l + 1)) * rnd.randrange(1, 3)) % n
    else:
        X[i] = rnd.randrange(n)
    return X


t0 = time.time()
best = (0, None)
ncount = 0
hist = {}
if (a, k) == (8, 6):
    v = pairs(9, [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 3, 3, 6, 6])
    print('the known pair of the sixteen-element text on Z_9: pairs', v, '(its Remark P86 prime says 208)')
moduli = [(27, 3), (81, 4), (243, 5), (135, 3), (405, 4), (945, 3), (2835, 4), (189, 3), (45, 2)]
while time.time() - t0 < secs:
    n, f3 = rnd.choice(moduli)
    C = rand_class(n, a, f3)
    K = rand_class(n, k, f3)
    cur = pairs(n, C, K); ncount += 1
    assert cur <= LIMIT, ('FAIL', n, C, K, cur)
    stale = 0
    while stale < 150 and time.time() - t0 < secs:
        if rnd.random() < 0.5:
            C2, K2 = mutate(n, C, f3), K
        else:
            C2, K2 = C, mutate(n, K, f3)
        v = pairs(n, C2, K2); ncount += 1
        assert v <= LIMIT, ('FAIL', n, C2, K2, v)
        if v >= cur:
            stale = 0 if v > cur else stale + 1
            C, K, cur = C2, K2, v
        else:
            stale += 1
    hist[cur] = hist.get(cur, 0) + 1
    if cur > best[0]:
        best = (cur, (n, sorted(C), sorted(K)))
print('P(%d,%d): asserted at most %d on every pair of classes counted; %d counts in %.0f s, seed %d' % (a, k, LIMIT, ncount, time.time() - t0, seed))
print('largest met:', best)
print('local maxima (value: climbs):', sorted(hist.items(), reverse=True)[:10])
