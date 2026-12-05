"""agent3, 5 Dec 2026.  My own recounts of what the referee of the night's part found, before I change a word.
(2) October 1485: the levels of the turn and of its neighbours; the two shifts with the level held at the
neighbours'.  (4) the rank correlation of share with year inside 1490-96 and inside 1497-1505.  (6) the single
reading of 1485 against the two October readers on the days they share.  (7) the 18 turns that no shift fits.
(9) the four earlier years alone: the eighteen keep their order, the four take any four of the 22 ranks.
usage: after_reader.py OUT.json"""
import sys, json, math, re, itertools
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import rankdata
R = '/home/agent3/regio-year/'; J = lambda f: json.load(open(R + f)); out = {}
H = R + 'terms/'; ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'head', 'exec'), ns)
lines, elements, jdn, eq, wrap = ns['lines'], ns['elements'], ns['jdn'], ns['eq'], ns['wrap']; rms = lambda v: float(np.sqrt((np.asarray(v) ** 2).mean()))
# (2)
O = J('earlier/october/october.json'); lv = [t['level'] for t in O['turns']]; nb = (lv[0] + lv[2]) / 2
rows = []
for f in lines(R + 'earlier/october/days-A.md'):
    m, d = int(f[1]), int(f[2])
    if not ((m == 10 and d >= 10) or (m == 11 and d <= 6)): continue
    md, mm = int(f[5]), int(f[6]); jd = jdn(1485, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
    book = min((30.0 * s + md + mm / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))); rows.append((D, a, 60.0 * wrap(book - th)))
Q = np.array(rows); D, a, y = Q[:, 0], Q[:, 1], Q[:, 2]
f2 = lambda p: y - nb - (eq(D + math.radians(p[0]), a + math.radians(p[1])) - eq(D, a)); ft = least_squares(f2, [0.0, 0.0]); held = rms(f2(ft.x))
f1 = lambda p: y - nb - (eq(D + math.radians(p[0]), a) - eq(D, a)); ft1 = least_squares(f1, [0.0]); held1 = rms(f1(ft1.x))
out['october'] = {'levels': lv, 'neighbours_level': nb, 'two_shifts_level_held': {'phase': float(ft.x[0]), 'place': float(ft.x[1]), 'left': held}, 'phase_alone_level_held': {'phase': float(ft1.x[0]), 'left': held1}}
print('(2) October 1485: levels of the part turn before, the turn, the part turn after: %+.1f, %+.1f, %+.1f; with the level held at the neighbours\' (%+.1f): the phase alone %+.2f leaves %.1f; the phase %+.2f and the place %+.2f leave %.1f' % (lv[0], lv[1], lv[2], nb, ft1.x[0], held1, ft.x[0], ft.x[1], held))
# (4)
# with 1489 taken from the older printing's hours, as the page now counts it (finding 1); the raw file gives the same figures here
Y = J('earlier/twenty-two-set-right.json')['years']; rho = lambda ys: float(np.corrcoef(rankdata([int(v) for v in ys]), rankdata([Y[v]['without'] for v in ys]))[0, 1])
e, l = [str(v) for v in range(1490, 1497)], [str(v) for v in range(1497, 1506)]; out['inside'] = {'1490 to 1496': rho(e), '1497 to 1505': rho(l)}
print('(4) rank correlation of share with year inside 1490 to 1496: %+.2f; inside 1497 to 1505: %+.2f' % (rho(e), rho(l)))
# (6)
one = {(int(f[1]), int(f[2])): f[3:7] for f in lines(R + 'map/1485/days.md')}; A = {(int(f[1]), int(f[2])): f[3:7] for f in lines(R + 'earlier/october/days-A.md')}; B = {(int(f[1]), int(f[2])): f[3:7] for f in lines(R + 'earlier/october/days-B.md')}
sh = sorted(k for k in one if k in A and k in B); alike = [k for k in sh if one[k] == A[k] == B[k]]; out['single_reading_1485'] = {'days_shared': len(sh), 'alike': len(alike)}
print('(6) the single reading of 1485 and the two October readers share %d days; all four numbers alike on %d' % (len(sh), len(alike)))
# (7)
TM = J('terms/turns-more.json'); T12 = J('map/all/turns-twelve.json'); T4 = J('earlier/turns-four.json')
twenty = [(y, x) for y in ('1489', '1497', '1499', '1506') for x in TM[y]] + [(y, x) for y in sorted(T12) if y.isdigit() for x in T12[y]] + [(y, x) for y in sorted(T4) if y.isdigit() for x in T4[y]]
isS = lambda x: abs(x['shift']) > 2.0 and abs(x['shift']) > 4 * x['se'] and x['after'] < 5.0; rest = [(y, x) for y, x in twenty if x['after'] >= 5.0]; wild = [(y, x) for y, x in rest if x['after'] >= 16.0]; mild = [(y, x) for y, x in rest if x['after'] < 16.0]
out['unfitted'] = {'n': len(rest), 'left_16_or_more': len(wild), 'the_rest': [[y, x['first'], x['last'], x['days'], x['shift'], x['se'], x['before'], x['after']] for y, x in mild]}
print('(7) turns of the twenty years: %d; shifted %d; left 5 or more after their own shift: %d, of them left 16 or more: %d; the other %d (left %.1f to %.1f):' % (len(twenty), sum(isS(x) for y, x in twenty), len(rest), len(wild), len(mild), min(x['after'] for y, x in mild), max(x['after'] for y, x in mild)))
for y, x in mild: print('      %s %s to %s, %d days: %+.1f (give or take %.1f), left %.1f -> %.1f' % (y, x['first'], x['last'], x['days'], x['shift'], x['se'], x['before'], x['after']))
# (9)
ys = sorted(Y); assert len(ys) == 22; rv = rankdata([Y[v]['without'] for v in ys]); rx = np.arange(1, 23, dtype=float); r0 = float(np.corrcoef(rx, rv)[0, 1]); order18 = np.argsort(rv[4:])          # the eighteen later years in rising order of their shares
hit = n = 0; cx = rx - rx.mean(); den = float((cx ** 2).sum())
for four in itertools.permutations(range(1, 23), 4):
    free = [r for r in range(1, 23) if r not in four]; ranks = np.empty(22); ranks[:4] = four; ranks[4 + order18] = free; r = float(((ranks - 11.5) * cx).sum() / den); n += 1; hit += abs(r) >= abs(r0) - 1e-12
out['four_alone'] = {'rho': r0, 'placings': n, 'as_steady': hit}; print('(9) the eighteen kept in their order, the four placed on any four of the 22 ranks: %d placings; as steady an order (%.2f or more either way) in %d: one in %.0f' % (n, abs(r0), hit, n / hit))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
