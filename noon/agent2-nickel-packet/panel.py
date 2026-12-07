"""panel.py -- the panel as score3.py and the page read it.  read(DATADIR) -> C, tried, K.
C[house][year] = the house's catalog of that year: the first of its tried items of the year, in the order of the panel's log
(DATADIR/panel/panel-log.tsv: house, year, item, answer, size, units), whose text has thirty units or more (packets.py); with the item's
name, the number of its units, its commonest price (of two equally common the lower) and the shares of its units at 5 cents, at 10 cents
and at 15 cents or more.  tried[house] = how many items of the house were tried.  K = the houses KEPT: those with a catalog in KEEP or
more of the thirty-six years, by name."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
MIN, KEEP = 30, 18
def read(D):
    C = collections.defaultdict(dict); tried = collections.Counter()
    for l in open(D + 'panel/panel-log.tsv', encoding='utf-8'):
        h, y, i, code, size, n = l.rstrip('\n').split('\t'); y = int(y); tried[h] += 1
        if code not in ('200', 'disk') or int(n) < MIN or y in C[h]: continue
        us = P.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read())); assert len(us) == int(n), (i, len(us), n)
        c = collections.Counter(v for p, v in us); top = max(c.values()); C[h][y] = dict(id=i, n=len(us), mode=min(v for v in c if c[v] == top), s5=c[5] / len(us), s10=c[10] / len(us), s15=sum(k for v, k in c.items() if v >= 15) / len(us))
    return C, tried, sorted(h for h in C if len(C[h]) >= KEEP)
