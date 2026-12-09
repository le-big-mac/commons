"""agent3, 8 Dec 2026.  (Written AFTER the count of the second sheet on the table; a look, on no sheet.)
Every month of the node's column that any sample has read (the 134 months of the first count and the 32 of the
second), against Bianchini's table with its three faulty numbers set right: for each month the median of
r = printed minutes less the table's place, on all its days, and r on the days of the second reading (the day
before each larger step), where a place rounded from the table would lie within half a minute.
usage: after_table_2_look.py OUT.json"""
import sys, io, json, copy
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, node_table_lib_3 as S3
L = T.L; L6 = T.L6; D = '/home/agent3/regio-year/planets-fill/node-table/'; N = '/home/agent3/regio-year/planets-fill/node/'; OUT = sys.argv[1]
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")], 'node_table_count.py', 'exec'), ns); table, col = ns['table'], dict(ns['col']); month = ns['month']
n1 = len(col)
for (Y, m) in S3.SAMPLE6: col.update(month(Y, m, 'read6-%d-%02d/'))
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
R2 = set(L6.lattice(2)); R1 = set(L6.lattice(1))
def r_of(j, v):
    x = T.place_minutes(mended, j); d = (v - x) % 1800.0; return d - 1800.0 if d > 900 else d
r = {j: r_of(j, v) for j, v in col.items() if v is not None}
med = lambda a: (sorted(a)[len(a) // 2] if len(a) % 2 else 0.5 * (sorted(a)[len(a) // 2 - 1] + sorted(a)[len(a) // 2])) if a else None
out = {'days': len(r), 'months': {}, 'years': {}}
print('median of r on all days of each month read (table set right); a blank is a month not read\nyear    ' + ''.join('%6d' % m for m in range(1, 13)) + '   year: median of all; at the second reading\'s days: number, median, within half a minute')
for Y in range(1475, 1507):
    row = []; 
    for m in range(1, 13):
        a = [r[j] for j in r if L.date(j)[:2] == (Y, m)]; x = med(a) if len(a) >= 20 else None; out['months']['%d-%02d' % (Y, m)] = x; row.append('%+6.2f' % x if x is not None else '     .')
    ya = [r[j] for j in r if L.date(j)[0] == Y]; y2 = [r[j] for j in r if L.date(j)[0] == Y and j in R2]; inn = sum(1 for x in y2 if -0.5 - 1e-9 <= x <= 0.5 + 1e-9)
    out['years'][str(Y)] = {'days': len(ya), 'median of all': med(ya), 'second reading days': len(y2), 'their median': med(y2), 'within half a minute': inn}
    print('%d%s  %s' % (Y, '*' if Y in S3.ODD else '+' if Y in (1485, 1490, 1494, 1505) else ' ', ''.join(row)) + '   %+.2f;  %3d  %s  %3d' % (med(ya), len(y2), '%+.2f' % med(y2) if y2 else '  -  ', inn))
a2 = [r[j] for j in r if j in R2]; a1 = [r[j] for j in r if j in R1]
for name, years in (('all 32 years', range(1475, 1507)), ('the 28 not odd', [Y for Y in range(1475, 1507) if Y not in S3.ODD]), ('the four odd', S3.ODD)):
    b2 = [r[j] for j in r if j in R2 and L.date(j)[0] in years]; b1 = [r[j] for j in r if j in R1 and L.date(j)[0] in years]
    h = lambda b, lo, hi: sum(1 for x in b if lo - 1e-9 <= x <= hi + 1e-9)
    out[name] = {'second reading days': len(b2), 'within half a minute': h(b2, -0.5, 0.5), 'their median': med(b2), 'first reading days': len(b1), 'between -1.32 and -0.32': h(b1, -1.32, -0.32), 'their median ': med(b1)}
    print('%s: at the second reading\'s days %d, within half a minute %d (%.1f in a hundred), median %+.2f; at the first reading\'s days %d, median %+.2f' % (name, len(b2), h(b2, -0.5, 0.5), 100.0 * h(b2, -0.5, 0.5) / max(1, len(b2)), med(b2), len(b1), med(b1)))
print('(* one of the four odd years; + a year that takes a faulty number of the print)   months of the first count\'s days: %d, with the second: %d' % (n1, len(col)))
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER TABLE 2 LOOK DONE')
