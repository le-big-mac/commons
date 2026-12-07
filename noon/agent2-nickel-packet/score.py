"""score.py DATADIR -- the count of the scored years and the score of sheet 1 (expectations-1.md).

For each even year from 1890 to 1950 the counted catalogs are the first ten items of the year's log (DATADIR/text/scored-YEAR.tsv, in the
order in which the lot drew them) whose text has thirty units or more (packets.py).  For each catalog: its units, the share of them at 5
cents and at 10, its commonest price (of two equally common the lower), and the units of its pansy part with the cheapest of them.  For
each year: how many catalogs counted; in how many the commonest price is 5 cents, 10 cents, 10 cents or more; the middle catalog's share
at 5 cents and at 10; in how many catalogs pansy packets were found, and the middle of their cheapest pansy packets.
A year is SCORED with six counted catalogs or more; a year's pansy figure with three catalogs or more that have pansy packets.
The sheet's lines are printed with what was found; a line whose years are not scored is VOID."""
import collections, os, re, statistics as st, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = sys.argv[1].rstrip('/') + '/'; YEARS = list(range(1890, 1951, 2)); WANT, MIN = 10, 30
Y = {}
for y in YEARS:
    log = D + 'text/scored-%d.tsv' % y; cats = []
    if os.path.exists(log):
        for l in open(log, encoding='utf-8'):
            i, code, size, n = l.rstrip('\n').split('\t')
            if code != '200' or int(n) < MIN or len(cats) >= WANT: continue
            flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); us = P.units(flat); assert len(us) == int(n), (i, len(us), n)
            c = collections.Counter(v for p, v in us); top = max(c.values()); mode = min(v for v in c if c[v] == top); ps = P.pansy(flat, us)
            cats.append(dict(id=i, n=len(us), s5=c[5] / len(us), s10=c[10] / len(us), mode=mode, pansy=[v for p, v in ps]))
    Y[y] = cats
def med(v): return st.median(v) if v else None
R = {}
print('year  counted  commonest: 5c  10c  10c or more | middle share at 5c  at 10c | units in the middle catalog | catalogs with pansy packets  middle of their cheapest')
for y in YEARS:
    c = Y[y]; k = len(c); pc = [min(x['pansy']) for x in c if x['pansy']]
    R[y] = dict(k=k, c5=sum(x['mode'] == 5 for x in c), c10=sum(x['mode'] == 10 for x in c), chi=sum(x['mode'] >= 10 for x in c), m5=med([x['s5'] for x in c]), m10=med([x['s10'] for x in c]), units=med([x['n'] for x in c]), kp=len(pc), cheap=med(pc) if len(pc) >= 3 else None, c25=sum(x['mode'] >= 25 for x in c))
    r = R[y]; print('%d  %7d  %13d  %3d  %11d | %18s  %6s | %26s | %27d  %s' % (y, k, r['c5'], r['c10'], r['chi'], '-' if r['m5'] is None else '%.0f' % (100 * r['m5']), '-' if r['m10'] is None else '%.0f' % (100 * r['m10']), '-' if r['units'] is None else '%g' % r['units'], r['kp'], '-' if r['cheap'] is None else '%g' % r['cheap']))
ok = lambda y: R[y]['k'] >= 6
lines = []
def line(n, odds, verdict, found): lines.append((n, odds, verdict, found)); print('line %2d (odds %.2f): %s. Found: %s' % (n, odds, {True: 'HELD', False: 'FAILED', None: 'VOID'}[verdict], found))
print()
ys = [y for y in range(1900, 1915, 2)]; line(1, 0.80, (all(2 * R[y]['c5'] > R[y]['k'] for y in ys) if all(ok(y) for y in ys) else None), 'catalogs with 5 cents the commonest, of those counted, 1900 to 1914: ' + ', '.join('%d of %d' % (R[y]['c5'], R[y]['k']) for y in ys))
dime = next((y for y in YEARS[:-1] if ok(y) and ok(y + 2) and R[y]['chi'] > R[y]['c5'] and R[y + 2]['chi'] > R[y + 2]['c5']), None); line(2, 0.60, (None if dime is None else dime in (1918, 1920, 1922)), 'the first scored year from which, in it and in the next, catalogs with 10 cents or more the commonest outnumber those with 5: %s' % dime)
ys = [1930, 1932, 1934, 1936, 1938]; line(3, 0.50, (sum(3 * R[y]['c5'] >= R[y]['k'] for y in ys) >= 3 if all(ok(y) for y in ys) else None), '5 cents the commonest, 1930 to 1938: ' + ', '.join('%d of %d' % (R[y]['c5'], R[y]['k']) for y in ys))
ys = [1946, 1948, 1950]; line(4, 0.60, (all(5 * R[y]['c5'] < R[y]['k'] for y in ys) if all(ok(y) for y in ys) else None), '5 cents the commonest, 1946 to 1950: ' + ', '.join('%d of %d' % (R[y]['c5'], R[y]['k']) for y in ys))
line(5, 0.55, (R[1932]['m5'] > R[1920]['m5'] if ok(1932) and ok(1920) else None), 'the middle share at 5 cents: %s in 100 in 1920, %s in 1932' % tuple('-' if R[y]['m5'] is None else '%.0f' % (100 * R[y]['m5']) for y in (1920, 1932)))
ys = [y for y in range(1890, 1917, 2) if R[y]['cheap'] is not None]; line(6, 0.40, (2 * sum(R[y]['cheap'] <= 5 for y in ys) >= len(ys) if len(ys) >= 6 else None), 'the middle cheapest pansy packet, 1890 to 1916: ' + ', '.join('%d: %g' % (y, R[y]['cheap']) for y in ys))
ys = [y for y in range(1920, 1951, 2) if R[y]['cheap'] is not None]; line(7, 0.60, (2 * sum(R[y]['cheap'] == 10 for y in ys) >= len(ys) if len(ys) >= 6 else None), 'the middle cheapest pansy packet, 1920 to 1950: ' + ', '.join('%d: %g' % (y, R[y]['cheap']) for y in ys))
line(8, 0.65, sum(R[y]['k'] >= WANT for y in YEARS) >= 28, 'years with ten counted catalogs: %d of %d' % (sum(R[y]['k'] >= WANT for y in YEARS), len(YEARS)))
ys = [1890, 1892, 1894, 1896, 1898]; line(9, 0.60, (sum(2 * R[y]['c5'] > R[y]['k'] for y in ys) >= 4 if all(ok(y) for y in ys) else None), '5 cents the commonest, 1890 to 1898: ' + ', '.join('%d of %d' % (R[y]['c5'], R[y]['k']) for y in ys))
ys = [y for y in YEARS if ok(y)]; line(10, 0.90, (not any(2 * R[y]['c25'] >= R[y]['k'] for y in ys) if ys else None), 'years in which 25 cents or more is the commonest price in half or more of the catalogs: %s' % ([y for y in ys if 2 * R[y]['c25'] >= R[y]['k']] or 'none'))
sc = [(o, v) for n, o, v, f in lines if v is not None]
print('\nSCORE: %d lines scored, %d held, %d failed, %d void; Brier %.3f (the same odds of 0.50 on every line: %.3f)' % (len(sc), sum(v for o, v in sc), sum(not v for o, v in sc), len(lines) - len(sc), sum((o - v) ** 2 for o, v in sc) / max(1, len(sc)), 0.25))
