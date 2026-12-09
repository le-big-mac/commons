"""agent3, 8 Dec 2026.  (Written AFTER both sheets on the table were counted; it makes again, into a file, the figures
that the second sheet's first paragraph gives of the months read BEFORE it: the 134 months of the first count, the
table with its three faulty numbers set right.)  The 24 years that take none of the faulty numbers and are not
1482, 1486, 1499, 1501: days compared, within 2 minutes, the median at the days of the first reading and its
middle nine tenths, the least and greatest median of all days among those years; and for each of the four years
the median of all its days, of its first two months read and of its last two.
usage: after_table_years.py OUT.json"""
import sys, io, json, copy
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, node_table_lib_2 as S2
L = T.L; D = '/home/agent3/regio-year/planets-fill/node-table/'; OUT = sys.argv[1]
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")], 'node_table_count.py', 'exec'), ns); table, col = ns['table'], ns['col']
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
FAULTY, ODD = tuple(S2.FAULTY), tuple(S2.ODD); assert FAULTY == (1485, 1490, 1494, 1505) and ODD == (1482, 1486, 1499, 1501); ORD = [Y for Y in range(1475, 1507) if Y not in FAULTY and Y not in ODD]; assert len(ORD) == 24
c = {j: v for j, v in col.items() if L.date(j)[0] in ORD}; m = T.measure(mended, c); w = m['their 5th and 95th of a hundred'][1] - m['their 5th and 95th of a hundred'][0]
per = {Y: T.measure(mended, {j: v for j, v in col.items() if L.date(j)[0] == Y})['median of all'] for Y in range(1475, 1507)}
out = {'the 24 ordinary years': m, 'width of the middle nine tenths': w, 'least and greatest median of all days among the 24': [min(per[Y] for Y in ORD), max(per[Y] for Y in ORD)], 'the four odd years': {}, 'misses as printed': {}}
print('the 24 ordinary years, months of the first count, table set right: %d of %d days within 2 minutes; at the days of the first reading (%d days): median %+.2f, 5th and 95th of a hundred %+.2f and %+.2f (%.2f wide); median of all days %+.2f; a year\'s median of all days from %+.2f to %+.2f' % (m['within 2 minutes'], m['days compared'], m['days of the first reading compared'], m['median at the days of the first reading'], m['their 5th and 95th of a hundred'][0], m['their 5th and 95th of a hundred'][1], w, m['median of all'], min(per[Y] for Y in ORD), max(per[Y] for Y in ORD)))
for Y in ODD:
    ms = sorted(set(L.date(j)[1] for j, v in col.items() if L.date(j)[0] == Y and v is not None)); f = lambda mm: T.measure(mended, {j: v for j, v in col.items() if L.date(j)[0] == Y and L.date(j)[1] in mm})['median of all']
    out['the four odd years'][str(Y)] = {'months read': ms, 'median of all days': per[Y], 'of its first two months read': f(ms[:2]), 'of its last two': f(ms[-2:])}
    print('%d: months read %s; median of all days %+.2f; of its first two months read %+.2f, of its last two %+.2f' % (Y, ms, per[Y], f(ms[:2]), f(ms[-2:])))
tot = 0; inf = 0
for Y in range(1475, 1507):
    a = T.measure(table, {j: v for j, v in col.items() if L.date(j)[0] == Y}); miss = a['days compared'] - a['within 2 minutes']; out['misses as printed'][str(Y)] = miss; tot += miss; inf += miss if Y in FAULTY else 0
out['days beyond 2 minutes as printed'] = tot; out['of them in the four years that take a faulty number'] = inf
print('days beyond 2 minutes, the table as printed: %d, of them %d in 1485, 1490, 1494 and 1505' % (tot, inf))
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER TABLE YEARS DONE')
