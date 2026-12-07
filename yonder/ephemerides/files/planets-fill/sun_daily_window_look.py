"""agent3, 7 Dec 2026.  A LOOK, on no sheet, at home, after the sheet expectations-sun-bow.md: were the days of 1476
and 1485, which follow the Sun's curve between the rows, taken day by day from Bianchini's table with one constant?
For each half-year named: r = the almanac's minute less the place reckoned from the table (as printed; made even)
on EVERY day; the greatest number of days whose r lie in one window a minute wide (the best constant for the
half-year).  The four half-years of 1476 and 1485 beside five half-years filled by straight lines between tenth
days.     usage: sun_daily_window_look.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, V, jdn = g['radix'], g['reckon'], g['V'], g['jdn']; out = {}
d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1474, 1487))
def win(r):
    r = sorted(r); return max(sum(1 for y in r if x <= y < x + 1.0) for x in r)
def res(j, Y, table): return ((V[j] - reckon(j, Y if j >= radix(Y)[0] else Y - 1, table) + 900) % 1800) - 900
NAMES = {'a': 'January to June', 'b': 'June to December'}
for kind, tags in (('1476 and 1485', ('1476a', '1476b', '1485a', '1485b')), ('straight lines between tenth days', ('1475b', '1477a', '1477b', '1480a', '1480b'))):
    out[kind] = {}
    for tag in tags:
        Y = int(tag[:4]); lo, hi, RY = (jdn(Y, 1, 1), d0[Y], Y - 1) if tag[4] == 'a' else (d0[Y], jdn(Y + 1, 1, 1), Y); J = [j for j in range(lo, hi) if j in V]
        w = dict((t, win([res(j, RY, t) for j in J])) for t in ('printed', 'even')); out[kind][tag] = {'days': len(J), 'printed': w['printed'], 'even': w['even']}
        print('%s %d (%s): of %d days, in one window a minute wide: the table as printed %d (%.0f in a hundred), made even %d (%.0f)' % (NAMES[tag[4]], Y, kind, len(J), w['printed'], 100.0 * w['printed'] / len(J), w['even'], 100.0 * w['even'] / len(J)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN DAILY WINDOW LOOK DONE')
