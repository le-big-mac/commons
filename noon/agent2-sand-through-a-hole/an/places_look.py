"""places_look.py RUNS-FOLDER : a look made after sheet 9's score: what the inside of each of its ten bins looks like, from the runs that
kept snapshots (starts 1 and 2, a snapshot twice a time unit), beside sheet 7's two bins (none of the five places; all of them).
From the snapshots taken while the flow runs (an/inside_look.py's rule), as the mean of the two runs: the discs in the standing zone by
score7.py's rule (A: sinking slower than a tenth of the filling's own sinking) and by the stricter rule B (the square's mean velocity, in
any direction, shorter than that), left and right of the hole; the acceleration on the hole's middle line in units of gravity from each
layer to the one below, for the lowest eight, and the greatest of them; how close the discs lie in the lowest layer over the hole; the
speed on the middle line in the lowest layer.  (an/zone_look.py with other sets.)"""
import sys, glob, math, bisect, numpy as np
R = sys.argv[1].rstrip('/') + '/'; YMAX = 40
def run(p):
    l = open(p + '.log').readline(); W, D = float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; t0 = E[300]; nx = int(W)
    cnt = np.zeros((YMAX, nx)); sy = np.zeros((YMAX, nx)); sx = np.zeros((YMAX, nx)); mc = np.zeros(YMAX); mv = np.zeros(YMAX); ns = 0; seen = 0; rows = []; t = None
    def take(t, rows):
        nonlocal ns, seen
        if t is None or t < t0 or not rows: return
        seen += 1; i = bisect.bisect_right(E, t)
        if i <= 0 or i >= len(E) or E[i] - E[i - 1] >= 1.0: return
        a = np.array(rows); x, y, vx, vy = a[:, 0], a[:, 1], a[:, 2], a[:, 3]; k = (y >= 0) & (y < YMAX) & (x >= 0) & (x < nx); iy, ix = y[k].astype(int), x[k].astype(int)
        np.add.at(cnt, (iy, ix), 1); np.add.at(sy, (iy, ix), -vy[k]); np.add.at(sx, (iy, ix), vx[k]); m = k & (np.abs(x - 0.5 * W) < 1.0); np.add.at(mc, y[m].astype(int), 1); np.add.at(mv, y[m].astype(int), -vy[m]); ns += 1
    for line in open(p + '.snap'):
        if line.startswith('#'): take(t, rows); t = float(line.split('t=')[1].split()[0]); rows = []
        else: f = line.split(); rows.append((float(f[1]), float(f[2]), float(f[4]), float(f[5])))
    take(t, rows); v = mv / np.maximum(mc, 1); acc = -np.diff(0.5 * v ** 2); occ = cnt / ns; c = np.maximum(cnt, 1); plug = float(sy[30:40].sum() / cnt[30:40].sum()); xl, xr = int(0.5 * (W - D)), int(0.5 * (W + D)); out = {}
    for name, speed in (('A', sy / c), ('B', np.hypot(sx / c, sy / c))):
        st = (speed < 0.1 * plug) & (cnt > 0); st[25:] = False; out[name] = (float(occ[st].sum()), float(occ[:, :xl][st[:, :xl]].sum()), float(occ[:, xr:][st[:, xr:]].sum()))
    return dict(A=out['A'], B=out['B'], acc=acc[:8], close=float(mc[0] / (2.0 * ns)), v0=float(v[0]), ns=ns, seen=seen, plug=plug)
PL = {'H': 'the wedges', 'M': 'the mouth', 'N': 'the inner ring', 'U': 'the outer ring', 'F': 'far above'}
SETS = (('I-free', 'resistance nowhere (sheet 7)'),) + tuple(('P-only-' + p, 'resistance only in ' + PL[p]) for p in 'HMNUF') + tuple(('P-but-' + p, 'resistance everywhere but in ' + PL[p]) for p in 'HMNUF') + (('I-stiff', 'resistance everywhere (sheet 7)'),)
for c, what in SETS:
    for tag in ('low', 'high'):
        A = [run(p[:-5]) for p in sorted(glob.glob(R + '%s-%s/s*.snap' % (c, tag))) if 'ended' in open(p[:-5] + '.log').read()]; m = lambda f: float(np.mean([f(a) for a in A])); acc = np.mean([a['acc'] for a in A], axis=0)
        print('%-14s %-48s %d runs; snapshots kept %s of %s' % (c + '-' + tag, what, len(A), '+'.join(str(a['ns']) for a in A), '+'.join(str(a['seen']) for a in A)))
        print('   standing discs, rule A: %3.0f (left %3.0f, right %3.0f); rule B: %3.0f (left %3.0f, right %3.0f)' % (m(lambda a: a['A'][0]), m(lambda a: a['A'][1]), m(lambda a: a['A'][2]), m(lambda a: a['B'][0]), m(lambda a: a['B'][1]), m(lambda a: a['B'][2])))
        print('   acc/gravity ' + ' '.join('%5.2f' % q for q in acc) + '   the greatest %.2f; closeness in the lowest layer %.3f; speed there %.3f; the filling sinks at %.3f' % (float(acc.max()), m(lambda a: a['close']), m(lambda a: a['v0']), m(lambda a: a['plug'])))
