"""score3.py RUNS-FOLDER : the score of sheet 3 (expectations-3.md).  For the sets whose filling is kept the same, the rate at each filling
(discs a time unit after the first 300, stops of 15 time units or more left out, mean over the runs), the fillings' heights (the mean "surface"
after five time units) and the power n between two fillings, as score2.py has it.  For the bins left to empty, the rate while the filling goes
from 160 to 140 and from 70 to 50 and their ratio run by run, and the rate from 150 down to 90, as score.py has them.  A set counts with two
runs or more."""
import sys, glob, math, numpy as np
R = sys.argv[1].rstrip('/') + '/'
def rate(p, skip=300):
    try: E = np.loadtxt(p + '.exits', ndmin=2)
    except Exception: return None
    if E.shape[0] < skip + 200: return None
    g = np.diff(E[skip:, 0]); g = g[g < 15.0]; return len(g) / float(np.sum(g))
def height(p):
    S = np.loadtxt(p + '.samples', ndmin=2); return float(np.mean(S[S[:, 0] > 5, 2])) if S.shape[0] > 10 else None
def ended(p): return 'ended' in open(p + '.log').read()
def one(cond):
    v = [(rate(p[:-8]), height(p[:-8])) for p in sorted(glob.glob(R + cond + '/s*.samples')) if ended(p[:-8])]; v = [x for x in v if x[0] is not None and x[1] is not None]
    if len(v) < 2: return None
    r = np.array([x[0] for x in v]); return float(r.mean()), float(r.std(ddof=1) / math.sqrt(len(r))), float(np.mean([x[1] for x in v])), len(v)
def n_of(lo, hi, name):
    a, b = one(lo), one(hi)
    if a is None or b is None: print('%-10s not enough runs' % name); return None
    L = math.log(b[2] / a[2]); n = math.log(b[0] / a[0]) / L; se = math.sqrt((a[1] / a[0]) ** 2 + (b[1] / b[0]) ** 2) / L
    print('%-10s filling %5.1f: %6.2f +- %.2f (%d runs);  filling %5.1f: %6.2f +- %.2f (%d runs);  n = %+.3f +- %.3f' % (name, a[2], a[0], a[1], a[3], b[2], b[0], b[1], b[3], n, se)); return n
def first_below(surf, h):
    w = np.nonzero(surf <= h)[0]; return int(w[0]) if len(w) else None
def band(S, hi, lo, stops):          # the time a bin stood under an arch (15 time units for each stop) is taken out of the band's time
    a, b = first_below(S[:, 2], hi), first_below(S[:, 2], lo)
    if a is None or b is None or b <= a: return None
    stood = 15.0 * sum(1 for t in stops if S[a, 0] <= t + 15.0 and t <= S[b, 0]); return (S[b, 10] - S[a, 10]) / (S[b, 0] - S[a, 0] - stood)
def emptying(cond):
    q, pl, ns = [], [], 0
    for p in sorted(glob.glob(R + cond + '/s*.samples')):
        if not ended(p[:-8]): continue
        S = np.loadtxt(p, ndmin=2); C = np.loadtxt(p[:-8] + '.clogs', ndmin=2); stops = list(C[:-1, 0]) if C.shape[0] > 1 else []          # the last line of a run's stops is its end, not an arch
        a, b, c = band(S, 160.0, 140.0, stops), band(S, 70.0, 50.0, stops), band(S, 150.0, 90.0, stops)
        if a and b: q.append(a / b)
        if c: pl.append(c)
        ns += len(stops)
    return np.array(q), np.array(pl), ns
ms = lambda v: '%.3f +- %.3f (n=%d)' % (np.mean(v), np.std(v, ddof=1) / math.sqrt(len(v)) if len(v) > 1 else 0, len(v))
N = {}
N['R1'] = n_of('S-mur0.3-high', 'R1-high8', 'R1 98-196')
for tag in ('R2', 'R3', 'R4'):
    for mur in ('0.3', '0'): N[tag + '-' + mur] = n_of('%s-%s-low' % (tag, mur), '%s-%s-high' % (tag, mur), '%s mur %s' % (tag, mur))
