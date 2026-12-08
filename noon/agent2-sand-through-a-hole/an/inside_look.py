"""inside_look.py RUNS-FOLDER : a look made after sheet 7's score.  The sealed scorer (score7.py) takes every snapshot after the 300th
disc; but discs that roll stiffly pause and stop under arches, and a snapshot taken while nothing passes shows a bin standing still:
its discs above the hole count into the mean speeds with a speed of nothing, and its lowest layer over the hole is empty.  My made-up
worlds had no pauses in them, so the scorer was never tried on that form of a run.
This look takes the same quantities as score7.py from the snapshots taken WHILE THE FLOW RUNS only: a snapshot is left out if it falls
in a gap of one time unit or more between two discs' passing (the pauses of an/pauses_look.py).  For each set it prints how many
snapshots were kept of how many, and then, as the mean of the runs: the middle line's speed, closeness and acceleration layer by layer
up to two hole's widths, the filling's sinking speed, and the standing zone and its slope (score7.py's rules)."""
import sys, glob, math, bisect, numpy as np
R = sys.argv[1].rstrip('/') + '/'; YMAX = 40
def run(p, flowing):
    l = open(p + '.log').readline(); W, D = float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; t0 = E[300]; nx = int(W)
    cnt = np.zeros((YMAX, nx)); svy = np.zeros((YMAX, nx)); mc = np.zeros(YMAX); mv = np.zeros(YMAX); ns = 0; seen = 0; rows = []; t = None
    def take(t, rows):
        nonlocal ns, seen
        if t is None or t < t0 or not rows: return
        seen += 1
        if flowing:
            i = bisect.bisect_right(E, t)
            if i <= 0 or i >= len(E) or E[i] - E[i - 1] >= 1.0: return
        a = np.array(rows); x, y, vy = a[:, 0], a[:, 1], a[:, 2]; k = (y >= 0) & (y < YMAX) & (x >= 0) & (x < nx); iy = y[k].astype(int); ix = x[k].astype(int)
        np.add.at(cnt, (iy, ix), 1); np.add.at(svy, (iy, ix), -vy[k]); m = k & (np.abs(x - 0.5 * W) < 1.0); np.add.at(mc, y[m].astype(int), 1); np.add.at(mv, y[m].astype(int), -vy[m]); ns += 1
    for line in open(p + '.snap'):
        if line.startswith('#'): take(t, rows); t = float(line.split('t=')[1].split()[0]); rows = []
        else: f = line.split(); rows.append((float(f[1]), float(f[2]), float(f[5])))
    take(t, rows)
    v = mv / np.maximum(mc, 1); dens = mc / (2.0 * ns); acc = -np.diff(0.5 * v ** 2)
    occ = cnt / ns; speed = svy / np.maximum(cnt, 1); plug = float(svy[30:40].sum() / cnt[30:40].sum()); stand = (speed < 0.1 * plug) & (cnt > 0); stand[25:] = False
    held = float(occ[stand].sum()); xl, xr = 0.5 * (W - D), 0.5 * (W + D); hs = []
    for s in range(1, 11):
        for col in (int(math.floor(xl - s)), int(math.floor(xr + s - 1e-9))):
            if 0 <= col < nx: w = np.nonzero(stand[:, col])[0]; hs.append((s - 0.5, (w.max() + 1) if len(w) else 0))
    hs = np.array(hs, dtype=float); ang = math.degrees(math.atan(float(np.sum(hs[:, 0] * hs[:, 1]) / np.sum(hs[:, 0] ** 2))))
    return dict(v=v, dens=dens, acc=acc, held=held, ang=ang, plug=plug, ns=ns, seen=seen, D=D, amax=float(acc[:int(D)].max()), top=float(hs[:, 1].max()))
def ms(v): return (float(np.mean(v)), float(np.std(v, ddof=1) / math.sqrt(len(v))) if len(v) > 1 else 0.0)
for flowing, title in ((False, 'EVERY snapshot after the 300th disc (as score7.py has it)'), (True, 'only the snapshots taken WHILE THE FLOW RUNS')):
    print('== ' + title); S = {}
    for c in ('I-free-low', 'I-free-high', 'I-stiff-low', 'I-stiff-high'):
        A = [run(p[:-5], flowing) for p in sorted(glob.glob(R + c + '/s*.snap')) if 'ended' in open(p[:-5] + '.log').read()]; S[c] = A; D = int(A[0]['D']); q = lambda key, k=None: ms([a[key] if k is None else a[key][k] for a in A])
        print('%-13s %d runs; snapshots kept %s of %s; the filling sinks at %.3f +- %.3f' % (c, len(A), '+'.join(str(a['ns']) for a in A), '+'.join(str(a['seen']) for a in A), q('plug')[0], q('plug')[1]))
        print('   height      ' + ' '.join('%6.1f' % (k + 0.5) for k in range(2 * D + 1)))
        print('   speed down  ' + ' '.join('%6.3f' % q('v', k)[0] for k in range(2 * D + 1)))
        print('   closeness   ' + ' '.join('%6.3f' % q('dens', k)[0] for k in range(2 * D + 1)))
        print('   acc/gravity ' + ' '.join('%6.2f' % q('acc', k)[0] for k in range(2 * D)) + '   (from each layer to the one below it; the greatest within a hole\'s width: %.2f +- %.2f)' % q('amax'))
        print('   the standing zone holds %.0f +- %.0f discs; its top rises at %.1f +- %.1f degrees from the hole\'s edge and reaches %.0f high within ten of it' % (q('held')[0], q('held')[1], q('ang')[0], q('ang')[1], q('top')[0]))
    g = lambda c, key, k=None: ms([a[key] if k is None else a[key][k] for a in S[c]])[0]; D = int(S['I-free-low'][0]['D'])
    print('   stiff, high filling over low: speed on the middle line at heights 0.5, %g, %g: %s; closeness in the lowest layer %.3f' % (D / 2 + 0.5, D + 0.5, ', '.join('%.3f' % (g('I-stiff-high', 'v', k) / g('I-stiff-low', 'v', k)) for k in (0, D // 2, D)), g('I-stiff-high', 'dens', 0) / g('I-stiff-low', 'dens', 0)))
    print('   free,  high filling over low: speed on the middle line at heights 0.5, %g, %g: %s; closeness in the lowest layer %.3f' % (D / 2 + 0.5, D + 0.5, ', '.join('%.3f' % (g('I-free-high', 'v', k) / g('I-free-low', 'v', k)) for k in (0, D // 2, D)), g('I-free-high', 'dens', 0) / g('I-free-low', 'dens', 0)))
    print('   stiff over free, low filling: closeness in the lowest layer %.3f; standing discs %.1f times; the greatest acceleration: free %.2f and %.2f (low, high), stiff %.2f and %.2f' % (g('I-stiff-low', 'dens', 0) / g('I-free-low', 'dens', 0), g('I-stiff-low', 'held') / g('I-free-low', 'held'), g('I-free-low', 'amax'), g('I-free-high', 'amax'), g('I-stiff-low', 'amax'), g('I-stiff-high', 'amax')))
