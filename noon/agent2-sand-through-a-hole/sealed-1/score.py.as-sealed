"""score.py RUNS-FOLDER : the score of the sealed sheet of the study of sand through a hole (expectations-1.md), from the files the runs wrote.

RUNS-FOLDER holds one folder for each set of runs, with the files of each run named sSEED.log / .samples / .exits / .clogs:
  A1 A2 A6a N1 N2 A3 A4 A5   bins left to empty (the hole 10 wide), eight seeds each
  B-D6 B-D7 B-D8 B-D10 B-D12 B-D14 B-D16 B-D20   the filling kept the same; three seeds each
  C-D2 C-D2.5 C-D3 C-D3.5 C-D4   narrow holes, the arch taken away after each stop
  D-kn1e4 D-kn4000 D-kn1e6 D-en0.9 D-poly0.1 D-mu0.2 D-mu0.8 D-dt100   one run each, the hole 10 wide, the filling kept the same; D-base is B-D10

What each line counts is said in the sheet; this program is the sheet's meaning.  A line whose runs are missing is VOID and is said to be.
The height of the filling is the "surface" of the .samples file: twice the mean height of the discs in the bin."""
import sys, os, glob, math, numpy as np
from scipy.optimize import least_squares
R = sys.argv[1].rstrip('/') + '/'
HI, LO, PLAT = (160.0, 140.0), (70.0, 50.0), (150.0, 90.0)          # the high band, the low band, the plateau (heights of the filling)

def runs(cond): return sorted(p[:-8] for p in glob.glob(R + cond + '/s*.samples'))
def samples(p):
    S = np.loadtxt(p + '.samples', ndmin=2); return S if S.size else None
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
def band_rate(S, hi, lo):          # discs a time unit while the surface went from hi down to lo
    a, b = first_below(S[:, 2], hi), first_below(S[:, 2], lo)
    if a is None or b is None or b <= a: return None
    return (S[b, 10] - S[a, 10]) / (S[b, 0] - S[a, 0])
def band_force(S, hi, lo):         # the bottom's share of the weight of what is in the bin, while the surface went from hi down to lo
    a, b = first_below(S[:, 2], hi), first_below(S[:, 2], lo)
    if a is None or b is None or b <= a + 1: return None
    return float(np.mean(S[a + 1:b + 1, 4]) / np.mean(S[a + 1:b + 1, 7]))
def over_seeds(cond, f):
    v = [f(S) for S in (samples(p) for p in runs(cond)) if S is not None]; v = [x for x in v if x is not None]
    return np.array(v, float)
def q_of(cond):                    # the rate with the filling 140 to 160 high over the rate with it 50 to 70 high, run by run
    v = []
    for p in runs(cond):
        S = samples(p)
        if S is None: continue
        a, b = band_rate(S, *HI), band_rate(S, *LO)
        if a is not None and b is not None and b > 0: v.append(a / b)
    return np.array(v, float)
def plateau(cond): return over_seeds(cond, lambda S: band_rate(S, *PLAT))
def ten_bands(cond):               # the mean rate over the runs in bands of ten, from 140-150 down
    out = []
    for hi in range(150, 0, -10):
        v = over_seeds(cond, lambda S: band_rate(S, float(hi), float(hi - 10)))
        if len(v): out.append((hi - 5.0, float(np.mean(v)), len(v)))
    return out
def steady_rate(p, skip=300):      # discs a time unit after the first 300 have passed, stops left out
    try: E = np.loadtxt(p + '.exits', ndmin=2)
    except Exception: return None
    if E.shape[0] < skip + 200: return None
    g = np.diff(E[skip:, 0]); g = g[g < 15.0]          # a gap of 15 time units or more is a stop (the arch is then taken away): left out, with its disc
    return len(g) / float(np.sum(g))
def steady(cond):
    v = [steady_rate(p) for p in runs(cond)]; return np.array([x for x in v if x is not None], float)
def avalanches(cond):              # discs between two stops, the first of each run left out (it starts from the settled filling)
    v = []
    for p in runs(cond):
        try: C = np.loadtxt(p + '.clogs', ndmin=2)
        except Exception: continue
        if C.shape[0] > 1: v += list(C[1:, 1])
    return np.array(v, float)
def mankoc(D): return 1.090 * (1 - 0.5 * math.exp(-0.23 * (D - 1))) * (D - 1) ** 1.5          # Mankoc and others 2007, two dimensions, in my units (108 beads a second for 1 mm beads)

