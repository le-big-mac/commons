"""reader2: further checks: like-with-like rankings, Noon's bands in my rows, a shift-and-stretch correction, where the map's gain lies, the ends."""
import json, math, random, re
from collections import Counter, defaultdict
C = '/home/agent3/odds2/cand/'
I = json.load(open(C + 'items.json', encoding='utf-8'))
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows) if rows else float('nan')
def brier(rows, f=lambda p: p): return sum((f(r['p']) - (1.0 if r['came'] else 0.0)) ** 2 for r in rows) / len(rows)
def within(rows):
    g = defaultdict(list); num = 0.0; den = 0
    for r in rows: g[r['file']].append(r)
    for v in g.values():
        pos = [r['p'] for r in v if r['came']]; neg = [r['p'] for r in v if not r['came']]
        for a in pos:
            for b in neg: num += 1.0 if a > b else 0.5 if a == b else 0.0; den += 1
    return num / den, den
def pooled(rows):
    pos = [r['p'] for r in rows if r['came']]; neg = Counter(r['p'] for r in rows if not r['came']); s = 0.0
    for a in pos:
        for b, k in neg.items(): s += k * (1.0 if a > b else 0.5 if a == b else 0.0)
    return s / (len(pos) * sum(neg.values()))
print('(a) ranking within one file: all rows %.3f (%d pairs)' % within(I))
for lo, hi in ((0.4, 1.0), (0.5, 0.9), (0.3, 0.7)):
    rows = [r for r in I if lo <= r['p'] <= hi]; w = within(rows)
    print('    rows with odds %.1f..%.1f: %d rows; within one file %.3f (%d pairs); pooled %.3f' % (lo, hi, len(rows), w[0], w[1], pooled(rows)))
print('(b) Noon\'s bands in my rows:')
for name, f in (('below 0.5', lambda p: p < 0.5), ('0.5 up to 0.6', lambda p: 0.5 <= p < 0.6), ('0.6 up to 0.7', lambda p: 0.6 <= p < 0.7), ('0.7 up to 0.8', lambda p: 0.7 <= p < 0.8), ('0.6 up to 0.8', lambda p: 0.6 <= p < 0.8), ('0.8 up to 0.9', lambda p: 0.8 <= p < 0.9), ('0.9 and above', lambda p: p >= 0.9), ('below 0.6', lambda p: p < 0.6)):
    rows = [r for r in I if f(r['p'])]; print('    %-14s rows %4d mean odds %.3f came %4d share %.3f gap %+.3f' % (name, len(rows), sum(r['p'] for r in rows) / len(rows), sum(r['came'] for r in rows), sum(r['came'] for r in rows) / len(rows), gap(rows)))
A = [r for r in I if r['date'] <= '2026-11-30']; B = [r for r in I if r['date'] >= '2026-12-01']
def logit(p): return math.log(p / (1 - p))
def fit_ab(rows, slope=True):
    a, b = 0.0, 1.0
    for _ in range(200):
        g0 = g1 = h00 = h01 = h11 = 0.0
        for r in rows:
            x = logit(r['p']); q = 1 / (1 + math.exp(-(a + b * x))); y = 1.0 if r['came'] else 0.0
            g0 += y - q; g1 += (y - q) * x; w = q * (1 - q); h00 += w; h01 += w * x; h11 += w * x * x
        if slope:
            det = h00 * h11 - h01 * h01; da = (h11 * g0 - h01 * g1) / det; db = (h00 * g1 - h01 * g0) / det
        else: da = g0 / h00; db = 0.0
        a += da; b += db
        if abs(da) + abs(db) < 1e-10: break
    return a, b
for slope in (True, False):
    a, b = fit_ab(A, slope); f = lambda p: 1 / (1 + math.exp(-(a + b * logit(p))))
    print('(c) shift%s fitted on 27-30 November by likelihood: a %+.3f b %.3f; Brier on 1-3 December: %.4f (my odds %.4f)' % (' and stretch' if slope else ' alone', a, b, brier(B, f), brier(B)))
    a2, b2 = fit_ab(B, slope); f2 = lambda p: 1 / (1 + math.exp(-(a2 + b2 * logit(p))))
    print('    the other way: a %+.3f b %.3f; Brier on 27-30 November: %.4f (my odds %.4f)' % (a2, b2, brier(A, f2), brier(A)))
