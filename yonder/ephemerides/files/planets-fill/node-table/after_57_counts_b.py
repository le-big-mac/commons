"""agent3, 8 Dec 2026.  THE SUCCESSOR of after_57_counts.py for two of its points (the first program's other points
stand as it wrote them in after-57-counts.json):
 C and D by the table's other two roots with the whole years since EACH ROOT taken from the table's rows, the
   largest first, as the count takes them since 1440 (the first program carried each root to 1440 and then
   reckoned from there, which differs by a second or two);
 G. December 1485 by its minutes alone, the 31st by its last figure (its reader gave "?3").
usage: after_57_counts_b.py OUT.json"""
import sys, io, json, copy
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, node_table_lib_3 as S3, turn_lib_2 as U
L = T.L; D = '/home/agent3/regio-year/planets-fill/node-table/'; N = '/home/agent3/regio-year/planets-fill/node/'; OUT = sys.argv[1]
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")], 'node_table_count.py', 'exec'), ns); table, col, month, A = ns['table'], dict(ns['col']), ns['month'], ns['A']
for (Y, m) in S3.SAMPLE6: col.update(month(Y, m, 'read6-%d-%02d/'))
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
RX = T.SEC(*[int(x) for x in A[('R', 'xpi')][4:]]); assert RX == T.SEC(1, 31, 55, 42); ORIG = T.place_minutes
def place_from(root, year0):
    def f(tb, j):
        Y, m, d = L.date(j); yrs = Y - 1 - year0; days = j - L.jdn(Y - 1, 12, 31)
        mo = (root + sum(tb['years'][k] for k in T.compose(yrs, tb['years'])) + sum(tb['days'][k] for k in T.compose(days, tb['days']))) % T.CIRCLE
        return ((T.CIRCLE - mo) % T.CIRCLE) / 60.0
    return f
out = {}
for name, root, y0 in (('the root of 1440 (the count\'s own, as a check of this road)', mended['radix'][1440], 1440), ('the root of 1400', mended['radix'][1400], 1400), ('the root of the year of Christ', RX, 0)):
    T.place_minutes = place_from(root, y0)
    s1 = U.step1(mended, col); diff = {}
    for k in range(50, 58):
        x = U.step2(mended, col, k / 100.0); diff['%.2f' % (k / 100.0)] = x['second reading']['agree'] - x['first reading']['agree']
    out[name] = {'most stretches agree': s1['most agree'], 'at t from': s1['at t from'], 'to': s1['to'], "the second reading's turns less the first's, 0.50 to 0.57": diff}
    print('%s: most stretches agree (%d) at %.2f to %.2f; the second reading\'s turns less the first\'s from 0.50 to 0.57: %s' % (name, s1['most agree'], s1['at t from'], s1['to'], ' '.join('%+d' % v for v in diff.values())))
T.place_minutes = ORIG
k0 = list(out)[0]; assert (out[k0]['most stretches agree'], out[k0]['at t from'], out[k0]['to']) == (303, 0.57, 0.58)
rep = io.open(N + 'read5-1485-12/report.md', encoding='utf-8').read(); last = {}
for l in rep.split('\n'):
    f = [y.strip().strip('`') for y in l.strip().strip('`').split('|')]
    if len(f) >= 5 and f[0] == 'day' and f[2].isdigit() and f[4][-1:].isdigit(): last[int(f[2])] = (f[4], int(f[4][-1]))
v1 = col.get(L.jdn(1486, 1, 1)); assert v1 is not None
g = {'minutes as given, 26, 27 and 31 December 1485': [last[26][0], last[27][0], last[31][0]], '1 January 1486, minutes': v1 % 60, 'fall over the first reading\'s stretch (27 December to 1 January), by the minutes': (int(last[27][0]) - v1 % 60) % 60,
     'fall over the second reading\'s stretch (26 to 31 December), by the last figures': (last[26][1] - last[31][1]) % 10,
     'the table at 0.57 and 0.58, second reading': [U.by_table(mended, L.jdn(1485, 12, 26), L.jdn(1485, 12, 31), t) for t in (0.57, 0.58)], 'first reading': [U.by_table(mended, L.jdn(1485, 12, 27), L.jdn(1486, 1, 1), t + 1.0 - (4.0 - U.DAY)) for t in (0.57, 0.58)]}
out['G'] = g; print('G. December 1485: %s' % g)
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER 57 COUNTS B DONE')
