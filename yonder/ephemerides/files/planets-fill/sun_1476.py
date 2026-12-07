"""agent3, 7 Dec 2026.  For the sheet expectations-sun-1476.md (sealed before this program is run on the Sun).
Two measures of a column, year by year: M, the share of days whose fourth difference of the daily places is 0 or 1
minute (smooth_years_look.py's), and T, the share of the changes of the daily step that turn back (a change of one
sign followed, as the next change that is not nought, by one of the other sign: turnbacks_look.py's).
With `sun`: the Sun's column (../sun-early/sun-first-printing.csv), 1475 to 1506.  With a planet's name: that
planet, by rounding_models_look.py's own text for the readings (to hold this program against the two looks).
usage: sun_1476.py OUT.json sun|Saturn|Jupiter|Mars|Venus"""
import sys, io, csv, json, math
from fractions import Fraction as Fr
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
who = sys.argv[2]; V = {}
if who == 'sun':
    prev = None
    for r in csv.DictReader(open('/home/agent3/regio-year/sun-early/sun-first-printing.csv')):
        if r['degrees'] == '' or r['minutes'] == '': prev = None; continue
        v = int(r['degrees']) * 60 + int(r['minutes']); j = int(r['julian_day_number'])
        if prev is not None: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
        V[j] = v; prev = (j, v)
else:
    D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'rounding_models_look.py', encoding='utf-8').read(); a = src.index('D = '); b = src.index("MODELS = ("); g = {'io': io, 'json': json, 'math': math, 'Fr': Fr}; exec(src[a:b], g)
    prev = None; pj = None
    for j in sorted(g['RAW'][who]):
        v = g['RAW'][who][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
out = {}; line = []
for Y in range(1475, 1507):
    lo, hi = jdn(Y, 1, 1), jdn(Y, 12, 31); n = k = 0; ch = []
    for j in range(lo + 2, hi - 1):
        if all(j + q in V for q in range(-2, 3)) and all(abs(V[j + q + 1] - V[j + q]) < 300 for q in range(-2, 2)):
            n += 1; k += abs(V[j - 2] - 4 * V[j - 1] + 6 * V[j] - 4 * V[j + 1] + V[j + 2]) <= 1
    for j in range(lo + 2, hi + 1):
        if all(q in V for q in (j - 2, j - 1, j)) and abs(V[j] - V[j - 1]) < 300 and abs(V[j - 1] - V[j - 2]) < 300:
            c = (V[j] - V[j - 1]) - (V[j - 1] - V[j - 2])
            if c: ch.append(c)
    tb = sum(1 for x, y in zip(ch, ch[1:]) if (x > 0) != (y > 0)); out[str(Y)] = {'M': [k, n], 'T': [tb, len(ch)]}
    line.append('%d: M %d; T %d of %d' % (Y, round(100.0 * k / n) if n else 0, tb, len(ch)))
print('%s (year: M, days in a hundred whose fourth difference is 0 or 1; T, changes of step that turn back, of those not nought)' % who); print('   ' + '; '.join(line))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN 1476 DONE')
