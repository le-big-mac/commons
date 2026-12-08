"""smooth_bottom_look.py RUNS-FOLDER [PREFIX] : my own count of the checker's "one thing" on the addition (reader/inside-look-report.md, part 5):
sheet 2's bin with the BOTTOM'S FRICTION TAKEN AWAY (mub=0), so that no heaps can stand beside the hole; discs with rolling resisted at 0.3
and free-rolling discs, the filling kept at 2,000 and at 4,000 discs.  The sets are PREFIX-stiff-low, -stiff-high, -free-low, -free-high
(PREFIX is M for the checker's own runs, in its folder).  By my rules: the rate after the first 300 discs with gaps of 15 time units or more
left out (score2.py), and between pauses (gaps of a time unit or more left out); n is the logarithm to the base 2 of the higher filling's
rate over the lower's; the standing zone by score7.py's rule from the snapshots taken while the flow runs (an/inside_look.py)."""
import sys, glob, math, bisect, numpy as np
R = sys.argv[1].rstrip('/') + '/'; PRE = sys.argv[2] if len(sys.argv) > 2 else 'M'
def rates(p, skip=300):
    E = np.loadtxt(p + '.exits', ndmin=2); g = np.diff(E[skip:, 0]); a = g[g < 15.0]; b = g[g < 1.0]; return len(a) / float(a.sum()), len(b) / float(b.sum()), int((g >= 1.0).sum()), int((g >= 15.0).sum())
def standing(p):
    l = open(p + '.log').readline(); W = float(l.split(' W=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; t0 = E[300]; nx = int(W); YMAX = 40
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
    take(t, rows); occ = cnt / max(ns, 1); speed = svy / np.maximum(cnt, 1); plug = float(svy[30:40].sum() / max(cnt[30:40].sum(), 1)); stand = (speed < 0.1 * plug) & (cnt > 0); stand[25:] = False
    return float(occ[stand].sum())
for kind in ('stiff', 'free'):
    S = {}
    for tag in ('low', 'high'):
        P = [p[:-6] for p in sorted(glob.glob(R + '%s-%s-%s/s*.exits' % (PRE, kind, tag))) if 'ended' in open(p[:-6] + '.log').read()]; v = np.array([rates(p) for p in P]); z = [standing(p) for p in P if glob.glob(p + '.snap')]
        mub = open(P[0] + '.log').readline().split(' mub=')[1].split()[0] if P else '?'; se = (v[:, :2].std(axis=0, ddof=1) / math.sqrt(len(v))) if len(v) > 1 else np.array([float('nan')] * 2); S[tag] = (v[:, 0].mean(), se[0], v[:, 1].mean(), se[1], len(v))
        print('%s-%s-%-4s (bottom\'s friction %s) %d runs: rate %6.2f +- %.2f; between pauses %6.2f +- %.2f; gaps of a time unit or more %d, of 15 or more %d; standing discs %s' % (PRE, kind, tag, mub, len(v), S[tag][0], se[0], S[tag][2], se[1], int(v[:, 2].sum()), int(v[:, 3].sum()), ' and '.join('%.0f' % q for q in z) if z else '-'))
    lo, hi = S['low'], S['high']; L = math.log(2)
    print('   %s rolling: n = %+.3f +- %.3f; between pauses n = %+.3f +- %.3f' % (kind, math.log(hi[0] / lo[0]) / L, math.hypot(lo[1] / lo[0], hi[1] / hi[0]) / L, math.log(hi[2] / lo[2]) / L, math.hypot(lo[3] / lo[2], hi[3] / hi[2]) / L))
