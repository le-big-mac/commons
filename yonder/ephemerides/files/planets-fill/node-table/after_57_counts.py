"""agent3, 8 Dec 2026.  (Written AFTER the referee's fifty-seventh look; a recount of the referee's own new figures by
a program of mine, on no sheet.)
 A. step 2 at the fractions 0.57 and 0.58: each reading's turns that agree; the table's rarer years (1485 among them or not);
 B. at each fraction from 0.46 to 0.65: the second reading's turns less the first's;
 C. the same from 0.50 to 0.57 by the table's other two roots;
 D. step 1: the fewest stretches that agree from 0.50 to 0.61; where most agree by the root of Christ;
 E. the 28 years other than the four odd ones: the fraction at which most stretches agree, by third of the year;
 F. at 0.58: the turns that agree with neither reading, with the first alone, with the second alone;
 G. December 1485 by its minutes alone: the fall over each reading's stretch, and the table's;
 H. leap years: stretches that do not agree at 0.58, beside all;
 I. how often a short stretch has the rarer fall.
usage: after_57_counts.py OUT.json"""
import sys, io, json, copy, math, re
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, node_table_lib_3 as S3, turn_lib_2 as U
L = T.L; D = '/home/agent3/regio-year/planets-fill/node-table/'; N = '/home/agent3/regio-year/planets-fill/node/'; OUT = sys.argv[1]
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")], 'node_table_count.py', 'exec'), ns); table, col, month, A = ns['table'], dict(ns['col']), ns['month'], ns['A']
for (Y, m) in S3.SAMPLE6: col.update(month(Y, m, 'read6-%d-%02d/'))
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
out = {}; ODD = set(S3.ODD)
# A, B
def s2(tb, t, years=range(1475, 1506)): return U.step2(tb, col, t, years)
A_ = {}
for t in (0.57, 0.58):
    x = s2(mended, t); rare_all = [Y for Y in range(1475, 1506) if U.by_table(mended, *U.ends(Y, 2)[:2], t) != (19 if U.ends(Y, 2)[2] else 16)]
    A_['%.2f' % t] = {'second reading agrees': x['second reading']['agree'], 'first reading agrees': x['first reading']['agree'], 'turns': x['second reading']['turns read'], 'the table\'s rarer years over the second reading\'s stretch, read or not': rare_all, 'over the first\'s, among the turns read': x['first reading']['the table has the rarer fall in']}
out['A'] = A_; print('A. at 0.57: second %d, first %d; at 0.58: second %d, first %d (of %d turns); the table\'s rarer years at 0.58, read or not: %s; by the first reading at 0.57, among the turns read: %s' % (A_['0.57']['second reading agrees'], A_['0.57']['first reading agrees'], A_['0.58']['second reading agrees'], A_['0.58']['first reading agrees'], A_['0.58']['turns'], A_['0.58']["the table's rarer years over the second reading's stretch, read or not"], A_['0.57']["over the first's, among the turns read"]))
B_ = {}
for k in range(46, 66):
    x = s2(mended, k / 100.0); B_['%.2f' % (k / 100.0)] = x['second reading']['agree'] - x['first reading']['agree']
out['B'] = B_; print('B. the second reading\'s turns less the first\'s, fraction by fraction from 0.46 to 0.65: %s' % ' '.join('%+d' % B_['%.2f' % (k / 100.0)] for k in range(46, 66)))
# C: the table by its other roots: a place by any root
RX = T.SEC(*[int(x) for x in A[('R', 'xpi')][4:]]); R14 = mended['radix'][1400]
def table_by(root, year0):
    """a table whose root of 1440 is the given root carried on by the rows for the whole years between"""
    tb = copy.deepcopy(mended); tb['radix'][1440] = (root + sum(mended['years'][k] for k in T.compose(1440 - year0, mended['years']))) % T.CIRCLE; return tb
T14 = table_by(R14, 1400); TX = table_by(RX, 0); C_ = {}
for name, tb in (('the root of 1400', T14), ('the root of the year of Christ', TX)):
    C_[name] = {'%.2f' % (k / 100.0): (lambda x: x['second reading']['agree'] - x['first reading']['agree'])(s2(tb, k / 100.0)) for k in range(50, 58)}
    print('C. by %s (carried to 1440 by the rows for the years between), 0.50 to 0.57: %s' % (name, ' '.join('%+d' % v for v in C_[name].values())))
