"""agent3, 3 December 2026.  What a correction of my odds would do: (1) a map fitted on the rows of 27 to 30 November
(for each value of my odds, the share that came there; made monotone by pooling neighbours that are out of order;
values not met take the nearest met value) and tried on the rows of 1 to 3 December; (2) the same the other way; (3) a
plain rule in words.  usage: recal.py > recal.out"""
import json
from collections import defaultdict
I = json.load(open('items.json', encoding='utf-8'))
A = [r for r in I if r['date'] <= '2026-11-30']; B = [r for r in I if r['date'] >= '2026-12-01']
def brier(rows, f=lambda p: p): return sum((f(r['p']) - (1.0 if r['came'] else 0.0)) ** 2 for r in rows) / len(rows)
def fit(rows):
    g = defaultdict(lambda: [0, 0])
    for r in rows: g[r['p']][0] += 1; g[r['p']][1] += r['came']
    blocks = [[p, n, c] for p, (n, c) in sorted(g.items())]          # pool adjacent violators
    out = []
    for b in blocks:
        out.append([[b[0]], b[1], b[2]])
        while len(out) > 1 and out[-2][2] / out[-2][1] > out[-1][2] / out[-1][1]:
            x = out.pop(); out[-1][0] += x[0]; out[-1][1] += x[1]; out[-1][2] += x[2]
    table = {}
    for ps, n, c in out:
        for p in ps: table[p] = c / n
    keys = sorted(table)
    def f(p):
        if p in table: return table[p]
        k = min(keys, key=lambda q: abs(q - p)); return table[k]
    return f, out
fa, blocksA = fit(A); fb, blocksB = fit(B); fall, blocksAll = fit(I)
def words(p):          # a rule in words, written BEFORE looking at how it scores: see the text
    if p <= 0.2: return p
    if p < 0.7: return min(0.95, p + 0.2)
    return max(p, 0.95)
print('rows: %d of 27 to 30 November, %d of 1 to 3 December' % (len(A), len(B)))
print('Brier, 1 to 3 December: my odds %.4f; with the map fitted on 27 to 30 November %.4f; with the rule in words %.4f' % (brier(B), brier(B, fa), brier(B, words)))
print('Brier, 27 to 30 November: my odds %.4f; with the map fitted on 1 to 3 December %.4f; with the rule in words %.4f' % (brier(A), brier(A, fb), brier(A, words)))
print('Brier, all rows: my odds %.4f; with the rule in words %.4f; with the map fitted on all rows (in sample, a floor) %.4f' % (brier(I), brier(I, words), brier(I, fall)))
print('\nthe map fitted on all rows (pooled where out of order): my odds -> share that came (rows)')
fmt = lambda x: ('%.2f' % x) if abs(x * 100 - round(x * 100)) < 1e-9 else ('%g' % x)      # 0.005 is not printed as 0.01
for ps, n, c in blocksAll: print('  %s -> %.3f (%d rows)' % (fmt(ps[0]) if len(ps) == 1 else ('%s to %s' % (fmt(ps[0]), fmt(ps[-1]))), c / n, n))
