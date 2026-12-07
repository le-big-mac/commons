"""agent3, 7 Dec 2026.  My own count of the figures that the page's referee gave at its thirty-seventh look
(reader-32/report-reader-37.md), on Mercury, with the grid, the rounds and the test of mercury_rows.py (its own text
for the readings and the rounds):
 (a) year by year, how many of the table's three-day rows that lie within the year are evenly filled (straight) at
     the tables' own days, at the day before and at the day after; in how many years of 1484 to 1506 the tables' days
     have the most, and the sums; in how many years of 1475 to 1483 the day before has the most, and the sums for
     1475 to 1482;
 (b) the same sums for the two-day rows, 1484 to 1506 and before;
 (c) the plain size of the column's bend (the second difference) in the three parts of a round (rows 0 to 42, 42 to
     76, 76 to 115), the share of row days in each, and within each part the bend on row days over the bend on other
     days, at the tables' own days; and the same over all parts together.
usage: after_37_counts.py OUT.json"""
import sys, io, json, statistics
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY, GRID, kind = g['bp'], g['V'], g['RY'], g['GRID'], g['kind']; out = {'years': {}}
for Y in range(1475, 1507):
    lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31); c = {}
    for s in (0, -1, 1):
        st = {3: [0, 0], 2: [0, 0]}; seen = set()
        for r in RY[str(Y)]['rounds']:
            nodes = [r['first_noon_jdn'] + s + gg for gg in GRID]
            for x, y in zip(nodes, nodes[1:]):
                if x < lo or y > hi or (x, y) in seen or not all(d in V for d in range(x, y + 1)): continue
                seen.add((x, y)); st[y - x][1] += 1; st[y - x][0] += bool(kind(V, x, y - x))
        c[s] = st
    out['years'][str(Y)] = {'threes': {str(s): c[s][3] for s in c}, 'twos': {str(s): c[s][2] for s in c}}
Yr = out['years']; t3 = lambda y, s: Yr[str(y)]['threes'][str(s)]; t2 = lambda y, s: Yr[str(y)]['twos'][str(s)]
late = list(range(1484, 1507)); early = list(range(1475, 1484)); lead = [y for y in late if t3(y, 0)[0] > max(t3(y, -1)[0], t3(y, 1)[0])]; before = [y for y in early if t3(y, -1)[0] > max(t3(y, 0)[0], t3(y, 1)[0])]
S = lambda ys, f, s: [sum(f(y, s)[0] for y in ys), sum(f(y, s)[1] for y in ys)]
out['from_1484'] = {'years': len(late), 'tables_days_have_the_most': len(lead), 'threes': {str(s): S(late, t3, s) for s in (0, -1, 1)}, 'twos': {str(s): S(late, t2, s) for s in (0, -1, 1)}}
out['to_1483'] = {'years': len(early), 'day_before_has_the_most': len(before), 'not': [y for y in early if y not in before], 'threes_1475_to_1482': {str(s): S(list(range(1475, 1483)), t3, s) for s in (0, -1, 1)}, 'twos': {str(s): S(early, t2, s) for s in (0, -1, 1)}}
print('1484 to 1506: the tables\' own days have the most evenly filled three-day rows in %d of %d years; in all %d of %d at the tables\' days, %d of %d at the day before, %d of %d at the day after' % (len(lead), len(late), *S(late, t3, 0), *S(late, t3, -1), *S(late, t3, 1)))
print('1475 to 1483: the day before has the most in %d of %d years (not in %s); 1475 to 1482 in all: %d of %d at the day before, %d at the tables\' days, %d at the day after' % (len(before), len(early), out['to_1483']['not'], *S(list(range(1475, 1483)), t3, -1), S(list(range(1475, 1483)), t3, 0)[0], S(list(range(1475, 1483)), t3, 1)[0]))
print('two-day rows, 1484 to 1506: %d of %d at the tables\' days, %d of %d at the day before, %d of %d at the day after; 1475 to 1483: %d, %d, %d' % (*S(late, t2, 0), *S(late, t2, -1), *S(late, t2, 1), S(early, t2, 0)[0], S(early, t2, -1)[0], S(early, t2, 1)[0]))
D2 = {j: abs(V[j + 1] - 2 * V[j] + V[j - 1]) for j in V if j - 1 in V and j + 1 in V and abs(V[j + 1] - V[j]) < 300 and abs(V[j] - V[j - 1]) < 300}; starts = sorted({r['first_noon_jdn'] for y in RY.values() for r in y['rounds']}); P = {'rows 0 to 42': ([], []), 'rows 42 to 76': ([], []), 'rows 76 to 115': ([], [])}
for f in starts:
    for k in range(1, 115):
        j = f + k
        if j not in D2: continue
        part = 'rows 0 to 42' if k < 42 else 'rows 42 to 76' if k < 76 else 'rows 76 to 115'; P[part][0 if k in GRID else 1].append(D2[j])
out['bends'] = {}; allon, alloff = [], []
for part, (on, off) in P.items():
    allon += on; alloff += off; out['bends'][part] = {'plain_size': round(statistics.mean(on + off), 2), 'share_of_row_days': round(len(on) / float(len(on) + len(off)), 3), 'row_days_over_other_days': round(statistics.mean(on) / statistics.mean(off), 3)}
    print('%s: the bend has plain size %.2f minutes; %.2f of its days are row days; row days over other days %.3f' % (part, statistics.mean(on + off), len(on) / float(len(on) + len(off)), statistics.mean(on) / statistics.mean(off)))
out['bends']['all'] = {'row_days_over_other_days': round(statistics.mean(allon) / statistics.mean(alloff), 3)}; print('all parts together: row days over other days %.3f' % (statistics.mean(allon) / statistics.mean(alloff)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 37 COUNTS DONE')
