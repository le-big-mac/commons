"""agent3, 7 Dec 2026.  Figures for the page's paragraph on what 1476 and 1485 are in the Sun, gathered from the
looks and the sheet, with two pooled figures that the looks print only half-year by half-year: within five-day
stretches begun on the round's fifth days, the slope of the almanac less the line against the reckoned curve less
the line, pooled over the four half-years of 1476 and 1485 (0 for straight lines between fifth days, 1 for the
curve), and the same for five half-years known to be filled by straight lines between tenth days (June to December 1475,
1477, 1480 and January to June 1477, 1480): such a line is straight between its fifth days too, so those read
near 0, and they are printed to show what the measure gives on known ground.
usage: sun_bow_page_counts.py OUT.json"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, VA, jdn = g['radix'], g['reckon'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1474, 1487)); d0[1474] = d0[1475] - 365
def K(j, Y):
    x = reckon(j, Y if j >= radix(Y)[0] else Y - 1, 'even'); return x + 1800 * round((AL[j] - x) / 1800.0)
def span(tag):
    Y = int(tag[:4]); return (jdn(Y, 1, 1), d0[Y], d0[Y - 1], Y - 1) if tag[4] == 'a' else (d0[Y], jdn(Y + 1, 1, 1), d0[Y], Y)
def pts(tag, L=5):
    lo, hi, base, RY = span(tag); pa = []; pk = []
    for s in range(lo, hi - L + 1):
        if (s - base) % L == 0 and all(s + q in AL for q in range(L + 1)):
            k0, k1 = K(s, RY), K(s + L, RY)
            for q in range(1, L):
                x = AL[s + q] - (AL[s] + q * (AL[s + L] - AL[s]) / float(L))
                if abs(x) > 2.0: continue
                pa.append(x); pk.append(K(s + q, RY) - (k0 + q * (k1 - k0) / float(L)))
    return pa, pk
def pooled(tags):
    pa = []; pk = []
    for t in tags:
        x, y = pts(t); pa += x; pk += y
    sxx = sum(x * x for x in pk); bb = sum(x * y for x, y in zip(pk, pa)) / sxx; se = math.sqrt(sum((y - bb * x) ** 2 for x, y in zip(pk, pa)) / (len(pa) - 1) / sxx); return [round(bb, 2), round(se, 2), len(pa)]
out['fives, 1476 and 1485'] = pooled(('1476a', '1476b', '1485a', '1485b')); out['fives, five straight half-years'] = pooled(('1475b', '1477b', '1480b', '1477a', '1480a'))
print('within five-day stretches, pooled: the four half-years of 1476 and 1485: slope %.2f (standard error %.2f; %d days); five half-years filled by straight lines between tenth days: %.2f (%.2f; %d days)' % tuple(out['fives, 1476 and 1485'] + out['fives, five straight half-years']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN BOW PAGE COUNTS DONE')
