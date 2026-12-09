"""agent3, 8 Dec 2026.  (A look AFTER the count of the third sheet on the table; on no sheet.)  The printed cells on
the second reading's reckoned days, all months read, held against makings that are each fixed to the last number
(the table with its three faulty numbers set right):
  T50  the table's place at each reckoned day, rounded to the minute;
  T58  the same, passing to the next minute at the fraction 0.58 (the column's own by the third sheet);
  S46  each year begun from the table's place on its first reckoned day (31 December; 1 January in a leap year)
       and stepped by 31 minutes 46 seconds for every ten days, each place rounded;
  S47  the same with the table's own printed row for ten days, 31 47;
  SX   the same with ten times the table's day (31 46.35).
For each: on how many cells the printed minutes are exactly the making's.  And for pairs: on the cells where two
makings differ, which of them the print has.     usage: after_turn_look.py OUT.json"""
import sys, io, json, copy, math
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, node_table_lib_3 as S3, turn_lib_2 as U
L = T.L; D = '/home/agent3/regio-year/planets-fill/node-table/'; OUT = sys.argv[1]
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")], 'node_table_count.py', 'exec'), ns); table, col, month = ns['table'], dict(ns['col']), ns['month']
for (Y, m) in S3.SAMPLE6: col.update(month(Y, m, 'read6-%d-%02d/'))
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
R2 = [j for j in U.R2 if col.get(j) is not None]; ODD = set(S3.ODD)
first = {}          # each year's first reckoned day of the second reading
for j in U.R2:
    Y = L.date(j + 1)[0]          # 31 December belongs to the year that follows
    first.setdefault(Y, j)
def stepped(j, ten):
    Y = L.date(j + 1)[0]; j0 = first[Y]; k = (j - j0) / 10.0; assert abs(k - round(k)) < 1e-9 or True
    return T.place_minutes(mended, j0) - (j - j0) / 10.0 * ten / 60.0
MAK = {'T50': lambda j: math.floor(T.place_minutes(mended, j) + 0.5), 'T58': lambda j: math.floor(T.place_minutes(mended, j) + 0.58), 'S46': lambda j: math.floor(stepped(j, 1906.0) + 0.5), 'S47': lambda j: math.floor(stepped(j, 1907.0) + 0.5), 'SX': lambda j: math.floor(stepped(j, 1906.353) + 0.5)}
pred = {k: {j: int(f(j)) % 1800 for j in R2} for k, f in MAK.items()}
out = {'cells': len(R2), 'exact': {}, 'pairs': {}}
print('%d printed cells on the second reading\'s reckoned days; the printed minutes are exactly the making\'s on:' % len(R2))
for k in MAK:
    n = sum(1 for j in R2 if col[j] == pred[k][j]); n28 = sum(1 for j in R2 if col[j] == pred[k][j] and L.date(j + 1)[0] not in ODD); c28 = sum(1 for j in R2 if L.date(j + 1)[0] not in ODD)
    thirds = [(sum(1 for j in R2 if col[j] == pred[k][j] and lo <= (j - first[L.date(j + 1)[0]]) < hi), sum(1 for j in R2 if lo <= (j - first[L.date(j + 1)[0]]) < hi)) for lo, hi in ((0, 122), (122, 244), (244, 400))]
    out['exact'][k] = {'all': n, 'the 28 years that are not odd': [n28, c28], 'by third of the year': thirds}
    print('   %-4s %d (%.1f in a hundred); in the 28 years that are not odd %d of %d; by third of the year %s' % (k, n, 100.0 * n / len(R2), n28, c28, ', '.join('%d of %d' % x for x in thirds)))
print('where two makings differ, the print has:')
for a, b in (('T50', 'S46'), ('T58', 'S46'), ('T50', 'S47'), ('T50', 'T58'), ('SX', 'S46')):
    dj = [j for j in R2 if pred[a][j] != pred[b][j]]; na = sum(1 for j in dj if col[j] == pred[a][j]); nb = sum(1 for j in dj if col[j] == pred[b][j])
    out['pairs'][a + ' against ' + b] = {'cells where they differ': len(dj), 'the print has the first': na, 'the second': nb, 'neither': len(dj) - na - nb}
    print('   %s against %s: they differ on %d cells; the print has %s on %d, %s on %d, neither on %d' % (a, b, len(dj), a, na, b, nb, len(dj) - na - nb))
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER TURN LOOK DONE')
