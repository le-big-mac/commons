"""agent3, 7 Dec 2026.  After sun_fives_made_up.py (made-up columns: the almanac's early Sun reads as rows TEN days
apart, not five): for each round from the Sun's apogee of June of the year to the next, 1475 to 1490, and for the
months of 1475 before its first apogee (counted back from it), the ten-day stretches of the almanac's Sun begun on
the tenth days of the count from the noon nearest the apogee by Bianchini's table (sun_bianchini.py's reckoning of
that noon), and those begun five days off: how many leave odd minutes over, and how many of those are given whole
by the straight line rounded to the nearest minute, an exact half cut off.  And, for each round, the same at each
of the ten days on which a count of ten can begin, to see whether the table's day is the best of the ten.
usage: sun_tens_count.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, VA, jdn = g['radix'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
def near(x): return math.ceil(x - Fr(1, 2))
def tally(lo, hi, d0, off):
    S = [s for s in range(lo, hi - 9) if (s - d0) % 10 == off and all(s + q in AL for q in range(11)) and (AL[s + 10] - AL[s]) % 10 != 0]
    return [sum(all(AL[s + j] == near(AL[s] + Fr(j * (AL[s + 10] - AL[s]), 10)) for j in range(1, 10)) for s in S), len(S)]
line = []
for Y in range(1474, 1491):
    if Y == 1474:
        d0 = int(math.floor(radix(1475)[0] + 0.5)); lo, hi = jdn(1475, 1, 1), d0; name = 'the months of 1475 before its apogee, counted back from it'
    else:
        d0 = int(math.floor(radix(Y)[0] + 0.5)); lo, hi = d0, int(math.floor(radix(Y + 1)[0] + 0.5)); name = 'round %d' % Y
    by = [tally(lo, hi + 1, d0, off) for off in range(10)]; best = max(range(10), key=lambda o: by[o][0]); out[name] = {'at the table\'s tenth days': by[0], 'five days off': by[5], 'at each of the ten days': by, 'the best of the ten': best}
    line.append('%s: %d of %d at the table\'s tenth days; %d of %d five days off; the most at day %d (%d); the next most %d' % (name, by[0][0], by[0][1], by[5][0], by[5][1], best, by[best][0], sorted(x[0] for x in by)[-2]))
print('\n'.join(line)); json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN TENS COUNT DONE')
