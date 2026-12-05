"""box_looks.py BOX.tsv -- looks at the table of the 1846 box after the third sheet was scored; none is a sealed line.
1. every day on which Liverpool's date changed: the issue, the old date, the new, and the age before and after
2. by month: issues, median age for Liverpool and New-Orleans, the youngest and oldest of each
3. New-Orleans: how many times its date moved forward, the longest stand-still, its ages counted
4. dates that cannot be (after their issue), and the days on which a date went backward, for each place
5. how often each age occurs for Liverpool, by week of age"""
import csv, datetime, sys, collections
R = list(csv.DictReader(open(sys.argv[1], encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE)); R.sort(key=lambda r: r['date'])
def day(s): return datetime.date.fromisoformat(s) if s else None
for r in R:
    r['d'] = day(r['date'])
    for k in ('london', 'havre', 'liverpool', 'neworleans'): r[k] = day(r[k]); r['a_' + k] = (r['d'] - r[k]).days if r[k] else None
def med(a): a = sorted(a); n = len(a); return None if not n else (a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2)
print('LOOK 1. Every change of Liverpool\'s date')
prev = None
for r in R:
    if prev and r['liverpool'] != prev['liverpool']: print('  issue of %s: %s -> %s; the age was %d days on %s and is %d now%s' % (r['d'].strftime('%d %b'), prev['liverpool'].strftime('%d %b'), r['liverpool'].strftime('%d %b'), prev['a_liverpool'], prev['d'].strftime('%d %b'), r['a_liverpool'], '   BACKWARD' if r['liverpool'] < prev['liverpool'] else ''))
    prev = r
print('LOOK 2. By month')
for m in range(1, 13):
    rr = [r for r in R if r['d'].month == m]; L = [r['a_liverpool'] for r in rr]; N = [r['a_neworleans'] for r in rr]
    print('  %s: %2d issues; Liverpool median %-4s (from %d to %d); New-Orleans median %-4s (from %d to %d)' % (datetime.date(1846, m, 1).strftime('%b'), len(rr), med(L), min(L), max(L), med(N), min(N), max(N)))
print('LOOK 3. New-Orleans')
seq = [(r['d'], r['neworleans']) for r in R]; fw = sum(1 for a, b in zip(seq, seq[1:]) if b[1] > a[1]); bw = [(b[0], a[1], b[1]) for a, b in zip(seq, seq[1:]) if b[1] < a[1]]; run = best = 1; where = None
for a, b in zip(seq, seq[1:]):
    run = run + 1 if a[1] == b[1] else 1
    if run > best: best = run; where = b[0]
c = collections.Counter(r['a_neworleans'] for r in R); print('  the date moved forward %d times in %d issues; the longest stand-still: %d issues, ending %s' % (fw, len(R), best, where)); print('  ages: ' + ' '.join('%d:%d' % (k, c[k]) for k in sorted(c)))
print('LOOK 4. Dates after their issue, and moves backward')
for k in ('london', 'havre', 'liverpool', 'neworleans'):
    neg = [(r['date'], r[k].isoformat()) for r in R if r['a_' + k] < 0]; s = [(r['d'], r[k]) for r in R]; b = [(y[0].isoformat(), x[1].strftime('%d %b'), y[1].strftime('%d %b')) for x, y in zip(s, s[1:]) if y[1] < x[1]]
    print('  %-10s after its issue: %s; backward: %s' % (k, neg or 'none', b or 'none'))
print('LOOK 5. Liverpool: how many mornings at each age')
c = collections.Counter(r['a_liverpool'] for r in R)
for lo in range(14, 56, 7): print('  %d to %d days: %3d mornings' % (lo, lo + 6, sum(c[a] for a in range(lo, lo + 7))))
print('  median %s; quartiles %s and %s' % (med([r['a_liverpool'] for r in R]), sorted(r['a_liverpool'] for r in R)[len(R) // 4], sorted(r['a_liverpool'] for r in R)[3 * len(R) // 4]))
