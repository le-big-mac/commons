#!/usr/bin/env python3
"""AFTER THE RUN (not on the sheet). R6 found a "drift" of the zero. What is it made of? Within each of the four
blocks (south side limb east, south west, north west, north east) the leftovers of a star's readings about that
star's own mean in the block, against the date: one slope a block. A zero creeping one way while the sector stood
gives +d, -d, -d, +d (east +, west -); an error of the star places that grows with time gives the same sign in
both faces of a side. Readings: xi Draconis mended as Zach mended it (after/data-xi/). The marked are left out.
usage: block_slopes.py [made FOLDER]"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, math, json
import numpy as np
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import reduce as R
H = os.path.expanduser('~/maskelyne/')
R.DATA = (sys.argv[2].rstrip('/') + '/') if len(sys.argv) > 2 else H + 'after/data-xi/'
O, SL = R.load(); ID, m2, n = R.identify(O, SL, quiet=True); R.prepare(O, ID)
out = []; res = {}
for side, face in (('S', 'E'), ('S', 'W'), ('N', 'W'), ('N', 'E')):
    use = [o for o in O if o['y'] is not None and not o['colons'] and o['side'] == side and o['face'] == face]
    cnt = {}
    for o in use:
        cnt[o['star']] = cnt.get(o['star'], 0) + 1
    use = [o for o in use if cnt[o['star']] >= 2]           # a star seen once in the block says nothing of a slope
    labs = sorted(set(o['star'] for o in use)); ix = {s: i for i, s in enumerate(labs)}
    t0 = sum(o['jd'] for o in use) / len(use)
    A = np.zeros((len(use), len(labs) + 1)); b = np.zeros(len(use))
    for i, o in enumerate(use):
        A[i, ix[o['star']]] = 1.0; A[i, -1] = (o['jd'] - t0) / 10.0; b[i] = o['y']
    x = np.linalg.lstsq(A, b, rcond=None)[0]; r = b - A @ x; dof = len(use) - len(labs) - 1
    s = math.sqrt(float(r @ r) / dof); se = s * math.sqrt(float(np.linalg.inv(A.T @ A)[-1, -1]))
    days = sorted(set((o['month'], o['day']) for o in use))
    line = '%s side, limb %s: %3d readings of %2d stars seen twice or more, %d-%02d to %d-%02d: the leftovers change by %+.2f" in ten days (error %.2f"; scatter %.2f")' % (
        'south' if side == 'S' else 'north', 'east' if face == 'E' else 'west', len(use), len(labs), days[0][0], days[0][1], days[-1][0], days[-1][1], float(x[-1]), se, s)
    print(line); out.append(line); res[side + face] = (float(x[-1]), se)
d = (res['SE'][0] - res['SW'][0] - res['NW'][0] + res['NE'][0]) / 4; ed = math.sqrt(sum(v[1] ** 2 for v in res.values())) / 4
c = sum(v[0] for v in res.values()) / 4
line = 'as a creep of the zero (east + west - : +,-,-,+): %+.2f" in ten days (error %.2f"); as a change common to all four blocks: %+.2f" (error %.2f")' % (d, ed, c, ed)
print(line); out.append(line)
if len(sys.argv) <= 2:
    open(H + 'after/out/block-slopes.out', 'w').write('\n'.join(out) + '\n')
