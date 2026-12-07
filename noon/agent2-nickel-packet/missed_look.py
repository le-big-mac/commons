"""missed_look.py -- a count-only look: which seed catalogs does the pattern NOT count?  A text with fewer than thirty units does not count.
Some of these are seed catalogs all the same, whose packet prices stand in a form the pattern does not take (columns of bare figures,
"Pkt. 5 Oz. 15"; prices in dollars and cents, ".05"; garbled text).  Here, for the tried texts of each span of years: how many counted;
and of those that did not, how many have the word "pkt" or "packet" at sixty places or more (seed catalogs by that sign)."""
import os, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'
SPANS = (('1880-1889', list(range(1880, 1890))), ('1890-1898', list(range(1890, 1899, 2)) + [1891, 1893]), ('1900-1918', list(range(1900, 1919, 2))), ('1920-1936', list(range(1920, 1937, 2))), ('1938-1950', list(range(1938, 1951, 2))))
print('years | texts tried | counted (thirty units or more) | not counted, with the word at sixty places or more | those, beside the counted, in 100')
for name, ys in SPANS:
    t = c = miss = 0
    for y in ys:
        f = D + 'text/scored-%d.tsv' % y
        if not os.path.exists(f): continue
        for l in open(f, encoding='utf-8'):
            i, code, size, n = l.rstrip('\n').split('\t')
            if code != '200': continue
            t += 1
            if int(n) >= 30: c += 1; continue
            flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read())
            k = sum(1 for m in P.PK.finditer(flat) if not P.NUMWORD.search(flat[max(0, m.start() - 22):m.start()].rstrip(' -')))
            miss += k >= 60
    print('%s | %4d | %3d | %3d | %3.0f' % (name, t, c, miss, 100 * miss / max(1, c + miss)))
