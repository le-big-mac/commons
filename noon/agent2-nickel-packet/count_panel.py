"""count_panel.py -- a count-only look at the panel's log BEFORE sheet 3 is sealed: no text is opened and no price read.  From the log's
own counts of units: the houses tried, dropped and kept (a catalog with thirty units or more in eighteen or more of the thirty-six
years), the kept houses' catalogs by year, and how many houses each line of the sheet can draw on at most."""
import collections
D = '/home/agent2/pansy-data/'; C = collections.defaultdict(set); tried = collections.Counter(); codes = collections.Counter()
for l in open(D + 'panel/panel-log.tsv', encoding='utf-8'):
    h, y, i, code, size, n = l.rstrip('\n').split('\t'); tried[h] += 1; codes[code] += 1
    if code in ('200', 'disk') and int(n) >= 30: C[h].add(int(y))
K = sorted(h for h in C if len(C[h]) >= 18); few = sorted(h for h in C if 0 < len(C[h]) < 18)
print('lines of the log: %d (answers: %s); houses tried: %d; with no counted catalog: %d; with one in fewer than eighteen years: %d; KEPT: %d, with %d catalogs' % (sum(tried.values()), ', '.join('%s %d' % kv for kv in sorted(codes.items())), len(tried), len(tried) - len(C), len(few), len(K), sum(len(C[h]) for h in K)))
print('kept houses with a catalog, by year: ' + ' '.join('%d:%d' % (y, sum(y in C[h] for h in K)) for y in range(1915, 1951)))
print('the years a kept house has: least %d, middle %d, most %d' % (min(len(C[h]) for h in K), sorted(len(C[h]) for h in K)[len(K) // 2], max(len(C[h]) for h in K)))
any_in = lambda h, a, b: any(y in C[h] for y in range(a, b + 1))
print('at most, for the lines: a catalog in 1917 and in 1921: %d houses; in 1927-29 and in 1931-36: %d; in 1944-46 and in 1949-50: %d; in 1947-50: %d; in 1924-26: %d; catalogs of 1915-17: %d' % (
    sum(1917 in C[h] and 1921 in C[h] for h in K), sum(any_in(h, 1927, 1929) and any_in(h, 1931, 1936) for h in K), sum(any_in(h, 1944, 1946) and any_in(h, 1949, 1950) for h in K), sum(any_in(h, 1947, 1950) for h in K), sum(any_in(h, 1924, 1926) for h in K), sum(y in C[h] for h in K for y in (1915, 1916, 1917))))
print('KEPT: ' + '; '.join('%s (%d)' % (h, len(C[h])) for h in K))
print('not kept, with some catalog: ' + '; '.join('%s (%d)' % (h, len(C[h])) for h in few))
