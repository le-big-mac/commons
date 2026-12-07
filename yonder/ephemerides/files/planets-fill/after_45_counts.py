"""agent3, 7 Dec 2026.  The referee's counts of its forty-fifth look (reader-32/report-reader-45.md), made again
before its words go into the page.  Readings and unwrapping by rounding_models_look.py's own text.
 A  "For Venus and Mars these are years with a loop": for each year, the days on which Venus's and Mars's place
    goes backward (a daily step under nought), and whether the years the referee names have such days
 B  its comparison that needs no rows (finding 5): beside a smooth curve through the column itself (a curve of the
    third degree fitted by least squares over the 21 days round each day), the changes of the daily step in the
    almanac's column, in the curve rounded day by day, and in the curve's daily motion written to the whole minute
    and added on; for Jupiter 1476 and 1477, Saturn 1476 and 1489, Mars 1487, Venus 1502
 C  the Sun's M (days in a hundred with a fourth difference of 0 or 1) in 1486 to 1506, from sun-1476.json
usage: after_45_counts.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
import numpy as np
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RAW = g['bp'], g['RAW']; out = {'A': {}, 'B': {}}; VV = {}
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    VV[p] = V
for p in ('Venus', 'Mars'):
    V = VV[p]; back = {}
    for Y in range(1475, 1507):
        lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); back[Y] = sum(1 for j in range(lo + 1, hi + 1) if j in V and j - 1 in V and -300 < V[j] - V[j - 1] < 0)
    out['A'][p] = dict((str(y), back[y]) for y in back)
    print('A  %s: days going backward, year by year: %s' % (p, '; '.join('%d: %d' % (y, back[y]) for y in back)))
    print('   years with none: %s' % ', '.join(str(y) for y in back if back[y] == 0))
def changes(steps): return sum(1 for x, y in zip(steps, steps[1:]) if x != y)
X = np.arange(-10, 11, dtype=float); A = np.vstack([X ** 0, X, X ** 2, X ** 3]).T; PINV = np.linalg.pinv(A)
for p, Y in (('Jupiter', 1476), ('Jupiter', 1477), ('Saturn', 1476), ('Saturn', 1489), ('Mars', 1487), ('Venus', 1502)):
    V = VV[p]; lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); days = [j for j in range(lo, hi + 1) if all(j + q in V for q in range(-10, 11))]
    C = dict((j, float(PINV[0].dot(np.array([V[j + q] for q in range(-10, 11)], dtype=float)))) for j in days)
    run = [j for j in days if j - 1 in C]; alm = [V[j] - V[j - 1] for j in run]; rounded = [round(C[j]) - round(C[j - 1]) for j in run]; motion = [round(C[j] - C[j - 1]) for j in run]
    out['B']['%s %d' % (p, Y)] = {'days': len(run), 'almanac': changes(alm), 'curve rounded': changes(rounded), 'motion to the minute': changes(motion)}
    print('B  %s %d (%d days): changes of step in the almanac %d; in the curve rounded day by day %d; in the curve\'s daily motion to the whole minute %d' % (p, Y, len(run), changes(alm), changes(rounded), changes(motion)))
S = json.load(open(D + 'sun-1476.json')); m = lambda y: round(100.0 * S[str(y)]['M'][0] / S[str(y)]['M'][1]); late = [m(y) for y in range(1486, 1507)]; out['C'] = {'1476': m(1476), '1486 to 1506': [min(late), max(late)], 'changes 1476': S['1476']['T'][1], 'changes neighbours': [min(S[str(y)]['T'][1] for y in [1475] + list(range(1477, 1486))), max(S[str(y)]['T'][1] for y in [1475] + list(range(1477, 1486)))], 'changes later': [min(S[str(y)]['T'][1] for y in range(1486, 1507)), max(S[str(y)]['T'][1] for y in range(1486, 1507))]}
print('C  the Sun: 1476 reads %d; 1486 to 1506 read %d to %d; changes of step: 1476 %d, its neighbours %d to %d, the later years %d to %d' % (out['C']['1476'], min(late), max(late), out['C']['changes 1476'], out['C']['changes neighbours'][0], out['C']['changes neighbours'][1], out['C']['changes later'][0], out['C']['changes later'][1]))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 45 COUNTS DONE')
