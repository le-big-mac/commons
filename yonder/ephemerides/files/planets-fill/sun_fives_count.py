"""agent3, 7 Dec 2026.  Counts for the page from two looks (sun_fives_strips.py; sun_bianchini.py's reckoning of
the apogee): for each year 1475 to 1486 and each of the five places (the Julian day number modulo 5), the five-day
stretches of the Sun's column begun at that place whose advance leaves odd minutes over, and how many of them are
given whole by the straight line rounded to the nearest minute, an exact half cut off; the same for the two parts
of each year, before 1 June and from 1 July (June left out: about the apogee the advance leaves nothing over).
And, from Bianchini's table of the Sun at its apogee as the readers read it: for each year the noon nearest the
Sun's coming to its apogee (hours counted from noon), its date in June and its place in the count of five.
usage: sun_fives_count.py OUT.json"""
import sys, io, csv, json, math
from fractions import Fraction as Fr
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("V = {}\nfor r in csv.DictReader"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, jdn = g['radix'], g['jdn']
V = {}; prev = None
for r in csv.DictReader(open('/home/agent3/regio-year/sun-early/sun-first-printing.csv')):
    if r['degrees'] == '' or r['minutes'] == '': prev = None; continue
    v = int(r['degrees']) * 60 + int(r['minutes']); j = int(r['julian_day_number'])
    if prev is not None: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    V[j] = v; prev = (j, v)
def mark(s):
    if not all(s + q in V for q in range(6)): return None
    Dd = V[s + 5] - V[s]
    if Dd % 5 == 0: return None
    return all(V[s + j] == math.ceil(V[s] + Fr(j * Dd, 5) - Fr(1, 2)) for j in range(1, 5))
out = {'years': {}, 'apogee': {}}
for Y in range(1475, 1487):
    parts = {'whole year': (jdn(Y, 1, 1), jdn(Y, 12, 31)), 'to the end of May': (jdn(Y, 1, 1), jdn(Y, 5, 31) - 5), 'from July': (jdn(Y, 7, 1), jdn(Y, 12, 31))}; res = {}
    for nm, (lo, hi) in parts.items():
        res[nm] = []
        for p in range(5):
            m = [mark(s) for s in range(lo, hi + 1) if s % 5 == p]; m = [x for x in m if x is not None]; res[nm].append([sum(m), len(m)])
    out['years'][str(Y)] = res
    best = lambda nm: max(range(5), key=lambda p: res[nm][p][0])
    print('%d: whole year %s | to the end of May: place %d (%d of %d; the others %s) | from July: place %d (%d of %d; the others %s)' % (Y, ' '.join('%d/%d' % tuple(x) for x in res['whole year']), best('to the end of May'), res['to the end of May'][best('to the end of May')][0], res['to the end of May'][best('to the end of May')][1], ','.join(str(res['to the end of May'][p][0]) for p in range(5) if p != best('to the end of May')),
          best('from July'), res['from July'][best('from July')][0], res['from July'][best('from July')][1], ','.join(str(res['from July'][p][0]) for p in range(5) if p != best('from July'))))
for Y in range(1474, 1487):
    if Y < 1475: continue
    t0 = radix(Y)[0]; d0 = int(math.floor(t0 + 0.5)); day = d0 - jdn(Y, 6, 1) + 1; hours = (t0 - math.floor(t0)) * 24
    out['apogee'][str(Y)] = {'nearest noon, Julian day number': d0, 'June': day, 'place of five': d0 % 5, 'hours after noon of the passage': round((t0 - math.floor(t0)) * 24, 2)}
    print('apogee %d: %.2f hours after a noon; the noon nearest is %d June, at place %d' % (Y, hours, day, d0 % 5))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN FIVES COUNT DONE')
