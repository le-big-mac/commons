"""exit_look.py RUNS-FOLDER [count] : what the discs do as they cross the hole's plane.  Sheet 6's look (score6.py reads what this prints).
Every run's list of exits has, for each disc that passed, the time, its place x along the bottom and its speed downwards as it crossed.
For a set of runs this takes the discs that passed (after the first 300 where the filling is kept; while the surface sinks from 150 to
90 where a bin is left to empty) and gives, as the mean over the runs with its error:
  the rate between pauses (discs over time, every gap of a time unit or more left out);
  the SPEED of the stream at the hole: the number of discs over the sum of 1/speed (the mean speed of what stands in the hole's plane
    at one moment; a plain mean over the discs would count the fast ones too often);
  how THICK the discs come: the rate over that speed (discs to a unit of height of the stream), so that rate = thick x speed;
  the speed in the MIDDLE of the hole (discs crossing within an eighth of the hole's width of its middle);
  the share of the discs that cross in the OUTER half of the hole's width (more than a quarter of the width from the middle).
With "count" it prints only how many discs each set gives, for a trial on sets that the sheet does not score."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'; COUNT = len(sys.argv) > 2 and sys.argv[2] == 'count'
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
    return rate, speed, rate / speed, len(mid) / np.sum(1.0 / mid), float(np.mean(u > 0.25)), len(E), int(np.sum(v <= 0))
def aset(c, band=None):
    out = [one(p[:-6], band) for p in sorted(glob.glob(R + c + '/s*.exits')) if 'ended' in open(p[:-6] + '.log').read()]; out = [x for x in out if x]
    return np.array(out) if len(out) >= (1 if COUNT else 2) else None
ms = lambda v: (float(np.mean(v)), float(np.std(v, ddof=1) / math.sqrt(len(v))))
SETS = [('S-base-low', None), ('S-base-high', None), ('S-mur0.3-low', None), ('S-mur0.3-high', None), ('S-mur0.1-low', None), ('S-mur0.1-high', None), ('R1-high8', None), ('R2-0-low', None), ('R2-0-high', None), ('R2-0.3-low', None), ('R2-0.3-high', None),
        ('R4-0-low', None), ('R4-0-high', None), ('R4-0.3-low', None), ('R4-0.3-high', None), ('S-mu0.2-low', None), ('S-mu0.2-high', None), ('B-D6', None), ('B-D8', None), ('B-D10', None), ('B-D12', None), ('B-D14', None), ('B-D16', None), ('B-D20', None),
        ('A1', (150.0, 90.0)), ('F7lid', (150.0, 90.0)), ('R7', (150.0, 90.0)), ('R7lid', (150.0, 90.0)), ('A2', (150.0, 90.0)), ('A6a', (150.0, 90.0))]
if COUNT: SETS = [('D-en0.9', None), ('D-poly0.1', None), ('N1', (150.0, 90.0)), ('A5', (150.0, 90.0))]
print('set            runs   rate between pauses      speed of the stream        thick (rate/speed)       speed in the middle      share in the outer half')
for c, band in SETS:
    A = aset(c, band)
    if A is None: print('%-14s not enough runs' % c); continue
    if COUNT: print('%-14s %d runs; discs taken in each: %s; discs with no speed downwards: %d' % (c, len(A), ' '.join('%d' % x for x in A[:, 5]), int(A[:, 6].sum()))); continue
    print('%-14s %d   %s' % (c, len(A), '   '.join('%8.3f +- %.3f' % ms(A[:, k]) for k in range(5))))