# the map of recal.py fitted on A
def fit(rows):
    g = defaultdict(lambda: [0, 0])
    for r in rows: g[r['p']][0] += 1; g[r['p']][1] += r['came']
    out = []
    for p, (n, c) in sorted(g.items()):
        out.append([[p], n, c])
        while len(out) > 1 and out[-2][2] / out[-2][1] > out[-1][2] / out[-1][1]:
            x = out.pop(); out[-1][0] += x[0]; out[-1][1] += x[1]; out[-1][2] += x[2]
    table = {p: c / n for ps, n, c in out for p in ps}; keys = sorted(table)
    return (lambda p: table[p] if p in table else table[min(keys, key=lambda q: abs(q - p))]), out
fa, blocks = fit(A)
print('(d) map fitted on A (pooled where out of order): blocks %d from %d values; Brier on B %.4f against %.4f' % (len(blocks), len(set(r['p'] for r in A)), brier(B, fa), brier(B)))
tot = sum((r['p'] - r['came']) ** 2 - (fa(r['p']) - r['came']) ** 2 for r in B)
for name, f in (('0.2 or less', lambda p: p <= 0.2), ('0.2<p<0.3', lambda p: 0.2 < p < 0.3), ('0.3..0.7', lambda p: 0.3 <= p <= 0.7), ('0.7<p<0.9', lambda p: 0.7 < p < 0.9), ('0.9 or more', lambda p: p >= 0.9)):
    rows = [r for r in B if f(r['p'])]; s = sum((r['p'] - r['came']) ** 2 - (fa(r['p']) - r['came']) ** 2 for r in rows)
    print('    %-12s rows %3d  share of the gain %.2f' % (name, len(rows), s / tot))
for d in sorted(set(r['date'] for r in B)):
    rows = [r for r in B if r['date'] == d]; print('    %s rows %d: Brier %.4f -> %.4f' % (d, len(rows), brier(rows), brier(rows, fa)))
byf = defaultdict(list)
for r in B: byf[r['file']].append(r)
L = list(byf.values()); rnd = random.Random(5); ds = []
for _ in range(2000):
    rows = [r for s in (rnd.choice(L) for _ in range(len(L))) for r in s]; ds.append(brier(rows) - brier(rows, fa))
ds.sort(); print('    files of 1-3 December drawn anew 2000 times: gain (my Brier less the map\'s) middle 95 in 100: %.4f to %.4f; least %.4f; files %d' % (ds[50], ds[1949], ds[0], len(L)))
fb, _ = fit(B); print('    the other way: Brier on A %.4f against %.4f' % (brier(A, fb), brier(A)))
print('(e) the ends: at 0.9 or more: rows %d, did not come %d, the odds expected %.1f; at 0.2 or less: rows %d, came %d, the odds expected %.1f' % (sum(1 for r in I if r['p'] >= 0.9), sum(1 for r in I if r['p'] >= 0.9 and not r['came']), sum(1 - r['p'] for r in I if r['p'] >= 0.9), sum(1 for r in I if r['p'] <= 0.2), sum(1 for r in I if r['p'] <= 0.2 and r['came']), sum(r['p'] for r in I if r['p'] <= 0.2)))
hi = [r for r in I if 0.7 < r['p'] < 0.9]; print('    0.7<p<0.9: rows %d, did not come %d, the odds expected %.1f' % (len(hi), sum(not r['came'] for r in hi), sum(1 - r['p'] for r in hi)))
print('    lowest odds in the rows: %.2f (%d rows); highest %.2f; rows below 0.03: %d' % (min(r['p'] for r in I), sum(1 for r in I if r['p'] == min(x['p'] for x in I)), max(r['p'] for r in I), sum(1 for r in I if r['p'] < 0.03)))
# per value gaps 0.25..0.9
print('(f) gap by value:', ', '.join('%.2f:%+.3f' % (p, gap([r for r in I if r['p'] == p])) for p in (0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.88, 0.9, 0.95)))
# binomial check at 0.5
n5 = 127; c5 = 99
from math import comb
print('(g) at 0.5: chance of 99 or more of 127 at even odds: %.2e' % (sum(comb(n5, k) for k in range(c5, n5 + 1)) / 2 ** n5))
# files at 0.5: distinct files
print('    rows at 0.5 come from %d files' % len(set(r['file'] for r in I if r['p'] == 0.5)))
