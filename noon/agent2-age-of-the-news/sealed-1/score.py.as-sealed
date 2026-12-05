"""score.py DATELINES.tsv -- the sealed sheet's lines, each by its letter, from the table that extract.py writes for the three groups ENG (London,
Liverpool), SF (San Francisco) and NO (New Orleans).  Only datelines that stand in CAPITALS and have shape p or d count; an age counts when it
is from 0 to 60 days (New Orleans: 0 to 30), but for line 16, which is about the ages that cannot be.  A statistic of fewer datelines than
its line's least number is VOID.  The median of an even number is the mean of the middle two.  Prints one line for each expectation (HELD,
FAILED or VOID) and a last line beginning SCORE."""
import csv, sys
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE) if r['head'] == 'caps' and r['shape'] in ('p', 'd')]
for r in R: r['age'] = int(r['age']); r['y'] = int(r['issue'][:4])
TOP = {'ENG': 60, 'SF': 60, 'NO': 30}
def ages(g, y0, y1, d0=None, d1=None): return sorted(r['age'] for r in R if r['group'] == g and y0 <= r['y'] <= y1 and 0 <= r['age'] <= TOP[g] and (d0 is None or d0 <= r['issue'] <= d1))
def med(a): n = len(a); return None if not n else (a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2)
def share(a, f): return sum(1 for x in a if f(x)) / len(a) if a else None
def first_year(g, lim, least, y0, y1):
    for y in range(y0, y1 + 1):
        a = ages(g, y, y)
        if len(a) >= least and share(a, lambda x: x <= lim) > 0.5: return y
    return None
ODDS = [0.75, 0.60, 0.55, 0.65, 0.70, 0.75, 0.55, 0.60, 0.80, 0.60, 0.55, 0.75, 0.70, 0.50, 0.55, 0.70, 0.60, 0.60]; out = []
def line(i, least, a_list, test, say):
    if any(len(a) < least for a in a_list): out.append((i, None, 'too few datelines (%s; at least %d wanted)' % (', '.join(str(len(a)) for a in a_list), least)))
    else: out.append((i, bool(test()), say()))
