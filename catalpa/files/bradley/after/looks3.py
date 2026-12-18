#!/usr/bin/env python3
"""After-looks, third part: the pick of "the day reckoned from noon" among seven readings of his dates, tried on made-up columns
(a best pick is told only with its planted rate).   usage: looks3.py > after/out/looks3.out"""
import os, sys, math, random
sys.path.insert(0, os.path.expanduser('~/bradley/src'))
import bradley as B
sys.path.insert(0, os.path.expanduser('~/bradley/after'))
import looks2 as L2                      # prints its own lines when loaded; they go to this output's head
stars = B.stars; D = B.load(); rms = B.rms; rng = random.Random(1727)
print('AFTER-LOOKS, third part (not forecasts): made-up "by the hypothesis" columns of 20.17, rounded to halves, reckoned for one reading of the dates and read by another')
for T in 'GE':
    st = B.star(*B.STAR[T]); dates = [r[0] for r in D[T]]
    civil = [B.passage(st, *d) for d in dates]; astro = [stars.transit_jd(st, d[0], d[1], d[2] + B.OS, reckoning='astronomical') for d in dates]
    read = {'civil': L2.table_at(T, civil), 'noon': L2.table_at(T, astro), 'a day later': L2.table_at(T, [j + 1 for j in civil]), 'a day earlier': L2.table_at(T, [j - 1 for j in civil])}
    h = [B.SIGN[T] * r[2] for r in D[T]]
    his = {k: rms(tb.fit(h, 'N')[1]) for k, tb in read.items()}
    print('TABLE %s: his own column leaves: %s' % (T, ', '.join('%s %.3f' % (k, v) for k, v in his.items())))
    for truth in ('civil', 'noon'):
        n = 2000; lo = {k: [] for k in read}; pick = {k: 0 for k in read}; asgood = 0
        for it in range(n):
            off = rng.uniform(-0.25, 0.25); col = [round((20.17 * u + off) / 0.5) * 0.5 for u in read[truth].u]
            r = {k: rms(tb.fit(col, 'N')[1]) for k, tb in read.items()}
            for k in read: lo[k].append(r[k])
            pick[min(r, key=r.get)] += 1
            other = 'noon' if truth == 'civil' else 'civil'
            asgood += (r[other] <= his['noon'] and r[truth] >= his['civil']) if truth == 'civil' else 0
        mean = lambda v: sum(v) / len(v); q = lambda v, p: sorted(v)[int(p * len(v))]
        print('   columns truly reckoned for the %s day: leftovers when read as %s; the least falls on: %s'
              % (truth, '; '.join('%s %.3f (%.3f to %.3f)' % (k, mean(lo[k]), q(lo[k], 0.025), q(lo[k], 0.975)) for k in read), ', '.join('%s %d' % (k, v) for k, v in pick.items())))
        if truth == 'civil':
            print('   ... and in %d of %d such columns the noon reading leaves as little as his column does by it (%.3f) while the civil reading leaves as much as his does (%.3f)' % (asgood, n, his['noon'], his['civil']))
