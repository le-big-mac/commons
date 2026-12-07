"""agent3, 7 Dec 2026.  For the sheet expectations-sun-constant.md (sealed before this program is run on the
almanac).  If the Sun's rows were taken from Bianchini's table of true motion with a constant added for the round
(the apogee's place and the hours, which a reckoner sets once a round and may set a little otherwise than I do),
then on the tenth days of a round the almanac's minute less the table's place lies within one window a minute
wide; and the table as printed should fit so on more days than the table made even, since its own uneven steps
would be in the almanac.  For each round (sun_bianchini.py's reckoning; the tenth days counted from the noon
nearest the apogee; from 1486 on the days whose Julian day number ends in 4): the differences r = the almanac's
minute less the reckoned place before rounding; the greatest number of days whose r lie in one window of a minute
(the best constant for the round), with the table as printed and with the table made even.
usage: sun_constant.py OUT.json [made-up]     (made-up: on a column made from the printed table itself with a
constant of my choosing for each round, and on one made from the even table, to try the count before the sheet)"""
import sys, io, json, math, random
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, V = g['radix'], g['reckon'], g['V']; out = {}
def best_window(r):
    r = sorted(r); return max(sum(1 for y in r if x <= y < x + 1.0) for x in r)
def rows(Y):
    t0 = radix(Y)[0]; t1 = radix(Y + 1)[0]; d0 = int(math.floor(t0 + 0.5))
    return [j for j in range(d0, int(math.ceil(t1))) if j >= t0 and ((j - d0) % 10 == 0 if Y < 1486 else j % 10 == 4)]
def run(col, years):
    res = {}; tp = te = n = 0
    for Y in years:
        J = [j for j in rows(Y) if j in col]; rp = [((col[j] - reckon(j, Y, 'printed') + 900) % 1800) - 900 for j in J]; re_ = [((col[j] - reckon(j, Y, 'even') + 900) % 1800) - 900 for j in J]
        res[str(Y)] = {'days': len(J), 'printed': best_window(rp), 'even': best_window(re_)}; tp += res[str(Y)]['printed']; te += res[str(Y)]['even']; n += len(J)
    res['together'] = {'days': n, 'printed': tp, 'even': te}; return res
if sys.argv[2:] == ['made-up']:
    random.seed(7); M = {}
    for name in ('printed', 'even'):
        col = {}
        for Y in range(1475, 1485):
            c = random.uniform(-0.9, 0.9)
            for j in rows(Y): col[j] = int(math.floor(reckon(j, Y, name) + c + 0.5)) % 1800
        M[name] = run(col, range(1475, 1485))['together']
        print('a column made from the table %s, a constant of my choosing a round, the rows only: of %d tenth days, the table as printed fits %d in one window a round, the table made even %d' % ('as printed' if name == 'printed' else 'made even', M[name]['days'], M[name]['printed'], M[name]['even']))
    json.dump(M, open(sys.argv[1], 'w'), indent=1); print('SUN CONSTANT MADE-UP DONE'); raise SystemExit
E = run(V, range(1475, 1485)); Lt = run(V, range(1486, 1496)); out = {'1475 to 1484': E, '1486 to 1495': Lt}
for nm, R in (('the ten rounds from June 1475 (tenth days of the table\'s count)', E), ('the ten rounds from June 1486 (days ending in 4)', Lt)):
    t = R['together']; print('%s: %d days; with one constant a round the table as printed fits %d (%.1f in a hundred), the table made even %d (%.1f); the difference %+.1f' % (nm, t['days'], t['printed'], 100.0 * t['printed'] / t['days'], t['even'], 100.0 * t['even'] / t['days'], 100.0 * (t['printed'] - t['even']) / t['days']))
    print('   round by round (printed / even of days): ' + '; '.join('%s: %d / %d of %d' % (y, R[y]['printed'], R[y]['even'], R[y]['days']) for y in sorted(R) if y != 'together'))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN CONSTANT DONE')
