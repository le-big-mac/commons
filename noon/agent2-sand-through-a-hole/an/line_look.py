"""line_look.py RUNS-FOLDER : a look made after the score.  Is the rate one curve of what the bottom carries?
For the three sets in the bin 60 wide (rough walls; smooth side walls; smooth side walls with a lid), in bands of ten of the filling's height
from 170 down to 30: the straight line through rate squared against the bottom's pressure (the bottom's force over its length W - D), the
scatter of the rate about it, where each set lies, and, for comparison, the best single power of the pressure.  Then the same line held
against the narrow bin's two sets and the soft and the slippery discs: how far each lies from it."""
import sys, glob, math, numpy as np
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
main = {c: bands(c) for c in ('A1', 'A2', 'A6a')}; pts = [(c,) + x for c in main for x in main[c]]
p = np.array([x[3] for x in pts]); q = np.array([x[2] for x in pts]); c = np.polyfit(p, q ** 2, 1); res = q / np.sqrt(np.polyval(c, p)) - 1
print('bin 60 wide, hole 10; %d bands of three sets (rough walls %d, smooth side walls %d, smooth with a lid %d)' % (len(pts), len(main['A1']), len(main['A2']), len(main['A6a'])))
print('rate squared = %.1f + %.3f * bottom pressure; the rate with no load on the bottom would be %.2f' % (c[1], c[0], math.sqrt(c[1])))
print('scatter of the rate about that line: %.1f in 100; the largest distance %.1f in 100' % (100 * res.std(), 100 * abs(res).max()))
for s in ('A1', 'A2', 'A6a'): print('   %s lies %+.1f in 100 from it on the mean' % (s, 100 * np.mean([res[k] for k, x in enumerate(pts) if x[0] == s])))
b = np.polyfit(np.log(p), np.log(q), 1); r2 = np.log(q) - np.polyval(b, np.log(p)); print('one power of the pressure fits worse: power %.3f, scatter %.1f in 100' % (b[0], 100 * (math.exp(r2.std()) - 1)))
print('the range of bottom pressures: %.0f to %.0f; of rates: %.1f to %.1f' % (p.min(), p.max(), q.min(), q.max()))
print('what a liquid would do: all its rate from the pressure, rate squared = 2 * density * D^2 * pressure, about %.0f * pressure with one disc to the unit of area: the discs take %.1f in 100 of that' % (2 * 100, 100 * c[0] / 200))
print('the same line held against the other sets (their own bands; mean distance of the rate from the line, and the range):')
for s, what in (('N1', 'bin 24 wide, rough walls'), ('N2', 'bin 24 wide, smooth side walls'), ('A5', 'soft discs with friction'), ('A3', 'slippery hard discs'), ('A4', 'slippery soft discs')):
    try: bb = bands(s)
    except Exception: print('   %s: no runs' % s); continue
    if not bb: print('   %s: no bands' % s); continue
    d = np.array([x[1] / math.sqrt(np.polyval(c, x[2])) - 1 for x in bb]); print('   %s (%s): %+.0f in 100 (from %+.0f to %+.0f), %d bands' % (s, what, 100 * d.mean(), 100 * d.min(), 100 * d.max(), len(bb)))
