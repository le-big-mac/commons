#!/usr/bin/env python3
"""AFTER THE RUN (not on the sheet). R6's drift with an honest range: the nights drawn again within their side and
face (as the sheet does for R1), 4,000 times; the drift and the difference of latitude with the drift term, each
time. Readings: xi Draconis mended as Zach mended it (after/data-xi/), or a made-up table (made FOLDER)."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, random
sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import reduce as R
H = os.path.expanduser('~/maskelyne/')
R.DATA = (sys.argv[2].rstrip('/') + '/') if len(sys.argv) > 2 else H + 'after/data-xi/'
O, SL = R.load(); ID, m2, n = R.identify(O, SL, quiet=True); R.prepare(O, ID)
f0 = R.fit(O, drift=True); f1 = R.fit(O)
cells = {}
for o in O:
    if o['y'] is not None:
        cells.setdefault((o['side'], o['face']), set()).add((o['month'], o['day']))
cells = {k: sorted(v) for k, v in cells.items()}
rnd = random.Random(1778); D = []; P = []; P1 = []; N = 4000
for _ in range(N):
    m = {}
    for k in sorted(cells):
        for dt in (rnd.choice(cells[k]) for _ in cells[k]):
            m[k + dt] = m.get(k + dt, 0) + 1
    w = lambda o: 0.0 if o['colons'] else float(m.get((o['side'], o['face'], o['month'], o['day']), 0))
    f = R.fit(O, weight=w, drift=True)
    if f['rank'] == f['npar']:
        D.append(f['dr']); P.append(f['dphi'])
D.sort(); P.sort(); q = lambda v, p: v[min(len(v) - 1, int(p * len(v)))]
out = ['with the drift term: difference of latitude %.2f" (formal error %.2f"), drift %+.3f" in ten days (formal error %.3f"); without it %.2f"' % (f0['dphi'], f0['se'], f0['dr'], f0['se_dr'], f1['dphi']),
       'the nights drawn again %d times (%d usable): the drift from %+.3f" to %+.3f" (16th to 84th hundredth), %+.3f" to %+.3f" (2.5th to 97.5th); nought or less in %d draws' % (N, len(D), q(D, 0.16), q(D, 0.84), q(D, 0.025), q(D, 0.975), sum(d <= 0 for d in D)),
       '   the difference of latitude with the drift term: from %.2f" to %.2f" (16th to 84th), %.2f" to %.2f" (2.5th to 97.5th)' % (q(P, 0.16), q(P, 0.84), q(P, 0.025), q(P, 0.975))]
print('\n'.join(out))
if len(sys.argv) <= 2:
    open(H + 'after/out/drift-range.out', 'w').write('\n'.join(out) + '\n')
