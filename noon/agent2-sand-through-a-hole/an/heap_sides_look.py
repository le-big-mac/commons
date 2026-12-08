"""heap_sides_look.py RUNS-FOLDER SET [SET ...] : are the two heaps beside the hole alike?  For each run of the sets that kept snapshots: the
discs standing on the left of the hole and on its right (score7.py's rule, snapshots taken while the flow runs), and how high the
standing squares reach on each side.  (The plain reader measured the page's map: the stiff-rolling discs' left heap flat-topped at 7, the
right one climbing to 15.  Two runs lie in that map.)"""
import sys, glob, bisect, numpy as np
R = sys.argv[1].rstrip('/') + '/'; YMAX = 40
def run(p):
    l = open(p + '.log').readline(); W, D = float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; t0 = E[300]; nx = int(W)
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
    take(t, rows); occ = cnt / ns; speed = svy / np.maximum(cnt, 1); plug = float(svy[30:40].sum() / cnt[30:40].sum()); st = (speed < 0.1 * plug) & (cnt > 0); st[25:] = False; xl = int(0.5 * (W - D)); xr = int(0.5 * (W + D))
    top = lambda a: int(np.nonzero(a.any(axis=1))[0].max() + 1) if a.any() else 0
    return float(occ[:, :xl][st[:, :xl]].sum()), float(occ[:, xr:][st[:, xr:]].sum()), top(st[:, :xl]), top(st[:, xr:])
tot = [0, 0]; ratios = {}
for c in sys.argv[2:]:
    for p in sorted(glob.glob(R + c + '/s*.snap')):
        if 'ended' not in open(p[:-5] + '.log').read(): continue
        a = run(p[:-5]); print('%-14s %s: standing discs left %3.0f, right %3.0f; the standing squares reach %2d high on the left, %2d on the right' % (c, p.split('/')[-1][:-5], a[0], a[1], a[2], a[3])); tot[0] += a[0] > a[1]; tot[1] += a[1] > a[0]; ratios.setdefault(c[0], []).append(max(a[0], a[1]) / max(min(a[0], a[1]), 1e-9))
print('in %d runs the left heap holds more, in %d the right' % tuple(tot))
for k in sorted(ratios):
    r = sorted(ratios[k]); print('sets whose names begin with %s: %d runs; the larger heap over the smaller: median %.2f, from %.2f to %.2f; a quarter larger or more in %d' % (k, len(r), float(np.median(r)), r[0], r[-1], sum(1 for x in r if x >= 1.25)))
