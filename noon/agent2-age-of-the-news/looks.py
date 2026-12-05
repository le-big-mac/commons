"""looks.py DATELINES.tsv ALL.tsv -- looks made AFTER the sealed sheet was scored; none of them is a sealed line.
DATELINES.tsv is the table for the three groups; ALL.tsv the same rule run on many more places (made by the command in finish.sh).
LOOK 1  the three groups by spans of years: how many datelines in capitals, the median age, the quarter marks, the shares young and old.
LOOK 2  England by how the place stands (capitals, first on a line, mid-line) and by shape (p, d, u).
LOOK 3  the ages that cannot be (a dateline dated after its issue), beside the ages 0 to 14, by group and standing.
LOOK 4  the freshest England dateline of each issue, by span of years (how old was the LATEST news).
LOOK 5  1858, 1861 and 1866 issue by issue.
LOOK 6  where in the paper the datelines stand (by page), for a hint of what the first eight pages leave out.
LOOK 7  other places: the median age by span of years.
LOOK 8  England after the cable, year by year: the share a week old or more (the mail that the cable did not replace)."""
import collections, csv, sys
rd = lambda f: [dict(r, age=int(r['age']), y=int(r['issue'][:4]), page=int(r['page'])) for r in csv.DictReader(open(f, encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE)]
R = rd(sys.argv[1]); ALL = rd(sys.argv[2]) if len(sys.argv) > 2 else []
TOP = {'ENG': 60, 'SF': 60, 'NO': 30}; SPANS = [(1842, 1848), (1849, 1849), (1850, 1857), (1858, 1859), (1860, 1865), (1866, 1866), (1867, 1870), (1871, 1879), (1880, 1889), (1890, 1899), (1900, 1914)]
def med(a): n = len(a); return None if not n else (a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2)
def q(a, f): return None if not a else a[min(len(a) - 1, int(f * len(a)))]
caps = lambda r: r['head'] == 'caps' and r['shape'] in ('p', 'd')
def line(a): return '%4d datelines' % len(a) + ('' if not a else '; median %4s; quarter marks %2d and %2d; %3.0f in 100 at most 2 days, %3.0f in 100 a week or more' % (med(a), q(a, 0.25), q(a, 0.75), 100 * sum(1 for x in a if x <= 2) / len(a), 100 * sum(1 for x in a if x >= 7) / len(a)))
print('LOOK 1. The three groups by spans of years (in capitals, shape p or d, ages in the window).')
for g, name in (('ENG', 'London and Liverpool'), ('SF', 'San Francisco'), ('NO', 'New Orleans')):
    print('  ' + name)
    for y0, y1 in SPANS: print('    %d-%d: %s' % (y0, y1, line(sorted(r['age'] for r in R if caps(r) and r['group'] == g and y0 <= r['y'] <= y1 and 0 <= r['age'] <= TOP[g]))))
print('LOOK 2. England by how the place stands and by shape.')
for h, s, what in (('caps', 'pd', 'in capitals, shape p or d (the sheet\'s)'), ('line', 'pd', 'first on a line, not in capitals'), ('mid', 'pd', 'mid-line'), ('any', 'u', '"dates to the Nth" (shape u)')):
    print('  ' + what)
    for y0, y1 in [(1842, 1848), (1850, 1857), (1860, 1865), (1867, 1879), (1880, 1914)]: print('    %d-%d: %s' % (y0, y1, line(sorted(r['age'] for r in R if r['group'] == 'ENG' and (h == 'any' or r['head'] == h) and r['shape'] in s and y0 <= r['y'] <= y1 and 0 <= r['age'] <= 60))))
print('LOOK 3. The ages that cannot be: datelines dated 1 to 14 days AFTER their issue, beside those aged 0 to 14 days.')
for g in ('ENG', 'SF', 'NO'):
    for h in ('caps', 'line', 'mid'):
        pos = sum(1 for r in R if r['group'] == g and r['head'] == h and r['shape'] in 'pd' and 0 <= r['age'] <= 14); neg = sum(1 for r in R if r['group'] == g and r['head'] == h and r['shape'] in 'pd' and -14 <= r['age'] <= -1)
        print('    %-3s %-4s: aged 0 to 14: %5d; dated 1 to 14 days after: %4d (%.1f in 100)' % (g, h, pos, neg, 100 * neg / pos if pos else 0))
print('LOOK 4. The freshest England dateline of each issue (how old was the latest news), by spans of years.')
fresh = collections.defaultdict(list)
for r in R:
    if caps(r) and r['group'] == 'ENG' and 0 <= r['age'] <= 60: fresh[r['issue']].append(r['age'])
for y0, y1 in SPANS: a = sorted(min(v) for k, v in fresh.items() if y0 <= int(k[:4]) <= y1); print('    %d-%d: %3d issues with an England dateline; the freshest is in the middle %s days old (from %s to %s)' % (y0, y1, len(a), med(a), a[0] if a else '-', a[-1] if a else '-'))
print('LOOK 5. Issue by issue in the three years read twice a month.')
for g, y in (('ENG', 1858), ('SF', 1861), ('ENG', 1866)):
    print('  %s %d' % (g, y)); by = collections.defaultdict(list)
    for r in R:
        if caps(r) and r['group'] == g and r['y'] == y and 0 <= r['age'] <= TOP[g]: by[r['issue']].append(r['age'])
    for k in sorted(by): print('    %s: %s' % (k, ' '.join(str(x) for x in sorted(by[k]))))
print('LOOK 6. England datelines in capitals by the page they stand on, 1842-1865 and 1867-1914.')
for y0, y1 in ((1842, 1865), (1867, 1914)):
    c = collections.Counter(r['page'] for r in R if caps(r) and r['group'] == 'ENG' and y0 <= r['y'] <= y1 and 0 <= r['age'] <= 60); print('    %d-%d: %s' % (y0, y1, ', '.join('p%d %d' % (p, c[p]) for p in sorted(c))))
if ALL:
    print('LOOK 7. Other places: datelines in capitals, the median age by spans of years (a dash where fewer than 8).')
    S2 = [(1842, 1849), (1850, 1859), (1860, 1865), (1867, 1879), (1880, 1899), (1900, 1914)]; print('    %-18s' % 'place' + ''.join('%14s' % ('%d-%d' % s) for s in S2))
    for g in sorted(set(r['group'] for r in ALL)):
        cells = []
        for y0, y1 in S2:
            a = sorted(r['age'] for r in ALL if caps(r) and r['group'] == g and y0 <= r['y'] <= y1 and 0 <= r['age'] <= 90); cells.append('%14s' % ('-' if len(a) < 8 else '%s (%d)' % (med(a), len(a))))
        print('    %-18s' % g + ''.join(cells))
print('LOOK 8. England after the cable, year by year: datelines in capitals, and the share a week old or more.')
for y in range(1866, 1915):
    a = [r['age'] for r in R if caps(r) and r['group'] == 'ENG' and r['y'] == y and 0 <= r['age'] <= 60]
    if a: print('    %d: %3d datelines, %3.0f in 100 a week old or more, %3.0f in 100 at most 2 days' % (y, len(a), 100 * sum(1 for x in a if x >= 7) / len(a), 100 * sum(1 for x in a if x <= 2) / len(a)))
