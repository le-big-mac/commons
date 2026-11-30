"""D: does the fixed rule find a storm that is stronger than what it finds when t_c is moved? For each trusted ridge, U_max with the true t_c
against U_max with t_c moved by k*3 days, k = -10..10 except -1,0,1 (18 placebo runs each). Also the ratio's spread against the placebo's."""
import sys, numpy as np
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
from ridge import *
W = Wind()
rows = []
for st in ['51004', '51101', '51002']:
    f, E, D, R, ts = load_buoy(st)
    S = smooth(E)
    for ch in chains(S, f):
        o = describe(st, f, E, D, R, S, ch, None, verbose=False)
        a1 = o['a1']; a2 = o['a2']; dr = o['dir']
        if a2['r2'] < 0.85 or a1 is None or a1['r2'] < 0.5 or a1['span'][1] - a1['span'][0] < 0.015: continue
        if not (1000 <= a1['d'] <= 25000 and 1000 <= a2['d'] <= 25000): continue
        if max(S[p, k] for k, p in ch) < 1.0: continue
        if dr['spread'] > 25 or np.nanmedian([p[3] for p in dr['per']]) < 0.8: continue
        o['storm'] = storm_rule(W, st, dr['theta'], o['f_c'], o['t_c'])
        rows.append(o)
shifts = [k * 3 for k in range(-10, 11) if abs(k) > 1]
top = 0; top3 = 0; ranks = []; nrun = 0
PL = {s: [] for s in shifts}
for o in rows:
    us = []
    for sh in shifts:
        s = storm_rule(W, o['st'], o['dir']['theta'], o['f_c'], o['t_c'] + 24.0 * sh); nrun += 1
        if s is not None:
            us.append(s['Umax']); PL[sh].append((o, s))
    us = np.array(us); u0 = o['storm']['Umax']
    rk = int((us >= u0).sum()) + 1
    ranks.append(rk); top += (rk == 1); top3 += (rk <= 3)
print('ridges %d; placebo runs %d' % (len(rows), nrun))
print('true-time U_max is the largest of its 19 in %d of %d ridges (chance: %.1f); among the top three in %d (chance: %.1f); median rank %.0f of 19 (chance 10)'
      % (top, len(rows), len(rows) / 19.0, top3, 3 * len(rows) / 19.0, np.median(ranks)))
def sp(x): return np.percentile(np.log(x), 75) - np.percentile(np.log(x), 25)
r1 = np.array([o['a1']['d'] / o['storm']['r'] for o in rows]); r2 = np.array([o['a2']['d'] / o['storm']['r'] for o in rows]); r2c = np.array([o['a2c']['d'] / o['storm']['r'] for o in rows])
print('TRUE time: interquartile range of ln(ratio): A1 %.3f, A2 %.3f, A2 centre %.3f; medians %.3f %.3f %.3f' % (sp(r1), sp(r2), sp(r2c), np.median(r1), np.median(r2), np.median(r2c)))
i1 = []; i2 = []; i2c = []; m1 = []; m2 = []; m2c = []
for sh in shifts:
    a = np.array([o['a1']['d'] / s['r'] for o, s in PL[sh]]); b = np.array([o['a2']['d'] / s['r'] for o, s in PL[sh]]); c = np.array([o['a2c']['d'] / s['r'] for o, s in PL[sh]])
    i1.append(sp(a)); i2.append(sp(b)); i2c.append(sp(c)); m1.append(np.median(a)); m2.append(np.median(b)); m2c.append(np.median(c))
print('PLACEBO (18 shifts): interquartile range of ln(ratio): A1 %.3f..%.3f (median %.3f; %d of 18 are tighter than the true one), A2 %.3f..%.3f (median %.3f; %d tighter), A2 centre %.3f..%.3f (median %.3f; %d tighter)'
      % (min(i1), max(i1), np.median(i1), sum(x < sp(r1) for x in i1), min(i2), max(i2), np.median(i2), sum(x < sp(r2) for x in i2), min(i2c), max(i2c), np.median(i2c), sum(x < sp(r2c) for x in i2c)))
print('PLACEBO medians of the ratio: A1 %.3f..%.3f; A2 %.3f..%.3f; A2 centre %.3f..%.3f' % (min(m1), max(m1), min(m2), max(m2), min(m2c), max(m2c)))
# same, only the ridges whose true-time U_max is top three
best = [o for o, rk in zip(rows, ranks) if rk <= 3]
if len(best) >= 5:
    a = np.array([o['a1']['d'] / o['storm']['r'] for o in best]); b = np.array([o['a2']['d'] / o['storm']['r'] for o in best]); c = np.array([o['a2c']['d'] / o['storm']['r'] for o in best])
    print('ridges whose true-time U_max is among the top three of 19 (n=%d): A1/r median %.3f (q %.3f..%.3f), above 1: %d; A2/r median %.3f (q %.3f..%.3f), above 1: %d; A2 centre/r median %.3f (q %.3f..%.3f)'
          % (len(best), np.median(a), np.percentile(a, 25), np.percentile(a, 75), (a > 1).sum(), np.median(b), np.percentile(b, 25), np.percentile(b, 75), (b > 1).sum(), np.median(c), np.percentile(c, 25), np.percentile(c, 75)))
    for o in best:
        print('    %s %s theta %.0f U_max %.1f r_storm %.0f lat %.1f: A1/r %.2f A2/r %.2f A2c/r %.2f' % (o['st'], hstr(o['ch'][0][1])[5:13], o['dir']['theta'], o['storm']['Umax'], o['storm']['r'], o['storm']['lat'], o['a1']['d'] / o['storm']['r'], o['a2']['d'] / o['storm']['r'], o['a2c']['d'] / o['storm']['r']))
print('COUNT', COUNT)
