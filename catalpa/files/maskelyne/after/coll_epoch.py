#!/usr/bin/env python3
"""AFTER THE RUN (not on the sheet). A second look at the creep that does not use what the first look used.

The first look (block_slopes.py) took each star's readings WITHIN one block of nights (one hut, one position) about
that star's own mean, against the date. This one takes, for each star seen in both positions at one hut, half the
difference of its east mean and its west mean (that star's "collimation" at that hut) and sets it against the
middle of its east and west mean dates. If the zero crept at a steady rate d, a star's collimation is
   c0 + d x (middle date),
so stars whose readings fall later should show a larger collimation, by the same rate. The two looks share no
difference of readings: the first uses a star against itself within a position, this one uses one star against
another across the two positions.

usage: coll_epoch.py                 the readings with xi Draconis's two readings moved (after/data-xi)
       coll_epoch.py made FOLDER [D] a made-up table; with D, a creep of D seconds in ten days is put into its
                                     north-side readings first (the truth planted), to see the look find it
The marked readings are left out. Errors from the scatter of the stars about the line."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, math
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import reduce as R
H = os.path.expanduser('~/maskelyne/'); made = len(sys.argv) > 2 and sys.argv[1] == 'made'
R.DATA = (sys.argv[2].rstrip('/') + '/') if made else H + 'after/data-xi/'
O, SL = R.load(); ID, m2, n = R.identify(O, SL, quiet=True); R.prepare(O, ID)
plant = float(sys.argv[3]) if made and len(sys.argv) > 3 else 0.0
if plant:
    for o in O:
        if o['y'] is not None and o['side'] == 'N':
            o['y'] += (1.0 if o['face'] == 'E' else -1.0) * plant * (o['jd'] - R.JDM) / 10.0
out = []; res = {}
for side in 'SN':
    P = []
    for st in sorted(set(o['star'] for o in O if o['y'] is not None)):
        e = [o for o in O if o['star'] == st and o['side'] == side and o['face'] == 'E' and o['y'] is not None and not o['colons']]
        w = [o for o in O if o['star'] == st and o['side'] == side and o['face'] == 'W' and o['y'] is not None and not o['colons']]
        if e and w:
            c = 0.5 * (sum(o['y'] for o in e) / len(e) - sum(o['y'] for o in w) / len(w))
            t = 0.5 * (sum(o['jd'] for o in e) / len(e) + sum(o['jd'] for o in w) / len(w))
            P.append((st, t, c, 4.0 / (1.0 / len(e) + 1.0 / len(w))))          # weight: one over the variance, in units of one reading's
    t0 = sum(p[1] * p[3] for p in P) / sum(p[3] for p in P)
    X = [(p[1] - t0) / 10.0 for p in P]; Y = [p[2] for p in P]; W = [p[3] for p in P]
    sw = sum(W); mx = sum(w * x for w, x in zip(W, X)) / sw; my = sum(w * y for w, y in zip(W, Y)) / sw
    sxx = sum(w * (x - mx) ** 2 for w, x in zip(W, X)); b = sum(w * (x - mx) * (y - my) for w, x, y in zip(W, X, Y)) / sxx
    rss = sum(w * (y - my - b * (x - mx)) ** 2 for w, x, y in zip(W, X, Y)); s1 = math.sqrt(rss / (len(P) - 2)); eb = s1 / math.sqrt(sxx)
    line = '%s hut: %2d stars seen in both positions; their middle dates span %.1f days; collimation in the mean %.2f"; it changes by %+.2f" for each ten days of middle date (error %.2f"; one reading scatters %.2f" by this)' % (
        'south' if side == 'S' else 'north', len(P), max(p[1] for p in P) - min(p[1] for p in P), my, b, eb, s1)
    print(line); out.append(line); res[side] = (b, eb)
both = sum(res[k][0] / res[k][1] ** 2 for k in 'SN') / sum(1 / res[k][1] ** 2 for k in 'SN'); eboth = 1 / math.sqrt(sum(1 / res[k][1] ** 2 for k in 'SN'))
line = 'both huts together: %+.2f" in ten days (error %.2f")%s' % (both, eboth, ('   [a creep of %+.2f was put into the north side]' % plant) if plant else '')
print(line); out.append(line)
if not made:
    open(H + 'after/out/coll-epoch.out', 'w').write('\n'.join(out) + '\n')
