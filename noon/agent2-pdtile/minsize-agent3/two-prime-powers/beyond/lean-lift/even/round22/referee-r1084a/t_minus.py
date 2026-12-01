# The set Pi^-(X, Y): pairs with a common d = 3^v e (v >= 1) such that for NO divisor e' of e both are bad at e'
# (every pair that comes from a signing of III° lies in it, whatever the class Z).  Claim of the referee: |Pi^-| <= 2928 + 14 |N'(X)| in
# case (C2) with Y of 3-split (4,2,2), and every signing of N'(X) outside O*(X) has at most 6 partners of sum 0.
import sys, time, random, math
import numpy as np
from rf_lib import *
import t_cases as T

def pim(n, X, Y):
    ix = info_class(X, n); iy = info_class(Y, n)
    mx, my = ix['masks'], iy['masks']
    sx = sums(10); sy = sums(8)
    J = {}
    for e in divisors(n):
        if e % 3 == 0: continue
        j = np.zeros((1024, 256), bool)
        for e2 in divisors(e):
            if mx[e2].any() and my[e2].any(): j |= np.outer(mx[e2], my[e2])
        J[e] = j
    P = np.zeros((1024, 256), bool); Pm = P.copy()
    for d in divisors(n):
        v = v3(d)
        if v == 0 or not (mx[d].any() and my[d].any()): continue
        e = d // 3**v
        Q = np.outer(mx[d], my[d])
        P |= Q & ~np.outer(mx[e], my[e]); Pm |= Q & ~J[e]
    ok = (sx[:, None] + sy[None, :]) != 0
    P &= ok; Pm &= ok
    lone = ix["Np"] & ~ix["Ostar"]
    tot12 = 0
    for h in np.flatnonzero(ix["Np"]):
        a_ = int(P[h][sy != 0].sum()); b_ = int(Pm[h][sy == 0].sum()) if lone[h] else 0
        tot12 = max(tot12, a_ + b_)
    part = Pm[lone][:, sy == 0].sum(axis=1) if lone.any() else np.zeros(0, int)
    return ix, iy, int(P.sum()), int(Pm.sum()), (int(part.max()) if len(part) else 0), tot12

named = {
    'p2956': (2835, [0, 0, 504, 504, 756, 756, 1512, 1512, 1953, 1953], [7, 652, 1057, 1702, 2107, 2107, 2107, 2437]),
    'p2952': (2835, [0, 0, 1386, 1386, 2772, 2772, 1218, 1218, 1869, 1869], [2430, 2430, 2430, 1701, 1540, 1, 2675, 1946]),
    'p2992': (2297295, [0, 0, 1072071, 1072071, 2144142, 2144142, 663663, 663663, 2246244, 2246244], [1007370, 1007370, 1007370, 302940, 1446445, 459460, 1458380, 1043120]),
}
for k, (n, X, Y) in named.items():
    ix, iy, p, pm, part, t12 = pim(n, X, Y)
    print("%s: |Pi| = %d, |Pi^-| = %d, most partners of sum 0 of a signing of N'(X) outside O*(X): %d; most partners (type A in Pi, sum 0 in Pi^-) of a signing of N'(X): %d" % (k, p, pm, part, t12))

seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
cnt = 0; fails = 0; best = (-1, None); bestpart = 0; hist = {}
while time.time() - t0 < secs:
    k = rng.choice((2, 3, 3)); q = rng.choice((5, 35, 55, 385, 25, 175)); n = 3**k * q
    spx = rng.choice([(6, 2, 2)] * 5 + [(4, 4, 2), (8, 2), (10,)]); spy = rng.choice([(4, 2, 2)] * 5 + [(6, 2), (5, 3), (3, 3, 2)])
    if spx == (10,):
        t = [0] * 10
        qs = T.qpart(10, q, rng, 'five'); X = [crt([(a, 3**k), (b, q)]) for a, b in zip(t, qs)]
    else:
        X = T.make(spx, rng.randrange(1, k + 1), k, q, rng, 'five', rng.choice((0.2, 0.5, 0.8)))
    Y = T.make(spy, rng.randrange(1, k + 1), k, q, rng, rng.choice(('orient', 'orient', 'pool')), rng.choice((0.5, 0.9)))
    ix, iy, p, pm, part, t12 = pim(n, X, Y)
    npx = int(ix['Np'].sum()); cnt += 1
    if npx == 0: continue
    hist[npx] = hist.get(npx, 0) + 1
    bad_ = pm > 2952 or part > 6 or pm > p or (iy["split"] == (4, 2, 2) and t12 > 12)
    best12 = max(globals().get("best12", 0), t12)
    if iy['split'] == (4, 2, 2) and pm > 2928 + 12 * npx: bad_ = True
    if bad_:
        fails += 1; print("FAIL", n, X, Y, p, pm, part, flush=True)
    if pm > best[0]: best = (pm, (n, X, Y, p))
    bestpart = max(bestpart, part)
print("seed %d: %d pairs in %d s, with N'(X) not empty: %s; failures %d; largest |Pi^-| met: %s; most partners of sum 0 met: %d; most partners in all met: %d" % (seed, cnt, time.time() - t0, hist, fails, best, bestpart, best12))
