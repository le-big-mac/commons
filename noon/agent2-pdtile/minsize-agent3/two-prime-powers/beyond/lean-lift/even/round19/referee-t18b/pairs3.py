# Second look: Lemma P106 (a class of ten and a class of six) and Lemma P88 (two classes of eight):
# the pairs (eta, eta') of bad signings, both bad at one common divisor, not both of sum 0, counted exactly
# (ref18core.bad_at for every divisor of the modulus), on pairs of classes of my own making: built starts and climbs.
# usage: pairs2.py KIND(106|88) MODULUS SEED SECONDS
import sys, time
import numpy as np
from ref18core import divisors, bad_at, sums_on, factor

kind = sys.argv[1]; n = int(sys.argv[2]); seed = int(sys.argv[3]); secs = float(sys.argv[4])
mC, mK, LIMIT = (10, 6, 976) if kind == '106' else (8, 8, 816)
rng = np.random.default_rng(seed)
ds = divisors(n)
fac = factor(n)
a3 = dict(fac)[3]
rest = [p ** k for p, k in fac if p != 3]
zC = (sums_on(mC, list(range(mC))) == 0)
zK = (sums_on(mK, list(range(mK))) == 0)
cache = {}


def prof(A):
    key = tuple(sorted(A))
    if key not in cache:
        if len(cache) > 300000:
            cache.clear()
        cache[key] = np.array([bad_at(list(key), d) for d in ds], dtype=np.int32)
    return cache[key]


def count(C, K):
    PC, PK = prof(C), prof(K)
    U = (PC.T @ PK) > 0
    both0 = int(PC[0].sum()) * int(PK[0].sum())      # d = 1 is ds[0]: the signings of sum 0
    c = int(U.sum()) - both0
    assert c <= LIMIT, (kind, n, sorted(C), sorted(K), c)
    return c


def elem(digs, res):
    """digits of 3 from the lowest (a3 of them), residues modulo the other prime powers"""
    x, mod = 0, 1
    r3 = sum(d * 3 ** i for i, d in enumerate(digs))
    for r, q in [(r3, 3 ** a3)] + list(zip(res, rest)):
        while x % q != r:
            x += mod
        mod *= q
    return x


def build(m):
    """a class of m elements: a 3-tree by a random splitting, residues from small pools"""
    lvl = int(rng.integers(0, a3))               # digits below lvl are common
    common = [int(rng.integers(0, 3)) for _ in range(lvl)]
    pools = [[int(x) for x in rng.integers(0, q, size=int(rng.integers(1, 4)))] for q in rest]
    out = []
    style = rng.integers(0, 4)
    for t in range(m):
        if style == 0:      # pairs
            u = t // 2
        elif style == 1:    # random
            u = int(rng.integers(0, 100))
        elif style == 2:    # a big class, pairs
            u = 0 if t < m - 4 else 1 + (t - (m - 4)) // 2
        else:
            u = t // 3
        g = np.random.default_rng(seed * 1000003 + u * 7919 + lvl + int(rng.integers(0, 2 ** 20)) * (style == 1))
        digs = common + [int(x) for x in g.integers(0, 3, size=a3 - lvl)]
        if style != 1 and lvl < a3:
            digs[lvl] = u % 3
        res = [pools[i][int(rng.integers(0, len(pools[i])))] if rng.random() < 0.85 else int(rng.integers(0, q)) for i, q in enumerate(rest)]
        out.append((tuple(digs), tuple(res)))
    return out


def move(C, K):
    C2, K2 = list(C), list(K)
    for _ in range(int(rng.choice([1, 1, 2]))):
        A = C2 if rng.random() < mC / (mC + mK) else K2
        t = int(rng.integers(0, len(A)))
        digs, res = list(A[t][0]), list(A[t][1])
        src = (C2 + K2)[int(rng.integers(0, mC + mK))]
        r = rng.random()
        if r < 0.3:
            i = int(rng.integers(0, a3)); digs[i] = int(rng.integers(0, 3))
        elif r < 0.5:
            i = int(rng.integers(0, a3)); digs[i:] = src[0][i:]
        elif r < 0.65:
            digs = list(src[0])
        elif r < 0.85 and rest:
            i = int(rng.integers(0, len(rest))); res[i] = src[1][i]
        elif rest:
            i = int(rng.integers(0, len(rest))); res[i] = int(rng.integers(0, rest[i]))
        A[t] = (tuple(digs), tuple(res))
    return C2, K2


