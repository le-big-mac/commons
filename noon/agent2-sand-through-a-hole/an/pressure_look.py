"""pressure_look.py RUNS-FOLDER SET [SET ...] : a look made after the score.  For each set of emptying runs, in bands of ten of the filling's
height: the rate (discs a time unit; mean over the runs, and its standard error), what the bottom carries (the bottom's force on the discs
over the bottom's length, W - D), the bottom's share of the weight in the bin, and the walls' share.  Then, for each set, the straight line
through log(rate) against log(height) and against log(bottom pressure) over the bands with their middle between 35 and 165: the powers."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'; sets = sys.argv[2:]
WIDTH = {}
def width(c):
    if c not in WIDTH:
        l = open(sorted(glob.glob(R + c + '/s*.log'))[0]).readline(); WIDTH[c] = (float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0]), float(l.split(' lid=')[1].split()[0]))
    return WIDTH[c]
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
allrows = {}
for c in sets:
    W, D, lid = width(c); runs = sorted(p[:-8] for p in glob.glob(R + c + '/s*.samples')); rows = []
    S = [np.loadtxt(p + '.samples', ndmin=2) for p in runs if open(p + '.log').read().count('ended')]
    print('== %s: %d runs; bin %g wide, hole %g, lid %g' % (c, len(S), W, D, lid)); print('   height   rate   +-    bottom pressure   bottom share of (weight + lid)   walls share   runs')
    for hi in range(190, 0, -10):
        v = []
        for s in S:
            a, b = first_below(s[:, 2], hi), first_below(s[:, 2], hi - 10)
            if a is None or b is None or b <= a + 1: continue
            rate = (s[b, 10] - s[a, 10]) / (s[b, 0] - s[a, 0]); fb = float(np.mean(s[a + 1:b + 1, 4])); fw = float(np.mean(s[a + 1:b + 1, 5])); wt = float(np.mean(s[a + 1:b + 1, 7])) + lid
            v.append((rate, fb / (W - D), fb / wt, fw / wt))
        if len(v) >= 3:
            v = np.array(v); m = v.mean(axis=0); se = v[:, 0].std(ddof=1) / math.sqrt(len(v)); rows.append((hi - 5, m[0], se, m[1], m[2], m[3], len(v)))
            print('   %5.0f  %6.2f  %4.2f  %8.2f  %8.3f  %8.3f   %d' % rows[-1])
    allrows[c] = rows; fit = [r for r in rows if 35 <= r[0] <= 165]
    if len(fit) >= 5:
        h, q, p = np.array([r[0] for r in fit]), np.array([r[1] for r in fit]), np.array([r[3] for r in fit])
        a = np.polyfit(np.log(h), np.log(q), 1); b = np.polyfit(np.log(p), np.log(q), 1) if (p > 0).all() else (float('nan'), 0)
        print('   bands 35 to 165: rate goes as height^%.3f; as bottom pressure^%.3f; the rate at 155 over the rate at 55: %.3f' % (a[0], b[0], dict((r[0], r[1]) for r in rows).get(155, float('nan')) / dict((r[0], r[1]) for r in rows).get(55, float('nan'))))
# all sets together: is the rate one curve of the bottom pressure?
pts = [(c, r[0], r[1], r[3]) for c in sets for r in allrows[c] if 35 <= r[0] <= 165 and r[3] > 0]
if len(sets) > 1 and len(pts) >= 10:
    p, q = np.array([x[3] for x in pts]), np.array([x[2] for x in pts]); b = np.polyfit(np.log(p), np.log(q), 1); res = np.log(q) - np.polyval(b, np.log(p))
    print('== all these sets together (%d bands): rate goes as bottom pressure^%.3f; the scatter about that line: %.3f in the logarithm (%.1f in 100)' % (len(pts), b[0], res.std(), 100 * (math.exp(res.std()) - 1)))
    for c in sets:
        r = [res[k] for k, x in enumerate(pts) if x[0] == c]; print('   %s: mean distance from the line %+.3f' % (c, float(np.mean(r))))
