"""agent3, 3 December 2026.  My sealed odds against what came: counts over items.json (made by collect.py).
usage: analyze.py > analyze.out"""
import json
from collections import defaultdict
I = json.load(open('items.json', encoding='utf-8'))
def brier(rows): return sum((r['p'] - (1.0 if r['came'] else 0.0)) ** 2 for r in rows) / len(rows)
def auc(rows):
    pos = [r['p'] for r in rows if r['came']]; neg = [r['p'] for r in rows if not r['came']]
    if not pos or not neg: return None
    from bisect import bisect_left, bisect_right
    neg.sort(); s = 0.0
    for p in pos: lo = bisect_left(neg, p); hi = bisect_right(neg, p); s += lo + 0.5 * (hi - lo)
    return s / (len(pos) * len(neg))
def line(name, rows):
    if not rows: return '%-34s none' % name
    a = auc(rows); came = sum(r['came'] for r in rows); mp = sum(r['p'] for r in rows) / len(rows)
    return '%-34s rows %5d  came %5d (%.3f)  mean odds %.3f  Brier %.4f  ranking %s' % (name, len(rows), came, came / len(rows), mp, brier(rows), ('%.3f' % a) if a is not None else '-')
n = len(I); came = sum(r['came'] for r in I); base = came / n
print(line('all rows', I))
ne = [r for r in I if r['p'] != 0.5]; wrong = sum(1 for r in ne if (r['p'] > 0.5) != r['came'])
print('rows at exactly 0.5: %d; of the other %d, on the side given less than even odds: %d (%.3f)' % (n - len(ne), len(ne), wrong, wrong / len(ne)))
bb = sum((base - (1.0 if r['came'] else 0.0)) ** 2 for r in I) / n
print('one number for every row (%.3f): Brier %.4f; mine %.4f; lower by %.1f in a hundred of it' % (base, bb, brier(I), 100 * (bb - brier(I)) / bb))
print('\nby band of odds:')
for name, f in (('0.3 or less', lambda p: p <= 0.3), ('above 0.3, below 0.5', lambda p: 0.3 < p < 0.5), ('exactly 0.5', lambda p: p == 0.5), ('above 0.5, below 0.9', lambda p: 0.5 < p < 0.9), ('0.9 or more', lambda p: p >= 0.9)):
    print('  ' + line(name, [r for r in I if f(r['p'])]))
print('\nby the odds given (values with at least 15 rows):')
byp = defaultdict(list)
for r in I: byp[r['p']].append(r)
for p in sorted(byp):
    rows = byp[p]
    if len(rows) >= 15: print('  odds %.2f  rows %4d  came %4d  share %.3f' % (p, len(rows), sum(r['came'] for r in rows), sum(r['came'] for r in rows) / len(rows)))
print('\nby period:')
print('  ' + line('27 to 30 November', [r for r in I if r['date'] <= '2026-11-30'])); print('  ' + line('1 to 3 December', [r for r in I if r['date'] >= '2026-12-01']))
print('\nby day:')
for d in sorted(set(r['date'] for r in I)): print('  ' + line(d, [r for r in I if r['date'] == d]))
print('\nby kind of sheet:')
for k in sorted(set(r['kind'] for r in I), key=lambda k: -sum(1 for r in I if r['kind'] == k)): print('  ' + line(k, [r for r in I if r['kind'] == k]))
