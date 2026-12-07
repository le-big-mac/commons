"""agent3, 7 Dec 2026.  For the sheet expectations-sun-bow.md (sealed before this program is run on the almanac's
five half-years named below).  Between two rows ten days apart the Sun's true path bows away from the straight
line.  For each day between two rows: a = the almanac's place less the straight line between the almanac's two
rows; k = the reckoned place (Bianchini's table made even, sun_bianchini.py's reckoning) less the straight line
between the reckoned places on the two row days.  The slope of a against k (least squares through the origin) is
near 0 for a column filled by straight lines and near 1 for one that follows the curve; and of the days between more lie on the bow's side of the line than on the
other for a column that follows it (counted: days above the line, days below it; the mean is printed too).  The rows: the tenth days of the count from the noon
nearest the apogee of the June before (to June) or of that June (from June).  The same on two made-up columns for
the same rows: the reckoned places rounded day by day, and straight lines between the reckoned rows rounded.
A far day, on which the almanac stands more than two minutes off the line between its two rows, is left out of
the slope and of the counts, and the number of such days is printed.
usage: sun_bow.py OUT.json [made-up]     (made-up: only the two made-up columns, to try the count before the sheet)"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, VA, jdn = g['radix'], g['reckon'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1474, 1487)); d0[1474] = d0[1475] - 365
def K(j, Y, col):          # the reckoned place by the table made even, unwrapped beside the column's
    x = reckon(j, Y if j >= radix(Y)[0] else Y - 1, 'even'); return x + 1800 * round((col[j] - x) / 1800.0)
def span(tag):
    Y = int(tag[:4]); return (jdn(Y, 1, 1), d0[Y], d0[Y - 1], Y - 1) if tag[4] == 'a' else (d0[Y], jdn(Y + 1, 1, 1), d0[Y], Y)
def half(tag, col):
    lo, hi, base, RY = span(tag); S = [s for s in range(lo, hi - 9) if (s - base) % 10 == 0 and all(s + q in col for q in range(11))]; pa = []; pk = []; far = []
    for s in S:
        k0, k1 = K(s, RY, col), K(s + 10, RY, col)
        for q in range(1, 10):
            x = col[s + q] - (col[s] + q * (col[s + 10] - col[s]) / 10.0)
            if abs(x) > 2.0: far.append(s + q); continue          # a far day (a slip of the print or of a reading): left out, and counted
            pa.append(x); pk.append(K(s + q, RY, col) - (k0 + q * (k1 - k0) / 10.0))
    sxx = sum(x * x for x in pk); sxy = sum(x * y for x, y in zip(pk, pa)); bb = sxy / sxx; res = [y - bb * x for x, y in zip(pk, pa)]; se = math.sqrt(sum(r * r for r in res) / (len(res) - 1) / sxx)
    return {'stretches': len(S), 'days': len(pa), 'slope': round(bb, 2), 'standard error': round(se, 2), 'mean of the almanac less the line': round(sum(pa) / len(pa), 3), 'mean of the curve less the line': round(sum(pk) / len(pk), 3), 'days above the line': sum(x > 1e-9 for x in pa), 'days below the line': sum(x < -1e-9 for x in pa), 'far days left out': len(far)}
def made(tag, kind):
    lo, hi, base, RY = span(tag); new = dict(AL)
    for s in range(lo - 20, hi + 20):
        if (s - base) % 10 == 0 and all(s + q in AL for q in range(11)):
            k0, k1 = K(s, RY, AL), K(s + 10, RY, AL); r0, r1 = math.floor(k0 + 0.5), math.floor(k1 + 0.5)
            for q in range(0, 11): new[s + q] = math.floor(K(s + q, RY, AL) + 0.5) if kind == 'daily' else math.ceil(r0 + q * (r1 - r0) / 10.0 - 0.5)
    return half(tag, new)
NAMES = {'1476a': 'January to June 1476', '1485a': 'January to June 1485', '1485b': 'June to December 1485', '1477a': 'January to June 1477', '1480a': 'January to June 1480'}
for tag in ('1476a', '1485a', '1485b', '1477a', '1480a'):
    m1 = made(tag, 'daily'); m2 = made(tag, 'lines'); out[tag] = {'made up, reckoned daily': m1, 'made up, straight lines': m2}
    line = '%s: made-up columns on its rows: reckoned daily, slope %.2f (standard error %.2f), %d days above the line and %d below; straight lines, slope %.2f (%.2f), %d above and %d below; the curve\'s own mean %+.2f' % (NAMES[tag], m1['slope'], m1['standard error'], m1['days above the line'], m1['days below the line'], m2['slope'], m2['standard error'], m2['days above the line'], m2['days below the line'], m1['mean of the curve less the line'])
    if sys.argv[2:] != ['made-up']:
        r = half(tag, AL); out[tag]['almanac'] = r; line = '%s: %d stretches, %d days between: THE ALMANAC: slope %.2f (standard error %.2f); %d days above the line, %d below (the mean of the almanac less the line %+.3f, of the curve less the line %+.3f); far days left out: %d\n   ' % (NAMES[tag], r['stretches'], r['days'], r['slope'], r['standard error'], r['days above the line'], r['days below the line'], r['mean of the almanac less the line'], r['mean of the curve less the line'], r['far days left out']) + line
    print(line)
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN BOW MADE-UP DONE' if sys.argv[2:] == ['made-up'] else 'SUN BOW DONE')