def val(C, K):
    return count([elem(*e) for e in C], [elem(*e) for e in K])


def from_parts(digs, r5, r7):
    res = []
    for q in rest:
        res.append(r5 % q if q % 5 == 0 else (r7 % q if q % 7 == 0 else 0))
    d = list(digs) + [0] * (a3 - len(digs))
    return (tuple(d[:a3]), tuple(res))


def unit(L, vals):
    """digits: zero except the digit of level L"""
    return [tuple([0] * (L - 1) + [v]) for v in vals]


SEEDS_C, SEEDS_K = [], []
if kind == '106':
    ten = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]          # N1's example for beta(10), on Z_45
    SEEDS_C.append([from_parts((x % 3, (x % 9) // 3), x % 5, 0) for x in ten])
    SEEDS_C.append([from_parts((0, x % 3, (x % 9) // 3), x % 5, 0) for x in ten])
    SEEDS_C.append([from_parts((x % 3, (x % 9) // 3), x % 5, x % 5) for x in ten])
    for L in range(1, a3 + 1):
        SEEDS_C.append([from_parts(dg, 0, 0) for dg in unit(L, (0, 0, 0, 0, 0, 0, 1, 1, 2, 2))])
        SEEDS_K.append([from_parts(dg, 0, 0) for dg in unit(L, (0, 0, 1, 1, 2, 2))])
        SEEDS_K.append([from_parts(dg, r5, 0) for dg, r5 in zip(unit(L, (0, 0, 0, 0, 1, 2)), (0, 1, 2, 3, 4, 4))])
        for L2 in range(L + 1, a3 + 1):
            SEEDS_K.append([from_parts(tuple([0] * (L - 1) + [c] + [0] * (L2 - L - 1) + [t]), 0, 0) for c in (0, 1) for t in (0, 1, 2)])
else:
    for L in range(1, a3 + 1):
        for vals in ((0, 0, 0, 0, 1, 1, 2, 2), (0, 0, 0, 0, 0, 0, 1, 1), (0, 0, 0, 1, 1, 1, 2, 2)):
            SEEDS_C.append([from_parts(dg, 0, 0) for dg in unit(L, vals)])
            SEEDS_K.append([from_parts(dg, 0, 0) for dg in unit(L, vals)])
SEEDPAIRS = [(c, k) for c in SEEDS_C for k in SEEDS_K]
t0 = time.time()
best, bestpair, evals, starts = -1, None, 0, 0
hist = {}
while time.time() - t0 < secs:
    C, K = (list(SEEDPAIRS[starts][0]), list(SEEDPAIRS[starts][1])) if starts < len(SEEDPAIRS) else ((list(SEEDS_C[int(rng.integers(0, len(SEEDS_C)))]), build(mK)) if rng.random() < 0.5 else (build(mC), list(SEEDS_K[int(rng.integers(0, len(SEEDS_K)))])))
    cur = val(C, K); evals += 1; starts += 1
    stall = 0
    while stall < 250 and time.time() - t0 < secs:
        C2, K2 = move(C, K)
        v = val(C2, K2); evals += 1
        if v > cur or (v == cur and rng.random() < 0.5) or rng.random() < np.exp((v - cur) / 6.0):
            stall = 0 if v > cur else stall + 1
            C, K, cur = C2, K2, v
        else:
            stall += 1
        if cur > best:
            best = cur
            bestpair = (sorted(elem(*e) for e in C), sorted(elem(*e) for e in K))
    hist[cur // 100 * 100] = hist.get(cur // 100 * 100, 0) + 1
print('built starts first (' + str(len(SEEDPAIRS)) + ' pairs), then one class built and one random;', 'Lemma', 'P106' if kind == '106' else 'P88', ': modulus', n, 'seed', seed, ': starts', starts, '; pairs of classes counted exactly (each asserted <=', LIMIT, '):', evals)
print('  largest number of pairs met:', best, 'at', bestpair)
print('  ends of the climbs by hundreds:', dict(sorted(hist.items())))
print('no assertion failed')
