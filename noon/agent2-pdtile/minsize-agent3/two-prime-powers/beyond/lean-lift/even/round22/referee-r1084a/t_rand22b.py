# The regime where |III°| can pass 17592: X five pairs, one pair in each class modulo 5, 3-split (6,2,2) at level 2 with the six (2,2,2)
# at level 3; Y of 3-split (4,2,2) at level 1, each class constant modulo 27, residues 0/1 at random at the primes of q; Z four elements
# from a pool of one or two.  Twenty-two elements on Z_(81 q), every signing, every divisor.  usage: t_rand22b.py SEED SECONDS
import sys, time, random, math
from rf_lib import *
import t_row22 as R

seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
cnt = 0; fails = 0; hist = {}; best = (0, None); besttot = 0
while time.time() - t0 < secs:
    q = rng.choice((5, 5, 35, 35, 55, 385)); ps = sorted(factorize(q).keys()); n = 27 * q
    others = [p for p in ps if p != 5]
    X = []
    for i, r27 in enumerate((0, 9, 18, 3, 6)):
        x = crt([(r27, 27), (i, 5)] + [(0, p) for p in others]); X += [x, x]
    Y = []
    for r27 in (0, 0, 0, 0, 1, 1, 2, 2):
        Y.append(crt([(r27, 27)] + [(rng.choice((0, 0, 1)), p) for p in ps]))
    zpool = [rng.randrange(n) for _ in range(rng.choice((1, 1, 2)))]
    N, B = R.lift(n, X, Y, [rng.choice(zpool) for _ in range(4)], 4)
    tot, iiio, pi = R.count_row("b%d" % cnt, N, B, (10, 8, 4))
    cnt += 1; hist[iiio] = hist.get(iiio, 0) + 1
    if iiio > 6 * pi or iiio > 17712 or tot > 836930:
        fails += 1; print("FAIL", N, B, tot, iiio, pi, flush=True)
    if iiio > best[0]: best = (iiio, (N, B))
    besttot = max(besttot, tot)
print("SUMMARY family b, seed %d: %d multisets of twenty-two elements counted over all signings in %d s; failures %d; values of III° met: %s; largest III° %s; largest count met %d" % (
    seed, cnt, time.time() - t0, fails, sorted(hist.items()), best, besttot))
