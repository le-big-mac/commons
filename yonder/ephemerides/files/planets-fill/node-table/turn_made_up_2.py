"""agent3, 8 Dec 2026 (written BEFORE any comparison of this kind with the almanac).  turn_lib_2 tried on made-up
columns, each made from Bianchini's table as the two readers give it with its three faulty numbers set right:
(a) the second reading, rounded, the printed root; (b) the first reading, cut off, a root 17 seconds larger;
(c) the first reading, cut off, the printed root; (d) the second reading, rounded, but each year's places stepped
by the table's ten days from the year's first; then (a) and (b) with slips: one cell in twelve of those the count
uses a minute off, drawn anew forty times.     usage: turn_made_up_2.py OUT.json"""
import sys, io, json, copy, random
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, turn_lib_2 as U
L = T.L; D = '/home/agent3/regio-year/planets-fill/node-table/'; OUT = sys.argv[1]
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("col = {}; months = 0")], 'node_table_count.py', 'exec'), ns); table = ns['table']
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
big = copy.deepcopy(mended); big['radix'][1440] += 17
cols = [('(a) the second reading, rounded, the printed root', T.made_column(mended, 2, False)), ('(b) the first reading, cut off, a root 17 seconds larger', T.made_column(big, 1, True)),
        ('(c) the first reading, cut off, the printed root', T.made_column(mended, 1, True)), ('(d) the second reading, rounded, stepped by the table\'s ten days within the year', T.made_column(mended, 2, False, steps=True))]
out = {}
def run(col):
    s1 = U.step1(mended, col); s2 = U.step2(mended, col, s1['t taken']); return s1, s2
for name, col in cols:
    s1, s2 = run(col); out[name] = {'step 1': {k: v for k, v in s1.items() if k != 'by t'}, 'step 2': s2}; a, b = s2['second reading'], s2['first reading']
    print('%s\n   step 1: %d stretches (%d of 31, %d of 32, %d other); most agree at t from %.2f to %.2f: %d (at 0.5: %d; at 0.82: %d)' % (name, s1['stretches'], s1['with a fall of 31'], s1['of 32'], s1['other'], s1['at t from'], s1['to'], s1['most agree'], s1['agree at 0.5'], s1['agree at 0.82']))
    print('   step 2 at t = %.2f: second reading %d of %d turns (table rarer in %s, print departs in %s); first reading %d of %d (table rarer in %s, print departs in %s)' % (s1['t taken'], a['agree'], a['turns read'], a['the table has the rarer fall in'], a['the print departs from the common fall in'], b['agree'], b['turns read'], b['the table has the rarer fall in'], b['the print departs from the common fall in']))
rnd = random.Random(8122026)
for name, col in cols[:2]:
    res = []
    for k in range(40):
        c = dict(col)
        for j in set(U.R2) | set(U.R1):
            if j in c and rnd.random() < 1 / 12.0: c[j] = (c[j] + rnd.choice((-1, 1))) % 1800
        s1, s2 = run(c); res.append([100.0 * s1['most agree'] / s1['stretches'], s1['t taken'], s2['second reading']['agree'], s2['first reading']['agree']])
    med = lambda i: sorted(r[i] for r in res)[len(res) // 2]; lo = lambda i: min(r[i] for r in res); hi = lambda i: max(r[i] for r in res)
    out[name + ', with slips'] = res
    print('%s, one cell in twelve a minute off (40 draws)\n   step 1: most agree in %.0f in a hundred by the median (%.0f to %.0f); t taken %.2f (%.2f to %.2f)' % (name, med(0), lo(0), hi(0), med(1), lo(1), hi(1)))
    print('   step 2: second reading agrees in %d turns by the median (%d to %d), the first in %d (%d to %d); the second ahead in %d draws, the first in %d, level in %d; ahead by 3 or more: second %d, first %d' % (med(2), lo(2), hi(2), med(3), lo(3), hi(3), sum(1 for r in res if r[2] > r[3]), sum(1 for r in res if r[3] > r[2]), sum(1 for r in res if r[2] == r[3]), sum(1 for r in res if r[2] - r[3] >= 3), sum(1 for r in res if r[3] - r[2] >= 3)))
json.dump(out, open(OUT, 'w'), indent=1); print('TURN MADE-UP 2 DONE')
