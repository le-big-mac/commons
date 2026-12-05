"""score2.py TABLE.tsv -- the SECOND sheet's lines, each by its letter, from the table that extract2.py (the wider rule) writes for the three
groups ENG (London, Liverpool; words Europe, England), SF (San Francisco; word California) and NO (New Orleans).  Every row of the table
counts (kind D: a dateline in capitals or first on its line; kind V: the steamer's dates) unless the line says "the steamer's dates", which
are kind V alone.  An age counts when it is from 0 to 60 days (New Orleans: 0 to 30).  A statistic of fewer than its line's least number
is VOID.  The median of an even number is the mean of the middle two.  Prints one line for each expectation (HELD, FAILED or VOID) and a
last line beginning SCORE."""
import csv, sys
R = list(csv.DictReader(open(sys.argv[1], encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
for r in R: r['age'] = int(r['age']); r['y'] = int(r['issue'][:4])
TOP = {'ENG': 60, 'SF': 60, 'NO': 30}
def ages(g, y0, y1, d0=None, d1=None, kind=None): return sorted(r['age'] for r in R if r['group'] == g and y0 <= r['y'] <= y1 and 0 <= r['age'] <= TOP[g] and (d0 is None or d0 <= r['issue'] <= d1) and (kind is None or r['kind'] == kind))
def med(a): n = len(a); return None if not n else (a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2)
def share(a, f): return sum(1 for x in a if f(x)) / len(a) if a else None
ODDS = [0.85, 0.70, 0.50, 0.95, 0.90, 0.85, 0.65, 0.50, 0.75, 0.50, 0.70]; out = []
def line(i, least, a_list, test, say):
    if any(len(a) < least for a in a_list): out.append((i, None, 'too few (%s; at least %d wanted)' % (', '.join(str(len(a)) for a in a_list), least)))
    else: out.append((i, bool(test()), say()))
V2 = ages('ENG', 1850, 1857, kind='V'); line(1, 15, [V2], lambda: 10 <= med(V2) <= 16, lambda: 'England 1850-1857, the steamer\'s dates alone: %d, median age %s days' % (len(V2), med(V2)))
E1, E2, E3 = ages('ENG', 1842, 1848), ages('ENG', 1850, 1857), ages('ENG', 1860, 1865)
line(2, 15, [E1, E2], lambda: med(E1) - med(E2) >= 2, lambda: 'England 1842-1848: %d, median %s; 1850-1857: %d, median %s' % (len(E1), med(E1), len(E2), med(E2)))
line(3, 15, [E2, E3], lambda: med(E2) - med(E3) >= 1, lambda: 'England 1860-1865: %d, median %s; 1850-1857: %d, median %s' % (len(E3), med(E3), len(E2), med(E2)))
L = ages('ENG', 1900, 1914); line(4, 15, [L], lambda: share(L, lambda x: x <= 2) >= 0.8, lambda: 'England 1900-1914: %d, %.0f in 100 at most 2 days old' % (len(L), 100 * share(L, lambda x: x <= 2)))
B = [(y, min(y + 4, 1914), ages('ENG', y, min(y + 4, 1914))) for y in range(1871, 1915, 5)]
line(5, 15, [b[2] for b in B], lambda: all(med(b[2]) == 1 for b in B), lambda: 'England, medians of the five-year blocks from 1871: ' + ', '.join('%d-%d: %s' % (b[0], b[1], med(b[2])) for b in B))
S1, S2 = ages('SF', 1850, 1859), ages('SF', 1862, 1869)
line(6, 8, [S1], lambda: med(S1) >= 20, lambda: 'San Francisco 1850-1859: %d, median age %s days' % (len(S1), med(S1)))
line(7, 8, [S2], lambda: med(S2) <= 3, lambda: 'San Francisco 1862-1869: %d, median age %s days' % (len(S2), med(S2)))
S3 = ages('SF', 1860, 1861, '1860-05-01', '1861-10-15'); line(8, 8, [S3], lambda: 8 <= med(S3) <= 16, lambda: 'San Francisco, issues of May 1860 to mid-October 1861: %d, median age %s days' % (len(S3), med(S3)))
N1 = ages('NO', 1842, 1847); line(9, 8, [N1], lambda: med(N1) >= 6, lambda: 'New Orleans 1842-1847: %d, median age %s days' % (len(N1), med(N1)))
C = ages('ENG', 1858, 1858); line(10, 15, [C], lambda: min(C) > 3, lambda: 'England 1858: %d, the youngest %d days old' % (len(C), min(C)))
VA = ages('ENG', 1842, 1865, kind='V'); line(11, 15, [VA], lambda: share(VA, lambda x: 7 <= x <= 25) >= 0.8, lambda: 'England 1842-1865, the steamer\'s dates alone: %d, %.0f in 100 from 7 to 25 days old' % (len(VA), 100 * share(VA, lambda x: 7 <= x <= 25)))
print('rows: %d (England %d, of them steamer\'s dates %d; San Francisco %d, of them %d; New Orleans %d, of them %d)' % ((len(R),) + tuple(x for g in ('ENG', 'SF', 'NO') for x in (sum(1 for r in R if r['group'] == g), sum(1 for r in R if r['group'] == g and r['kind'] == 'V')))))
held = failed = void = 0; br = od = 0.0
for i, v, what in sorted(out):
    p = ODDS[i - 1]
    if v is None: void += 1; print('line %2d  VOID    (odds %.2f)  %s' % (i, p, what)); continue
    held += 1 if v else 0; failed += 0 if v else 1; br += (p - (1.0 if v else 0.0)) ** 2; od += p; print('line %2d  %s  (odds %.2f)  %s' % (i, 'HELD  ' if v else 'FAILED', p, what))
n = held + failed; flat = sum(((od / n if n else 0) - (1.0 if v else 0.0)) ** 2 for i, v, w in out if v is not None) / n if n else 0
print('SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f (the same odds on every line would score %.3f)' % (n, held, failed, void, od / n if n else 0, br / n if n else 0, flat))
