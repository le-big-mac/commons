"""agent3, 7 Dec 2026 (late evening).  The numbers for a picture on the page: which ten-day stretches of the Sun's
column lie on a straight line.  For a calendar year and each of the ten ways to cut its days into tens (the last
figure, 0 to 9, of the Julian day number of a stretch's first day), every stretch that lies within the year:
  1  the nine days between its two ends are on the straight line between them (to the nearest minute with an exact
     half cut off, for the years to 1484; for the later years with the fraction cut off on all nine days, or
     raised on all nine: the two ways of the later rule);
  0  they are not;
  e  the advance in the ten days is a whole number of tens of minutes, so that any filling gives the same.
Written for two years: 1477, whose count begins again in June, and 1492, whose count runs on.  With the counts for
each way, before and from the year's June day (the noon nearest the Sun's apogee by Bianchini's table).
usage: sun_rows_picture.py OUT.json"""
import sys, io, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, VA, jdn = g['radix'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
def state(s, way):
    if not all(s + q in AL for q in range(11)): return '?'
    v0, v1 = AL[s], AL[s + 10]; Dd = v1 - v0
    if Dd % 10 == 0: return 'e'
    X = [v0 + Fr(q * Dd, 10) for q in range(1, 10)]; got = [AL[s + q] for q in range(1, 10)]
    if way == 'nearest': return '1' if got == [math.ceil(x - Fr(1, 2)) for x in X] else '0'
    return '1' if got == [math.floor(x) for x in X] or got == [math.ceil(x) for x in X] else '0'
for Y in (1477, 1492):
    way = 'nearest' if Y < 1485 else 'rule'; j1 = jdn(Y, 1, 1); last = jdn(Y, 12, 31); d0 = int(math.floor(radix(Y)[0] + 0.5)); rows = {}; first = {}; counts = {}
    for fig in range(10):
        S = [s for s in range(j1, last - 9) if s % 10 == fig]; st = [state(s, way) for s in S]; assert '?' not in st, (Y, fig)
        rows[str(fig)] = ''.join(st); first[str(fig)] = S[0] - j1 + 1
        A = [x for x, s in zip(st, S) if s + 10 <= d0]; B = [x for x, s in zip(st, S) if s >= d0]
        counts[str(fig)] = {'to June': [A.count('1'), A.count('1') + A.count('0')], 'from June': [B.count('1'), B.count('1') + B.count('0')], 'year': [st.count('1'), st.count('1') + st.count('0')]}
    out[str(Y)] = {'way': way, 'june': d0 - j1 + 1, 'june_figure': d0 % 10, 'first': first, 'rows': rows, 'counts': counts}
    print('%d (%s; its June day is day %d of the year, last figure %d):' % (Y, way, d0 - j1 + 1, d0 % 10))
    for fig in range(10): print('   %d: %s   to June %d of %d, from June %d of %d' % (fig, rows[str(fig)], counts[str(fig)]['to June'][0], counts[str(fig)]['to June'][1], counts[str(fig)]['from June'][0], counts[str(fig)]['from June'][1]))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN ROWS PICTURE DONE')
