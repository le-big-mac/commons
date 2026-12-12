# byratio.py : an UNSEALED look (made after the first boxes of the sheet had ended and suggested it):
# are bars with more than one winning first bite rarer the longer the bar is for its number of rows?
# For bars of 6 rows or more (regions old, new and grey): the bars and the multi bars by how many times
# longer than tall the bar is; and, for each number of rows, the widest multi bar against the widest bar counted.
# usage: byratio.py CENSUS.tsv
import sys
bars = {}
for k, line in enumerate(open(sys.argv[1])):
    if k == 0:
        continue
    a, b, reg, copies, cnt, where = line.rstrip('\n').split('\t')
    a, b, cnt = int(a), int(b), int(cnt)
    if a >= 6 and reg in ('old', 'new', 'grey'):
        bars[(a, b)] = cnt
EDGES = [1, 1.5, 2, 3, 4, 6, 10, 1e9]
print('columns for each row       bars   with more than one   of 100')
for lo, hi in zip(EDGES[:-1], EDGES[1:]):
    ks = [k for k in bars if lo <= k[1] / k[0] < hi]
    m = sum(1 for k in ks if bars[k] > 1)
    print('%4.1f to %-12s %8d %12d %14s' % (lo, ('under %.1f' % hi) if hi < 1e8 else 'the widest', len(ks), m, ('%.1f' % (100 * m / len(ks))) if ks else '-'))
print()
print('rows   counted to   bars   multi   the widest multi bar   bars wider than it, all with one winning bite')
for a in sorted(set(k[0] for k in bars)):
    bs = sorted(b for (aa, b) in bars if aa == a)
    ms = [b for b in bs if bars[(a, b)] > 1]
    widest = max(ms) if ms else None
    print('%4d %10d %8d %6d %12s %30s' % (a, bs[-1], len(bs), len(ms), widest if widest else '-', sum(1 for b in bs if b > widest) if widest else len(bs)))
