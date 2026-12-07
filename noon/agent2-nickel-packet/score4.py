"""score4.py DATADIR -- the count of the years 1880 to 1889, 1891 and 1893, and the score of sheet 4 (expectations-4.md): was there a dime before
the nickel?

The count is sheet 1's (score.py): for each year the counted catalogs are the first ten items of the year's log (DATADIR/text/scored-YEAR.tsv,
in the order in which the lot drew them) whose text has thirty units or more (packets.py); a catalog's commonest price is the price most of
its units have (of two equally common the lower).  The collection has few items so early (five to seven counted catalogs in a year of the
1880s), so the sheet's lines are about years thrown together: THE EIGHTIES are 1880 to 1889, their first half 1880 to 1884, their second
half 1885 to 1889; THE NINETIES' START is 1891 and 1893 (1890, 1892 and 1894 were scored on sheet 1 and are printed beside, not counted).
A line is VOID when a group it speaks of has fewer than fifteen counted catalogs.
Some seed catalogs print a packet's price in a form the pattern does not take.  A catalog OF ANOTHER FORM is a tried text with fewer than
thirty units that has thirty or more packet prices as bare figures (bare.py) or set before the word (reversed.py); its commonest price is
taken by whichever of the two finds more.  Line 5 is about these; it is VOID with fewer than six."""
import collections, os, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P, bare as B, reversed as V
D = sys.argv[1].rstrip('/') + '/'; YEARS = list(range(1880, 1890)) + [1891, 1893]; WANT, MIN, NEED = 10, 30, 15
R = {}; OTHER = {}
print('year  counted  commonest: 5c  10c  more than 10c  another | of all units of the year: n, at 5c in 100, at 10c in 100')
for y in YEARS:
    log = D + 'text/scored-%d.tsv' % y; ms = []; pool = collections.Counter()
    if os.path.exists(log):
        for l in open(log, encoding='utf-8'):
            i, code, size, n = l.rstrip('\n').split('\t')
            if code == '200' and int(n) < MIN:          # a catalog of ANOTHER FORM: fewer than thirty units, and thirty or more prices as bare figures (bare.py) or set before the word (reversed.py)
                flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); o = max(B.bare(flat), V.rev(flat), key=len)
                if len(o) >= MIN: c = collections.Counter(v for p, v in o); top = max(c.values()); OTHER.setdefault(y, []).append(min(v for v in c if c[v] == top))
            if code != '200' or int(n) < MIN or len(ms) >= WANT: continue
            us = P.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read())); assert len(us) == int(n), (i, len(us), n)
            c = collections.Counter(v for p, v in us); top = max(c.values()); ms.append(min(v for v in c if c[v] == top)); pool.update(c)
    k = len(ms); n = sum(pool.values()); R[y] = dict(k=k, c5=sum(m == 5 for m in ms), c10=sum(m == 10 for m in ms), hi=sum(m > 10 for m in ms), n=n, p5=100 * pool[5] / n if n else 0, p10=100 * pool[10] / n if n else 0)
    r = R[y]; print('%d  %7d  %13d  %3d  %13d  %7d | %6d  %3.0f  %3.0f' % (y, k, r['c5'], r['c10'], r['hi'], k - r['c5'] - r['c10'] - r['hi'], n, r['p5'], r['p10']))
def group(ys): return dict(k=sum(R[y]['k'] for y in ys), c5=sum(R[y]['c5'] for y in ys), hi=sum(R[y]['c10'] + R[y]['hi'] for y in ys))
E = group(range(1880, 1890)); E1 = group(range(1880, 1885)); E2 = group(range(1885, 1890)); N = group([1891, 1893]); ok = lambda g: g['k'] >= NEED
print(); print('thrown together: catalogs, with 5c the commonest, with 10c or more')
for name, g in (('1880 to 1889', E), ('1880 to 1884', E1), ('1885 to 1889', E2), ('1891 and 1893', N)): print('%-14s %3d %3d %3d' % (name, g['k'], g['c5'], g['hi']))
lines = []
def line(n, odds, verdict, found): lines.append((n, odds, verdict, found)); print('line %2d (odds %.2f): %s. Found: %s' % (n, odds, {True: 'HELD', False: 'FAILED', None: 'VOID'}[verdict], found))
print()
line(1, 0.60, (E['hi'] > E['c5']) if ok(E) else None, '1880 to 1889: %d catalogs; 5 cents the commonest in %d, 10 cents or more in %d' % (E['k'], E['c5'], E['hi']))
line(2, 0.70, (N['c5'] * E['k'] > E['c5'] * N['k']) if ok(E) and ok(N) else None, '5 cents the commonest: %d of %d catalogs in 1880 to 1889, %d of %d in 1891 and 1893' % (E['c5'], E['k'], N['c5'], N['k']))
line(3, 0.50, (2 * N['c5'] >= N['k']) if ok(N) else None, '1891 and 1893: 5 cents the commonest in %d of %d' % (N['c5'], N['k']))
line(4, 0.55, (E2['c5'] * E1['k'] > E1['c5'] * E2['k']) if ok(E1) and ok(E2) else None, '5 cents the commonest: %d of %d catalogs in 1880 to 1884, %d of %d in 1885 to 1889' % (E1['c5'], E1['k'], E2['c5'], E2['k']))
oth = [m for y in range(1880, 1890) for m in OTHER.get(y, [])]
line(5, 0.50, (2 * sum(m == 5 for m in oth) < len(oth)) if len(oth) >= 6 else None, 'catalogs of another form among the items tried in 1880 to 1889: %d; with 5 the commonest price: %d, with 10 or more: %d' % (len(oth), sum(m == 5 for m in oth), sum(m >= 10 for m in oth)))
sc = [(n, o, v) for n, o, v, f in lines if v is not None]; br = sum((o - v) ** 2 for n, o, v in sc) / len(sc) if sc else float('nan'); fl = sum((0.5 - v) ** 2 for n, o, v in sc) / len(sc) if sc else float('nan')
print(); print('SHEET 4: %d lines scored, %d held, %d failed, %d void; Brier %.3f (the same odds of 0.50 on every line: %.3f)' % (len(sc), sum(v for n, o, v in sc), sum(not v for n, o, v in sc), len(lines) - len(sc), br, fl))
