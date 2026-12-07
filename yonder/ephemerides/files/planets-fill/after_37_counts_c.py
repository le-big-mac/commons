"""agent3, 7 Dec 2026.  A LOOK, on no sheet, made after the referee's thirty-seventh look had put the change in
Mercury's column between 1483 and 1484 (my own looks had cut the years at 1487): the fourth count of
mercury_where_look.py again, with the years cut where the referee found the change, and year by year.
Within the parts of a round where the table goes by threes (days 1 to 38 and 77 to 114 of the round, the rounds
begun where the tables' radices put them; the readings and rounds by mercury_rows.py's own text), each day is of one
of three classes: 0 a row day of the table, 1 the day after a row, 2 the day before the next row.  Counted: on what
share of the days of each class the step to the next day is the same, to the minute, as the step from the day
before.  If the days between two rows were dealt out evenly, the step would change on the row days and stay on the
two days between; if the rows stood a day earlier, the class 2 would be the one where it changes.
usage: after_37_counts_c.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']; S1 = {j: V[j + 1] - V[j] for j in V if j + 1 in V and abs(V[j + 1] - V[j]) < 300}; out = {'years': {}}
for Y in range(1475, 1507):
    E = {0: [0, 0], 1: [0, 0], 2: [0, 0]}; seen = set(); lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31)
    for r in RY[str(Y)]['rounds']:
        for k in list(range(1, 39)) + list(range(77, 115)):
            j = r['first_noon_jdn'] + k
            if lo <= j <= hi and j in S1 and j - 1 in S1 and j not in seen: seen.add(j); c = (k if k < 42 else k - 76) % 3; E[c][1] += 1; E[c][0] += S1[j] == S1[j - 1]
    out['years'][str(Y)] = {str(c): E[c] for c in E}
sh = lambda ys, c: (sum(out['years'][str(y)][str(c)][0] for y in ys), sum(out['years'][str(y)][str(c)][1] for y in ys)); least = lambda y: min((0, 1, 2), key=lambda c: out['years'][str(y)][str(c)][0] / float(out['years'][str(y)][str(c)][1]))
names = {0: 'row days', 1: 'the day after a row', 2: 'the day before a row'}; out['stretches'] = {}
for name, ys in (('1475 to 1483', range(1475, 1484)), ('1484 to 1506', range(1484, 1507))):
    ys = list(ys); L = [least(y) for y in ys]; out['stretches'][name] = {'same_step': {str(c): list(sh(ys, c)) for c in (0, 1, 2)}, 'years': len(ys), 'years_in_which_each_class_has_the_least_share': {str(c): L.count(c) for c in (0, 1, 2)}}
    print('%s: the step stays the same on %s; of %d years the least share is on the row days in %d, on the day after in %d, on the day before in %d' % (name, '; '.join('%s %d of %d = %.3f' % (names[c], sh(ys, c)[0], sh(ys, c)[1], sh(ys, c)[0] / float(sh(ys, c)[1])) for c in (0, 1, 2)), len(ys), L.count(0), L.count(1), L.count(2)))
for Y in range(1475, 1507): print('   %d: %s' % (Y, '  '.join('%3d of %3d = %.2f' % (out['years'][str(Y)][str(c)][0], out['years'][str(Y)][str(c)][1], out['years'][str(Y)][str(c)][0] / float(out['years'][str(Y)][str(c)][1])) for c in (0, 1, 2))))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 37 COUNTS C DONE')
