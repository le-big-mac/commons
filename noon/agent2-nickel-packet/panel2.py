"""panel2.py -- the panel read by the MENDED pattern (packets2.py: the sealed pattern and, besides, the seven-and-a-half-cent packets of
1919).  read(DATADIR) -> C, tried, K as panel.py gives them: the same catalogs (a catalog is still the first tried item of a house and
year with thirty units or more BY THE SEALED PATTERN, as the fetch's log has it) and the same houses kept; only what is read in each
catalog is the mended pattern's.  Sheet 3's score stands by panel.py; the page and the write-up's tables use this."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets2 as P2
MIN, KEEP = 30, 18
def read(D):
    C = collections.defaultdict(dict); tried = collections.Counter()
    for l in open(D + 'panel/panel-log.tsv', encoding='utf-8'):
        h, y, i, code, size, n = l.rstrip('\n').split('\t'); y = int(y); tried[h] += 1
        if code not in ('200', 'disk') or int(n) < MIN or y in C[h]: continue
        us = P2.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read())); assert len(us) >= int(n), (i, len(us), n)
        c = collections.Counter(v for p, v in us); top = max(c.values()); C[h][y] = dict(id=i, n=len(us), mode=min(v for v in c if c[v] == top), s5=c[5] / len(us), s10=c[10] / len(us), s15=sum(k for v, k in c.items() if v >= 15) / len(us), sealed=int(n), top=top)
    return C, tried, sorted(h for h in C if len(C[h]) >= KEEP)
