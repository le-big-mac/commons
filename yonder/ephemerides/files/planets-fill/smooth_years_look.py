"""agent3, 7 Dec 2026.  A LOOK, on no sheet, home only for now: the measure of the Mercury point (the share of
days whose fourth difference of the daily places is 0 or 1 minute, without its sign) for Saturn, Jupiter, Mars and
Venus, year by year.  Asked because the steps of 1476 are sorted wherever ten days begin: are that year's columns
smoother than the others'?  Readings and unwrapping by rounding_models_look.py's own text.
usage: smooth_years_look.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
bp, RAW = g['bp'], g['RAW']; out = {}
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    out[p] = {}; line = []
    for Y in range(1475, 1507):
        lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); n = k = 0
        for j in range(lo + 2, hi - 1):
            if all(j + q in V for q in range(-2, 3)) and all(abs(V[j + q + 1] - V[j + q]) < 300 for q in range(-2, 2)):
                d4 = V[j - 2] - 4 * V[j - 1] + 6 * V[j] - 4 * V[j + 1] + V[j + 2]; n += 1; k += abs(d4) <= 1
        out[p][str(Y)] = [k, n]; line.append('%d: %d' % (Y, round(100.0 * k / n)))
    print(p + ' (year: days in a hundred whose fourth difference is 0 or 1)'); print('   ' + '; '.join(line))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SMOOTH YEARS LOOK DONE')
