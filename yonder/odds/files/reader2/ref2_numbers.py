"""reader2: recompute every number of the page from items.json (cand folder), independently of analyze.py/split.py."""
import json, statistics
from collections import Counter, defaultdict
C = '/home/agent3/odds2/cand/'
I = json.load(open(C + 'items.json', encoding='utf-8'))
U = json.load(open(C + 'unread.json', encoding='utf-8'))
n = len(I)
print('rows', n, 'files', len(set(r['file'] for r in I)), 'dates', sorted(Counter(r['date'] for r in I).items()))
print('unread rows', len(U), 'unread files', len(set(u['file'] for u in U)), 'reasons', Counter(u['why'] for u in U))
print('keys', Counter(tuple(sorted(r.keys())) for r in I))
print('p range', min(r['p'] for r in I), max(r['p'] for r in I), 'came types', Counter(type(r['came']).__name__ for r in I))
byp = defaultdict(list)
for r in I: byp[r['p']].append(r['came'])
shown = 0
for p in sorted(byp):
    v = byp[p]
    flag = '' if len(v) >= 15 else '   (under 15)'
    if len(v) >= 15: shown += len(v)
    print('  p %.2f n %4d came %4d share %.3f%s' % (p, len(v), sum(v), sum(v) / len(v), flag))
print('shown (>=15):', shown, 'values shown', sum(1 for p in byp if len(byp[p]) >= 15), 'values in all', len(byp))
def pairs_auc(rows):
    pos = [r['p'] for r in rows if r['came']]; neg = [r['p'] for r in rows if not r['came']]
    cn = Counter(neg); s = 0.0
    for a in pos:
        for b, k in cn.items(): s += k * (1.0 if a > b else 0.5 if a == b else 0.0)
    return s / (len(pos) * len(neg)), len(pos) * len(neg)
def band(name, f):
    rows = [r for r in I if f(r['p'])]; c = sum(r['came'] for r in rows); mp = sum(r['p'] for r in rows) / len(rows)
    print('  %-28s n %4d came %4d share %.4f mean odds %.4f diff %+.4f' % (name, len(rows), c, c / len(rows), mp, c / len(rows) - mp))
    return rows
