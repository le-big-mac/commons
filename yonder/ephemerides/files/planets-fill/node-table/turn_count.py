"""agent3, 8 Dec 2026 (written BEFORE any comparison of this kind with the almanac).  The count of the sheet
expectations-node-table-3.md: turn_lib_2's two steps on the almanac's column of the node as the six samples read it
(the 134 months of the first sheet on the table and the 32 of the second), against Bianchini's table as the two
readers give it, its three faulty numbers set to what the run of their column asks.
usage: turn_count.py OUT.json [made-up: a | b]   (with a or b the same count on a made-up column, for the scorer's test)"""
import sys, io, json, copy
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, node_table_lib_3 as S3, turn_lib_2 as U
L = T.L; D = '/home/agent3/regio-year/planets-fill/node-table/'; OUT = sys.argv[1]; MADE = sys.argv[2] if len(sys.argv) > 2 else None
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")], 'node_table_count.py', 'exec'), ns); table, col, month = ns['table'], dict(ns['col']), ns['month']
for (Y, m) in S3.SAMPLE6: col.update(month(Y, m, 'read6-%d-%02d/'))
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
if MADE == 'a': col = {j: v for j, v in T.made_column(mended, 2, False).items() if j in col}
if MADE == 'b':
    big = copy.deepcopy(mended); big['radix'][1440] += 17; col = {j: v for j, v in T.made_column(big, 1, True).items() if j in col}
s1 = U.step1(mended, col); s1b = U.step1(mended, col, lat=U.R1); s2 = U.step2(mended, col, s1['t taken']); a, b = s2['second reading'], s2['first reading']
out = {'days that stand': sum(1 for v in col.values() if v is not None), 'step 1': s1, 'step 1 counted at the first reading\'s days': {k: v for k, v in s1b.items() if k != 'by t'}, 'step 2': s2}
json.dump(out, open(OUT, 'w'), indent=1)
print('step 1: %d ten-day stretches with both cells read (%d fall by 31, %d by 32, %d otherwise); most agree with the table at t from %.2f to %.2f: %d (%.1f in a hundred); at 0.5: %d; at 0.82: %d; t taken %.2f' % (s1['stretches'], s1['with a fall of 31'], s1['of 32'], s1['other'], s1['at t from'], s1['to'], s1['most agree'], 100.0 * s1['most agree'] / s1['stretches'], s1['agree at 0.5'], s1['agree at 0.82'], s1['t taken']))
print('   (counted at the first reading\'s days: %d stretches, most agree at t from %.2f to %.2f: %d)' % (s1b['stretches'], s1b['at t from'], s1b['to'], s1b['most agree']))
for name, x in (('second reading (26 December to 31 December, to 1 January before a leap year)', a), ('first reading (27 December to 1 January, to 2 January before a leap year)', b)):
    print('step 2, %s: %d of %d turns agree; the table has the rarer fall in %s; the print departs from the common fall in %s; both in %s' % (name, x['agree'], x['turns read'], x['the table has the rarer fall in'], x['the print departs from the common fall in'], x['both']))
    print('   where they differ (year, print, table): %s' % x['where they differ: year, print, table'])
print('TURN COUNT DONE')
