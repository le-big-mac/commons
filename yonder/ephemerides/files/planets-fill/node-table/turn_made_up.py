"""agent3, 8 Dec 2026 (written BEFORE any comparison of this kind with the almanac).  turn_lib.hold tried on made-up
columns of the node, each made from Bianchini's table as the two readers give it, its three faulty numbers set
right: (a) the second reading, each place rounded, the larger steps first; (b) the first reading, the fraction cut
off, from a table whose root is 17 seconds larger, the larger steps last; (c) and (d) the same two with a slip in
one printed cell of ten at the stretches' ends (the cell a minute off, up or down), drawn anew forty times.
usage: turn_made_up.py OUT.json"""
import sys, io, json, copy, random
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, turn_lib as U
L = T.L; D = '/home/agent3/regio-year/planets-fill/node-table/'; OUT = sys.argv[1]
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("col = {}; months = 0")], 'node_table_count.py', 'exec'), ns); table = ns['table']
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
big = copy.deepcopy(mended); big['radix'][1440] += 17
col2 = T.made_column(mended, 2, False); col1 = T.made_column(big, 1, True)
def say(name, h):
    a = h['second reading, rounded, the printed root']; b = h["first reading, cut off, by the root's shift in seconds"]; best = h['first reading: the shift with most turns agreeing (the one nearest 17 among equals)']; bb = b[str(best)]
    print('%s\n   second reading at the printed root: %d of %d turns agree; the table has the rarer fall in %s; the print departs in %s' % (name, a['agree'], a['turns read'], a['the table has the rarer fall in'], a['the print departs from the common fall in']))
    print('   first reading: most turns agree at a shift of %s seconds: %d of %d (at 0: %d, at 17: %d); there the table has the rarer fall in %s; the print departs in %s' % (h['first reading: the shifts with as many'], bb['agree'], bb['turns read'], b['0']['agree'], b['17']['agree'], bb['the table has the rarer fall in'], bb['the print departs from the common fall in']))
out = {}
for name, col in (('(a) made by the second reading, rounded, the printed root', col2), ('(b) made by the first reading, cut off, the root 17 seconds larger', col1)):
    h = U.hold(mended, col); out[name] = h; say(name, h)
rnd = random.Random(20261208)
for name, col in (('(c) as (a), one end cell of ten a minute off', col2), ('(d) as (b), one end cell of ten a minute off', col1)):
    res = []
    for k in range(40):
        c = dict(col)
        for Y in range(1475, 1506):
            for reading in (1, 2):
                for j in U.ends(Y, reading)[:2]:
                    if rnd.random() < 0.1: c[j] = (c[j] + rnd.choice((-1, 1))) % 1800
        h = U.hold(mended, c); a = h['second reading, rounded, the printed root']; b = h["first reading, cut off, by the root's shift in seconds"]; best = h['first reading: the shift with most turns agreeing (the one nearest 17 among equals)']
        res.append([a['agree'], b[str(best)]['agree'], best, len(a['both']), len(a['the table has the rarer fall in']), len(b[str(best)]['both']), len(b[str(best)]['the table has the rarer fall in'])])
    med = lambda i: sorted(r[i] for r in res)[len(res) // 2]; lo = lambda i: min(r[i] for r in res); hi = lambda i: max(r[i] for r in res)
    out[name] = {'runs: second reading agree, first reading agree at its best shift, that shift, second: both rare / table rare, first: both rare / table rare': res}
    print('%s (40 draws; 31 turns)\n   second reading at the printed root agrees in %d turns by the median (%d to %d); the first reading at its best shift in %d (%d to %d); the second ahead in %d draws, the first in %d, level in %d; best shifts from %d to %d' % (name, med(0), lo(0), hi(0), med(1), lo(1), hi(1), sum(1 for r in res if r[0] > r[1]), sum(1 for r in res if r[1] > r[0]), sum(1 for r in res if r[0] == r[1]), lo(2), hi(2)))
    print('   of the turns where the table has the rarer fall the print has it too: second reading %d of %d by the medians; first reading %d of %d' % (med(3), med(4), med(5), med(6)))
json.dump(out, open(OUT, 'w'), indent=1); print('TURN MADE-UP DONE')
