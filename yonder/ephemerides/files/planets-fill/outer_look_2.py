"""agent3, 7 Dec 2026.  outer_look.py MENDED IN ONE LINE (made from it by program): that program took the Earth's mean
place for the mean Sun's, half a circle off, so that its rounds began at mean opposition and not where the mean
argument is zero, as its own words and the sheet's say; found when three of the six years were in (their straight
stretches change place in the middle of each of its rounds).  Nothing else is changed.
Saturn and Jupiter in Regiomontanus's Ephemerides against the days of Bianchini's tables.
In the edition of Venice 1495 (Munich copy, pictures 150 and 200) Saturn's place is given for every 10th day of its
round of anomaly from 0 to 370 and for day 378, Jupiter's for every 10th day from 0 to 390 and for day 398 (rows
added at the stations are left out here).  A round begins where the planet's mean argument (the mean Sun's place
less the planet's mean place) comes round to zero: here the days on which it passes zero by modern mean elements,
all moved together by a SHIFT of -5 to +5 days.  The readings are the readers' reports in outer-YEAR/.
Printed for each planet: (1) for each shift, of the table's ten-day intervals read whole, how many are STRAIGHT by
count_planets.py's test (function `kind`), and how many are flat (daily steps at most a minute apart);
(2) with no shift, for each round that has at least six ten-day stretches read at every one of the ten places: the
straight ten-day stretches by place (the Julian day number of the first day, modulo ten), the place with the most
(a tie is no place), and the place of the round's own beginning.
usage: outer_look_2.py OUT.json YEAR [YEAR ...]"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
GRID = {'Saturn': list(range(0, 371, 10)) + [378], 'Jupiter': list(range(0, 391, 10)) + [398]}
EL = (100.466457, 35999.3728565); PL = {'Saturn': (50.077444, 1222.1138488), 'Jupiter': (34.351519, 3034.9056606)}
YEARS = sorted(int(a) for a in sys.argv[2:]); RAW = {p: {} for p in GRID}; lines = 0
for Y in YEARS:
    for mth in range(1, 13):
        t = io.open(D + 'outer-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
            if int(l[0]) != mth: continue
            j = bp.jdn(Y, mth, int(l[1])); lines += 1
            for i, p in enumerate(('Saturn', 'Jupiter')):
                a, b = l[2 + 2 * i].strip(), l[3 + 2 * i].strip()
                if a.isdigit() and b.isdigit(): RAW[p][j] = int(a) * 60 + int(b)
days = sum(366 if y % 4 == 0 else 365 for y in YEARS)
print('%d lines read from the reports of %d years; cells left open or not a number: %s' % (lines, len(YEARS), ', '.join('%s %d' % (p, days - len(RAW[p])) for p in GRID)))
out = {'years': YEARS, 'lines': lines, 'open': {p: days - len(RAW[p]) for p in GRID}, 'planets': {}}


def arg(p, j):
    T = (j - 2451545.0) / 36525.0; l0, l1 = PL[p]
    return ((EL[0] + EL[1] * T + 180.0) - (l0 + l1 * T)) % 360.0          # the mean SUN is half a circle from the Earth's mean place: outer_look.py left the 180 degrees out, and so began its rounds at mean opposition


def flat(V, a, L):
    st = [V[a + k + 1] - V[a + k] for k in range(L)]; return max(st) - min(st) <= 1


lo, hi = bp.jdn(1390, 1, 1), bp.jdn(1508, 12, 31)          # from 1390, so that the made-up years 1400 and 1401 (outer-1400, outer-1401: a test of this program) have rounds too
for p in ('Jupiter', 'Saturn'):
    V = {}; prev = None; pj = None
    for j in sorted(RAW[p]):
        v = RAW[p][j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    START = [j for j in range(lo, hi) if arg(p, j) > 180.0 and arg(p, j + 1) < 180.0]; res = {}
    for d in range(-5, 6):
        st = [0, 0, 0]
        for s, s2 in zip(START, START[1:]):
            nodes = [s + d + g for g in GRID[p] if s + d + g < s2 + d]
            for a, b in zip(nodes, nodes[1:]):
                if b - a != 10 or not all(x in V for x in range(a, b + 1)): continue
                st[2] += 1; st[0] += bool(kind(V, a, 10)); st[1] += flat(V, a, 10)
        res[d] = st
    print('%s: one round is %.2f days. The table\'s ten-day intervals, with all rounds\' beginnings moved by -5 to +5 days:' % (p, 36525 * 360.0 / (EL[1] - PL[p][1])))
    print('  straight: %s' % '  '.join('%+d: %d/%d=%.2f' % (d, res[d][0], res[d][2], res[d][0] / float(max(1, res[d][2]))) for d in range(-5, 6)))
    print('  flat:     %s' % '  '.join('%+d: %d/%d=%.2f' % (d, res[d][1], res[d][2], res[d][1] / float(max(1, res[d][2]))) for d in range(-5, 6)))
    rounds = []
    for s, s2 in zip(START, START[1:]):
        byp = [0] * 10; n = [0] * 10
        for a in range(s, s2 - 9):
            if all(x in V for x in range(a, a + 11)): n[a % 10] += 1; byp[a % 10] += bool(kind(V, a, 10))
        if min(n) < 6: continue
        top = max(byp); best = byp.index(top) if byp.count(top) == 1 else None; rounds.append({'begins_jdn': s, 'begins_place': s % 10, 'stretches_at_each_place_at_least': min(n), 'straight_by_place': byp, 'place_with_the_most': best})
        print('  round from JDN %d (place %d): straight ten-day stretches by place 0 to 9: %s; the most at %s' % (s, s % 10, ' '.join(map(str, byp)), 'no one place' if best is None else 'place %d' % best))
    pairs = [(a['place_with_the_most'], b['place_with_the_most']) for a, b in zip(rounds, rounds[1:]) if b['begins_jdn'] - a['begins_jdn'] < 420]
    back = [None if (x is None or y is None) else (x - y) % 10 for x, y in pairs]
    print('  from one round to the next the place with the most moves back by: %s' % ', '.join('no place' if b is None else str(b) for b in back))
    out['planets'][p] = {'by_shift': {str(d): res[d] for d in res}, 'rounds': rounds, 'moves_back': back}
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('OUTER LOOK 2 DONE')
