"""looks2.py TABLE2.tsv -- looks at the wider rule's table after the second sheet was scored; none of them is a sealed line.
1. each group by span of years: how many, the median age, the quartiles, the shares at most 2 days and 7 days or more (ages 0 to 60; New Orleans 0 to 30)
2. the same for England's two kinds apart, and its datelines in capitals and first on a line apart
3. the null: rows dated after their issue, by group
4. England after the cable, by decade: the old ones (7 days or more) and where they are dated from"""
import csv, sys, collections
R = list(csv.DictReader(open(sys.argv[1], encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
for r in R: r['age'] = int(r['age']); r['y'] = int(r['issue'][:4])
TOP = {'ENG': 60, 'SF': 60, 'NO': 30}; NAME = {'ENG': 'England', 'SF': 'San Francisco', 'NO': 'New Orleans'}
def q(a, f): a = sorted(a); return a[min(len(a) - 1, int(f * len(a)))] if a else None
def med(a): a = sorted(a); n = len(a); return None if not n else (a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2)
def say(rows): a = [r['age'] for r in rows]; return '%4d  median %-5s quartiles %2s and %2s   at most 2 days: %3.0f in 100   7 days or more: %3.0f in 100' % (len(a), med(a), q(a, 0.25), q(a, 0.75), 100 * sum(x <= 2 for x in a) / len(a), 100 * sum(x >= 7 for x in a) / len(a)) if a else '   0'
SPANS = [(1842, 1849), (1850, 1857), (1858, 1859), (1860, 1865), (1866, 1866), (1867, 1870), (1871, 1879), (1880, 1889), (1890, 1899), (1900, 1914)]
print('LOOK 1. Each group by span of years (all kinds)')
for g in ('ENG', 'SF', 'NO'):
    for y0, y1 in SPANS: print('  %-13s %d-%d: %s' % (NAME[g], y0, y1, say([r for r in R if r['group'] == g and y0 <= r['y'] <= y1 and 0 <= r['age'] <= TOP[g]])))
print('LOOK 2. England, the kinds apart')
for label, f in [('steamer\'s dates', lambda r: r['kind'] == 'V'), ('datelines in capitals', lambda r: r['kind'] == 'D' and r['head'] == 'caps'), ('datelines first on a line', lambda r: r['kind'] == 'D' and r['head'] == 'line')]:
    for y0, y1 in SPANS: print('  %-25s %d-%d: %s' % (label, y0, y1, say([r for r in R if r['group'] == 'ENG' and f(r) and y0 <= r['y'] <= y1 and 0 <= r['age'] <= 60])))
print('LOOK 3. The null: rows dated 1 to 14 days AFTER their issue, beside those 0 to 14 days before')
for g in ('ENG', 'SF', 'NO'):
    pos = sum(1 for r in R if r['group'] == g and 0 <= r['age'] <= 14); neg = sum(1 for r in R if r['group'] == g and -14 <= r['age'] <= -1); print('  %-13s %4d aged 0 to 14; %3d dated after (%.1f in 100)' % (NAME[g], pos, neg, 100 * neg / pos if pos else 0))
print('LOOK 4. England from 1867: the ages, counted')
for y0, y1 in SPANS[5:]:
    c = collections.Counter(min(r['age'], 15) for r in R if r['group'] == 'ENG' and y0 <= r['y'] <= y1 and 0 <= r['age'] <= 60); print('  %d-%d: ' % (y0, y1) + ' '.join('%s:%d' % ('15+' if k == 15 else k, c[k]) for k in sorted(c)))
print('LOOK 5. England by single year, 1862 to 1872: how many, median, share at most 2 days')
for y in range(1862, 1873): print('  %d: %s' % (y, say([r for r in R if r['group'] == 'ENG' and r['y'] == y and 0 <= r['age'] <= 60])))
print('LOOK 6. England in 1866, issue by issue: the ages')
by = collections.defaultdict(list)
for r in R:
    if r['group'] == 'ENG' and r['y'] == 1866 and 0 <= r['age'] <= 60: by[r['issue']].append(r['age'])
for d in sorted(by): print('  %s: %s' % (d, ' '.join(str(x) for x in sorted(by[d]))))
