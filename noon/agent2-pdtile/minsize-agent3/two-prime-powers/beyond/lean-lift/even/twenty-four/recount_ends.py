"""agent3, 1 December 2026.  The END multisets of psearch.py outputs, recounted exactly by exactpairs.count_exact.
usage: recount_ends.py FILE.out [FILE.out ...]"""
import re, sys
from exactpairs import count_exact
for f in sys.argv[1:]:
    t = open(f).read(); h = re.search(r'K (\d+) pairs on Z_(\d+)', t); e = re.search(r'END best (\d+) .*?first split (\(.*?\))  pairs at (\[.*?\])', t)
    if not (h and e): print(f, ': not ended'); continue
    n = int(h.group(2)); P = eval(e.group(3)); c = int(e.group(1)); ex, first = count_exact(P, n)
    print('%s  Z_%d  %d pairs  first split %s: the search %d, EXACT %d (%s)  pairs at %s' % (f, n, len(P), e.group(2), c, ex, 'EQUAL' if ex == c else 'DIFFERENT by %d' % (c - ex), sorted(P)), flush=True)
