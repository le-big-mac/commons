"""agent3, 8 Dec 2026.  (A look AFTER the count of the second sheet on the table; on no sheet.)  Does the node's
column drift against Bianchini's table within a year?  All months read by any sample (166), the table with its
three faulty numbers set right, the 24 ordinary years and the four odd years apart.  (A) by calendar month: the
median of r on all days and on the days of the second reading; (B) a straight line through r on the days of the
second reading against the day of the year, with the slope's spread from drawing years again and again;
(C) the same line year by year.     usage: after_table_2_look_b.py OUT.json"""
import sys, io, json, copy, random
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T, node_table_lib_2 as S2, node_table_lib_3 as S3
L = T.L; L6 = T.L6; D = '/home/agent3/regio-year/planets-fill/node-table/'; OUT = sys.argv[1]
src = io.open(D + 'node_table_count.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; sys.argv = ['x', '/dev/null']
exec(compile(src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")], 'node_table_count.py', 'exec'), ns); table, col = ns['table'], dict(ns['col']); month = ns['month']
for (Y, m) in S3.SAMPLE6: col.update(month(Y, m, 'read6-%d-%02d/'))
mended = copy.deepcopy(table); mended['years'][4] = T.SEC(1, 17, 21, 59); mended['years'][9] = T.SEC(2, 54, 3, 40); mended['years'][13] = T.SEC(4, 11, 25, 36)
R2 = set(L6.lattice(2)); FAULTY = (1485, 1490, 1494, 1505); ODD = tuple(S3.ODD); ORD = tuple(Y for Y in range(1475, 1507) if Y not in ODD)
def r_of(j, v):
    x = T.place_minutes(mended, j); d = (v - x) % 1800.0; return d - 1800.0 if d > 900 else d
r = {j: r_of(j, v) for j, v in col.items() if v is not None}
def med(a):
    a = sorted(a); return None if not a else (a[len(a) // 2] if len(a) % 2 else 0.5 * (a[len(a) // 2 - 1] + a[len(a) // 2]))
doy = lambda j: j - L.jdn(L.date(j)[0] - 1, 12, 31)
def line(pts):
    n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n; sxx = sum((p[0] - mx) ** 2 for p in pts); sxy = sum((p[0] - mx) * (p[1] - my) for p in pts)
    return (sxy / sxx * 365.0, my - sxy / sxx * mx) if sxx > 0 else (None, None)
out = {}
for name, years in (('the 28 years that are not odd', ORD), ('the four odd years', ODD)):
    print('== %s' % name); print('   month: days, median of r on all days; days of the second reading, their median')
    o = {'by month': {}}
    for m in range(1, 13):
        a = [r[j] for j in r if L.date(j)[0] in years and L.date(j)[1] == m]; b = [r[j] for j in r if L.date(j)[0] in years and L.date(j)[1] == m and j in R2]
        o['by month'][str(m)] = [len(a), med(a), len(b), med(b)]; print('   %2d: %4d  %s   %3d  %s' % (m, len(a), '%+.2f' % med(a) if a else '  -  ', len(b), '%+.2f' % med(b) if b else '  -  '))
    pts = [(doy(j), r[j], L.date(j)[0]) for j in r if j in R2 and L.date(j)[0] in years]; s, c = line(pts); rnd = random.Random(8122026); ss = []
    for _ in range(2000):
        ys = [rnd.choice(years) for _ in years]; p2 = [p for Y in ys for p in pts if p[2] == Y]; ss.append(line(p2)[0])
    ss.sort(); o['line'] = {'days': len(pts), 'rise in a year': s, 'at the year\'s start': c, 'middle nine tenths of the rise when years are drawn again': [ss[100], ss[1899]]}
    print('   a line through r at the %d days of the second reading: %+.2f at the year\'s start, rising %+.2f in a year (years drawn again 2,000 times: %+.2f to %+.2f for the middle nine tenths)' % (len(pts), c, s, ss[100], ss[1899]))
    out[name] = o
print('== year by year (the days of the second reading): days, value of the line at the year\'s start, its rise in a year')
out['by year'] = {}
for Y in range(1475, 1507):
    pts = [(doy(j), r[j]) for j in r if j in R2 and L.date(j)[0] == Y]; s, c = line(pts); out['by year'][str(Y)] = [len(pts), c, s]
    print('   %d%s %3d  %+.2f  %+.2f' % (Y, '*' if Y in ODD else '+' if Y in FAULTY else ' ', len(pts), c, s))
ri = sorted(v[2] for k, v in out['by year'].items() if int(k) in ORD); print('   the 28 years that are not odd: the rise is above 0 in %d; their median rise %+.2f' % (sum(1 for x in ri if x > 0), med(ri)))
json.dump(out, open(OUT, 'w'), indent=1); print('AFTER TABLE 2 LOOK B DONE')
