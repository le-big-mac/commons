"""inside_map.py RUNS-FOLDER : the map behind the page's fourth picture.  For the two low-filling sets of sheet 7 (free rolling; rolling
resisted at 0.3), from the snapshots taken while the flow runs (an/inside_look.py's rule), the mean of the two runs of: the mean speed
downwards in each square of side one, over the lowest 24 of height and the bin's whole width of 40, as a share of that set's own speed
on the hole's middle line in the lowest layer; a square that holds discs less than a twentieth of the time is marked "-"; a square of
the standing zone (slower than a tenth of the filling's own sinking speed: score7.py's rule) is marked "S".
One line for each height, from the top down; the hole is the eight squares from 16 to 23 of the lowest line."""
import sys, glob, bisect, numpy as np
R = sys.argv[1].rstrip('/') + '/'; YMAX = 40; ROWS = 24
def run(p):
    l = open(p + '.log').readline(); W = float(l.split(' W=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; t0 = E[300]; nx = int(W)
    cnt = np.zeros((YMAX, nx)); svy = np.zeros((YMAX, nx)); ns = 0; rows = []; t = None
    def take(t, rows):
        nonlocal ns
        if t is None or t < t0 or not rows: return
        i = bisect.bisect_right(E, t)
        if i <= 0 or i >= len(E) or E[i] - E[i - 1] >= 1.0: return
        a = np.array(rows); x, y, vy = a[:, 0], a[:, 1], a[:, 2]; k = (y >= 0) & (y < YMAX) & (x >= 0) & (x < nx); np.add.at(cnt, (y[k].astype(int), x[k].astype(int)), 1); np.add.at(svy, (y[k].astype(int), x[k].astype(int)), -vy[k]); ns += 1
    for line in open(p + '.snap'):
        if line.startswith('#'): take(t, rows); t = float(line.split('t=')[1].split()[0]); rows = []
        else: f = line.split(); rows.append((float(f[1]), float(f[2]), float(f[5])))
    take(t, rows); return cnt / ns, svy / np.maximum(cnt, 1), float(svy[30:40].sum() / cnt[30:40].sum()), W
for c, what in (('I-free-low', 'free rolling'), ('I-stiff-low', 'rolling resisted at 0.3')):
    A = [run(p[:-5]) for p in sorted(glob.glob(R + c + '/s*.snap')) if 'ended' in open(p[:-5] + '.log').read()]; occ = np.mean([a[0] for a in A], axis=0); sp = np.mean([a[1] for a in A], axis=0); plug = np.mean([a[2] for a in A]); W = A[0][3]
    mid = sp[0, int(W / 2) - 1:int(W / 2) + 1].mean(); stand = (sp < 0.1 * plug) & (occ >= 0.05); n = int(stand[:ROWS].sum())
    print('== %s: %s (%d runs); speed on the middle line in the lowest layer %.3f; the filling sinks at %.3f; %d standing squares in the lowest %d of height' % (c, what, len(A), mid, plug, n, ROWS))
    for y in range(ROWS - 1, -1, -1): print('%2d ' % y + ' '.join('  -  ' if occ[y, x] < 0.05 else '  S  ' if stand[y, x] else '%5.3f' % (sp[y, x] / mid) for x in range(int(W))))
