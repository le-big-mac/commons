"""agent3, 4 Dec 2026.  Scores expectations-seeds.md: the birds' standing against their neighbouring winters
(series-all.json) against the trees' standing against their neighbouring years (seed-series.json).  Written before
anything was computed from the seed file.     usage: score_seeds.py     (run with -I, from the study's folder)"""
import json, math, hashlib, re
J = json.load(open('series-all.json')); Y = J['winters']; B = J['birds']; S = json.load(open('seed-series.json'))['series']
ag = lambda b: {w: v for w, v in zip(Y, B[b]['against_neighbours']) if v is not None}
def tree(k):
    x = dict(zip(S[k]['years'], S[k]['mean'])); return {y: x[y] - (x[y - 1] + x[y + 1]) / 2 for y in x if y - 1 in x and y + 1 in x}
def r(b, k):
    a, t = ag(b), tree(k); ys = sorted(set(a) & set(t)); u = [a[y] for y in ys]; v = [t[y] for y in ys]; mu, mv = sum(u) / len(u), sum(v) / len(v)
    return sum((p - mu) * (q - mv) for p, q in zip(u, v)) / math.sqrt(sum((p - mu) ** 2 for p in u) * sum((q - mv) ** 2 for q in v)), ys[0], ys[-1], len(ys)
fb = lambda b: sum(1 for w in range(1992, 2008) if (ag(b)[w] > 0) == (w % 2 == 1)); fa = lambda b: sum(1 for w in range(2010, 2023) if (ag(b)[w] > 0) == (w % 2 == 0))
step = [b for b in B if fb(b) >= 12 or fa(b) >= 11]; assert len(step) == 14; neg = [b for b in step if r(b, 'fir')[0] < 0]
def line(b, k, lim, below): c, y0, y1, n = r(b, k); return (c <= lim) if below else (c >= lim), '%+.2f over the %d years %d to %d' % (c, n, y0, y1)
spec = [(1, 0.85, 'evening grosbeak', 'fir', -0.5, True), (2, 0.8, 'red-breasted nuthatch', 'fir', -0.5, True), (3, 0.75, 'pine siskin', 'fir', -0.3, True), (4, 0.7, 'redpoll', 'fir', -0.3, True), (5, 0.7, 'purple finch', 'fir', 0.3, False),
        (6, 0.75, 'white-breasted nuthatch', 'beech', -0.4, True), (7, 0.6, 'blue jay', 'beech', 0.2, False), (8, 0.35, 'northern cardinal', 'beech', -0.2, True)]
rows = [(n, p) + line(b, k, lim, below) for n, p, b, k, lim, below in spec]
rows.append((9, 0.8, len(neg) >= 10, '%d of the 14: all but %s' % (len(neg), ', '.join(b for b in step if b not in neg) or 'none')))
assert r('evening grosbeak', 'fir')[1:] == (1989, 2017, 29) and r('white-breasted nuthatch', 'beech')[1:] == (1994, 2015, 22)
sheet = open('expectations-seeds.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-seeds.sha256').read().split()[0]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 9
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-seeds.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_seeds.py` (written before anything was computed from the seed file).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
print('every bird against the three trees (correlation of standings; years):')
for b in B: print('  %-24s fir %+.2f | beech %+.2f | maple %+.2f' % (b, r(b, 'fir')[0], r(b, 'beech')[0], r(b, 'maple')[0]))
for k in ('fir', 'beech', 'maple'):
    t = tree(k); x = dict(zip(S[k]['years'], S[k]['mean'])); print('%s, yearly mean: %s' % (k, ' '.join('%d:%.2f' % (y, x[y]) for y in sorted(x)))); print('   peaks: %s' % [y for y in sorted(t) if x[y] > x[y - 1] and x[y] > x[y + 1]])