E1, E2, E3, E4 = ages('ENG', 1842, 1848), ages('ENG', 1850, 1857), ages('ENG', 1860, 1865), ages('ENG', 1867, 1870)
line(1, 15, [E2], lambda: 10 <= med(E2) <= 16, lambda: 'England 1850-1857: %d datelines, median age %s days' % (len(E2), med(E2)))
line(2, 15, [E1, E2], lambda: med(E1) - med(E2) >= 2, lambda: 'England 1842-1848: %d datelines, median %s; 1850-1857: median %s' % (len(E1), med(E1), med(E2)))
line(3, 15, [E2, E3], lambda: med(E2) - med(E3) >= 1, lambda: 'England 1860-1865: %d datelines, median %s; 1850-1857: median %s' % (len(E3), med(E3), med(E2)))
line(4, 15, [E4], lambda: share(E4, lambda x: x <= 2) > 0.5, lambda: 'England 1867-1870: %d datelines, %.0f in 100 at most 2 days old' % (len(E4), 100 * share(E4, lambda x: x <= 2)))
line(5, 15, [E4], lambda: share(E4, lambda x: x >= 8) >= 0.1, lambda: 'England 1867-1870: %.0f in 100 are 8 days old or more' % (100 * share(E4, lambda x: x >= 8)))
L = ages('ENG', 1900, 1914); line(6, 15, [L], lambda: share(L, lambda x: x <= 2) >= 0.8, lambda: 'England 1900-1914: %d datelines, %.0f in 100 at most 2 days old' % (len(L), 100 * share(L, lambda x: x <= 2)))
B = [(y, min(y + 4, 1914), ages('ENG', y, min(y + 4, 1914))) for y in range(1871, 1915, 5)]
line(7, 15, [b[2] for b in B], lambda: all(med(b[2]) == 1 for b in B), lambda: 'England, medians of the five-year blocks from 1871: ' + ', '.join('%d-%d: %s' % (b[0], b[1], med(b[2])) for b in B))
fy = first_year('ENG', 2, 8, 1842, 1914); out.append((8, None if fy is None else fy in (1866, 1867), 'no such year' if fy is None else 'England: the first year with over half of at least 8 datelines at most 2 days old is %d' % fy))
S1, S2 = ages('SF', 1850, 1859), ages('SF', 1862, 1869)
line(9, 8, [S1], lambda: med(S1) >= 20, lambda: 'San Francisco 1850-1859: %d datelines, median age %s days' % (len(S1), med(S1)))
line(10, 8, [S2], lambda: med(S2) <= 3, lambda: 'San Francisco 1862-1869: %d datelines, median age %s days' % (len(S2), med(S2)))
S3 = ages('SF', 1860, 1861, '1860-05-01', '1861-10-15'); line(11, 8, [S3], lambda: 8 <= med(S3) <= 16, lambda: 'San Francisco, issues of May 1860 to mid-October 1861: %d datelines, median age %s days' % (len(S3), med(S3)))
N1, N2 = ages('NO', 1842, 1847), ages('NO', 1850, 1859)
line(12, 8, [N1], lambda: med(N1) >= 6, lambda: 'New Orleans 1842-1847: %d datelines, median age %s days' % (len(N1), med(N1)))
line(13, 8, [N2], lambda: med(N2) <= 2, lambda: 'New Orleans 1850-1859: %d datelines, median age %s days' % (len(N2), med(N2)))
fy = first_year('NO', 2, 5, 1842, 1914); out.append((14, None if fy is None else fy in (1848, 1849), 'no such year' if fy is None else 'New Orleans: the first year with over half of at least 5 datelines at most 2 days old is %d' % fy))
A = ages('ENG', 1842, 1914); out.append((15, len(A) >= 1500, 'England, all years: %d datelines in capitals with an age from 0 to 60 days' % len(A)))
pos = sum(1 for r in R if r['group'] == 'ENG' and 0 <= r['age'] <= 14); neg = sum(1 for r in R if r['group'] == 'ENG' and -14 <= r['age'] <= -1)
out.append((16, None if pos < 15 else neg < 0.05 * pos, 'England: %d datelines aged 0 to 14 days; %d dated 1 to 14 days AFTER their issue (%.1f in 100)' % (pos, neg, 100 * neg / pos if pos else 0)))
C = ages('ENG', 1858, 1858); line(17, 15, [C], lambda: min(C) > 3, lambda: 'England 1858: %d datelines, the youngest %d days old' % (len(C), min(C)))
M = ages('ENG', 1880, 1889); line(18, 15, [M], lambda: share(M, lambda x: x >= 7) >= 0.05, lambda: 'England 1880-1889: %d datelines, %.0f in 100 are 7 days old or more' % (len(M), 100 * share(M, lambda x: x >= 7)))
print('datelines in capitals of shape p or d: %d (England %d, San Francisco %d, New Orleans %d)' % (len(R), sum(1 for r in R if r['group'] == 'ENG'), sum(1 for r in R if r['group'] == 'SF'), sum(1 for r in R if r['group'] == 'NO')))
held = failed = void = 0; br = od = 0.0
for i, v, what in sorted(out):
    p = ODDS[i - 1]
    if v is None: void += 1; print('line %2d  VOID    (odds %.2f)  %s' % (i, p, what)); continue
    held += 1 if v else 0; failed += 0 if v else 1; br += (p - (1.0 if v else 0.0)) ** 2; od += p; print('line %2d  %s  (odds %.2f)  %s' % (i, 'HELD  ' if v else 'FAILED', p, what))
n = held + failed; flat = sum(((od / n if n else 0) - (1.0 if v else 0.0)) ** 2 for i, v, w in out if v is not None) / n if n else 0
print('SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f (the same odds on every line would score %.3f)' % (n, held, failed, void, od / n if n else 0, br / n if n else 0, flat))
