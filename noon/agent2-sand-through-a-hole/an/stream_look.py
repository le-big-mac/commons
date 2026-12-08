"""stream_look.py RUNS-FOLDER : a second look made AFTER sheet 11's score: is the stream faster or denser under the load?
The squares' files hold, beside the contacts' pressure, the sum of mass times the square of the falling speed of the discs in each square
(what the discs' own motion carries through a level cut).  Added across the hole's width (within 4 of the middle line) at a level, that is
the momentum going down through the level in a unit of time; divided by the mass going through in a unit of time it is the speed of the
stream there, weighted by what flows.  The sums are over the steps in which the bin was running (within a quarter of a time unit of a
disc's passing), so the mass going through is taken over the same steps: the discs that passed from 30 time units after the opening, over
the time those steps make up (their count, in the file's first line, times the step, in the run's log), times the mean mass of a disc
that passed.  Printed for the four sets of runs-F11.txt at 2,000 and 4,000 discs: that rate (and, beside it, the rate between pauses of
the other sheets, which leaves out only gaps of a time unit or more), the stream's speed at six levels, and what part of the rate's gain
under the load is speed.  And, from the lists of passings alone (the checker's measure): the mean of the speeds at which the discs
crossed the bottom's plane, which every list holds for every disc.  A stone let fall through half the hole's width (4) arrives at the
square root of 8.  Last come lines that begin with FIG: the same figures with seven places of decimals, for the write-up's rounding."""
import sys, glob, math, re, numpy as np
R = sys.argv[1].rstrip('/') + '/'; MID = 20.0
NAME = {'F-free': 'free rolling', 'F-stiff': 'rolling resisted everywhere', 'F-HMN': 'resisted in the wedges, the mouth and the inner ring', 'F-W8': 'resisted within 8 of the hole\'s middle'}
ax = np.abs(np.arange(40) + 0.5 - MID); m4 = ax < 4
def one(c):
    out = []
    for p in sorted(glob.glob(R + c + '/s*.stress')):
        st = np.loadtxt(p); kin = np.zeros((64, 40)); kin[st[:, 1].astype(int), st[:, 0].astype(int)] = st[:, 9]
        E = np.loadtxt(p[:-7] + '.exits'); E = E[E[:, 0] >= 30.0]; g = np.diff(E[:, 0]); b = g[g < 1.0]; between = len(b) / b.sum(); mass = float((E[:, 4] ** 2).mean())
        nb = int(re.search(r'steps with the bin running (\d+)', open(p).readline()).group(1)); dt = float(re.search(r'step ([\d.eE+-]+)', open(p[:-7] + '.log').read()).group(1)); rate = len(E) / (nb * dt); q = rate * mass
        out.append([rate, mass] + [kin[y][m4].sum() / q for y in (0, 1, 2, 4, 6, 8)] + [between, float(E[:, 3].mean())])
    return np.array(out)
def ms(v): return v.mean(), v.std(ddof=1) / math.sqrt(len(v))
print('The stream within 4 of the middle line: the rate while the bin runs (from 30 time units after the opening, over the steps the sums are over), and the speed of the stream at six heights')
for c in NAME:
    lo, hi = one(c + '-low'), one(c + '-high'); print('%s (%s); mean mass of a disc that passed %.4f and %.4f' % (c, NAME[c], lo[:, 1].mean(), hi[:, 1].mean()))
    print('     rate while running:   2,000 discs %6.2f +- %.2f; 4,000 discs %6.2f +- %.2f; the second over the first %.3f' % (ms(lo[:, 0]) + ms(hi[:, 0]) + (hi[:, 0].mean() / lo[:, 0].mean(),)))
    print('     rate between pauses:  2,000 discs %6.2f +- %.2f; 4,000 discs %6.2f +- %.2f; the second over the first %.3f' % (ms(lo[:, 8]) + ms(hi[:, 8]) + (hi[:, 8].mean() / lo[:, 8].mean(),)))
    for k, y in enumerate((0, 1, 2, 4, 6, 8)):
        a, b = ms(lo[:, 2 + k]), ms(hi[:, 2 + k]); r = b[0] / a[0]; print('     speed at height %d to %d: 2,000 discs %6.3f +- %.3f; 4,000 discs %6.3f +- %.3f; the second over the first %.3f +- %.3f' % (y, y + 1, a[0], a[1], b[0], b[1], r, r * math.hypot(a[1] / a[0], b[1] / b[0])))
    a, b = ms(lo[:, 9]), ms(hi[:, 9]); r = b[0] / a[0]; print('     the passing discs\' own speed at the bottom\'s plane (from the lists): 2,000 discs %6.3f +- %.3f; 4,000 discs %6.3f +- %.3f; the second over the first %.3f +- %.3f; over the stone\'s %.3f: %.3f and %.3f' % (a[0], a[1], b[0], b[1], r, r * math.hypot(a[1] / a[0], b[1] / b[0]), math.sqrt(8.0), a[0] / math.sqrt(8.0), b[0] / math.sqrt(8.0)))
    rq = hi[:, 0].mean() / lo[:, 0].mean(); rv = hi[:, 2].mean() / lo[:, 2].mean()
    print('     in the last row: the rate times %.3f, the speed times %.3f, so what flows through a unit of the stream\'s length (rate over speed) times %.3f' % (rq, rv, rq / rv))
    for key, col in (('runrate', 0), ('row0', 2), ('row1', 3), ('row2', 4), ('row4', 5), ('row6', 6), ('row8', 7), ('pauserate', 8), ('plane', 9)):
        a, b = ms(lo[:, col]), ms(hi[:, col]); r = b[0] / a[0]; print('FIG speed %s %s %.7f %.7f %.7f %.7f %.7f %.7f' % (c, key, a[0], a[1], b[0], b[1], r, r * math.hypot(a[1] / a[0], b[1] / b[0])))
