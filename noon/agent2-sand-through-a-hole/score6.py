"""score6.py RUNS-FOLDER : the score of sheet 6 (expectations-6.md): what the discs do as they cross the hole's plane.
Every run's list of exits has, for each disc that passed, the time, its place x along the bottom and its speed downwards as it crossed.
For a set of runs this takes the discs that passed (after the first 300 where the filling is kept; while the surface sinks from 150 to
90 where a bin is left to empty) and gives, as the mean over the runs with its error:
  the RATE between pauses (discs over time, every gap of a time unit or more left out);
  the SPEED of the stream at the hole: the number of discs over the sum of 1/speed (the mean speed of the discs that stand in the
    hole's plane at one moment; a plain mean over the discs that pass would count the fast ones too often);
  how THICK the discs come: the rate over that speed (discs to a unit of height of the stream), so that rate = thick x speed;
  the speed in the MIDDLE of the hole (discs crossing within an eighth of the hole's width of its middle);
  the share of the discs that cross in the OUTER half of the hole's width (more than a quarter of the width from the middle).
A ratio of two sets is the ratio of their means; its error comes from the scatter of the runs.  A set counts with two runs or more."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
def one(p, band=None):
    l = open(p + '.log').readline(); W, D = float(l.split(' W=')[1].split()[0]), float(l.split(' D=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2)
    if band is None: E = E[300:]
    else:
        S = np.loadtxt(p + '.samples', ndmin=2); a, b = first_below(S[:, 2], band[0]), first_below(S[:, 2], band[1])
        if a is None or b is None: return None
        E = E[(E[:, 0] >= S[a, 0]) & (E[:, 0] <= S[b, 0])]
    if len(E) < 500: return None
    g = np.diff(E[:, 0]); gb = g[g < 1.0]; rate = len(gb) / gb.sum(); v = E[:, 3]; u = np.abs(E[:, 2] - 0.5 * W) / D; speed = len(v) / np.sum(1.0 / v); mid = v[u < 0.125]
    return rate, speed, rate / speed, len(mid) / np.sum(1.0 / mid), float(np.mean(u > 0.25)), D
def aset(c, band=None):
    out = [one(p[:-6], band) for p in sorted(glob.glob(R + c + '/s*.exits')) if 'ended' in open(p[:-6] + '.log').read()]; out = [x for x in out if x]
    return np.array(out) if len(out) >= 2 else None
ms = lambda v: (float(np.mean(v)), float(np.std(v, ddof=1) / math.sqrt(len(v))))
BAND = (150.0, 90.0)
SETS = [('S-base-low', None), ('S-base-high', None), ('S-mur0.3-low', None), ('S-mur0.3-high', None), ('R1-high8', None), ('R2-0-low', None), ('R2-0-high', None), ('R2-0.3-low', None), ('R2-0.3-high', None),
        ('R4-0-low', None), ('R4-0-high', None), ('R4-0.3-low', None), ('R4-0.3-high', None), ('B-D6', None), ('B-D7', None), ('B-D8', None), ('B-D10', None), ('B-D12', None), ('B-D14', None), ('B-D16', None), ('B-D20', None),
        ('A1', BAND), ('F7lid', BAND), ('R7', BAND), ('R7lid', BAND), ('A2', BAND), ('A6a', BAND)]
A = {}
print('set            runs   rate between pauses      speed of the stream        thick (rate/speed)       speed in the middle      share in the outer half')
for c, band in SETS:
    A[c] = aset(c, band)
    if A[c] is None: print('%-14s not enough runs' % c); continue
    print('%-14s %d   %s' % (c, len(A[c]), '   '.join('%8.3f +- %.3f' % ms(A[c][:, k]) for k in range(5))))
def ratio(hi, lo, k):
    if A.get(hi) is None or A.get(lo) is None: return None
    a, b = ms(A[lo][:, k]), ms(A[hi][:, k]); r = b[0] / a[0]; return r, r * math.sqrt((a[1] / a[0]) ** 2 + (b[1] / b[0]) ** 2)
print('ratios (the second set over the first): the rate, the speed, the thickness')
PAIRS = [('S-base-low', 'S-base-high', 'free rolling, the bin of sheet 2, twice the filling'), ('S-mur0.3-low', 'S-mur0.3-high', 'rolling resisted at 0.3, the same'), ('S-mur0.3-high', 'R1-high8', 'rolling resisted at 0.3, the filling doubled again'),
         ('R2-0-low', 'R2-0-high', 'free rolling, hole 12'), ('R2-0.3-low', 'R2-0.3-high', 'rolling resisted, hole 12'), ('R4-0-low', 'R4-0-high', 'free rolling, the wide bin'), ('R4-0.3-low', 'R4-0.3-high', 'rolling resisted, the wide bin'),
         ('S-base-low', 'S-mur0.3-low', 'rolling resisted over free rolling, the low filling'), ('A1', 'F7lid', 'free rolling, rough walls, the lid over no lid'), ('R7', 'R7lid', 'rolling resisted, rough walls, the lid over no lid'), ('A2', 'A6a', 'free rolling, smooth walls, the lid over no lid')]
RT = {}
for lo, hi, what in PAIRS:
    r = [ratio(hi, lo, k) for k in (0, 1, 2)]; RT[(lo, hi)] = r
    print('%-52s %s' % (what, 'not enough runs' if r[0] is None else '   '.join('%.3f +- %.3f' % x for x in r)))
B = [(c, A[c]) for c in ('B-D6', 'B-D7', 'B-D8', 'B-D10', 'B-D12', 'B-D14', 'B-D16', 'B-D20') if A.get(c) is not None]; power = None
if len(B) >= 6:
    d = np.log([x[:, 5].mean() for c, x in B]); sp = np.log([x[:, 1].mean() for c, x in B]); th = np.log([x[:, 2].mean() for c, x in B]); power = float(np.polyfit(d, sp, 1)[0]); pth = float(np.polyfit(d, th, 1)[0])
    print('holes 6 to 20 (%d widths): the speed of the stream goes as the width to the power %.3f, the thickness as the width to the power %.3f' % (len(B), power, pth))
lines = []
def line(k, text, value, held, enough=True):
    lines.append((k, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (k, lines[-1][1], text, value))
f = lambda r: '-' if r is None else '%.3f +- %.3f' % r
r = RT[('S-base-low', 'S-base-high')]; ok = r[0] is not None
line(1, 'free rolling, twice the filling: the speed of the stream rises by more than 10 in 100', 'speed ' + f(r[1]), ok and r[1][0] > 1.10, ok)
line(2, 'free rolling, twice the filling: the thickness changes by less than 7 in 100 either way', 'thick ' + f(r[2]), ok and 0.93 <= r[2][0] <= 1.07, ok)
r = RT[('S-mur0.3-low', 'S-mur0.3-high')]; ok = r[0] is not None
line(3, 'rolling resisted at 0.3, twice the filling: speed and thickness each change by less than 4 in 100', 'speed ' + f(r[1]) + '; thick ' + f(r[2]), ok and 0.96 <= r[1][0] <= 1.04 and 0.96 <= r[2][0] <= 1.04, ok)
r = RT[('S-base-low', 'S-mur0.3-low')]; ok = r[0] is not None
line(4, 'at the low filling the stiff-rolling discs\' stream is at least 0.90 times as fast as the free-rolling discs\' (they come sparser, not slower)', 'rate ' + f(r[0]) + '; speed ' + f(r[1]) + '; thick ' + f(r[2]), ok and r[1][0] >= 0.90, ok)
r = RT[('A1', 'F7lid')]; ok = r[0] is not None
line(5, 'free rolling between rough walls, the lid: the speed of the stream rises by more than 12 in 100', 'rate ' + f(r[0]) + '; speed ' + f(r[1]) + '; thick ' + f(r[2]), ok and r[1][0] > 1.12, ok)
ok = A.get('S-base-low') is not None and A.get('S-base-high') is not None; dsh = (ms(A['S-base-high'][:, 4])[0] - ms(A['S-base-low'][:, 4])[0]) if ok else None
line(6, 'free rolling, twice the filling: the share of discs crossing in the outer half of the hole changes by less than 0.02', '-' if not ok else 'the share %.3f at the low filling, %.3f at the high: a change of %+.3f' % (ms(A['S-base-low'][:, 4])[0], ms(A['S-base-high'][:, 4])[0], dsh), ok and abs(dsh) < 0.02, ok)
line(7, 'holes 6 to 20: the speed of the stream goes as the hole\'s width to a power between 0.40 and 0.60', '-' if power is None else 'power %.3f' % power, power is not None and 0.40 <= power <= 0.60, power is not None)
ok = A.get('B-D10') is not None; vm = ms(A['B-D10'][:, 3])[0] / math.sqrt(10.0) if ok else None
line(8, 'hole 10: the speed in the middle of the hole is between 0.8 and 1.2 times the speed of a fall through half the hole\'s width (the square root of 10)', '-' if not ok else 'the middle speed over the square root of 10: %.3f' % vm, ok and 0.8 <= vm <= 1.2, ok)
h = sum(1 for _, s in lines if s == 'HELD'); fl = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, fl, v))
