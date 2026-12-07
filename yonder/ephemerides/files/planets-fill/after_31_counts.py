"""agent3, 7 Dec 2026.  My own count of figures that the page's referee gave at its thirty-first look
(reader-32/report-reader-31.md), made before its words went into the page:
 (a) findings 7: five-day stretches on the rows of Venus's table in three parts of the fives (days 190 to 235, 240 to
     335, 340 to 385 of a round), evenly filled or not (count_planets.py's test), and the same begun two and three
     days off the rows; all thirty-two years; rounds by whole_book.py's rule;
 (b) finding 4: how long after the MOMENT at which the mean argument is zero (modern mean elements, as
     outer_look_2.py has them) each round of Saturn and Jupiter begins in the almanac, the round's first day being the
     noon of the day whose place has the most straight stretches (outer-2-all-six.json);
 (c) finding 3: ten-day stretches of Venus that begin on days 190 to 380 of a round: read, and evenly filled, and where.
usage: after_31_counts.py OUT.json"""
import sys, io, re, json, math, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))
RAW = {}
for Y in range(1475, 1507):
    for mth in range(1, 13):
        t = io.open(D + 'read-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
        for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \|', t):
            if int(l[0]) == mth and l[4].strip().isdigit() and l[5].strip().isdigit(): RAW[bp.jdn(Y, mth, int(l[1]))] = int(l[4]) * 60 + int(l[5])
V = {}; prev = None; pj = None
for j in sorted(RAW):
    v = RAW[j]
    if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
    V[j] = v; prev = v; pj = j
J0 = bp.jdn(1484, 1, 10); START = [J0 + math.floor(n * 583.92 + 0.2) for n in range(-7, 17)]; out = {'fives': {}}
for name, lo, hi in (('days 190 to 235', 190, 235), ('days 240 to 335', 240, 335), ('days 340 to 385', 340, 385)):
    res = {}
    for off in (0, 2, 3):
        a_, n_ = 0, 0
        for s, s2 in zip(START, START[1:]):
            for g in range(lo, hi + 1, 5):
                a = s + g + off
                if a + 5 > s2 or not all(x in V for x in range(a, a + 6)): continue
                n_ += 1; a_ += bool(kind(V, a, 5))
        res[off] = [a_, n_]
    out['fives'][name] = res; print('five-day stretches, %s: on the table\'s rows %d of %d evenly filled; begun two days off %d of %d; three days off %d of %d' % (name, res[0][0], res[0][1], res[2][0], res[2][1], res[3][0], res[3][1]))
mid = [0, 0]; where = []
for s, s2 in zip(START, START[1:]):
    for g in range(190, 381, 10):
        a = s + g
        if a + 10 > s2 or not all(x in V for x in range(a, a + 11)): continue
        mid[1] += 1
        if kind(V, a, 10): mid[0] += 1; where.append(g)
out['venus_190_to_380'] = {'straight': mid[0], 'read': mid[1], 'begin_on_days': sorted(where)}; print('Venus, ten-day stretches beginning on days 190 to 380 of a round: %d of %d evenly filled; they begin on days %s' % (mid[0], mid[1], sorted(where)))
EL = (100.466457, 35999.3728565); PL = {'Saturn': (50.077444, 1222.1138488), 'Jupiter': (34.351519, 3034.9056606)}; O6 = json.load(open(D + 'outer-2-all-six.json')); out['after_the_moment'] = {}
for p in ('Saturn', 'Jupiter'):
    arg = lambda j: ((EL[0] + EL[1] * ((j - 2451545.0) / 36525.0) + 180.0) - (PL[p][0] + PL[p][1] * ((j - 2451545.0) / 36525.0))) % 360.0
    rate = (EL[1] - PL[p][1]) / 36525.0; offs = []
    for r in O6['planets'][p]['rounds']:
        j = r['begins_jdn']; assert arg(j) > 180.0 and arg(j + 1) < 180.0; moment = j + (360.0 - arg(j)) / rate; shift = (r['place_with_the_most'] - r['begins_place']) % 10; shift = shift - 10 if shift > 5 else shift; offs.append(round(j + shift - moment, 2))
    out['after_the_moment'][p] = offs; print('%s: the six rounds begin %s days after the moment (the Sun gains %.3f of a degree a day on it: %.2f to %.2f degrees)' % (p, ', '.join('%+.2f' % o for o in offs), rate, min(offs) * rate, max(offs) * rate))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 31 COUNTS DONE')
