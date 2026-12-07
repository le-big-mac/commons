"""score5.py RUNS-FOLDER : the score of sheet 5 (expectations-5.md).  Free-rolling discs between rough walls, left to empty: sheet 1's set A1
(no lid) and the new set F7lid (a lid as heavy as the filling).  The rate while the filling's surface sinks from 150 to 90, and in the bands
of ten whose middles are 45, 35 and 25 (discs passed over the time the surface takes; these runs do not stop before their end), mean over
the runs; the lid's factor is the mean rate with it over the mean rate without, with its error from the scatter of the runs.  For
comparison it prints the same factors for discs that roll stiffly (sets R7lid over R7), which no line uses.  A set counts with two runs
or more."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
def rates(cond, hi, lo):
    v = []
    for p in sorted(glob.glob(R + cond + '/s*.samples')):
        if 'ended' not in open(p[:-8] + '.log').read(): continue
        S = np.loadtxt(p, ndmin=2); a, b = first_below(S[:, 2], hi), first_below(S[:, 2], lo)
        if a is None or b is None or b <= a + 1: continue
        v.append((S[b, 10] - S[a, 10]) / (S[b, 0] - S[a, 0]))
    return np.array(v)
def factor(with_, without, hi, lo):
    a, b = rates(without, hi, lo), rates(with_, hi, lo)
    if len(a) < 2 or len(b) < 2: return None
    r = b.mean() / a.mean(); return r, r * math.sqrt((a.std(ddof=1) / math.sqrt(len(a)) / a.mean()) ** 2 + (b.std(ddof=1) / math.sqrt(len(b)) / b.mean()) ** 2), a.mean(), len(a), b.mean(), len(b)
BANDS = (('150 to 90', 150.0, 90.0), ('50 to 40', 50.0, 40.0), ('40 to 30', 40.0, 30.0), ('30 to 20', 30.0, 20.0)); F = {}
for name, hi, lo in BANDS:
    f = factor('F7lid', 'A1', hi, lo); F[name] = f
    print('free rolling, rough walls, %-9s: %s' % (name, 'not enough runs' if f is None else 'no lid %6.2f (%d runs); lid %6.2f (%d runs); the lid makes it run %.3f +- %.3f times as fast' % (f[2], f[3], f[4], f[5], f[0], f[1])))
for name, hi, lo in BANDS:
    f = factor('R7lid', 'R7', hi, lo); print('   for comparison, rolling resisted at 0.3, %-9s: %s' % (name, '-' if f is None else '%.3f +- %.3f' % (f[0], f[1])))
lines = []
def line(k, text, value, held, enough=True):
    lines.append((k, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (k, lines[-1][1], text, value))
P = F['150 to 90']; low = [F[n] for n in ('50 to 40', '40 to 30', '30 to 20')]; okl = all(f is not None for f in low)
line(1, 'free rolling, rough walls: from 150 down to 90 the lid makes the discs run more than 1.08 times as fast', '-' if P is None else 'times %.3f +- %.3f' % (P[0], P[1]), P is not None and P[0] > 1.08, P is not None)
line(2, 'that factor is under 1.35 (sheet 1, smooth walls: 1.45): rough walls carry part of the lid', '-' if P is None else 'times %.3f' % P[0], P is not None and P[0] < 1.35, P is not None)
line(3, 'in each of the bands 50-40, 40-30 and 30-20 the lid makes them run more than 1.25 times as fast', '-' if not okl else 'times ' + ', '.join('%.3f' % f[0] for f in low), okl and all(f[0] > 1.25 for f in low), okl)
h = sum(1 for _, s in lines if s == 'HELD'); f = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, f, v))
