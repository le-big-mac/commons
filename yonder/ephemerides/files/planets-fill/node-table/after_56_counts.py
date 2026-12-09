"""agent3, 8 Dec 2026.  (Written AFTER the referee's fifty-sixth look; a recount of the referee's own new figures by a
program of mine, on no sheet.)
 A. the days within 2 minutes of the table's place with ONLY the 50 degrees set to 54 (the other two faulty numbers as printed);
 B. the years' medians at the days of the first reading, as printed: 1485, 1505, 1494, and the lowest of the other years but 1490;
 C. the second sheet's 24 months with the root of 1440 made larger by 6, 15 and 19 seconds of arc: the median at those days;
 D. the same median by the table's other two roots (1400; the year of Christ), each with its whole years since.
usage: after_56_counts.py OUT.json"""
import sys, io, json, copy
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, node_table_lib_3 as S3
L = T.L; D = '/home/agent3/regio-year/planets-fill/node-table/'; N = '/home/agent3/regio-year/planets-fill/node/'; OUT = sys.argv[1]
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")], 'node_table_count.py', 'exec'), ns); table, col, month, A = ns['table'], ns['col'], ns['month'], ns['A']
out = {}
# A
one = copy.deepcopy(table); assert one['years'][9] == T.SEC(2, 50, 3, 40); one['years'][9] = T.SEC(2, 54, 3, 40); m = T.measure(one, col); out['A'] = {'days': m['days compared'], 'within 2 minutes with only the 50 set to 54': m['within 2 minutes']}
print('A. with only the 50 degrees set to 54: %d of %d days within 2 minutes' % (m['within 2 minutes'], m['days compared']))
# B
med = {Y: T.measure(table, {j: v for j, v in col.items() if L.date(j)[0] == Y})['median at the days of the first reading'] for Y in range(1475, 1507)}
others = sorted((med[Y], Y) for Y in med if Y not in (1485, 1490, 1494, 1505)); out['B'] = {'1485': med[1485], '1505': med[1505], '1494': med[1494], 'lowest of the other years but 1490': list(others[0]), 'highest': list(others[-1])}
print('B. as printed, median at the days of the first reading: 1485 %+.2f, 1505 %+.2f, 1494 %+.2f; the other years but 1490 run from %+.2f (%d) to %+.2f (%d)' % (med[1485], med[1505], med[1494], others[0][0], others[0][1], others[-1][0], others[-1][1]))
# C and D: the second sheet's 24 months
c2 = {}
for (Y, mm) in S3.SAMPLE_ORD: c2.update(month(Y, mm, 'read6-%d-%02d/'))
base = T.measure(table, c2)['median at the days of the first reading']; out['C'] = {'as printed': base}
for s in (6, 15, 19):
    t2 = copy.deepcopy(table); t2['radix'][1440] += s; out['C']['root larger by %d seconds' % s] = T.measure(t2, c2)['median at the days of the first reading']
print('C. the 24 months of the second sheet, median at the days of the first reading: as printed %+.2f; root larger by 6 seconds %+.2f, by 15 %+.2f, by 19 %+.2f' % (base, out['C']['root larger by 6 seconds'], out['C']['root larger by 15 seconds'], out['C']['root larger by 19 seconds']))
xpi = A[('R', 'xpi')]; assert [int(x) for x in xpi[4:]] == [1, 31, 55, 42]; RX = T.SEC(1, 31, 55, 42); R14 = table['radix'][1400]
def measure_root(root, year0):
    T1 = T.first_days(); r = []
    for j, v in c2.items():
        if v is None or j not in T1: continue
        Y, m_, d = L.date(j); yrs = Y - 1 - year0; days = j - L.jdn(Y - 1, 12, 31)
        mo = (root + sum(table['years'][k] for k in T.compose(yrs, table['years'])) + sum(table['days'][k] for k in T.compose(days, table['days']))) % T.CIRCLE
        x = ((T.CIRCLE - mo) % T.CIRCLE) / 60.0; dd = (v - x) % 1800.0; r.append(dd - 1800.0 if dd > 900 else dd)
    r.sort(); q = lambda a, p: a[min(len(a) - 1, max(0, int(round(p * (len(a) - 1)))))]; return q(r, 0.5), len(r)
chk = measure_root(table['radix'][1440], 1440); assert abs(chk[0] - base) < 1e-9, (chk, base)          # my second road gives the count's own figure by the root of 1440
d1400 = measure_root(R14, 1400); dx = measure_root(RX, 0); out['D'] = {'by the root of 1440 (the count)': base, 'by the root of 1400': d1400[0], 'by the root of the year of Christ': dx[0], 'days': d1400[1]}
print('D. the same median by the root of 1400: %+.2f; by the root of the year of Christ: %+.2f (%d days)' % (d1400[0], dx[0], d1400[1]))
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER 56 COUNTS DONE')
