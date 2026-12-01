# Random multisets of twenty-two elements with first split (10,8,4), and of twenty with (10,8,2): Lemma III1084 and Remark E
# against the count over all signings.  usage: t_rand22.py ZSIZE SEED SECONDS
import sys, time, random, math
import numpy as np
from rf_lib import *
import t_cases as T
import t_row22 as R

zs = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed); t0 = time.time()
fac = math.comb(zs, zs // 2); cnt = 0; fails = 0; eq = 0; big = 0; best = (0, None); besttot = 0; above = 0
while time.time() - t0 < secs:
    k = rng.choice((2, 3, 3)); q = rng.choice((1, 5, 5, 35, 35, 7)); n = 3**k * q
    spx = rng.choice([(6, 2, 2)] * 5 + [(4, 4, 2)] * 2 + [(8, 2), (6, 4), (5, 5), (7, 3), (4, 3, 3), (5, 3, 2)])
    spy = rng.choice([(4, 2, 2)] * 5 + [(6, 2), (5, 3), (3, 3, 2), (4, 4), (6, 1, 1), (4, 3, 1)])
    mx = rng.choice(('five', 'five', 'const', 'pairs')) if q % 5 == 0 else rng.choice(('const', 'pairs'))
    my = rng.choice(('orient', 'orient', 'const', 'pool')) if q > 1 else 'const'
    ps = rng.choice((0.3, 0.6, 0.9))
    X = T.make(spx, rng.randrange(1, k + 1), k, q, rng, mx, ps); Y = T.make(spy, rng.randrange(1, k + 1), k, q, rng, my, ps)
    zpool = [rng.randrange(n) for _ in range(rng.choice((1, 1, 2)))]
    Z0 = [rng.choice(zpool) for _ in range(4)]
    N, B = R.lift(n, X, Y, Z0, zs)
    tot, iiio, pi = R.count_row("r%d" % cnt, N, B, (10, 8, zs))
    cnt += 1
    if iiio == fac * pi: eq += 1
    if iiio > fac * 2932: above += 1
    if iiio > fac * pi or iiio > fac * 2992 or iiio > fac * 2952 or (zs == 4 and tot > 836930):
        fails += 1; print("FAIL", N, B, tot, iiio, pi, flush=True)
    if iiio > best[0]: best = (iiio, (N, B))
    besttot = max(besttot, tot)
print("SUMMARY class of %d, seed %d: %d multisets counted over all signings in %d s; failures %d; III° = %d |Pi| in %d; III° above %d in %d; largest III° met %s; largest count met %d" % (
    zs, seed, cnt, time.time() - t0, fails, fac, eq, fac * 2932, above, best, besttot))
