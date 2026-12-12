# interlock.py : how well the rows' winning bites keep out of each other's way.
# For bars of a rows: the share of widths at which each row (2..a) holds a winning bite; and what would come of it
# if the rows were lit independently of each other with those shares: the share of bars with no winning bite
# (which cannot be: Gale), with exactly one, with two or more.  Beside it what the census has.
# usage: interlock.py CENSUS.tsv ROWS [REGIONS]      REGIONS default "proved,old,new"
import sys
from itertools import product

def main():
    path, a = sys.argv[1], int(sys.argv[2])
    regions = set((sys.argv[3] if len(sys.argv) > 3 else 'proved,old,new').split(','))
    bars = {}
    for k, line in enumerate(open(path)):
        if k == 0:
            continue
        aa, b, reg, copies, cnt, where = line.rstrip('\n').split('\t')
        if int(aa) == a and reg in regions:
            bars[int(b)] = [tuple(map(int, x.split(','))) for x in where.split()]
    n = len(bars)
    share = {}
    for i in range(2, a + 1):
        share[i] = sum(1 for b in bars if any(c[0] == i for c in bars[b])) / n
    p0 = p1 = 0.0
    rows = list(range(2, a + 1))
    none = 1.0
    for i in rows:
        none *= 1 - share[i]
    one = sum(share[i] * none / (1 - share[i]) for i in rows if share[i] < 1)
    more = 1 - none - one
    have = [sum(1 for b in bars if len(bars[b]) == k) for k in (0, 1)]
    have_more = sum(1 for b in bars if len(bars[b]) > 1)
    print('%d rows, %d bars (columns %d to %d; regions %s)' % (a, n, min(bars), max(bars), ','.join(sorted(regions))))
    print('  shares of bars with a winning bite in row 2..%d: %s; their sum %.4f' % (a, ' '.join('%.4f' % share[i] for i in rows), sum(share.values())))
    print('  if the rows were lit independently: no winning bite on %.1f bars, exactly one on %.1f, two or more on %.1f' % (none * n, one * n, more * n))
    print('  the census: no winning bite on %d bars, exactly one on %d, two or more on %d' % (have[0], have[1], have_more))

main()
