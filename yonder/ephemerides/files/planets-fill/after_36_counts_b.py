"""agent3, 7 Dec 2026.  A second count for the referee's finding 4 (thirty-sixth look), beside after_36_counts.py,
whose days differed from the referee's.  In the two rounds that change their day at a new year, every evenly filled
ten-day stretch at the two places from 20 November to 31 January is listed with the day it begins and whether it
lies within one year; and the two days are given both ways: (1) counting only stretches that lie within one year
(the last at the first place in the old year, the first at the other place in the new), which is how the referee
counted; (2) counting stretches across the new year too, as after_36_counts.py did.
usage: after_36_counts_b.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'after_36_counts.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("RY = json.load(open(D + 'radix-years.json')); out['change'] = {}"); g = {}; exec(src[a:b], g)
bp, column, kind, date = g['bp'], g['column'], g['kind'], g['date']; RY = json.load(open(D + 'radix-years.json')); out = {}
for p, years, rdate, first_is_table in (('Saturn', (1505, 1506), '15.7.1505', True), ('Jupiter', (1488, 1489), '15.2.1488', False)):
    r = [x for x in RY[p.lower()]['years'][str(years[0])]['rounds'] if x['date'] == rdate][0]; tab = r['place']; before = tab if first_is_table else (tab - 1) % 10; after = (tab - 1) % 10 if first_is_table else tab
    V = column(p, years); ny = bp.jdn(years[1], 1, 1); lo, hi = bp.jdn(years[0], 11, 20), bp.jdn(years[1], 1, 31); rows = []
    for pl, name in ((before, 'the first place'), (after, 'the other place')):
        for s in range(lo, hi):
            if s % 10 == pl and all(x in V for x in range(s, s + 11)): rows.append((s, name, bool(kind(V, s, 10)), 'within %d' % years[0] if s + 10 < ny else 'within %d' % years[1] if s >= ny else 'across the new year'))
    for s, name, ok, where in sorted(rows): print('   %s: the stretch from %-11s at %s (%s): %s' % (p, date(s), name, where, 'evenly filled' if ok else 'not'))
    in1 = max(s for s, n, ok, w in rows if n == 'the first place' and ok and w == 'within %d' % years[0]); in2 = min(s for s, n, ok, w in rows if n == 'the other place' and ok and w == 'within %d' % years[1])
    any1 = max(s for s, n, ok, w in rows if n == 'the first place' and ok and s < ny + 14); any2 = min(s for s, n, ok, w in rows if n == 'the other place' and ok and s > in1)
    out[p] = {'round': rdate, 'within_one_year': [date(in1), date(in2)], 'across_too': [date(any1), date(any2)]}
    print('%s, the round of %s: counting stretches within one year, the last at the %s begins on %s and the first at the %s on %s; counting those across the new year too: %s and %s' % (p, rdate, "tables' place" if first_is_table else 'day before', date(in1), 'day before' if first_is_table else "tables' place", date(in2), date(any1), date(any2)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 36 COUNTS B DONE')