print('AUC all: %.4f over %d pairs' % pairs_auc(I))
band('all', lambda p: True)
M = band('0.3..0.7 incl', lambda p: 0.3 <= p <= 0.7)
band('<=0.2', lambda p: p <= 0.2)
band('>=0.9', lambda p: p >= 0.9)
band('0.2<p<0.3', lambda p: 0.2 < p < 0.3)
band('0.7<p<0.9', lambda p: 0.7 < p < 0.9)
band('0.25..0.7 incl', lambda p: 0.25 <= p <= 0.7)
band('0.25<p<0.7 strict', lambda p: 0.25 < p < 0.7)
band('0.5..0.9 incl', lambda p: 0.5 <= p <= 0.9)
band('0.5<p<0.9', lambda p: 0.5 < p < 0.9)
band('0.7..0.9 incl', lambda p: 0.7 <= p <= 0.9)
band('0.72..0.88', lambda p: 0.72 <= p <= 0.88)
band('0.2<p<0.9', lambda p: 0.2 < p < 0.9)
band('0.3<=p<0.9', lambda p: 0.3 <= p < 0.9)
print('AUC 0.5..0.9: %.4f over %d pairs' % pairs_auc([r for r in I if 0.5 <= r['p'] <= 0.9]), 'rows', sum(1 for r in I if 0.5 <= r['p'] <= 0.9))
print('middle by day:')
g = defaultdict(list)
for r in M: g[r['date']].append(r)
for k in sorted(g): v = g[k]; print('  %s n %4d diff %+.4f' % (k, len(v), (sum(r['came'] for r in v) - sum(r['p'] for r in v)) / len(v)))
print('middle by kind:')
g = defaultdict(list)
for r in M: g[r['kind']].append(r)
for k in sorted(g, key=lambda k: -len(g[k])): v = g[k]; print('  %-12s n %4d diff %+.4f' % (k, len(v), (sum(r['came'] for r in v) - sum(r['p'] for r in v)) / len(v)))
print('kinds all:', Counter(r['kind'] for r in I))
ks = sum(1 for r in I if r['kind'] in ('referee', 'reader', 'second look', 'search'))
print('referee+reader+second look+search: %d of %d = %.4f; without search %.4f' % (ks, n, ks / n, sum(1 for r in I if r['kind'] in ('referee', 'reader', 'second look')) / n))
per = Counter(r['file'] for r in I); v = sorted(per.values())
print('rows per file: min %d median(stat) %s v[len//2] %d max %d mean %.2f' % (v[0], statistics.median(v), v[len(v) // 2], v[-1], sum(v) / len(v)))
# within-file pairs
num = 0.0; den = 0; byf = defaultdict(list)
for r in I: byf[r['file']].append(r)
for v in byf.values():
    pos = [r['p'] for r in v if r['came']]; neg = [r['p'] for r in v if not r['came']]
    for a in pos:
        for b in neg: num += 1.0 if a > b else 0.5 if a == b else 0.0; den += 1
print('within-file ranking %.4f over %d pairs; files with at least one pair: %d' % (num / den, den, sum(1 for v in byf.values() if any(r['came'] for r in v) and any(not r['came'] for r in v))))
# periods
A = [r for r in I if r['date'] <= '2026-11-30']; B = [r for r in I if r['date'] >= '2026-12-01']
def brier(rows, f=lambda p: p): return sum((f(r['p']) - (1.0 if r['came'] else 0.0)) ** 2 for r in rows) / len(rows)
print('periods', len(A), len(B), 'Brier B %.4f A %.4f all %.4f' % (brier(B), brier(A), brier(I)))
# raw map (no pooling): share at that value in A; values unmet in A keep own odds
ga = defaultdict(lambda: [0, 0])
for r in A: ga[r['p']][0] += 1; ga[r['p']][1] += r['came']
raw = lambda p: (ga[p][1] / ga[p][0]) if p in ga and ga[p][0] else p
unmet = [r for r in B if r['p'] not in ga or not ga[r['p']][0]]
print('raw map (share at the value itself, unmet values keep own odds): Brier on B %.4f; B rows whose value was not met in A: %d' % (brier(B, raw), len(unmet)))
# page rule in words: between 0.25 and 0.7 add 0.2
pr = lambda p: p + 0.2 if 0.25 <= p <= 0.7 else p
print('page rule (0.25..0.7 add 0.2, nothing else): Brier B %.4f A %.4f all %.4f' % (brier(B, pr), brier(A, pr), brier(I, pr)))
def words(p):
    if p <= 0.2: return p
    if p < 0.7: return min(0.95, p + 0.2)
    return max(p, 0.95)
print('recal.py rule: Brier B %.4f A %.4f all %.4f' % (brier(B, words), brier(A, words), brier(I, words)))
# values by period
print('by value and period (n, share):')
for p in (0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9):
    a = [r['came'] for r in A if r['p'] == p]; b = [r['came'] for r in B if r['p'] == p]
    print('  %.2f  A n %3d share %.3f | B n %3d share %.3f' % (p, len(a), sum(a) / max(1, len(a)), len(b), sum(b) / max(1, len(b))))
for name, rows in (('A', A), ('B', B)):
    m = [r for r in rows if 0.3 <= r['p'] <= 0.7]; h = [r for r in rows if 0.7 < r['p'] < 0.9]
    print('  period %s: middle n %d diff %+.4f ; 0.7<p<0.9 n %d diff %+.4f' % (name, len(m), (sum(r['came'] for r in m) - sum(r['p'] for r in m)) / len(m), len(h), (sum(r['came'] for r in h) - sum(r['p'] for r in h)) / len(h)))
