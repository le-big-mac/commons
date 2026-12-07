"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after the sheet expectations-sun-bianchini.md came 1 of 8: how does
the almanac's Sun differ from the reckoning from Bianchini's table?  With sun_bianchini.py's own text for the
tables and the reckoning: for each round from June 1475 to June 1505, the almanac's minute less the reckoned place
before rounding (in minutes): its middle value, and the share of days on which the almanac is the reckoning with
the seconds cut off, rounded to the nearest, or rounded up; and for the four rounds 1477 to 1480 together the
middle value month by month.     usage: sun_bianchini_look.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
src2 = src[a:b].replace("print(", "(lambda *x: None)("); exec(src2, g)
radix, reckon, V = g['radix'], g['reckon'], g['V']; out = {}
def med(x): x = sorted(x); return x[len(x) // 2]
def jd_month(j):          # the month of a Julian day number (Julian calendar)
    f = j + 1401; e = 4 * f + 3; gq = (e % 1461) // 4; h = 5 * gq + 2; return (h // 153 + 2) % 12 + 1
line = []; bym = dict((m, []) for m in range(1, 13))
for Y in range(1475, 1506):
    t0 = radix(Y)[0]; t1 = radix(Y + 1)[0]; R = []
    for j in range(int(math.ceil(t0)), int(math.ceil(t1))):
        if j not in V: continue
        x = reckon(j, Y, 'printed'); dlt = ((V[j] - x + 900) % 1800) - 900; R.append((j, dlt, x))
        if 1477 <= Y <= 1480: bym[jd_month(j)].append(dlt)
    n = float(len(R)); fl = sum(1 for j, d, x in R if (V[j] - math.floor(x)) % 1800 == 0); nr = sum(1 for j, d, x in R if (V[j] - math.floor(x + 0.5)) % 1800 == 0); ce = sum(1 for j, d, x in R if (V[j] - math.ceil(x)) % 1800 == 0)
    out[str(Y)] = {'days': len(R), 'middle difference, minutes': round(med([d for j, d, x in R]), 2), 'cut off': fl, 'nearest': nr, 'rounded up': ce}
    line.append('%d: %+.2f; %d/%d/%d' % (Y, med([d for j, d, x in R]), round(100 * fl / n), round(100 * nr / n), round(100 * ce / n)))
print('each round from June of the year: the middle value of the almanac less the reckoning (minutes); days in a hundred on which the almanac is the reckoning cut off / to the nearest / rounded up')
print('   ' + '; '.join(line))
print('the four rounds 1477 to 1480, month by month, the middle value of the almanac less the reckoning (minutes): ' + '; '.join('%d: %+.2f' % (m, med(bym[m])) for m in range(1, 13)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN BIANCHINI LOOK DONE')
