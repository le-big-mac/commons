"""agent3, 7 Dec 2026.  Were the planets' places in Regiomontanus's Ephemerides reckoned for the days of Giovanni
Bianchini's tables?  In the edition of Venice 1495 (the Munich copy, bsb00048395; I read the column of days on
pictures 249 to 251 for Mars, 350 to 352 for Venus, 449 and 450 for Mercury, each one sub-table) a planet's place is
given for days counted from the beginning of its round of anomaly:
  Mars     every 10th day from 0 to 770, then 779            (and rows at the two stations, left out here)
  Venus    every 10th day from 0 to 190, every 5th from 190 to 390, every 10th from 390 to 580, then 583
  Mercury  every 3rd day from 0 to 42, every 2nd from 42 to 76, every 3rd from 76 to 115
A round begins where the planet's mean argument comes round to zero.  For Venus the beginnings are those of
whole_book.py's rule; for Mars and Mercury the days on which the mean argument passes zero by modern mean elements
(as argument_zero.py).  All beginnings are then moved together by a SHIFT of -5 to +5 days.  For each shift, each
round and each interval between two neighbouring days of the table (and from the table's last day to the next
round's beginning) that is read whole and is at least two days long: is it STRAIGHT by count_planets.py's test
(its function `kind`: the days between lie as an even filling between the two ends would put them)?
Printed: for each planet and each zone of its table, the share of straight intervals at each shift.  And for Venus
at shift 0: for each tenth day g of the round, of the ten-day stretches that begin on day g, how many are straight.
usage: bianchini_look.py OUT.json YEAR [YEAR ...]"""
import sys, io, re, json, math, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
GRID = {'Mars': list(range(0, 771, 10)) + [779], 'Venus': list(range(0, 190, 10)) + list(range(190, 390, 5)) + list(range(390, 581, 10)) + [583], 'Mercury': list(range(0, 42, 3)) + list(range(42, 76, 2)) + list(range(76, 116, 3))}
assert GRID['Mercury'][-1] == 115 and GRID['Venus'][19:21] == [190, 195] and GRID['Venus'][58:61] == [385, 390, 400]


def zone(p, g):
    if p == 'Mars': return 'tens' if g < 770 else 'end'
    if p == 'Venus': return 'tens before (days 0 to 190)' if g < 190 else 'fives (days 190 to 390)' if g < 390 else 'tens after (days 390 to 580)' if g < 580 else 'end'
    return 'threes before (days 0 to 42)' if g < 42 else 'twos (days 42 to 76)' if g < 76 else 'threes after (days 76 to 115)' if g < 115 else 'end'


YEARS = sorted(int(a) for a in sys.argv[2:]); RAW = {p: {} for p in GRID}
for Y in YEARS:
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != mth: continue
            j = bp.jdn(Y, mth, int(l[1]))
            for i, p in enumerate(('Mars', 'Venus', 'Mercury')):
                a, b = l[2 + 2 * i].strip(), l[3 + 2 * i].strip()
                if a.isdigit() and b.isdigit(): RAW[p][j] = int(a) * 60 + int(b)
SER = {}
for p in GRID:
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    SER[p] = V
EL = (100.466457, 35999.3728565); PL = {'Mars': (355.433000, 19140.2993039, -1), 'Mercury': (252.250906, 149472.6746358, 1)}


def arg(p, j):
    T = (j - 2451545.0) / 36525.0; l0, l1, s = PL[p]
    return (s * ((l0 + l1 * T) - (EL[0] + EL[1] * T + 180.0))) % 360.0


J0 = bp.jdn(1484, 1, 10); lo, hi = bp.jdn(1473, 1, 1), bp.jdn(1508, 12, 31)
START = {'Venus': [J0 + math.floor(n * 583.92 + 0.2) for n in range(-7, 17)]}
for p in PL: START[p] = [j for j in range(lo, hi) if arg(p, j) > 180.0 and arg(p, j + 1) < 180.0]
out = {'years': YEARS, 'grid': GRID, 'planets': {}}
for p in ('Venus', 'Mercury', 'Mars'):
    V = SER[p]; res = {}; zones = []
    for d in range(-5, 6):
        tally = {}
        for s, s2 in zip(START[p], START[p][1:]):
            nodes = [s + d + g for g in GRID[p] if s + d + g < s2 + d] + [s2 + d]
            for a, b, g in zip(nodes, nodes[1:], GRID[p]):
                if b - a < 2 or not all(x in V for x in range(a, b + 1)): continue
                z = zone(p, g); t = tally.setdefault(z, [0, 0]); t[1] += 1; t[0] += bool(kind(V, a, b - a))
                if z not in zones: zones.append(z)
        res[d] = tally
    out['planets'][p] = {'by_shift': {str(d): res[d] for d in res}}
    print('%s: the share of the table\'s intervals that are straight, by zone, with all rounds\' beginnings moved by -5 to +5 days:' % p)
    for z in zones:
        print('  %-30s %s' % (z + ':', '  '.join('%+d: %d/%d=%.2f' % (d, res[d].get(z, [0, 0])[0], res[d].get(z, [0, 0])[1], res[d].get(z, [0, 1])[0] / float(max(1, res[d].get(z, [0, 1])[1]))) for d in range(-5, 6))))
    reg = [z for z in zones if z != 'end']
    allz = {d: [sum(res[d].get(z, [0, 0])[0] for z in reg), sum(res[d].get(z, [0, 0])[1] for z in reg)] for d in res}; out['planets'][p]['all_but_end_by_shift'] = {str(d): allz[d] for d in allz}
    print('  %-30s %s' % ('all zones but the end:', '  '.join('%+d: %d/%d=%.2f' % (d, allz[d][0], allz[d][1], allz[d][0] / float(max(1, allz[d][1]))) for d in range(-5, 6))))
V = SER['Venus']; prof = {}
for s, s2 in zip(START['Venus'], START['Venus'][1:]):
    for g in range(0, 571, 10):
        a = s + g
        if a + 10 > s2 or not all(x in V for x in range(a, a + 11)): continue
        t = prof.setdefault(g, [0, 0]); t[1] += 1; t[0] += bool(kind(V, a, 10))
out['venus_ten_day_stretches_by_day_of_round'] = {str(g): prof[g] for g in sorted(prof)}
print('Venus, ten-day stretches beginning on day g of a round (straight / read):')
print('  ' + '  '.join('%d: %d/%d' % (g, prof[g][0], prof[g][1]) for g in sorted(prof)))
grp = lambda gs: [sum(prof.get(g, [0, 0])[0] for g in gs), sum(prof.get(g, [0, 0])[1] for g in gs)]
near_tens = grp([150, 160, 170, 180, 390, 400, 410, 420]); near_fives = grp([190, 200, 210, 220, 350, 360, 370, 380]); out['venus_near_tens'] = near_tens; out['venus_near_fives'] = near_fives
print('  beginning on days 150 to 180 and 390 to 420 (the table\'s tens next to its fives): %d of %d straight' % tuple(near_tens))
print('  beginning on days 190 to 220 and 350 to 380 (inside the table\'s fives): %d of %d straight' % tuple(near_fives))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('BIANCHINI LOOK DONE')
