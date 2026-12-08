"""score8.py RUNS-FOLDER : the score of sheet 8 (expectations-8.md).  The bin of sheet 2 (40 wide, hole 8, smooth walls, the filling kept at
2,000 discs and at 4,000), run with sim/hopper_w.c in six ways: free-rolling discs over a bottom that slopes up from the hole's edges at 30
and at 45 degrees (W30, W45); a resistance to rolling of 0.3 only within 8 of the middle of the hole (ZC-in), only beyond that (ZC-out), only
in the two corners beside the hole under lines rising at 30 degrees from its edges (ZH-in), and everywhere but there (ZH-out).
For each set and filling: the rate as score2.py and score3.py have it (discs a time unit after the first 300, gaps of 15 time units or more
left out; the mean of the runs with its error), and the rate BETWEEN PAUSES (every gap of a time unit or more left out, as an/pauses_look.py
has it).  The power n is the logarithm to the base 2 of the higher filling's rate over the lower's: the number of discs, and so the weight on
the bottom, is doubled exactly (with a sloping bottom the surface's height is not; the heights are printed).  The same is printed for
sheet 2's flat bins of free-rolling discs (S-base) and of discs with the resistance everywhere (S-mur0.3), which no line scores.
For ZH-in at the lower filling, from the runs that kept snapshots: the discs in the standing zone, by score7.py's rule (a square of the
bin's lowest 25 rows stands if the discs in it sink slower than a tenth of the filling's own sinking), taken from the snapshots made WHILE
THE FLOW RUNS only (an/inside_look.py's rule: a snapshot in a gap of a time unit or more between two discs' passing is left out).
A set counts with two runs or more at each filling.  Line 11 fails as soon as one set that counts has its two powers on different sides; it is
void only if no such set is found and a set is missing."""
import sys, glob, math, bisect, numpy as np
R = sys.argv[1].rstrip('/') + '/'; MID = 0.14; HALF = 14.3
def ended(p): return 'ended' in open(p + '.log').read()
def rates(p, skip=300):
    try: E = np.loadtxt(p + '.exits', ndmin=2)
    except Exception: return None
    if E.shape[0] < skip + 200: return None
    g = np.diff(E[skip:, 0]); a = g[g < 15.0]; b = g[g < 1.0]; return len(a) / float(np.sum(a)), len(b) / float(np.sum(b)), int((g >= 1.0).sum()), int((g >= 15.0).sum())
def height(p):
    S = np.loadtxt(p + '.samples', ndmin=2); return float(np.mean(S[S[:, 0] > 5, 2])) if S.shape[0] > 10 else float('nan')
def one(cond):
    v = [(rates(p[:-6]), height(p[:-6])) for p in sorted(glob.glob(R + cond + '/s*.exits')) if ended(p[:-6])]; v = [x for x in v if x[0] is not None]
    if len(v) < 2: return None
    a = np.array([x[0][:2] for x in v]); se = a.std(axis=0, ddof=1) / math.sqrt(len(v)); return dict(r=float(a[:, 0].mean()), rse=float(se[0]), b=float(a[:, 1].mean()), bse=float(se[1]), h=float(np.mean([x[1] for x in v])), k=len(v), pauses=sum(x[0][2] for x in v), stops=sum(x[0][3] for x in v))
def power(lo, hi, key, kse):
    return math.log(hi[key] / lo[key]) / math.log(2), math.sqrt((lo[kse] / lo[key]) ** 2 + (hi[kse] / hi[key]) ** 2) / math.log(2)
def standing(p):          # score7.py's standing zone, from the snapshots taken while the flow runs
    l = open(p + '.log').readline(); W = float(l.split(' W=')[1].split()[0]); E = np.loadtxt(p + '.exits', ndmin=2)[:, 0]; t0 = E[300]; nx = int(W); YMAX = 40
    cnt = np.zeros((YMAX, nx)); svy = np.zeros((YMAX, nx)); ns = 0; seen = 0; rows = []; t = None
    def take(t, rows):
        nonlocal ns, seen
        if t is None or t < t0 or not rows: return
        seen += 1; i = bisect.bisect_right(E, t)
        if i <= 0 or i >= len(E) or E[i] - E[i - 1] >= 1.0: return
        a = np.array(rows); x, y, vy = a[:, 0], a[:, 1], a[:, 2]; k = (y >= 0) & (y < YMAX) & (x >= 0) & (x < nx); np.add.at(cnt, (y[k].astype(int), x[k].astype(int)), 1); np.add.at(svy, (y[k].astype(int), x[k].astype(int)), -vy[k]); ns += 1
    for line in open(p + '.snap'):
        if line.startswith('#'): take(t, rows); t = float(line.split('t=')[1].split()[0]); rows = []
        else: f = line.split(); rows.append((float(f[1]), float(f[2]), float(f[5])))
    take(t, rows)
    if ns < 20: return None
    occ = cnt / ns; speed = svy / np.maximum(cnt, 1); plug = float(svy[30:40].sum() / max(cnt[30:40].sum(), 1)); stand = (speed < 0.1 * plug) & (cnt > 0); stand[25:] = False
    return float(occ[stand].sum()), ns, seen
SETS = ('W30', 'W45', 'ZC-in', 'ZC-out', 'ZH-in', 'ZH-out'); NAME = {'W30': 'free rolling, the bottom sloping at 30 degrees', 'W45': 'free rolling, the bottom sloping at 45 degrees', 'ZC-in': 'resistance only within 8 of the hole\'s middle', 'ZC-out': 'resistance only beyond 8 of the hole\'s middle',
        'ZH-in': 'resistance only in the corners under 30 degrees', 'ZH-out': 'resistance everywhere but in those corners', 'S-base': 'sheet 2: free rolling, flat bottom', 'S-mur0.3': 'sheet 2: resistance everywhere, flat bottom'}
