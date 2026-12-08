"""made_up11.py OUT WORLD : made-up files to try score11.py on.  Nothing here is a result.
WORLD 1: under twice the load the pressure over the hole rises where the discs roll freely (1.5 times) and not where rolling is resisted
  (1.05); high up it rises 2.7 times in both; the resisted discs' inner ring 1.15, outer ring 1.6; their bottom beside the hole 1.8 times;
  with 2,000 discs the resisted discs' pressure over the hole is the lower.
WORLD 2: the other way in every line.
WORLD 3: odd forms: a run of F-stiff with no stress file, one whose stress file holds noughts only (nothing was added up), and F-free with
  one run only at the higher filling (lines 1, 3, 5 and 9 void)."""
import sys, os, math, numpy as np
OUT, WORLD = sys.argv[1].rstrip('/') + '/', int(sys.argv[2]); rng = np.random.default_rng(110 + WORLD); T30 = math.tan(math.radians(30))
def run(cond, s, base, fac, bnear, stress=True, zeros=False):
    d = OUT + cond + '/'; os.makedirs(d, exist_ok=True); open(d + 's%d.log' % s, 'w').write('N=2000 W=40 D=8 made up\nstep\nended at t=200\n')
    if not stress: return
    rows = []
    for iy in range(64):
        for ix in range(40):
            cx, cy = ix + 0.5, iy + 0.5; ax = abs(cx - 20); r = math.hypot(ax, cy); wedge = cy < (ax - 4) * T30
            k = 'hole' if (ax < 4 and 1 < cy < 5) else 'wedge' if wedge else 'inner' if 4 <= r < 8 else 'outer' if 8 <= r < 20 else 'high'
            p = 0.0 if zeros or cy > 45 else base.get(k, 30.0) * fac.get(k, 1.0) * (1 + 0.02 * rng.standard_normal()); rows.append((ix, iy, p * 0.9, p * 0.5, 0.0, 0.1, p, p * 0.6, 0.0, 0.1))
    np.savetxt(d + 's%d.stress' % s, np.array(rows), fmt='%d %d %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f', header='made up')
    b = []
    for ix in range(40):
        dd = abs(ix + 0.5 - 20) - 4; f = 0.0 if dd < 0 or zeros else (30.0 * bnear if dd < 4 else 40.0 * (bnear + 1) / 2 if dd < 8 else 50.0) * (1 + 0.02 * rng.standard_normal()); b.append((ix, f * 0.9, f))
    np.savetxt(d + 's%d.bottom' % s, np.array(b), fmt='%d %.5f %.5f', header='made up')
BASE = {1: {'F-free': {'hole': 30.0, 'inner': 40.0, 'outer': 45.0, 'high': 25.0}, 'F-stiff': {'hole': 20.0, 'inner': 35.0, 'outer': 45.0, 'high': 25.0}},
        2: {'F-free': {'hole': 30.0, 'inner': 40.0, 'outer': 45.0, 'high': 25.0}, 'F-stiff': {'hole': 40.0, 'inner': 35.0, 'outer': 45.0, 'high': 25.0}}}
FAC = {1: {'F-free': ({'hole': 1.5, 'inner': 1.5, 'outer': 1.7, 'high': 2.7}, 1.6), 'F-stiff': ({'hole': 1.05, 'inner': 1.15, 'outer': 1.6, 'high': 2.7}, 1.8)},
       2: {'F-free': ({'hole': 1.1, 'inner': 1.1, 'outer': 1.2, 'high': 1.5}, 1.2), 'F-stiff': ({'hole': 1.5, 'inner': 1.6, 'outer': 1.1, 'high': 1.5}, 1.2)}}
W = 1 if WORLD == 3 else WORLD
for c in ('F-free', 'F-stiff', 'F-HMN', 'F-W8'):
    cc = c if c in BASE[W] else 'F-stiff'
    for tag in ('low', 'high'):
        fac, bn = (FAC[W][cc] if tag == 'high' else ({}, 1.0))
        for s in (1, 2, 3, 4):
            if WORLD == 3 and c == 'F-free' and tag == 'high' and s > 1: continue
            run('%s-%s' % (c, tag), s, BASE[W][cc], fac, bn)
        if WORLD == 3 and c == 'F-stiff': run('%s-%s' % (c, tag), 5, BASE[W][cc], fac, bn, stress=False); run('%s-%s' % (c, tag), 6, BASE[W][cc], fac, bn, zeros=True)
print('EXPECTED, world %d: %s' % (WORLD, {1: ', '.join('%d HELD' % k for k in range(1, 10)), 2: ', '.join('%d FAILED' % k for k in range(1, 10)),
                                          3: '1 VOID, 2 HELD, 3 VOID, 4 HELD, 5 VOID, 6 HELD, 7 HELD, 8 HELD, 9 VOID'}[WORLD]))
