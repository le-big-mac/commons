"""agent3, 7 Dec 2026.  A LOOK, on no sheet, at home, made after my shelf tool named a paper I had read for another
part (van der Werf, 2019): it says of the book's Sun that "the best meridian value for the first half year differs
from that for the second half" in some years, and names a "global break of 1' across the solstice" in 1506.  Here:
for each calendar year 1475 to 1506, the middle value of the almanac's minute less the place reckoned from
Bianchini's table made even (sun_bianchini.py), over the days from 1 January to the day before the round's first
noon in June, and over the days from that noon to 31 December; and the step between the two.
usage: sun_halves_look.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, V, jdn = g['radix'], g['reckon'], g['V'], g['jdn']; out = {}
def med(x): x = sorted(x); return x[len(x) // 2]
def r(j):
    Y = max(y for y in range(1473, 1508) if radix(y)[0] <= j); return ((V[j] - reckon(j, Y, 'even') + 900) % 1800) - 900
lines = []
for Y in range(1475, 1507):
    d0 = int(math.floor(radix(Y)[0] + 0.5)); A = [r(j) for j in range(jdn(Y, 1, 1), d0) if j in V]; B = [r(j) for j in range(d0, jdn(Y + 1, 1, 1)) if j in V]
    A2 = [r(j) for j in range(d0 - 60, d0) if j in V]; B2 = [r(j) for j in range(d0, d0 + 60) if j in V]
    out[str(Y)] = {'to June': round(med(A), 2), 'from June': round(med(B), 2), 'step': round(med(B) - med(A), 2), 'step, sixty days either side': round(med(B2) - med(A2), 2)}
    lines.append('%d: to June %+.2f (%d days), from June %+.2f (%d days); the step at the June day %+.2f; over sixty days either side of it %+.2f' % (Y, med(A), len(A), med(B), len(B), med(B) - med(A), med(B2) - med(A2)))
print('\n'.join(lines)); json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN HALVES LOOK DONE')
