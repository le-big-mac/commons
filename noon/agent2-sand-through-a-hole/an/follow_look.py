"""follow_look.py RUNS-FOLDER : a second instrument for the acceleration over the hole (an/inside_look.py takes it from the mean flow:
the change of v squared over two from layer to layer).  This one FOLLOWS SINGLE DISCS: for every disc that stands on the middle line
(within one disc's width of the hole's middle) in a snapshot taken while the flow runs, it looks the same disc up in the next snapshot,
a quarter of a time unit later, and takes its gain of speed downwards over that time.  The gains are averaged by the layer in which the
disc stood at the first of the two snapshots.  A disc that has passed the hole and been put back on top is left out (it is higher in
the second snapshot than in the first).  A quarter of a time unit is long beside the fall through one layer near the hole (a disc at
speed 3 moves three quarters of a layer), so this instrument smears the layers into each other; it is here to say whether the other
one's "more than gravity" and "gravity or less" are an artefact of taking means."""
import sys, glob, math, bisect, numpy as np
R = sys.argv[1].rstrip('/') + '/'; YMAX = 12
def run(p):
    l = open(p + '.log').readline(); W = float(l.split(' W=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; t0 = E[300]
    sa = np.zeros(YMAX); sc = np.zeros(YMAX); prev = None; rows = []; t = None
    def flowing(t):
        i = bisect.bisect_right(E, t); return 0 < i < len(E) and E[i] - E[i - 1] < 1.0
    def take(t, rows):
        nonlocal prev
        if t is None or t < t0 or not rows or not flowing(t): prev = None; return
        cur = {int(r[0]): (r[1], r[2], r[3]) for r in rows}
        if prev is not None and abs((t - prev[0]) - 0.25) < 1e-6:
            for i, (x, y, vy) in prev[1].items():
                if abs(x - 0.5 * W) < 1.0 and 0 <= y < YMAX and i in cur and cur[i][1] <= y: sa[int(y)] += (vy - cur[i][2]) / 0.25; sc[int(y)] += 1
        prev = (t, cur)
    for line in open(p + '.snap'):
        if line.startswith('#'): take(t, rows); t = float(line.split('t=')[1].split()[0]); rows = []
        else: f = line.split(); rows.append((f[0], float(f[1]), float(f[2]), float(f[5])))
    take(t, rows); return sa / np.maximum(sc, 1), sc
print('the gain of speed downwards of single discs on the middle line, over gravity, by the layer they start in (mean of the runs; under it, how many discs)')
print('               ' + ' '.join('%7.1f' % (k + 0.5) for k in range(YMAX)))
for c in ('I-free-low', 'I-free-high', 'I-stiff-low', 'I-stiff-high'):
    A = [run(p[:-5]) for p in sorted(glob.glob(R + c + '/s*.snap')) if 'ended' in open(p[:-5] + '.log').read()]
    print('%-13s  ' % c + ' '.join('%7.2f' % np.mean([a[0][k] for a in A]) for k in range(YMAX))); print('               ' + ' '.join('%7d' % sum(a[1][k] for a in A) for k in range(YMAX)))
