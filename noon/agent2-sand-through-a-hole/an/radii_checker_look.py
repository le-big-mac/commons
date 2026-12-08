"""radii_checker_look.py CHECKER-RUNS-FOLDER : my own count of the checker's "one thing" on sheet 8 (reader/where-look-report.md, part 6):
sheet 8's bin and program with the resistance to rolling only within 4 of the hole's middle (X-in4) and only beyond 20 of it (X-out20),
starts 1 and 2 at each filling; the runs are the checker's, in its folder.  By sheet 8's reckoning (score8.py): the rate after the first 300
discs with gaps of 15 time units or more left out, the rate between pauses, and n as the logarithm to the base 2 of the higher filling's
rate over the lower's."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def rates(p, skip=300):
    E = np.loadtxt(p + '.exits', ndmin=2); g = np.diff(E[skip:, 0]); a = g[g < 15.0]; b = g[g < 1.0]; return len(a) / float(a.sum()), len(b) / float(b.sum()), int((g >= 1.0).sum()), int((g >= 15.0).sum())
for c, what in (('X-in4', 'resistance only within 4 of the hole\'s middle'), ('X-out20', 'resistance only beyond 20 of the hole\'s middle')):
    S = {}
    for tag in ('low', 'high'):
        P = [p[:-6] for p in sorted(glob.glob(R + '%s-%s/s*.exits' % (c, tag))) if 'ended' in open(p[:-6] + '.log').read()]; v = np.array([rates(p) for p in P]); se = v[:, :2].std(axis=0, ddof=1) / math.sqrt(len(v)); S[tag] = (v[:, 0].mean(), se[0], v[:, 1].mean(), se[1])
        print('%-8s %-5s %s: %d runs: rate %6.2f +- %.2f; between pauses %6.2f +- %.2f; gaps of a time unit or more %d, of 15 or more %d' % (c, tag, what, len(v), S[tag][0], se[0], S[tag][2], se[1], int(v[:, 2].sum()), int(v[:, 3].sum())))
    lo, hi = S['low'], S['high']; L = math.log(2); print('   n = %+.3f +- %.3f; between pauses n = %+.3f +- %.3f' % (math.log(hi[0] / lo[0]) / L, math.hypot(lo[1] / lo[0], hi[1] / hi[0]) / L, math.log(hi[2] / lo[2]) / L, math.hypot(lo[3] / lo[2], hi[3] / hi[2]) / L))
