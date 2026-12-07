"""stiff_bands_look.py RUNS-FOLDER : the rate against the height of the filling, band by band, for the bins of 12,000 discs left to empty
between ROUGH walls: free-rolling discs (sheet 1's set A1), discs with rolling resisted at 0.3 (sheet 3's set R7) and the same under a lid
as heavy as the filling (R7lid); and between smooth side walls (A2, R6, R6lid).  Sheet 5's control, free-rolling discs under the lid between rough walls (F7lid), stands with them.  For the page's picture of the finding.
A band is ten of the filling's height; its rate is the discs that passed over the time the surface took to sink through it, the 15 time
units of every stop in the band taken out (as score3.py does); the mean over the set's runs, and its error.
Then, for each set, the lowest and the highest band's rate from a filling of 185 down to 25 and the straight line through the 17 bands (its
slope for 100 of height, with the error of the fit); and what the lid does band by band: the rate with it over the rate without."""
import sys, glob, math, numpy as np
T = {}
R = sys.argv[1].rstrip('/') + '/'
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
for c, what in (('A1', 'free rolling, rough walls'), ('F7lid', 'free rolling, rough walls, a lid as heavy as the filling (sheet 5)'), ('R7', 'rolling resisted at 0.3, rough walls'), ('R7lid', 'rolling resisted at 0.3, rough walls, a lid as heavy as the filling'),
                ('A2', 'free rolling, smooth side walls'), ('R6', 'rolling resisted at 0.3, smooth side walls'), ('R6lid', 'rolling resisted at 0.3, smooth side walls, a lid as heavy as the filling')):
    runs = []
    for p in sorted(glob.glob(R + c + '/s*.samples')):
        if 'ended' not in open(p[:-8] + '.log').read(): continue
        S = np.loadtxt(p, ndmin=2); C = np.loadtxt(p[:-8] + '.clogs', ndmin=2); runs.append((S, list(C[:-1, 0]) if C.shape[0] > 1 else []))
    print('== %s: %s (%d runs)\n   filling  rate  +-  runs' % (c, what, len(runs)))
    for hi in range(190, 20, -10):
        v = []
        for S, stops in runs:
            a, b = first_below(S[:, 2], hi), first_below(S[:, 2], hi - 10)
            if a is None or b is None or b <= a + 1: continue
            stood = 15.0 * sum(1 for t in stops if S[a, 0] <= t + 15.0 and t <= S[b, 0]); v.append((S[b, 10] - S[a, 10]) / (S[b, 0] - S[a, 0] - stood))
        if len(v) >= 3: T.setdefault(c, {})[hi - 5] = float(np.mean(v)); print('   %5d %6.2f %5.2f %d' % (hi - 5, np.mean(v), np.std(v, ddof=1) / math.sqrt(len(v)), len(v)))

print('== the 17 bands from 185 down to 25: lowest and highest rate, and the slope of a straight line through them (discs a time unit for 100 of height)')
for c in ('A1', 'F7lid', 'R7', 'R7lid', 'A2', 'R6', 'R6lid'):
    h = np.array(sorted(T[c])); r = np.array([T[c][x] for x in h]); A = np.vstack([h / 100.0, np.ones(len(h))]).T; coef, res, rk, sv = np.linalg.lstsq(A, r, rcond=None); se = math.sqrt(float(res[0]) / (len(h) - 2) / float(np.sum((h / 100.0 - (h / 100.0).mean()) ** 2)))
    print('%-6s lowest %5.2f, highest %5.2f; slope %+.2f +- %.2f; the rate at 185 over the rate at 25: %.2f' % (c, r.min(), r.max(), coef[0], se, T[c][185] / T[c][25]))
print('== the lid, band by band: the rate with it over the rate without')
for a, b, what in (('R7lid', 'R7', 'rolling resisted at 0.3, rough walls'), ('R6lid', 'R6', 'rolling resisted at 0.3, smooth side walls'), ('F7lid', 'A1', 'free rolling, rough walls')):
    f = {x: T[a][x] / T[b][x] for x in sorted(T[a], reverse=True)}; up = [f[x] for x in f if x >= 55]; low = [f[x] for x in f if x <= 45]
    print('%s: %s' % (what, ' '.join('%d:%.2f' % (x, f[x]) for x in f))); print('   from 185 down to 55: %.2f to %.2f (mean %.3f); at 45, 35 and 25: %s' % (min(up), max(up), float(np.mean(up)), ', '.join('%.2f' % v for v in low)))
