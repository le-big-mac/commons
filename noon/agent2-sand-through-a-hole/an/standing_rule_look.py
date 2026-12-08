"""standing_rule_look.py RUNS-FOLDER : how much the "standing zone" of sheet 7 is its rule's (the checker's point on the addition).
From the snapshots taken while the flow runs (an/inside_look.py's rule), for the four sets of sheet 7, the discs in the squares of the
lowest 25 rows that "stand" by three rules, each against a tenth of the filling's own sinking speed:
  A. the mean speed DOWNWARDS in the square is under it (score7.py's rule);
  B. the length of the square's mean velocity (sideways and downwards together) is under it;
  C. the mean of the discs' own speeds, in any direction, is under it (the checker's "moving slower in any direction").
Also: the mean area of a disc (from one snapshot's diameters), so that "discs to a unit of area" can be said as the share of the area
covered, and the fit of Janda, Zuriguel and Maza (2012) for the share of area covered in the middle of a hole of half-width 4 beads."""
import sys, glob, math, bisect, numpy as np
R = sys.argv[1].rstrip('/') + '/'; YMAX = 40
def run(p):
    l = open(p + '.log').readline(); W = float(l.split(' W=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; t0 = E[300]; nx = int(W)
    cnt = np.zeros((YMAX, nx)); sy = np.zeros((YMAX, nx)); sx = np.zeros((YMAX, nx)); sm = np.zeros((YMAX, nx)); ns = 0; rows = []; t = None; d2 = None
    def take(t, rows):
        nonlocal ns, d2
        if t is None or t < t0 or not rows: return
        i = bisect.bisect_right(E, t)
        if i <= 0 or i >= len(E) or E[i] - E[i - 1] >= 1.0: return
        a = np.array(rows); x, y, vx, vy = a[:, 0], a[:, 1], a[:, 2], a[:, 3]; k = (y >= 0) & (y < YMAX) & (x >= 0) & (x < nx); iy, ix = y[k].astype(int), x[k].astype(int)
        np.add.at(cnt, (iy, ix), 1); np.add.at(sy, (iy, ix), -vy[k]); np.add.at(sx, (iy, ix), vx[k]); np.add.at(sm, (iy, ix), np.hypot(vx[k], vy[k])); ns += 1
        if d2 is None: d2 = float(np.mean(a[:, 4] ** 2))
    for line in open(p + '.snap'):
        if line.startswith('#'): take(t, rows); t = float(line.split('t=')[1].split()[0]); rows = []
        else: f = line.split(); rows.append((float(f[1]), float(f[2]), float(f[4]), float(f[5]), float(f[3])))
    take(t, rows); occ = cnt / ns; c = np.maximum(cnt, 1); plug = float(sy[30:40].sum() / cnt[30:40].sum()); out = []
    for speed in (sy / c, np.hypot(sx / c, sy / c), sm / c):
        st = (speed < 0.1 * plug) & (cnt > 0); st[25:] = False; out.append(float(occ[st].sum()))
    return out, d2
D2 = []
print('discs in the standing zone by three rules (A: sinking slower than a tenth of the filling; B: the square\'s mean velocity shorter than that; C: the discs\' own speeds, in any direction, under it on the mean)')
for c in ('I-free-low', 'I-free-high', 'I-stiff-low', 'I-stiff-high'):
    A = [run(p[:-5]) for p in sorted(glob.glob(R + c + '/s*.snap')) if 'ended' in open(p[:-5] + '.log').read()]; v = np.array([a[0] for a in A]); D2 += [a[1] for a in A]
    print('%-13s %d runs: A %3.0f (%s); B %3.0f (%s); C %3.0f (%s)' % (c, len(A), v[:, 0].mean(), ' and '.join('%.0f' % q for q in v[:, 0]), v[:, 1].mean(), ' and '.join('%.0f' % q for q in v[:, 1]), v[:, 2].mean(), ' and '.join('%.0f' % q for q in v[:, 2])))
area = math.pi / 4 * float(np.mean(D2)); print('the mean area of a disc: %.4f (the mean of the diameters squared %.4f); so 1 disc to a unit of area covers %.3f of it' % (area, float(np.mean(D2)), area))
il = open('/home/agent2/hopper/looks/inside-look.out').read(); fl = il[il.index('== only the snapshots taken WHILE THE FLOW RUNS'):]
import re
for c in ('I-free-low', 'I-free-high', 'I-stiff-low', 'I-stiff-high'):
    m = re.search(r'(?m)^%s .*\n.*\n.*\n +closeness +([\d.]+)' % c, fl); q = float(m.group(1)); print('%-13s on the middle line in the lowest layer: %.3f discs to a unit of area, which is %.2f of the area covered' % (c, q, q * area))
print('Janda, Zuriguel and Maza (2012), their fit for the share covered in the middle of the hole, 0.83 * (1 - 0.50 * exp(-R / 3.3 mm)), beads of 1 mm: at a half-width R of 4 beads %.2f; for wide holes 0.83' % (0.83 * (1 - 0.50 * math.exp(-4 / 3.3))))