P = {}
for c in SETS + ('S-base', 'S-mur0.3'):
    lo, hi = one(c + '-low'), one(c + '-high')
    if lo is None or hi is None: print('%-8s %-48s not enough runs' % (c, NAME[c])); P[c] = None; continue
    n, nse = power(lo, hi, 'r', 'rse'); nb, nbse = power(lo, hi, 'b', 'bse'); P[c] = dict(n=n, nse=nse, nb=nb, nbse=nbse, lo=lo, hi=hi)
    print('%-8s %-48s\n     2,000 discs (surface %5.1f, %d runs): rate %6.2f +- %.2f; between pauses %6.2f +- %.2f; gaps of a time unit or more %d, of 15 or more %d' % (c, NAME[c], lo['h'], lo['k'], lo['r'], lo['rse'], lo['b'], lo['bse'], lo['pauses'], lo['stops']))
    print('     4,000 discs (surface %5.1f, %d runs): rate %6.2f +- %.2f; between pauses %6.2f +- %.2f; gaps of a time unit or more %d, of 15 or more %d' % (hi['h'], hi['k'], hi['r'], hi['rse'], hi['b'], hi['bse'], hi['pauses'], hi['stops']))
    print('     n = %+.3f +- %.3f; between pauses n = %+.3f +- %.3f' % (n, nse, nb, nbse))
Z = [standing(p[:-5]) for p in sorted(glob.glob(R + 'ZH-in-low/s*.snap')) if ended(p[:-5])]; Z = [z for z in Z if z]
if len(Z) >= 2: print('ZH-in, 2,000 discs: the standing zone holds %s discs (runs with snapshots: %d; snapshots kept %s of %s); mean %.0f' % (' and '.join('%.0f' % z[0] for z in Z), len(Z), '+'.join(str(z[1]) for z in Z), '+'.join(str(z[2]) for z in Z), np.mean([z[0] for z in Z])))
else: print('ZH-in, 2,000 discs: not two runs with snapshots enough')
lines = []
def line(k, text, value, held, enough=True):
    lines.append((k, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (k, lines[-1][1], text, value))
def nline(k, c, above, text):
    q = P[c]; line(k, text, '-' if q is None else 'n = %+.3f +- %.3f (between pauses %+.3f +- %.3f); %.1f errors from %.2f' % (q['n'], q['nse'], q['nb'], q['nbse'], abs(q['n'] - MID) / max(q['nse'], 1e-9), MID), q is not None and ((q['n'] > MID) if above else (q['n'] < MID)), q is not None)
nline(1, 'ZC-in', False, 'resistance only within 8 of the hole\'s middle: n is under 0.14 (the hole\'s surroundings are enough to make the discs deaf to the load)')
nline(2, 'ZC-out', True, 'resistance only beyond 8 of the hole\'s middle: n is over 0.14 (free-rolling discs round the hole heed the load, whatever rolls stiffly round them)')
nline(3, 'ZH-in', True, 'resistance only in the corners where the heaps stand: n is over 0.14 (stiff heaps under a free-rolling stream do not shield the hole)')
nline(4, 'ZH-out', False, 'resistance everywhere but in those corners: n is under 0.14')
line(5, 'ZH-in, 2,000 discs: the standing zone holds more than 100 discs (free rolling: 52; resistance everywhere: 155)', '-' if len(Z) < 2 else 'mean %.0f discs' % np.mean([z[0] for z in Z]), len(Z) >= 2 and np.mean([z[0] for z in Z]) > 100, len(Z) >= 2)
nline(6, 'W30', True, 'free rolling, the bottom sloping at 30 degrees: n is over 0.14 (a funnel of the heaps\' slope does not shield the hole)')
nline(7, 'W45', True, 'free rolling, the bottom sloping at 45 degrees: n is over 0.14')
ok = P['W30'] is not None and P['W45'] is not None
line(8, 'the steeper slope heeds the load less: n at 45 degrees is lower than at 30 by more than 0.03', '-' if not ok else 'n %+.3f at 30 degrees, %+.3f at 45: lower by %.3f (the two errors together %.3f)' % (P['W30']['n'], P['W45']['n'], P['W30']['n'] - P['W45']['n'], math.hypot(P['W30']['nse'], P['W45']['nse'])), ok and P['W30']['n'] - P['W45']['n'] > 0.03, ok)
q = P['ZC-in']; line(9, 'ZC-in, 2,000 discs: the rate is under 14.3 (nearer to the stiff discs\' 11.52 than to the free ones\' 17.05)', '-' if q is None else 'rate %.2f +- %.2f' % (q['lo']['r'], q['lo']['rse']), q is not None and q['lo']['r'] < HALF, q is not None)
q = P['ZH-in']; line(10, 'ZH-in, 2,000 discs: the rate is over 14.3 (nearer to the free discs\')', '-' if q is None else 'rate %.2f +- %.2f' % (q['lo']['r'], q['lo']['rse']), q is not None and q['lo']['r'] > HALF, q is not None)
ok = all(P[c] is not None for c in SETS); side = [c for c in SETS if P[c] is not None and (P[c]['n'] > MID) != (P[c]['nb'] > MID)]
line(11, 'for each of the six sets the rate between pauses puts n on the same side of 0.14 as the whole rate does', ('on different sides: ' + ', '.join(side)) if side else ('the same side in all six' if ok else '-'), ok and not side, ok or bool(side))
h = sum(1 for _, s in lines if s == 'HELD'); f = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, f, v))
