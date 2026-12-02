# Referee's test of the three pair numbers of the "second road" (R1264's Remark E1 one size up):
#   two classes of six: pairs of bad signings, bad at one common divisor, not both of sum 0: at most 56 (T14's Remark 66 (b'))
#   a class of eight and a class of six: at most 208 (T16's Remark P86')
#   a class of ten and a class of six: the pairs of R1064's Lemma A (common d = 3^v e, v >= 1, not both bad at e,
#   sum of the two sums not 0): at most 828
# and of what they give for X of fourteen elements in case (C2b): the pairs of PP(X, Y) that have a divisor of a
# level above j_X number at most 36 * 56, 12 * 208, 4 * 828 (asserted inside refpairs for 56 and 828; for 208 here
# through |PP| <= 11696 in refgen2).
import sys, time, random
import numpy as np
import refpairs as R
import refgen as G


def common(C, Y, n, kind):
    IC = R.Info(C, n)
    IY = R.Info(Y, n)
    P = np.zeros((len(IC.sum), len(IY.sum)), bool)
    if kind == 'bad':
        for key in IC.T:
            P |= np.outer(IC.T[key], IY.T[key])
        P &= ~np.outer(IC.sum == 0, IY.sum == 0)
    else:
        for (v, e) in IC.T:
            if v >= 1:
                P |= np.outer(IC.T[(v, e)], IY.T[(v, e)]) & ~np.outer(IC.T[(0, e)], IY.T[(0, e)])
        P &= (IC.sum[:, None] + IY.sum[None, :]) != 0
    return int(P.sum())


def main(seed, seconds):
    rng = random.Random(seed)
    t0 = time.time()
    best = {6: (-1, None), 8: (-1, None), 10: (-1, None)}
    cnt = {6: 0, 8: 0, 10: 0}
    lim = {6: 56, 8: 208, 10: 828}
    fails = 0
    named = [(6, [0, 0, 3, 3, 6, 6], [0, 0, 9, 9, 18, 18], 27), (6, [0, 0, 9, 9, 18, 18], [0, 0, 3, 3, 6, 6], 27),
             (8, [0, 0, 0, 0, 3, 3, 6, 6], [0, 0, 9, 9, 18, 18], 27), (8, [0, 0, 0, 0, 9, 9, 18, 18], [0, 0, 3, 3, 6, 6], 27),
             (10, [0, 0, 9, 9, 18, 18, 3, 3, 6, 6], [0, 0, 27, 27, 54, 54], 81), (10, [0, 0, 9, 9, 18, 18, 3, 3, 6, 6], [1, 1, 28, 28, 55, 55], 81)]
    k = 0
    while time.time() - t0 < seconds:
        if k < len(named):
            size, C, Y, n = named[k]
        else:
            size = rng.choice((6, 8, 10))
            n = rng.choice((81, 243, 81 * 5, 243 * 5, 81 * 35, 27 * 25, 729))
            P = G.Pair(n)
            units = size // 2
            lev0 = rng.randrange(0, 2)
            pre = [rng.randrange(3) for _ in range(lev0)]
            sufs = G.tree(rng, units, lev0, P.K, rng.choice((0.0, 0.3)))
            rm = G.rm_palette(rng, P.m, units, rng.choice(('spread', 'random', 'few', 'equal')))
            C = []
            for u in range(units):
                r3 = G.digits_to_int(pre + sufs[u])
                C += [R.crt(r3, rm[u], P.n3, P.m)] * 2
            if rng.random() < 0.2:
                i = rng.randrange(size)
                C[i] = (C[i] + rng.choice((1, 3, 9, 27)) * P.m) % n
            G.make_Y(rng, P, rng.choice(('222', '222', '33', '411', None)))
            Y = P.ints(P.Y)
        k += 1
        c = common(C, Y, n, 'bad' if size < 10 else 'pp')
        cnt[size] += 1
        if c > lim[size]:
            fails += 1
            print('ABOVE %d: %d on Z_%d C=%s Y=%s' % (lim[size], c, n, C, Y), flush=True)
        if c > best[size][0]:
            best[size] = (c, (n, C, Y))
    for size in (6, 8, 10):
        print('a class of %d and a class of six: %d pairs of classes, largest number of pairs of signings met %d (the number: %d), on %s' % (size, cnt[size], best[size][0], lim[size], best[size][1]))
    print('failures: %d; %.0f s' % (fails, time.time() - t0))


main(int(sys.argv[1]), float(sys.argv[2]))
