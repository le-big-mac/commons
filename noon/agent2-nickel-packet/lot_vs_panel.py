"""lot_vs_panel.py -- a look made after the scores: why does the lot (ten catalogs a year, any house) show fewer catalogs with five cents
in 1920 to 1924 than the houses followed year by year?  (1) The lot's catalogs of 1916 to 1930, split by whether their house is one of
the sixty-six kept houses: how many of each kind, and in how many five cents is the commonest price.  (2) The same years of the panel,
for the even years only, as the lot has them.  (3) Of the houses the panel's fetch tried and did not keep because they have no catalog
with thirty units: how many have "Nurser", "Orchard" or "Gardens" in their names."""
import collections, json, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P, panel
D = '/home/agent2/pansy-data/'; C, tried, K = panel.read(D); ROLE = re.compile(r'(?:,\s*(?:author|creator|issuing body|publisher|distributor|compiler|editor)\.?)+\s*$')
print('year | the lot: catalogs of kept houses, with 5c the commonest | the lot: catalogs of other houses, with 5c the commonest | the panel that year: houses, with 5c the commonest')
T = collections.Counter()
for y in range(1916, 1931, 2):
    rec = {}
    for d in json.load(open(D + 'lists-c/list-%d.json' % y, encoding='utf-8')): c = d.get('creator'); rec[d['identifier']] = ROLE.sub('', c[0] if isinstance(c, list) else c or '').strip()
    a = [0, 0, 0, 0]; k = 0
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
        i, code, size, n = l.rstrip('\n').split('\t')
        if code != '200' or int(n) < 30 or k >= 10: continue
        k += 1; c = collections.Counter(v for p, v in P.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()))); top = max(c.values()); m = min(v for v in c if c[v] == top); kept = rec.get(i) in K
        a[0 if kept else 2] += 1; a[1 if kept else 3] += m == 5
    pk = sum(y in C[h] for h in K); pn = sum(y in C[h] and C[h][y]['mode'] == 5 for h in K)
    print('%d | %d %d | %d %d | %d %d' % (y, a[0], a[1], a[2], a[3], pk, pn))
    if 1920 <= y <= 1924: T['kept'] += a[0]; T['kept5'] += a[1]; T['other'] += a[2]; T['other5'] += a[3]; T['pk'] += pk; T['pn'] += pn
print('1920, 1922 and 1924 together: the lot\'s catalogs of kept houses %d, with 5c the commonest %d; of other houses %d, with 5c the commonest %d; the panel in those three years: %d catalogs, with 5c the commonest %d' % (T['kept'], T['kept5'], T['other'], T['other5'], T['pk'], T['pn']))
none = sorted(h for h in tried if h not in C or not C[h]); nur = [h for h in none if re.search(r'(?i)nurser|orchard|gardens', h)]
print('houses tried with no counted catalog: %d; with Nurser, Orchard or Gardens in the name: %d; the others: %s' % (len(none), len(nur), '; '.join(h for h in none if h not in nur)))
