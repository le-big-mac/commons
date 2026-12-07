"""line_points.py RUNS-FOLDER : the points behind looks/line-look.out, one to a line, for the page's picture of the line.
For the three sets in the bin 60 wide, in bands of ten of the filling's height from 170 down to 30 (as line_look.py takes them):
the set, the middle of the band, the mean rate of the set's runs in it, the mean pressure on the bottom (the bottom's force over
its length W - D).  Then the straight line through rate squared against pressure, as line_look.py fits it."""
import sys, glob, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
def bands(c):
    l = open(sorted(glob.glob(R + c + '/s*.log'))[0]).readline(); W, D = float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0])
    S = [np.loadtxt(p, ndmin=2) for p in sorted(glob.glob(R + c + '/s*.samples'))]; out = []
    for hi in range(170, 30, -10):
        v = []
        for s in S:
            a, b = first_below(s[:, 2], hi), first_below(s[:, 2], hi - 10)
            if a is None or b is None or b <= a + 1: continue
            v.append(((s[b, 10] - s[a, 10]) / (s[b, 0] - s[a, 0]), float(np.mean(s[a + 1:b + 1, 4])) / (W - D)))
        if len(v) >= 3: v = np.array(v); out.append((hi - 5, float(v[:, 0].mean()), float(v[:, 1].mean())))
    return out
pts = [(c,) + x for c in ('A1', 'A2', 'A6a') for x in bands(c)]
print('set  filling  rate  pressure-on-the-bottom   (%d points)' % len(pts))
for c, h, q, p in pts: print('%-4s %4d %7.2f %8.1f' % (c, h, q, p))
p = np.array([x[3] for x in pts]); q = np.array([x[2] for x in pts]); c = np.polyfit(p, q ** 2, 1)
print('line: rate squared = %.1f + %.3f * pressure' % (c[1], c[0]))
