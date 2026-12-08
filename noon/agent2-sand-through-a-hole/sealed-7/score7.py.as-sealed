"""score7.py RUNS-FOLDER : the score of sheet 7 (expectations-7.md): inside the bin, from snapshots.
The sets I-free-low, I-free-high, I-stiff-low, I-stiff-high are runs of sheet 2's bin (40 wide, hole 8, smooth side walls, the filling kept
at 2,000 and at 4,000 discs; free rolling, and rolling resisted at 0.3) made again with a snapshot of every disc's place and velocity four
times in a time unit.  Snapshots before the 300th disc has passed are left out.  From the rest, for each run:
  the MIDDLE LINE: discs whose middle lies within one disc's width of the hole's middle line, in layers one disc high from the bottom up:
    their mean speed downwards v(y), and how closely they lie (discs to a unit of area);
  the ACCELERATION on the middle line, in units of gravity: the change of v squared over two from one layer to the next (what a disc that
    moves with the mean flow gains in a unit of height);
  the STANDING ZONE: the squares of side one, in the lowest 25 of height, in which the mean speed downwards is less than a tenth of the
    filling's own sinking speed far above the hole (its mean between heights 30 and 40); how many discs they hold; and the SLOPE of its
    top: for each column of squares from 1 to 10 out from the hole's edge, on both sides, the height of the highest standing square, and
    the straight line through those heights from the hole's edge (its angle to the bottom).
A set's figure is the mean over its runs, with the error from their scatter where there are two or more."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'; YMAX = 40
def run(p):
    l = open(p + '.log').readline(); W, D = float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2); t0 = E[300, 0]; nx = int(W)
    cnt = np.zeros((YMAX, nx)); svy = np.zeros((YMAX, nx)); mc = np.zeros(YMAX); mv = np.zeros(YMAX); ns = 0; rows = []; t = None
    def take(t, rows):
        nonlocal ns
        if t is None or t < t0 or not rows: return
        a = np.array(rows); x, y, vy = a[:, 0], a[:, 1], a[:, 2]; k = (y >= 0) & (y < YMAX) & (x >= 0) & (x < nx); iy = y[k].astype(int); ix = x[k].astype(int)
        np.add.at(cnt, (iy, ix), 1); np.add.at(svy, (iy, ix), -vy[k]); m = k & (np.abs(x - 0.5 * W) < 1.0); np.add.at(mc, y[m].astype(int), 1); np.add.at(mv, y[m].astype(int), -vy[m]); ns += 1
    for line in open(p + '.snap'):
        if line.startswith('#'): take(t, rows); t = float(line.split('t=')[1].split()[0]); rows = []
        else: f = line.split(); rows.append((float(f[1]), float(f[2]), float(f[5])))
    take(t, rows)
    v = mv / np.maximum(mc, 1); dens = mc / (2.0 * ns); acc = np.diff(0.5 * v ** 2) * -1.0          # layer k to layer k+1 is one unit up: the gain going DOWN from k+1 to k
    occ = cnt / ns; speed = svy / np.maximum(cnt, 1); plug = float(svy[30:40].sum() / cnt[30:40].sum()); stand = (speed < 0.1 * plug) & (cnt > 0); stand[25:] = False
    held = float(occ[stand].sum()); xl, xr = 0.5 * (W - D), 0.5 * (W + D); hs = []
    for s in range(1, 11):
        for col in (int(math.floor(xl - s)), int(math.floor(xr + s - 1e-9))):
            if 0 <= col < nx: w = np.nonzero(stand[:, col])[0]; hs.append((s - 0.5, (w.max() + 1) if len(w) else 0))
    hs = np.array(hs, dtype=float); slope = float(np.sum(hs[:, 0] * hs[:, 1]) / np.sum(hs[:, 0] ** 2)); ang = math.degrees(math.atan(slope))
    return dict(v=v, dens=dens, acc=acc, held=held, ang=ang, plug=plug, ns=ns, D=D, amax=float(acc[:int(D)].max()))
def aset(c):
    out = [run(p[:-5]) for p in sorted(glob.glob(R + c + '/s*.snap')) if 'ended' in open(p[:-5] + '.log').read()]; return out if out else None
def ms(v): return (float(np.mean(v)), float(np.std(v, ddof=1) / math.sqrt(len(v))) if len(v) > 1 else 0.0)
S = {c: aset(c) for c in ('I-free-low', 'I-free-high', 'I-stiff-low', 'I-stiff-high')}
for c in S:
    if S[c] is None: print('%-13s no runs' % c); continue
    A = S[c]; D = int(A[0]['D']); q = lambda key, k=None: ms([a[key] if k is None else a[key][k] for a in A])
    print('%-13s %d runs, %s snapshots; speed down on the middle line at heights 0.5, %g, %g, %g: %s; the filling sinks at %.3f' % (c, len(A), '+'.join(str(a['ns']) for a in A), D / 2 + 0.5, D + 0.5, 2 * D + 0.5, ', '.join('%.3f +- %.3f' % q('v', k) for k in (0, D // 2, D, 2 * D)), q('plug')[0]))
    print('%-13s   discs to a unit of area on the middle line at heights 0.5, 1.5, %g, 30.5: %s' % ('', D + 0.5, ', '.join('%.3f +- %.3f' % q('dens', k) for k in (0, 1, D, 30))))
    print('%-13s   acceleration over gravity from layer to layer, heights 1 to %d: %s; the greatest: %.2f +- %.2f' % ('', D, ' '.join('%.2f' % q('acc', k)[0] for k in range(D)), q('amax')[0], q('amax')[1]))
    print('%-13s   the standing zone holds %.0f +- %.0f discs; its top rises at %.1f +- %.1f degrees from the hole\'s edge' % ('', q('held')[0], q('held')[1], q('ang')[0], q('ang')[1]))
lines = []
def line(k, text, value, held, enough=True):
    lines.append((k, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (k, lines[-1][1], text, value))
g = lambda c, key, k=None: ms([a[key] if k is None else a[key][k] for a in S[c]])[0]
ok = all(S[c] is not None for c in S)
if ok:
    D = int(S['I-free-low'][0]['D'])
    line(1, 'the standing zone of the stiff-rolling discs holds at least twice as many discs as that of the free-rolling ones (low filling)', 'stiff %.0f, free %.0f' % (g('I-stiff-low', 'held'), g('I-free-low', 'held')), g('I-stiff-low', 'held') >= 2 * g('I-free-low', 'held'))
    line(2, 'its top rises more steeply by more than 10 degrees (low filling)', 'stiff %.1f, free %.1f degrees' % (g('I-stiff-low', 'ang'), g('I-free-low', 'ang')), g('I-stiff-low', 'ang') > g('I-free-low', 'ang') + 10)
    r = [(g('I-free-low', 'v', D) / g('I-free-low', 'v', 0)) ** 2, (g('I-stiff-low', 'v', D) / g('I-stiff-low', 'v', 0)) ** 2]
    line(3, 'one hole\'s width above the bottom the discs on the middle line have less than a quarter of the v squared with which they cross the bottom (both kinds, low filling)', 'free %.3f, stiff %.3f of it' % tuple(r), max(r) < 0.25)
    line(4, 'free rolling, the high filling: somewhere within one hole\'s width of the bottom the acceleration on the middle line is more than 1.1 times gravity', 'the greatest %.2f (low filling: %.2f)' % (g('I-free-high', 'amax'), g('I-free-low', 'amax')), g('I-free-high', 'amax') > 1.1)
    line(5, 'rolling resisted: nowhere within one hole\'s width of the bottom is it more than 1.1 times gravity, at either filling', 'the greatest %.2f and %.2f' % (g('I-stiff-low', 'amax'), g('I-stiff-high', 'amax')), max(g('I-stiff-low', 'amax'), g('I-stiff-high', 'amax')) <= 1.1)
    rr = [g('I-stiff-high', 'v', k) / g('I-stiff-low', 'v', k) for k in (0, D // 2, D)]
    line(6, 'rolling resisted: the speed on the middle line at heights 0.5, %g and %g is the same at both fillings to within 4 in 100' % (D / 2 + 0.5, D + 0.5), 'high over low: ' + ', '.join('%.3f' % x for x in rr), all(0.96 <= x <= 1.04 for x in rr))
    rd = g('I-stiff-low', 'dens', 0) / g('I-free-low', 'dens', 0)
    line(7, 'on the middle line in the lowest layer the stiff-rolling discs lie less than 0.85 times as close as the free-rolling ones (low filling)', 'stiff over free: %.3f' % rd, rd < 0.85)
else:
    for k in range(1, 8): line(k, 'no runs', '-', False, False)
h = sum(1 for _, s in lines if s == 'HELD'); fl = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, fl, v))
