"""steady_look.py RUNS-FOLDER : looks made after the score, at the runs whose filling is kept the same (sheet 1's sets B, C and D).
(a) For each hole of set B: the rate in the first and in the second half of the 3,000 counted discs (does it drift with time at a fixed
    filling?), the filling's height, the bottom's pressure, and the published law; and the rate that the emptying bins (set A1) had when their
    filling stood at the same height (bands of ten).
(b) For each hole of set C: how many stops, the mean and the middle number of discs between two stops, the largest, and the published fit.
(c) Set D: each changed setting's rate at D = 10 over the base's."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def mankoc(D): return 1.090 * (1 - 0.5 * math.exp(-0.23 * (D - 1))) * (D - 1) ** 1.5
def gaps(p, a, b):
    E = np.loadtxt(p + '.exits', ndmin=2); g = np.diff(E[a:b, 0]); g = g[g < 15.0]; return len(g) / float(np.sum(g))
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
print('(a) the filling kept the same; hole, runs, filling, bottom pressure, rate (first half of the count, second half), the law, rate over the law')
for D in (6, 7, 8, 10, 12, 14, 16, 20):
    ps = sorted(p[:-8] for p in glob.glob(R + 'B-D%g/s*.samples' % D)); ps = [p for p in ps if 'ended' in open(p + '.log').read()]
    if not ps: print('   D %g: no runs' % D); continue
    W = float(open(ps[0] + '.log').readline().split(' W=')[1].split()[0]); r1 = np.mean([gaps(p, 300, 1800) for p in ps]); r2 = np.mean([gaps(p, 1800, 3300) for p in ps]); r = np.mean([gaps(p, 300, 3300) for p in ps])
    S = [np.loadtxt(p + '.samples', ndmin=2) for p in ps]; h = np.mean([s[s[:, 0] > 5, 2].mean() for s in S]); pb = np.mean([s[s[:, 0] > 5, 4].mean() for s in S]) / (W - D)
    print('   D %2g: %d runs; filling %5.1f; pressure %5.1f; rate %6.2f (%6.2f, %6.2f); law %6.2f; %+.1f in 100' % (D, len(ps), h, pb, r, r1, r2, mankoc(D), 100 * (r / mankoc(D) - 1)))
    if D == 10:
        v = []
        for p in sorted(glob.glob(R + 'A1/s*.samples')):
            s = np.loadtxt(p, ndmin=2); a, b = first_below(s[:, 2], h + 5), first_below(s[:, 2], h - 5)
            if a is not None and b is not None and b > a: v.append((s[b, 10] - s[a, 10]) / (s[b, 0] - s[a, 0]))
        if v: print('         the emptying bins (rough walls, the same width and hole) while their filling passed %.0f to %.0f: %.2f (%d runs): the kept filling gives %+.1f in 100 against them' % (h + 5, h - 5, np.mean(v), len(v), 100 * (r / np.mean(v) - 1)))
print('(b) narrow holes; hole, stops counted (the first of each run left out), mean discs between two stops, the middle one, the largest; the published fit for steel beads')
for D in (2, 2.5, 3, 3.5, 4, 4.5):
    v = []
    for p in sorted(glob.glob(R + 'C-D%g/s*.clogs' % D)):
        try: C = np.loadtxt(p, ndmin=2)
        except Exception: continue
        if C.shape[0] > 1: v += list(C[1:, 1])
    if v: v = np.array(v); print('   D %3g: %4d stops; mean %7.1f; middle %6.0f; largest %6.0f; fit %7.1f' % (D, len(v), v.mean(), np.median(v), v.max(), 1.1e11 / (8.5 - D) ** 12.7))
print('(c) one setting changed, D = 10, the filling kept the same: rate, and over the base (set B, D 10)')
base = [gaps(p[:-8], 300, 3300) for p in sorted(glob.glob(R + 'B-D10/s*.samples')) if 'ended' in open(p[:-8] + '.log').read()]
for c in ('kn1e4', 'kn4000', 'kn1e6', 'en0.9', 'poly0.1', 'mu0.2', 'mu0.8', 'dt100'):
    ps = [p[:-8] for p in glob.glob(R + 'D-%s/s*.samples' % c) if 'ended' in open(p[:-8] + '.log').read()]
    if ps and base: r = np.mean([gaps(p, 300, 3300) for p in ps]); print('   %-8s %6.2f  %+.1f in 100' % (c, r, 100 * (r / np.mean(base) - 1)))
if base: print('   base     %6.2f  (%d runs, each of 3,000 discs: about 2 in 100 of chance in one run)' % (np.mean(base), len(base)))
