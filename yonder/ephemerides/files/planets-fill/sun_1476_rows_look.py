"""agent3, 7 Dec 2026.  A LOOK, on no sheet, at home.  The rows of the early Sun stand on the tenth days of a count
from the noon nearest the apogee, begun again each June (sun_tens_count.py).  The calendar year 1476 shows no rows
by the straight line.  Here, on those same tenth days: (1) the almanac's place on the rows of the round of June
1476 less its place on the same date four years later (rows only), against the same for all days; (2) for each
half-year of 1475 to 1485, the ten-day stretches whose days between are given whole by: the straight line (S), a
parabola through the row before and the stretch's two rows (Pb), a parabola through the two rows and the row after
(Pa), the mean of the two (Pm), a cubic through the four rows (C); each rounded to the nearest minute with an exact
half cut off, and with the fraction cut off (floor) and with it raised (ceiling); counted over stretches whose
advance is not a multiple of ten minutes.     usage: sun_1476_rows_look.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, VA, jdn = g['radix'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1474, 1487)); d0[1474] = d0[1475] - 365
# (1) rows of 1476 against the same dates of 1480
def cal_shift(j, years=4): return j + 1461
for nm, lo, hi, base in (('June to December 1476 against 1480', d0[1476], jdn(1477, 1, 1), d0[1476]), ('January to June 1476 against 1480', jdn(1476, 1, 1), d0[1476], d0[1475]), ('June to December 1475 against 1479', d0[1475], jdn(1476, 1, 1), d0[1475])):
    rows = [j for j in range(lo, hi) if (j - base) % 10 == 0 and j in AL and cal_shift(j) in AL]; alld = [j for j in range(lo, hi) if j in AL and cal_shift(j) in AL]
    dr = [AL[cal_shift(j)] - AL[j] for j in rows]; da = [AL[cal_shift(j)] - AL[j] for j in alld]; ch = lambda x: sum(1 for i in range(1, len(x)) if x[i] != x[i - 1])
    from collections import Counter
    print('%s: on the %d rows the later year less the earlier (minutes, less 1440 a round): %s; values %s' % (nm, len(rows), ' '.join(str(x % 21600 if x % 21600 < 10800 else x % 21600 - 21600) for x in dr), dict(Counter(x % 21600 for x in dr))))
    print('   on all %d days: values %s; it changes %d times' % (len(alld), dict(sorted(Counter(x % 21600 for x in da).items())), ch(da)))
    out[nm] = {'rows': dict(Counter(str(x % 21600) for x in dr)), 'all days': dict(Counter(str(x % 21600) for x in da)), 'changes on all days': ch(da)}
# (2) fillings
def lag(xs, ys, x):
    t = Fr(0)
    for i in range(len(xs)):
        w = Fr(1)
        for k in range(len(xs)):
            if k != i: w *= Fr(x - xs[k], xs[i] - xs[k])
        t += w * ys[i]
    return t
RND = {'nearest': lambda x: math.ceil(x - Fr(1, 2)), 'floor': lambda x: math.floor(x), 'ceiling': lambda x: math.ceil(x)}
def models(s):
    vb, v0, v1, va = AL.get(s - 10), AL[s], AL[s + 10], AL.get(s + 20); M = {'S': [v0 + Fr(q * (v1 - v0), 10) for q in range(1, 10)]}
    if vb is not None: M['Pb'] = [lag([-10, 0, 10], [vb, v0, v1], q) for q in range(1, 10)]
    if va is not None: M['Pa'] = [lag([0, 10, 20], [v0, v1, va], q) for q in range(1, 10)]
    if vb is not None and va is not None: M['Pm'] = [(x + y) / 2 for x, y in zip(M['Pb'], M['Pa'])]; M['C'] = [lag([-10, 0, 10, 20], [vb, v0, v1, va], q) for q in range(1, 10)]
    return M
KEYS = [(m, r) for m in ('S', 'Pb', 'Pa', 'Pm', 'C') for r in ('nearest', 'floor', 'ceiling')]
print('half-year: stretches; whole by ' + ' '.join('%s/%s' % (m, r[:2]) for m, r in KEYS))
for Y in range(1475, 1486):
    for half, lo, hi, base in (('to June', jdn(Y, 1, 1), d0[Y], d0[Y - 1]), ('from June', d0[Y], jdn(Y + 1, 1, 1), d0[Y])):
        S = [s for s in range(lo, hi - 9) if (s - base) % 10 == 0 and all(s + q in AL for q in range(11)) and (AL[s + 10] - AL[s]) % 10 != 0]; T = dict((k, 0) for k in KEYS)
        for s in S:
            got = [AL[s + q] for q in range(1, 10)]; M = models(s)
            for (m, r) in KEYS:
                if m in M and [RND[r](x) for x in M[m]] == got: T[(m, r)] += 1
        out['%d %s' % (Y, half)] = {'stretches': len(S), 'whole': dict(('%s/%s' % k, v) for k, v in T.items())}
        print('%d %-9s: %2d; %s' % (Y, half, len(S), ' '.join('%5d' % T[k] for k in KEYS)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN 1476 ROWS LOOK DONE')
