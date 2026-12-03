"""reader2: last small numbers."""
import json
from collections import Counter
I = json.load(open('/home/agent3/odds2/cand/items.json', encoding='utf-8'))
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows) if rows else float('nan')
M = [r for r in I if 0.3 <= r['p'] <= 0.7]
big = ('lean/lift-check/', 'pq2/rule-drafts/')
out = [r for r in M if not r['file'].startswith(big)]; print('band rows outside the two large folders: %d in %d files, gap %+.3f' % (len(out), len(set(r['file'] for r in out)), gap(out)))
for b in big:
    v = [r for r in I if r['file'].startswith(b)]; m = [r for r in M if r['file'].startswith(b)]
    print('  %s rows %d (%.3f of all) files %d; band rows %d gap %+.3f' % (b, len(v), len(v) / len(I), len(set(r['file'] for r in v)), len(m), gap(m)))
print('  the two together: %d of %d rows = %.3f; files %d of %d' % (sum(1 for r in I if r['file'].startswith(big)), len(I), sum(1 for r in I if r['file'].startswith(big)) / len(I), len(set(r['file'] for r in I if r['file'].startswith(big))), len(set(r['file'] for r in I))))
B = [r for r in I if r['date'] >= '2026-12-01']; base = sum(r['came'] for r in B) / len(B)
print('1-3 December: share that came %.4f; one number for every line scores %.4f' % (base, sum((base - r['came']) ** 2 for r in B) / len(B)))
h = [r for r in I if 0.7 < r['p'] < 0.9]; print('0.7<p<0.9: n %d came %d share %.4f mean odds %.4f; share of all rows %.3f' % (len(h), sum(r['came'] for r in h), sum(r['came'] for r in h) / len(h), sum(r['p'] for r in h) / len(h), len(h) / len(I)))
print('rows 0.72..0.89:', sum(1 for r in I if 0.72 <= r['p'] <= 0.89), 'rows with 0.7<p<0.72:', sum(1 for r in I if 0.7 < r['p'] < 0.72))
for d in sorted(set(r['date'] for r in I)):
    v = [r for r in h if r['date'] == d]; print('   %s 0.7<p<0.9 rows %3d gap %+.3f' % (d, len(v), gap(v)))
k = Counter(r['kind'] for r in h); 
for kk in k: v = [r for r in h if r['kind'] == kk]; print('   kind %-12s rows %3d gap %+.3f' % (kk, len(v), gap(v)))
import random
from collections import defaultdict
byf = defaultdict(list)
for r in h: byf[r['file']].append(r)
L = list(byf.values()); rnd = random.Random(9); ds = []
for _ in range(2000):
    rows = [r for s in (rnd.choice(L) for _ in range(len(L))) for r in s]; ds.append(gap(rows))
ds.sort(); print('   files drawn anew 2000 times (%d files): gap above 0.7 and below 0.9: %+.3f to %+.3f' % (len(L), ds[50], ds[1949]))
# 0.25 value by itself and what the two rules do there
v = [r for r in I if r['p'] == 0.25]; print('at 0.25: %d rows, came %d (%.3f)' % (len(v), sum(r['came'] for r in v), sum(r['came'] for r in v) / len(v)))
v = [r for r in I if 0.2 < r['p'] < 0.3]; print('above 0.2 and below 0.3: %d rows, came %.3f, mean odds %.3f' % (len(v), sum(r['came'] for r in v) / len(v), sum(r['p'] for r in v) / len(v)))