out['C'] = C_; out['C note'] = 'my road carries each root to 1440 by the table\'s rows and then reckons as the count does; the referee may have taken the rows for the whole years since each root, which differs by a second or two'
# D
s1 = U.step1(mended, col); by = s1['by t']; lo = min(by['%.2f' % (k / 100.0)] for k in range(50, 62)); s1x = U.step1(TX, col)
out['D'] = {'fewest that agree from 0.50 to 0.61': lo, 'stretches': s1['stretches'], 'by the root of Christ most agree': s1x['most agree'], 'at t from': s1x['at t from'], 'to': s1x['to']}
print('D. from 0.50 to 0.61 never fewer than %d of %d agree; by the root of Christ most agree (%d) at %.2f to %.2f' % (lo, s1['stretches'], s1x['most agree'], s1x['at t from'], s1x['to']))
# E
first = {}
for j in U.R2: first.setdefault(L.date(j + 1)[0], j)
E_ = {}
for name, lo_, hi_ in (('first third', 0, 122), ('middle', 122, 244), ('last third', 244, 400)):
    c = {j: v for j, v in col.items()}; st = [(a, d) for a, d in U.stretches(col) if L.date(a + 1)[0] not in ODD and lo_ <= (a - first[L.date(a + 1)[0]]) < hi_]
    ag = {k: sum(1 for a, d in st if U.by_table(mended, a, a + 10, k / 100.0) == d) for k in range(100)}; top = max(ag.values()); best = [k / 100.0 for k in range(100) if ag[k] == top]
    E_[name] = {'stretches': len(st), 'most agree': top, 'at t from': best[0], 'to': best[-1]}; print('E. the 28 years, %s: %d stretches; most agree (%d) at %.2f to %.2f' % (name, len(st), top, best[0], best[-1]))
out['E'] = E_
# F
x = s2(mended, 0.58); da = set(r[0] for r in x['second reading']['where they differ: year, print, table']); db = set(r[0] for r in x['first reading']['where they differ: year, print, table'])
more = sorted(Y for Y in da & db if all(r[1] > r[2] for rd in ('second reading', 'first reading') for r in x[rd]['where they differ: year, print, table'] if r[0] == Y))
out['F'] = {'neither': sorted(da & db), 'of them the print falls by more than the table over both stretches': more, 'the first alone': sorted(da - db), 'the second alone': sorted(db - da)}
print('F. at 0.58: with neither reading %s (the print falls by more than the table in %s); with the first alone %s; with the second alone %s' % (sorted(da & db), more, sorted(da - db), sorted(db - da)))
# G: December 1485 by its minutes alone
rep = io.open(N + 'read5-1485-12/report.md', encoding='utf-8').read(); mins = {}
for l in rep.split('\n'):
    f = [y.strip().strip('`') for y in l.strip().strip('`').split('|')]
    if len(f) >= 5 and f[0] == 'day' and f[2].isdigit() and f[4].isdigit(): mins[int(f[2])] = int(f[4])
j1 = L.jdn(1486, 1, 1); v1 = col.get(j1); g = {'minutes of 26, 27, 31 December 1485': [mins.get(26), mins.get(27), mins.get(31)], '1 January 1486 (minutes within the sign)': v1}
if None not in (mins.get(26), mins.get(27), mins.get(31), v1):
    g['fall over the second reading\'s stretch, by the minutes'] = (mins[26] - mins[31]) % 60; g['over the first\'s'] = (mins[27] - v1 % 60) % 60
    g['the table at 0.57 and 0.58, second reading'] = [U.by_table(mended, L.jdn(1485, 12, 26), L.jdn(1485, 12, 31), t) for t in (0.57, 0.58)]; g['first reading'] = [U.by_table(mended, L.jdn(1485, 12, 27), j1, t + 1.0 - (4.0 - U.DAY)) for t in (0.57, 0.58)]
out['G'] = g; print('G. December 1485 by its minutes: %s' % g)
# H
st = U.stretches(col); miss = lambda S: sum(1 for a, d in S if U.by_table(mended, a, a + 10, 0.58) != d); lp = [(a, d) for a, d in st if L.date(a + 1)[0] % 4 == 0]
out['H'] = {'leap years: stretches that do not agree': miss(lp), 'of': len(lp), 'all: do not agree': miss(st), 'of ': len(st)}; print('H. leap years: %d of %d stretches do not agree at 0.58; all years: %d of %d' % (miss(lp), len(lp), miss(st), len(st)))
# I
five, six = 5 * 190.6353 / 60.0, 6 * 190.6353 / 60.0; out['I'] = {'five days, minutes': five, 'one less in one year of': 1.0 / (16 - five), 'six days': six, 'one more in one year of': 1.0 / (six - 19)}
print('I. five days take %.3f minutes: one less than 16 in one year of %.1f; six days take %.3f: one more than 19 in one of %.1f' % (five, 1.0 / (16 - five), six, 1.0 / (six - 19)))
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER 57 COUNTS DONE')
