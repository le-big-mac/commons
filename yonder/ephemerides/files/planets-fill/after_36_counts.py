"""agent3, 7 Dec 2026.  My own count of figures that the page's referee gave at its thirty-sixth look
(reader-32/report-reader-36.md):
 (a) finding 4: in the two rounds that change their day at a new year (Saturn's of July 1505, Jupiter's of
     February 1488), the day on which the last evenly filled ten-day stretch at the one place begins and the day on
     which the first at the other begins after it;
 (b) finding 6: how many pieces of Saturn, Jupiter and Mars (outer-year-look.json) show their place by a lead of two
     straight stretches or fewer, and the leads of three pieces it names; and the lead by which Saturn's whole round
     of July 1505 shows its place (outer-2-all-32.json);
 (c) finding 1: the stretches by place in the pieces of 1476 and 1477 that it names;
 (d) finding 5: how far the far point's yearly motion moves Venus's mix of sub-tables in 1490, and which printed
     rows of the tables of radices, among the years the reckoning uses, were set right and by how much.
usage: after_36_counts.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; out = {}
src = io.open(D + 'count_planets.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(V, a0, L\):.*?(?=^def stands)', src); assert m; exec(m.group(0))


def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; mm = (5 * e + 2) // 153
    return '%d.%d.%d' % (e - (153 * mm + 2) // 5 + 1, mm + 3 - 12 * (mm // 10), d - 4800 + mm // 10)


def column(p, years):
    RAW = {}
    for Y in years:
        for mth in range(1, 13):
            t = io.open(D + 'outer-%d/report-%02d.md' % (Y, mth), encoding='utf-8').read()
            for l in re.findall(r'(?m)^`?day \| (\d\d) \| (\d+) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n]*?) \| ([^|\n`]*)`?\s*$', t):
                if int(l[0]) != mth: continue
                a, b = (l[2], l[3]) if p == 'Saturn' else (l[4], l[5])
                if a.strip().isdigit() and b.strip().isdigit(): RAW[bp.jdn(Y, mth, int(l[1]))] = int(a) * 60 + int(b)
    V = {}; prev = None; pj = None
    for j in sorted(RAW):
        v = RAW[j]
        if prev is not None and j - pj <= 3: v += 1800 * round((prev - v) / 1800.0)
        V[j] = v; prev = v; pj = j
    return V


RY = json.load(open(D + 'radix-years.json')); out['change'] = {}
for p, years, rdate, first_place_is_table in (('Saturn', (1505, 1506), '15.7.1505', True), ('Jupiter', (1488, 1489), '15.2.1488', False)):
    r = [x for x in RY[p.lower()]['years'][str(years[0])]['rounds'] if x['date'] == rdate][0]; tab = r['place']; before = tab if first_place_is_table else (tab - 1) % 10; after = (tab - 1) % 10 if first_place_is_table else tab
    V = column(p, years); lo = r['first_noon_jdn'] - 1; hi = bp.jdn(years[1], 12, 31) - 10; nxt = [x['first_noon_jdn'] for x in RY[p.lower()]['years'][str(years[1])]['rounds'] if x['first_noon_jdn'] > r['first_noon_jdn'] + 100]; hi = min([hi] + [n - 11 for n in nxt])
    sb = [a for a in range(lo, hi) if a % 10 == before and all(x in V for x in range(a, a + 11)) and kind(V, a, 10)]; last = max(a for a in sb if a < bp.jdn(years[1], 1, 15)); sa = [a for a in range(last, hi) if a % 10 == after and all(x in V for x in range(a, a + 11)) and kind(V, a, 10)]; first = min(sa)
    out['change'][p] = {'round': rdate, 'last_at_the_first_place_begins': date(last), 'first_at_the_other_begins': date(first), 'first_place_is_the_tables': first_place_is_table}
    print('%s, the round of %s: the last evenly filled stretch at the %s begins on %s; the first after it at the %s on %s' % (p, rdate, "tables' place" if first_place_is_table else 'day before', date(last), 'day before' if first_place_is_table else "tables' place", date(first)))
YL = json.load(open(D + 'outer-year-look.json')); lead = lambda r: sorted(r['straight_by_place'])[-1] - sorted(r['straight_by_place'])[-2]; allp = [(p, r) for p in ('Saturn', 'Jupiter', 'Mars') for r in YL[p]]; thin = [(p, r) for p, r in allp if r['shown'] is not None and lead(r) <= 2]
named = {}
for p, y, rd in (('Saturn', 1482, '6.10.1482'), ('Saturn', 1495, '24.2.1494'), ('Mars', 1477, '12.2.1475')):
    r = [x for q, x in allp if q == p and x['year'] == y and x['round'] == rd][0]; s = sorted(r['straight_by_place']); named['%s %d' % (p, y)] = [s[-1], s[-2]]
A32 = json.load(open(D + 'outer-2-all-32.json'))['planets']['Saturn']['rounds']; r05 = [r for r in A32 if abs(r['begins_jdn'] - bp.jdn(1505, 7, 14)) <= 3][0]; s05 = sorted(r05['straight_by_place'])
out['thin'] = {'pieces': len(allp), 'by_two_stretches_or_fewer': len(thin), 'named': named, 'saturn_round_of_july_1505': [s05[-1], s05[-2]], 'its_place': r05['place_with_the_most']}
print('pieces of Saturn, Jupiter and Mars: %d; showing their place by two stretches or fewer: %d; the three named: %s; Saturn\'s whole round of July 1505 shows place %d by %d to %d' % (len(allp), len(thin), '; '.join('%s %d to %d' % (k, v[0], v[1]) for k, v in named.items()), r05['place_with_the_most'], s05[-1], s05[-2]))
out['1476'] = {}
for p, rd, y in (('Jupiter', '10.2.1476', 1476), ('Saturn', '20.7.1476', 1476), ('Saturn', '20.7.1476', 1477), ('Jupiter', '10.2.1476', 1477)):
    r = [x for q, x in allp if q == p and x['year'] == y and x['round'] == rd][0]; out['1476']['%s %d' % (p, y)] = {'straight_by_place': r['straight_by_place'], 'example_place': r['example_place'], 'shown': r['shown']}
    print('%s in %d (round of %s): straight stretches by place %s; the tables\' place %d; shows %s' % (p, y, rd, ' '.join(map(str, r['straight_by_place'])), r['example_place'], r['shown']))
C = json.load(open(D + 'example-centre-2.json')); move = 0.0108 * (25 * (583 + (22 + 14 / 60.0) / 24.0)) / 365.25 / 10.0; used = set(range(34, 41)) | set(range(1, 26)); rows = {}
for p in ('saturn', 'jupiter', 'mars', 'venus'): rows[p] = [s for s in RY[p]['set_right'] if int(re.match(r'year (\d+)', s).group(1)) in used]
out['limits'] = {'far_point_moves_the_mix_of_1490_by': round(move, 3), 'rows_set_right_among_the_years_used': rows}
print('the far point\'s motion since the example moves the mix of 1490 by %.3f of the way; rows set right among the years the reckoning uses: %s' % (move, '; '.join('%s: %s' % (p, ' / '.join(v)) for p, v in rows.items() if v)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 36 COUNTS DONE')
