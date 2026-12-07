"""agent3, 7 Dec 2026.  A LOOK, on no sheet, after the sheet expectations-sun-bianchini.md (1 of 8, on the FIFTH
days) and after sun_tens_count.py (the rows are ten days apart): the sheet's first count made on the TENTH days of
the count from the noon nearest the apogee, where the rows stand.  With sun_bianchini.py's own text for the tables
and the reckoning: for each round from June 1475 to June 1485, the tenth days on which the almanac's Sun is the
reckoning from Bianchini's table to the minute, and within one minute; and the middle value of the almanac less
the reckoning on those days.     usage: sun_tens_numbers_look.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, V = g['radix'], g['reckon'], g['V']; out = {}; tot = [0, 0, 0]
for Y in range(1475, 1485):
    t0 = radix(Y)[0]; t1 = radix(Y + 1)[0]; d0 = int(math.floor(t0 + 0.5)); n = ex = w1 = 0; R = []
    for j in range(d0, int(math.ceil(t1))):
        if (j - d0) % 10 or j not in V or j < t0: continue
        x = reckon(j, Y, 'printed'); dlt = ((V[j] - x + 900) % 1800) - 900; p = (int(math.floor(x + 0.5)) - V[j] + 900) % 1800 - 900; n += 1; ex += p == 0; w1 += abs(p) <= 1; R.append(dlt)
    R.sort(); out[str(Y)] = {'tenth days': n, 'to the minute': ex, 'within one minute': w1, 'middle difference, minutes': round(R[len(R) // 2], 2)}; tot[0] += n; tot[1] += ex; tot[2] += w1
    print('round %d: %d tenth days; to the minute %d; within one minute %d; the almanac less the reckoning, middle value %+.2f' % (Y, n, ex, w1, R[len(R) // 2]))
print('the ten rounds together: %d tenth days; to the minute %d (%.0f in a hundred); within one minute %d (%.0f)' % (tot[0], tot[1], 100.0 * tot[1] / tot[0], tot[2], 100.0 * tot[2] / tot[0])); out['together'] = tot
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN TENS NUMBERS LOOK DONE')
