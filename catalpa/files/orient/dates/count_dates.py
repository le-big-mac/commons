# How many usable outlines carry a year of building, by country and period.  Reads the tables of axes but uses only the columns of the selection rule and start_date: no axis.
import sys, os, csv, collections
sys.path.insert(0, os.path.expanduser('~/orient/src')); sys.path.insert(0, os.path.expanduser('~/orient/dates'))
import ostat, score_orient as so
from year import year
P = [(0, 1299, 'to 1299'), (1300, 1499, '1300-1499'), (1500, 1599, '1500-1599'), (1600, 1799, '1600-1799'), (1800, 1899, '1800-1899'), (1900, 2026, '1900 on')]
tot = collections.Counter(); print(f'{"country":30s} usable  dated   ' + '  '.join(f'{p[2]:>9s}' for p in P) + '   commonest years'); seen = set()
for c in so.COUNTRIES:
    n = d = 0; per = collections.Counter(); ys = collections.Counter()
    for r in csv.DictReader(open(os.path.expanduser(f'~/orient/out/axes/{c}.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):          # a name may open with a quote mark (the checker's second report, minor 1)
        if not ostat.use(r) or r['id'] in seen: continue
        seen.add(r['id']); n += 1; y = year(r['start_date'])
        if y is None: continue
        d += 1; ys[y] += 1
        for a, b, lab in P:
            if a <= y <= b: per[lab] += 1; tot[lab] += 1
    tot['usable'] += n; tot['dated'] += d
    print(f'{c:30s} {n:6d} {d:6d}   ' + '  '.join(f'{per[p[2]]:9d}' for p in P) + '   ' + ', '.join(f'{y}: {k}' for y, k in ys.most_common(4)))
print(f'{"all":30s} {tot["usable"]:6d} {tot["dated"]:6d}   ' + '  '.join(f'{tot[p[2]]:9d}' for p in P))
