# t_pairs88.py SEED SECONDS -- for E: two classes of eight on one modulus: the exact number of pairs of bad signings with a
# common divisor, not both of sum 0, against the formula F for two classes and against 752.
import sys, time
from itertools import product
import numpy as np
import exact3 as ex, chk, gen, built

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(seed)
t0 = time.time()
FAIL = []
best = 0
n_p = 0
n752 = 0
bestex = None


def pairs(As):
    groups = []
    for a in As:
        g = {}
        for mk, sm in zip(a['masks'].tolist(), a['sums'].tolist()):
            if mk:
                e = g.setdefault(mk, [0, 0])
                e[0 if sm else 1] += 1
        groups.append(g)
    tot = 0
    for (m0, c0), (m1, c1) in product(*[g.items() for g in groups]):
        if m0 & m1:
            tot += (c0[0] + c0[1]) * (c1[0] + c1[1]) - c0[1] * c1[1]
    return tot


def one(Ks, n):
    global best, n_p, n752, bestex
    As = [chk.analyse(K, n) for K in Ks]
    kmax = ex.v3(n)
    ct = pairs(As)
    o, zeta = [], []
    for a in As:
        levs = list(a['lev'].values())
        if None in levs:
            FAIL.append(('level', Ks, n))
            return
        m = min(levs) if levs else kmax + 1
        o.append([sum(1 for l in levs if l == v) for v in range(kmax + 1)])
        zeta.append([70 if v < m else 24 for v in range(kmax + 1)])
        if any(a['z'][v] > zeta[-1][v] for v in range(kmax + 1)):
            FAIL.append(('zeta', Ks, n))
    F = sum((o[0][v] + zeta[0][v]) * (o[1][v] + zeta[1][v]) - zeta[0][v] * zeta[1][v] for v in range(kmax + 1))
    n_p += 1
    if not (ct <= F <= 752):
        FAIL.append(('bound', Ks, n, ct, F))
        print("FAIL", Ks, n, ct, F, flush=True)
    if ct > best:
        best = ct
        bestex = (Ks, n)
    n752 += ct == 752


for k in (2, 3, 4):
    for a, b in product(range(1, k + 1), repeat=2):
        one([[3 ** (a - 1) * x for x in (0, 0, 0, 0, 1, 1, 2, 2)], [3 ** (b - 1) * x for x in (0, 0, 0, 0, 1, 1, 2, 2)]], 3 ** k)
S8 = [(4, 2, 2), (4, 2, 2), (6, 2), (5, 3), (6, 1, 1), (4, 3, 1), (3, 3, 2), None]
while time.time() - t0 < secs:
    k = int(rng.integers(2, 6))
    q = [1, 5, 7, 35][int(rng.integers(4))]
    if k == 5 and q == 35:
        q = 5
    P = 3 ** k
    Ks = []
    for _ in range(2):
        if q % 5 == 0 and rng.random() < 0.3:
            K, n_, m_, name = built.built(rng, k=k, q=q, shape=[1, 2, 3, 5, 6][int(rng.integers(5))])
        else:
            T3 = gen.class3(8, S8[int(rng.integers(len(S8)))], int(rng.integers(1, k + 1)), k, rng)
            K = gen.build(T3, P, q, rng)
        Ks.append(K)
    one(Ks, P * q)
print("seed", seed, "seconds %.0f" % (time.time() - t0))
print("pairs of classes of eight:", n_p, " largest exact count:", best, " pairs with 752:", n752, " example:", bestex)
print("FAILURES:", len(FAIL))
for f in FAIL[:10]:
    print("   ", f)