N['R5'] = n_of('R5-low', 'R5-high', 'R5 soft')
E = {c: emptying(c) for c in ('R6', 'R6lid', 'R7', 'R7lid')}
for c in E: print('%-6s the rate at 140-160 over the rate at 50-70: %s; the rate from 150 down to 90: %s; stops under an arch in these runs: %d' % (c, ms(E[c][0]) if len(E[c][0]) else '-', ms(E[c][1]) if len(E[c][1]) else '-', E[c][2]))
lines = []
def line(k, text, value, held, enough=True):
    lines.append((k, 'VOID' if not enough else ('HELD' if held else 'FAILED'))); print('%2d. %-6s %s\n           %s' % (k, lines[-1][1], text, value))
ok = lambda k: N.get(k) is not None; f = lambda k: ('%.3f' % N[k]) if ok(k) else '-'
line(1, 'the bin of sheet 2, stiff rolling, fillings 98 and 196: n is within 0.06 of nothing', 'n = ' + f('R1'), ok('R1') and abs(N['R1']) <= 0.06, ok('R1'))
line(2, 'a wider hole (12 in a bin of 40), stiff rolling: n is under 0.08', 'n = ' + f('R2-0.3'), ok('R2-0.3') and N['R2-0.3'] < 0.08, ok('R2-0.3'))
line(3, 'the same bin, free rolling: n is over 0.2', 'n = ' + f('R2-0'), ok('R2-0') and N['R2-0'] > 0.2, ok('R2-0'))
line(4, 'a narrow bin (24 wide, hole 8), stiff rolling: n is over 0.08 (the load is heeded again)', 'n = ' + f('R3-0.3'), ok('R3-0.3') and N['R3-0.3'] > 0.08, ok('R3-0.3'))
line(5, 'a wide bin (60 wide, hole 8), stiff rolling: n is within 0.06 of nothing', 'n = ' + f('R4-0.3'), ok('R4-0.3') and abs(N['R4-0.3']) <= 0.06, ok('R4-0.3'))
line(6, 'the same bin, free rolling: n is over 0.2', 'n = ' + f('R4-0'), ok('R4-0') and N['R4-0'] > 0.2, ok('R4-0'))
line(7, 'the bin of sheet 2, stiff rolling, soft springs (kn 4000): n is over 0.08', 'n = ' + f('R5'), ok('R5') and N['R5'] > 0.08, ok('R5'))
def within(v): return len(v) >= 2 and 0.95 <= float(np.mean(v)) <= 1.05
line(8, 'left to empty, smooth side walls, stiff rolling: the rate at 140-160 is within 5 in 100 of the rate at 50-70', 'ratio ' + (ms(E['R6'][0]) if len(E['R6'][0]) else '-'), within(E['R6'][0]), len(E['R6'][0]) >= 2)
e = len(E['R6'][1]) >= 2 and len(E['R6lid'][1]) >= 2; r = float(np.mean(E['R6lid'][1]) / np.mean(E['R6'][1])) if e else float('nan')
line(9, 'the same with a lid as heavy as the filling: the rate from 150 to 90 is under 1.10 times the rate without it', 'ratio %.3f' % r, e and r < 1.10, e)
line(10, 'left to empty, ROUGH walls, stiff rolling (the experiment of 1829): the rate at 140-160 is within 5 in 100 of the rate at 50-70', 'ratio ' + (ms(E['R7'][0]) if len(E['R7'][0]) else '-'), within(E['R7'][0]), len(E['R7'][0]) >= 2)
e = len(E['R7'][1]) >= 2 and len(E['R7lid'][1]) >= 2; r = float(np.mean(E['R7lid'][1]) / np.mean(E['R7'][1])) if e else float('nan')
line(11, 'the same with the lid: the rate from 150 to 90 is within 5 in 100 of the rate without it', 'ratio %.3f' % r, e and 0.95 <= r <= 1.05, e)
h = sum(1 for _, s in lines if s == 'HELD'); fl = sum(1 for _, s in lines if s == 'FAILED'); v = sum(1 for _, s in lines if s == 'VOID')
print('SCORE: %d lines; %d held, %d failed, %d void' % (len(lines), h, fl, v))
