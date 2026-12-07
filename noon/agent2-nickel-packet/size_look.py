"""size_look.py -- a look made after the score: does the picture hang on WHICH catalogs the lot drew?  In 1890 three of the ten counted
catalogs are rose and flower lists, where ten cents was the usual packet.  Here the years' counts are made again (a) for the catalogs
with 150 units or more (the general seed catalogs), and (b) for all units of a year thrown together, whatever catalog they stand in."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'
print('year | catalogs counted, with 5c the commonest, with 10c or more | of them with 150 units or more: n, 5c, 10c or more | all units of the year: n, at 5c in 100, at 10c in 100, at 15c or more in 100, under 5c in 100')
for y in range(1890, 1951, 2):
    cats = []; pool = collections.Counter()
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
        i, code, size, n = l.rstrip('\n').split('\t')
        if code != '200' or int(n) < 30 or len(cats) >= 10: continue
        us = P.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read())); c = collections.Counter(v for p, v in us); top = max(c.values()); cats.append((len(us), min(v for v in c if c[v] == top))); pool.update(c)
    big = [m for n, m in cats if n >= 150]; N = sum(pool.values())
    print('%d | %2d %2d %2d | %2d %2d %2d | %6d %3.0f %3.0f %3.0f %3.0f' % (y, len(cats), sum(m == 5 for n, m in cats), sum(m >= 10 for n, m in cats), len(big), sum(m == 5 for m in big), sum(m >= 10 for m in big), N, 100 * pool[5] / N, 100 * pool[10] / N, 100 * sum(v for k, v in pool.items() if k >= 15) / N, 100 * sum(v for k, v in pool.items() if k < 5) / N))
