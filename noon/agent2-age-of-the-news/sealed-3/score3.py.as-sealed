"""score3.py BOX.tsv -- the THIRD sheet's lines, each by its letter, from the table of the "LATEST DATES" box of 1846: one row for each issue,
columns date, london, havre, liverpool, neworleans (the day the box names, as an ISO day; empty where the box is missing or could not be read).
The AGE is the issue's day less the box's day.  A line whose place has fewer than 200 issues read (a season: fewer than 40) is VOID.
The median of an even number is the mean of the middle two.  Prints one line for each expectation and a last line beginning SCORE."""
import csv, datetime, sys
R = list(csv.DictReader(open(sys.argv[1], encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE)); R.sort(key=lambda r: r['date'])
def day(s): return datetime.date.fromisoformat(s) if s else None
for r in R:
    r['d'] = day(r['date'])
    for k in ('london', 'havre', 'liverpool', 'neworleans'): r[k] = day(r.get(k, '')); r['age_' + k] = (r['d'] - r[k]).days if r[k] else None
def ages(k, months=None, lo=None, hi=None): return sorted(r['age_' + k] for r in R if r['age_' + k] is not None and (months is None or r['d'].month in months) and (lo is None or lo <= r['date'] <= hi))
def med(a): n = len(a); return None if not n else (a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2)
ODDS = [0.80, 0.70, 0.50, 0.75, 0.55, 0.70, 0.75, 0.60, 0.45]; out = []
def line(i, least, a_list, test, say):
    if any(len(a) < least for a in a_list): out.append((i, None, 'too few issues read (%s; at least %d wanted)' % (', '.join(str(len(a)) for a in a_list), least)))
    else: out.append((i, bool(test()), say()))
L = ages('liverpool'); line(1, 200, [L], lambda: 19 <= med(L) <= 26, lambda: 'Liverpool: %d issues read, median age %s days' % (len(L), med(L)))
line(2, 200, [L], lambda: 13 <= min(L) <= 16, lambda: 'Liverpool: the youngest date is %d days old' % min(L))
line(3, 200, [L], lambda: max(L) >= 36, lambda: 'Liverpool: the oldest date is %d days old' % max(L))
Wi, Su = ages('liverpool', (1, 2, 3, 12)), ages('liverpool', (5, 6, 7, 8, 9, 10))
line(4, 40, [Wi, Su], lambda: med(Wi) - med(Su) >= 4, lambda: 'Liverpool: median age in January to March and December %s days (%d issues), in May to October %s days (%d issues)' % (med(Wi), len(Wi), med(Su), len(Su)))
seq = [r['liverpool'] for r in R if r['liverpool']]; fw = sum(1 for a, b in zip(seq, seq[1:]) if b > a); bw = sum(1 for a, b in zip(seq, seq[1:]) if b < a)
line(5, 200, [L], lambda: 35 <= fw <= 60, lambda: 'Liverpool: the date moves forward from one issue to the next %d times in the year' % fw)
N = ages('neworleans'); line(6, 200, [N], lambda: 8 <= med(N) <= 10, lambda: 'New-Orleans: %d issues read, median age %s days' % (len(N), med(N)))
both = [(r['liverpool'] - r['london']).days for r in R if r['liverpool'] and r['london']]
line(7, 200, [both], lambda: sum(1 for x in both if x in (1, 2)) >= 0.75 * len(both), lambda: 'London\'s date is 1 or 2 days before Liverpool\'s in %d of %d issues (%.0f in 100)' % (sum(1 for x in both if x in (1, 2)), len(both), 100 * sum(1 for x in both if x in (1, 2)) / len(both)))
line(8, 200, [L], lambda: bw <= 3, lambda: 'Liverpool: the date moves BACKWARD from one issue to the next %d times in the year' % bw)
S = ages('liverpool', None, '1846-04-01', '1846-11-30'); line(9, 40, [S], lambda: max(S) <= 32, lambda: 'Liverpool, issues of 1 April to 30 November: %d read, the oldest date %d days old' % (len(S), max(S)))
held = failed = void = 0; br = od = 0.0
for i, v, what in sorted(out):
    p = ODDS[i - 1]
    if v is None: void += 1; print('line %2d  VOID    (odds %.2f)  %s' % (i, p, what)); continue
    held += 1 if v else 0; failed += 0 if v else 1; br += (p - (1.0 if v else 0.0)) ** 2; od += p; print('line %2d  %s  (odds %.2f)  %s' % (i, 'HELD  ' if v else 'FAILED', p, what))
n = held + failed; flat = sum(((od / n if n else 0) - (1.0 if v else 0.0)) ** 2 for i, v, w in out if v is not None) / n if n else 0
print('SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f (the same odds on every line would score %.3f)' % (n, held, failed, void, od / n if n else 0, br / n if n else 0, flat))
