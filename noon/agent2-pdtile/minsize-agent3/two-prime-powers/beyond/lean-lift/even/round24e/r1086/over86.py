# Can the set T of Lemma F86, and III deg of a multiset of the row, have more than the tree's 60176 ?
# The family: X = (6,2,2) at level jX with its class of six (2,2,2) at level v6, five pairs in the five classes of 5
# (ten equal signs are bad at 5: N'(X) has 2 signings); Y = (4,2,2) at level aY; Z = (2,2,2) at level vZ; Y and Z in
# one class of 5.  All orders of the four levels among 1..5, on Z_1215.  Exact (integer forms).
# usage: over86.py family | multiset jX v6 aY vZ | random SEED COUNT
import sys, itertools
import numpy as np
from lib86 import *
n = 1215
DIVS = exactn.divisors(n)
WIT = [(1 << i, 1 << DIVS.index(d // 3 ** v3(d))) for i, d in enumerate(DIVS) if v3(d) >= 1]
def groups(K):
    bt = badtable(K, n, DIVS); sm = signs(len(K)).sum(axis=1)
    mask = np.zeros(1 << len(K), dtype=np.int64)
    for i, d in enumerate(DIVS): mask |= bt[d].astype(np.int64) << i
    g = {}
    for i in range(len(mask)):
        if mask[i]: g[(int(mask[i]), bool(sm[i] == 0))] = g.get((int(mask[i]), bool(sm[i] == 0)), 0) + 1
    return g
def tcount(X, Y, Z):
    gX, gY, gZ = groups(X), groups(Y), groups(Z); T = 0
    for (mx, zx), cx in gX.items():
        for (my, zy), cy in gY.items():
            if not mx & my: continue
            for (mz, zz), cz in gZ.items():
                if zx and zy and zz: continue
                c = mx & my & mz
                if any(c & bd and not c & be for bd, be in WIT): T += cx * cy * cz
    return T
def crt35(r3, r5):
    return [(a + 243 * ((r - a) * pow(243, -1, 5) % 5)) % n for a, r in zip(r3, r5)]
def triple(jX, v6, aY, vZ):
    q = lambda l: 3 ** (l - 1)
    X = crt35([0, 0, q(v6), q(v6), 2 * q(v6), 2 * q(v6), q(jX), q(jX), 2 * q(jX), 2 * q(jX)], [0, 0, 1, 1, 2, 2, 3, 3, 4, 4])
    Y = crt35([0, 0, 0, 0, q(aY), q(aY), 2 * q(aY), 2 * q(aY)], [0] * 8)
    Z = crt35([0, 0, q(vZ), q(vZ), 2 * q(vZ), 2 * q(vZ)], [0] * 6)
    return X, Y, Z
if sys.argv[1] == 'family':
    res = []
    for jX, v6, aY, vZ in itertools.product(range(1, 6), repeat=4):
        if not jX < v6: continue
        X, Y, Z = triple(jX, v6, aY, vZ)
        T = tcount(X, Y, Z); assert T <= 61472
        res.append((T, jX, v6, aY, vZ))
    res.sort(reverse=True)
    print('the family on Z_1215: %d orders of the levels; the largest |T|:' % len(res))
    for r in res[:8]: print('  |T| = %d for j_X = %d, v_6 = %d, a_Y = %d, v_Z = %d' % r)
    print('orders with |T| > 60176: %d; every |T| is at most 61472 (asserted)' % sum(1 for r in res if r[0] > 60176))
elif sys.argv[1] == "multiset":
    jX, v6, aY, vZ = (int(x) for x in sys.argv[2:6])
    X, Y, Z = triple(jX, v6, aY, vZ)
    print('|T| of the triple: %d' % tcount(X, Y, Z))
    # the multiset of twenty-four elements on Z_3645: X = 0, Y = 1, Z = 2 modulo 3, the levels one higher
    def up(K, r): return [((3 * (b % 243) + r) + 729 * (((b % 5) - (3 * (b % 243) + r)) * pow(729, -1, 5) % 5)) % 3645 for b in K]
    B = up(X, 0) + up(Y, 1) + up(Z, 2)
    assert all(b % 5 == c % 5 for b, c in zip(B, X + Y + Z))
    print('MULTISET ' + ','.join(str(b) for b in B))
if sys.argv[1] == 'random':
    # a random search in a wider family: X five pairs in the five classes of 5 (N'(X) not empty), Y four pairs (or a
    # class of four equal elements and two pairs), Z three pairs, Y and Z in one class of 5; the pairs of each class in a
    # random tree of classes modulo 3^5.  Exact |T| for each triple; asserts |T| <= 61472.
    import random, time
    seed = int(sys.argv[2]); count = int(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
    def tree(npairs):
        out = []
        def rec(cnt, level, prefix):
            if cnt == 1 or level > 5:
                out.extend([prefix] * cnt); return
            if rng.random() < 0.35:
                rec(cnt, level + 1, prefix + rng.randrange(3) * 3 ** (level - 1)); return
            if cnt >= 3 and rng.random() < 0.6:
                x = rng.randint(1, cnt - 2); y = rng.randint(1, cnt - x - 1); parts = [x, y, cnt - x - y]
            else:
                x = rng.randint(1, cnt - 1); parts = [x, cnt - x]
            digs = rng.sample(range(3), len(parts))
            for pt, dg in zip(parts, digs): rec(pt, level + 1, prefix + dg * 3 ** (level - 1))
        rec(npairs, 1, 0)
        return [r for r in out for _ in range(2)]
    best = (0, None); above = 0; k = 0; hist = {}
    while k < count and time.time() - t0 < 500:
        X = crt35(tree(5), [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]); Y = crt35(tree(4), [0] * 8); Z = crt35(tree(3), [0] * 6)
        T = tcount(X, Y, Z); k += 1
        assert T <= 61472, (X, Y, Z, T)
        if T > 60176: above += 1; hist[T] = hist.get(T, 0) + 1
        if T > best[0]: best = (T, (X, Y, Z))
    print('random pair trees on Z_1215, seed %d: %d triples with N\'(X) not empty; the largest |T| = %d; triples above 60176: %d, their values: %s; %d s' % (seed, k, best[0], above, sorted(hist.items()), time.time() - t0))
    print('  the largest: X %s Y %s Z %s' % best[1])
    print('  every |T| is at most 61472 (asserted)')
