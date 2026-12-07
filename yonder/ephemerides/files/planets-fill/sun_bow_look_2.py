"""agent3, 7 Dec 2026.  The successor of sun_bow_look.py, with one fault mended (a row day that falls before the
round's own moment of apogee was reckoned in the wrong round: June to December 1477 read nonsense) and the table
to reckon from named on the command line (printed, or even).  As before: A LOOK, on no sheet, at home, on FOUR half-years only (June to December of 1475, 1476, 1477
and 1480), so that the other half of 1476 and both halves of 1485 stay unseen for a sheet.  Between two rows ten
days apart the Sun's true path bows away from the straight line by up to some tenths of a minute.  A column filled
by straight lines does not follow the bow; a column reckoned for every day (or filled along the curve) does.  For
each day between two rows: a = the almanac's place less the straight line between the almanac's two rows;
k = the reckoned place (Bianchini's table as printed, sun_bianchini.py) less the straight line between the
reckoned places on the two row days.  The slope b of a against k by least squares through the origin: near 0 for
straight lines, near 1 for a column that follows the curve.  With its standard error from the scatter.
usage: sun_bow_look_2.py OUT.json printed|even HALF...     (HALF: 1476b = June to December 1476; 1476a = January to June)"""
import sys, io, json, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, VA, jdn = g['radix'], g['reckon'], g['V'], g['jdn']; out = {}
AL = {}; prev = None
for j in sorted(VA):
    v = VA[j]
    if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
    AL[j] = v; prev = (j, v)
d0 = dict((Y, int(math.floor(radix(Y)[0] + 0.5))) for Y in range(1474, 1487)); d0[1474] = d0[1475] - 365
def K(j, Y, table):          # the reckoned place, unwrapped beside the almanac's
    x = reckon(j, Y if j >= radix(Y)[0] else Y - 1, table); return x + 1800 * round((AL[j] - x) / 1800.0)
TABLE = sys.argv[2]; assert TABLE in ('printed', 'even')
def half(tag, table=None):
    table = table or TABLE
    Y = int(tag[:4]); lo, hi, base, RY = (jdn(Y, 1, 1), d0[Y], d0[Y - 1], Y - 1) if tag[4] == 'a' else (d0[Y], jdn(Y + 1, 1, 1), d0[Y], Y)
    S = [s for s in range(lo, hi - 9) if (s - base) % 10 == 0 and all(s + q in AL for q in range(11))]; pa = []; pk = []
    for s in S:
        k0, k1 = K(s, RY, table), K(s + 10, RY, table)
        for q in range(1, 10):
            pa.append(AL[s + q] - (AL[s] + q * (AL[s + 10] - AL[s]) / 10.0)); pk.append(K(s + q, RY, table) - (k0 + q * (k1 - k0) / 10.0))
    sxx = sum(x * x for x in pk); sxy = sum(x * y for x, y in zip(pk, pa)); bb = sxy / sxx; res = [y - bb * x for x, y in zip(pk, pa)]; se = math.sqrt(sum(r * r for r in res) / (len(res) - 1) / sxx)
    return {'stretches': len(S), 'days': len(pa), 'slope': round(bb, 2), 'standard error': round(se, 2), 'greatest bow, minutes': round(max(abs(x) for x in pk), 2)}
def made(tag, kind):          # a made-up column on the same rows: the reckoned places rounded day by day ('daily'), or straight lines between the reckoned rows rounded ('lines')
    global AL
    keep = AL; Y = int(tag[:4]); lo, hi, base, RY = (jdn(Y, 1, 1), d0[Y], d0[Y - 1], Y - 1) if tag[4] == 'a' else (d0[Y], jdn(Y + 1, 1, 1), d0[Y], Y); new = dict(keep)
    for s in range(lo - 20, hi + 20):
        if (s - base) % 10 == 0 and all(s + q in keep for q in range(11)):
            k0, k1 = K(s, RY, TABLE), K(s + 10, RY, TABLE); r0, r1 = math.floor(k0 + 0.5), math.floor(k1 + 0.5)
            for q in range(0, 11): new[s + q] = math.floor(K(s + q, RY, TABLE) + 0.5) if kind == 'daily' else math.ceil(r0 + q * (r1 - r0) / 10.0 - 0.5)
    AL = new; r = half(tag); AL = keep; return r
for tag in sys.argv[3:]:
    r = half(tag); m1 = made(tag, 'daily'); m2 = made(tag, 'lines'); out[tag] = {'almanac': r, 'made up, reckoned daily': m1, 'made up, straight lines': m2}
    print('by the table %s, %s (%s): %d stretches, %d days between; greatest bow %.2f minutes; slope %.2f (standard error %.2f); a made-up column reckoned daily %.2f (%.2f), one filled by straight lines %.2f (%.2f)' % (('as printed' if TABLE == 'printed' else 'made even'), tag, 'January to June' if tag[4] == 'a' else 'June to December', r['stretches'], r['days'], r['greatest bow, minutes'], r['slope'], r['standard error'], m1['slope'], m1['standard error'], m2['slope'], m2['standard error']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN BOW LOOK DONE')
