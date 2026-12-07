"""agent3, 7 Dec 2026.  A LOOK, on no sheet, home only: was the Sun's column of the first ten years reckoned for
every FIFTH day and not every tenth?  (sun_1476_grid_look.py: in 1475 and 1477 five-day stretches at one place are
given whole by the straight line rounded to the nearest, an exact half cut off, in 36 of 56 and 37 of 58.)
A ten-day stretch that is straight gives two five-day halves that mostly fit too, so that count does not decide.
What decides: ten-day stretches whose two five-day halves are each given whole by the nearest minute while the
ten days as one stretch are NOT (the middle day stands off the ten-day line: it was a row of its own), against
those given whole as ten days.  For each year 1475 to 1506 and each of the five places (the Julian day number
modulo 5) the ten-day stretches begun at that place (both of its two figures of ten): how many are given whole as
one ten (T), as two fives and not as one ten (F), and neither; the place with the most T + F is shown.
For the years from 1486 the same with the line cut by the pace (the later rule) in place of the nearest minute.
usage: sun_fives_look.py OUT.json"""
import sys, csv, json, math
from fractions import Fraction as Fr
V = {}; prev = None
for r in csv.DictReader(open('/home/agent3/regio-year/sun-early/sun-first-printing.csv')):
    if r['degrees'] == '' or r['minutes'] == '': prev = None; continue
    v = int(r['degrees']) * 60 + int(r['minutes']); j = int(r['julian_day_number'])
    if prev is not None: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    V[j] = v; prev = (j, v)
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def whole(s, L, way):
    v0, v1 = V[s], V[s + L]; D = v1 - v0
    if way == 'N': return all(V[s + j] == math.ceil(v0 + Fr(j * D, L) - Fr(1, 2)) for j in range(1, L))
    vb, va = V[s - L], V[s + 2 * L]; up = (va - v1) > (v0 - vb)
    return all(V[s + j] == (math.floor(v0 + Fr(j * D, L)) if up else math.ceil(v0 + Fr(j * D, L))) for j in range(1, L))
out = {}; line = []
for Y in range(1475, 1507):
    lo, hi = jdn(Y, 1, 1), jdn(Y, 12, 31); way = 'N' if Y < 1486 else 'R'; best = None
    for place in range(5):
        T = F = n = 0
        for s in range(lo, hi - 10 + 1):
            if s % 5 != place or not all(s + q in V for q in range(-10, 21)): continue
            if (V[s + 10] - V[s]) % 10 == 0 or (V[s + 5] - V[s]) % 5 == 0 or (V[s + 10] - V[s + 5]) % 5 == 0: continue          # only stretches in which both ways have odd minutes to place
            n += 1; t = whole(s, 10, way); f = whole(s, 5, way) and whole(s + 5, 5, way)
            T += t; F += f and not t
        if best is None or T + F > best[1] + best[2]: best = (place, T, F, n)
    out[str(Y)] = {'place': best[0], 'as one ten': best[1], 'as two fives and not one ten': best[2], 'stretches': best[3], 'way': way}
    line.append('%d (%d, %s): %d: T %d, F %d' % (Y, best[0], way, best[3], best[1], best[2]))
print('the Sun (year (place of five, the way): ten-day stretches: T given whole as one ten; F as two fives and not as one ten)'); print('   ' + '; '.join(line))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN FIVES LOOK DONE')
