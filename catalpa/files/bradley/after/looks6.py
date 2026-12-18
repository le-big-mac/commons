#!/usr/bin/env python3
"""After-looks, sixth part: did he print the best-fitting observations? The checker's world of report 96 made again by a plain
reckoning of my own (no star places needed): an observation is the truth plus a scatter s; near each printed date he has m
observations and prints the one nearest his hypothesis; s is set so that the printed ones stand as far from the hypothesis as his
do; then, of all his observations in the year, how many would stand more than 2 seconds from it? He says one.
usage: looks6.py > after/out/looks6.out"""
import os, sys, math, random
sys.path.insert(0, os.path.expanduser('~/bradley/src'))
import bradley as B
D = B.load(); rng = random.Random(72)
print('AFTER-LOOKS, sixth part (not forecasts): a choice of the best-fitting observations, tried on made-up observations')
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
for T, nyear in (('G', 72), ('E', 50)):
    y = [r[1] for r in D[T]]; h = [r[2] for r in D[T]]; n = len(y); d = [a - b for a, b in zip(y, h)]; m0 = sum(d) / n
    target = math.sqrt(sum((v - m0) ** 2 for v in d) / (n - 1))            # the scatter of his printed figures about his column, a constant taken out
    print('TABLE %s: his printed observations stand %.3f from his column (a constant taken out, n - 1); he had %d observations in the year' % (T, target, nyear))
    for m in (1, 2, 3, 5):
        # the root mean square of the nearest of m draws of a unit scatter, by 200,000 trials
        tot = 0.0; N = 200000
        for it in range(N):
            tot += min(abs(rng.gauss(0, 1)) for k in range(m)) ** 2
        r = math.sqrt(tot / N); s = target / r; p = 2 * (1 - Phi(2.0 / s)); exp = nyear * p
        p1 = nyear * p * (1 - p) ** (nyear - 1); p01 = (1 - p) ** nyear + p1
        print('   the nearest of %d printed: one observation would scatter by %.2f; of %d, %.1f would stand more than 2 seconds off; the chance of just one %.3f, of none or one %.3f' % (m, s, nyear, exp, p1, p01))
print('Busch (p. 20): the mean error of one observation in the zenith of Wanstead, from all the years, 0.7824.')
