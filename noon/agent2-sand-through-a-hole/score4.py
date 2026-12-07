"""score4.py RUNS-FOLDER : the score of sheet 4 (expectations-4.md).  For each set, the rate (discs passed over time, the 15 time units stood
under each arch taken out) while the filling's surface sinks from 90 to 60, mean over the runs; then, for each kind of disc, the rate with
the lid over the rate without it, with its error from the scatter of the runs.  A set counts with two runs or more."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
def rates(cond):
    v = []
    for p in sorted(glob.glob(R + cond + '/s*.samples')):
        if 'ended' not in open(p[:-8] + '.log').read(): continue
        S = np.loadtxt(p, ndmin=2); C = np.loadtxt(p[:-8] + '.clogs', ndmin=2); stops = list(C[:-1, 0]) if C.shape[0] > 1 else []
        a, b = first_below(S[:, 2], 90.0), first_below(S[:, 2], 60.0)
        if a is None or b is None or b <= a: continue
        stood = 15.0 * sum(1 for t in stops if S[a, 0] <= t + 15.0 and t <= S[b, 0]); v.append((S[b, 10] - S[a, 10]) / (S[b, 0] - S[a, 0] - stood))
    return np.array(v)
U = {}
for name in ('L-usual-free', 'L-stiff-free', 'L-stiff-roll0.3'):
    a, b = rates(name + '-nolid'), rates(name + '-lid')
    if len(a) < 2 or len(b) < 2: print('%-16s not enough runs' % name); continue
    r = b.mean() / a.mean(); se = r * math.sqrt((a.std(ddof=1) / math.sqrt(len(a)) / a.mean()) ** 2 + (b.std(ddof=1) / math.sqrt(len(b)) / b.mean()) ** 2); U[name] = (r, se)
    print('%-16s no lid %6.2f (%d runs); lid of 12,000 %6.2f (%d runs); the lid makes it run %.3f +- %.3f times as fast' % (name, a.mean(), len(a), b.mean(), len(b), r, se))
lines = []
def line(k, text, value, held, enough=True):
    lines.append((k, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (k, lines[-1][1], text, value))
g = lambda k: U[k][0] if k in U else float('nan')
line(1, 'free rolling, springs ten times stiffer: the heavy lid makes them run more than 1.2 times as fast', 'times %.3f' % g('L-stiff-free'), g('L-stiff-free') > 1.2, 'L-stiff-free' in U)
line(2, 'free rolling: that factor with the stiffer springs is within 0.15 of the factor with the usual springs', 'stiffer %.3f, usual %.3f' % (g('L-stiff-free'), g('L-usual-free')), abs(g('L-stiff-free') - g('L-usual-free')) <= 0.15, 'L-stiff-free' in U and 'L-usual-free' in U)
line(3, 'stiff rolling (0.3), springs ten times stiffer: the heavy lid makes them run less than 1.10 times as fast', 'times %.3f' % g('L-stiff-roll0.3'), g('L-stiff-roll0.3') < 1.10, 'L-stiff-roll0.3' in U)
h = sum(1 for _, s in lines if s == 'HELD'); f = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, f, v))