def ms(v): return '%.3f +- %.3f (n=%d)' % (np.mean(v), (np.std(v, ddof=1) / math.sqrt(len(v))) if len(v) > 1 else 0, len(v))
lines = []
def line(n, text, value, held, enough=True):
    lines.append((n, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (n, lines[-1][1], text, value))

q = {c: q_of(c) for c in ('A1', 'A2', 'N1', 'N2', 'A3', 'A4', 'A5', 'A6a')}; pl = {c: plateau(c) for c in ('A1', 'A2', 'A6a', 'A3', 'A4', 'A5', 'N1', 'N2')}
def within(v, lo, hi): return len(v) > 0 and lo <= float(np.mean(v)) <= hi
MIN = 4          # a set of emptying runs counts with four runs or more
# 1
line(1, 'rough walls, wide bin: the rate with the filling 140-160 high is within 5 in 100 of the rate with it 50-70 high', 'ratio ' + (ms(q['A1']) if len(q['A1']) else '-'), within(q['A1'], 0.95, 1.05), len(q['A1']) >= MIN)
# 2
tb = ten_bands('A1'); P = np.mean(pl['A1']) if len(pl['A1']) else float('nan'); firstlow = next((m for m, r, n in tb if r < 0.9 * P), None); upper = [m for m, r, n in tb if m >= 35]
line(2, 'rough walls, wide bin: every band of ten with its middle at 35 or above (145 down to 35) runs at 90 in 100 of the plateau (90-150) or more', 'plateau %.2f; first band under 90 in 100: middle %s; bands: %s' % (P, firstlow, ' '.join('%g:%.1f' % (m, r) for m, r, n in tb)), firstlow is None or firstlow < 35, len(pl['A1']) >= MIN and len(upper) == 12)
# 3
f1, f2 = over_seeds('A1', lambda S: band_force(S, *HI)), over_seeds('A2', lambda S: band_force(S, *HI))
line(3, 'with the filling 140-160 high the bottom carries at most 0.60 of the weight with rough walls and at least 0.80 with smooth side walls', 'rough %s; smooth %s' % (ms(f1) if len(f1) else '-', ms(f2) if len(f2) else '-'), len(f1) and len(f2) and np.mean(f1) <= 0.60 and np.mean(f2) >= 0.80, len(f1) >= MIN and len(f2) >= MIN)
# 4
line(4, 'smooth side walls, wide bin: the same ratio within 5 in 100 of one', 'ratio ' + (ms(q['A2']) if len(q['A2']) else '-'), within(q['A2'], 0.95, 1.05), len(q['A2']) >= MIN)
# 5
ok = len(pl['A1']) >= MIN and len(pl['A2']) >= MIN; r5 = np.mean(pl['A2']) / np.mean(pl['A1']) if ok else float('nan')
line(5, 'the plateau with smooth side walls is within 5 in 100 of the plateau with rough ones', 'smooth %s; rough %s; ratio %.3f' % (ms(pl['A2']) if ok else '-', ms(pl['A1']) if ok else '-', r5), ok and 0.95 <= r5 <= 1.05, ok)
# 6
ok = len(pl['A6a']) >= MIN and len(pl['A2']) >= MIN; r6 = np.mean(pl['A6a']) / np.mean(pl['A2']) if ok else float('nan')
line(6, 'a lid as heavy as the whole filling on the smooth-walled wide bin: the plateau within 5 in 100 of the plateau without it', 'with lid %s; ratio %.3f' % (ms(pl['A6a']) if ok else '-', r6), ok and 0.95 <= r6 <= 1.05, ok)
# 7, 8
line(7, 'narrow bin (24 wide), smooth side walls: the ratio is above 1.05 (the rate grows with the filling)', 'ratio ' + (ms(q['N2']) if len(q['N2']) else '-'), len(q['N2']) and np.mean(q['N2']) > 1.05, len(q['N2']) >= MIN)
line(8, 'narrow bin, rough walls: the ratio within 5 in 100 of one', 'ratio ' + (ms(q['N1']) if len(q['N1']) else '-'), within(q['N1'], 0.95, 1.05), len(q['N1']) >= MIN)
# 9, 10, 11
line(9, 'slippery hard discs (no friction anywhere): the ratio is above 1.10', 'ratio ' + (ms(q['A3']) if len(q['A3']) else '-'), len(q['A3']) and np.mean(q['A3']) > 1.10, len(q['A3']) >= MIN)
line(10, 'slippery soft discs: the ratio is above 1.20', 'ratio ' + (ms(q['A4']) if len(q['A4']) else '-'), len(q['A4']) and np.mean(q['A4']) > 1.20, len(q['A4']) >= MIN)
line(11, 'soft discs with friction: the ratio within 5 in 100 of one', 'ratio ' + (ms(q['A5']) if len(q['A5']) else '-'), within(q['A5'], 0.95, 1.05), len(q['A5']) >= MIN)
# 12-15 the law
DS = [6, 7, 8, 10, 12, 14, 16, 20]; rate = {}
for D in DS:
    v = steady('B-D%g' % D)
    if len(v): rate[D] = float(np.mean(v))
dev = {D: rate[D] / mankoc(D) - 1 for D in rate}; show = ' '.join('D%g: %.2f (law %.2f, %+.0f%%)' % (D, rate[D], mankoc(D), 100 * dev[D]) for D in sorted(rate))
line(12, 'the filling kept the same: at least six of the eight rates are within 20 in 100 of the published law for two dimensions', show, sum(abs(x) <= 0.20 for x in dev.values()) >= 6, len(rate) == 8)
line(13, 'all eight are within 15 in 100 of it', '%d of %d within 15 in 100' % (sum(abs(x) <= 0.15 for x in dev.values()), len(rate)), len(rate) == 8 and all(abs(x) <= 0.15 for x in dev.values()), len(rate) == 8)
if len(rate) >= 6:
    Dv = np.array(sorted(rate)); rv = np.array([rate[D] for D in Dv])
    fit = least_squares(lambda p: np.log(rv) - (p[0] + p[1] * np.log(np.maximum(Dv - p[2], 1e-6))), [0.0, 1.5, 1.0], bounds=([-10, 0.3, -5], [10, 4, 5.9])); a_free, k_free = fit.x[1], fit.x[2]
    sl, ic = np.polyfit(Dv, rv ** (2 / 3), 1); k15 = -ic / sl
else: a_free = k_free = k15 = float('nan')
line(14, 'a free fit of rate = c (D - k)^a to the eight gives a between 1.3 and 1.7', 'a = %.3f, k = %.3f' % (a_free, k_free), 1.3 <= a_free <= 1.7, len(rate) == 8)
line(15, 'with a = 3/2 (a straight line through rate^(2/3)) k is between 0.8 and 2.2', 'k = %.3f' % k15, 0.8 <= k15 <= 2.2, len(rate) == 8)
# 16-18 stopping
CD = [2, 2.5, 3, 3.5, 4, 4.5]; av = {}
for D in CD:
    v = avalanches('C-D%g' % D)
    if len(v) >= 30: av[D] = (float(np.mean(v)), len(v))
show = ' '.join('D%g: %.1f (n=%d)' % (D, av[D][0], av[D][1]) for D in sorted(av))
line(16, 'the mean number of discs between two stops at D = 3 is between 15 and 130 (the published fit for steel beads gives 44)', show, 3 in av and 15 <= av[3][0] <= 130, 3 in av)
line(17, 'from D = 3 to D = 4 it grows by a factor between 5 and 40 (the published fit: 12.8)', 'factor %.1f' % (av[4][0] / av[3][0]) if (3 in av and 4 in av) else '-', 3 in av and 4 in av and 5 <= av[4][0] / av[3][0] <= 40, 3 in av and 4 in av)
if len(av) >= 4:
    Dv = np.array(sorted(av)); yv = np.log(np.array([av[D][0] for D in Dv]) + 1); res = {}
    for name, xv in (('D', Dv), ('D2', Dv ** 2)):
        c = np.polyfit(xv, yv, 1); res[name] = float(np.sum((yv - np.polyval(c, xv)) ** 2))
else: res = {'D': float('nan'), 'D2': float('nan')}
line(18, 'ln(mean + 1) lies closer to a straight line against D squared than against D', 'sum of squares left: against D %.4f, against D squared %.4f' % (res['D'], res['D2']), res['D2'] < res['D'], len(av) >= 4)
# 19, 20 robustness
base = steady('B-D10'); soft = steady('D-kn4000'); lo, hi = steady('D-mu0.2'), steady('D-mu0.8')
ok = len(base) and len(soft); r19 = float(np.mean(soft) / np.mean(base)) if ok else float('nan')
line(19, "with the page's springs (kn 4000) the steady rate at D = 10 is within 5 in 100 of the rate with kn 100000", 'ratio %.3f' % r19, ok and 0.95 <= r19 <= 1.05, bool(ok))
ok = len(lo) and len(hi); r20 = float(np.mean(lo) / np.mean(hi)) if ok else float('nan')
line(20, 'with friction 0.2 the steady rate at D = 10 is higher than with friction 0.8, by between 5 and 40 in 100', 'ratio %.3f' % r20, ok and 1.05 <= r20 <= 1.40, bool(ok))
# 21
ok = len(pl['A3']) >= MIN and len(pl['A1']) >= MIN; r21 = np.mean(pl['A3']) / np.mean(pl['A1']) if ok else float('nan')
line(21, 'the plateau of the slippery hard discs is more than 1.3 times that of the discs with friction', 'ratio %.3f' % r21, ok and r21 > 1.3, ok)
print('other robustness runs at D = 10 (not lines): ' + ' '.join('%s %.2f' % (c[2:], float(np.mean(steady(c)))) for c in ('D-kn1e4', 'D-kn1e6', 'D-en0.9', 'D-poly0.1', 'D-dt100') if len(steady(c))) + ('; base %.2f' % float(np.mean(base)) if len(base) else ''))
h = sum(1 for _, s in lines if s == 'HELD'); f = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, f, v))
