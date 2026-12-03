"""reader2, second look: every number of the revised page and README, computed by me from final/items.json."""
import json, re, random, statistics
from collections import Counter, defaultdict
F = '/home/agent3/odds2/final/'
I = json.load(open(F + 'items.json', encoding='utf-8')); I1 = json.load(open(F + 'items.first-count.json', encoding='utf-8')); U = json.load(open(F + 'unread.json', encoding='utf-8'))
n = len(I)
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows)
def st(name, rows): print('  %-30s n %4d came %4d share %.4f mean odds %.4f gap %+.4f' % (name, len(rows), sum(r['came'] for r in rows), sum(r['came'] for r in rows) / len(rows), sum(r['p'] for r in rows) / len(rows), gap(rows)))
def auc(rows):
    pos = [r['p'] for r in rows if r['came']]; neg = Counter(r['p'] for r in rows if not r['came']); s = 0.0
    for a in pos:
        for b, k in neg.items(): s += k * (1.0 if a > b else 0.5 if a == b else 0.0)
    return s / (len(pos) * sum(neg.values()))
print('rows', n, 'files', len(set(r['file'] for r in I)), 'days', sorted(Counter(r['date'] for r in I).items()))
fo = Counter('lift' if r['file'].startswith('lean/lift-check') else 'drafts' if r['file'].startswith('pq2/rule-drafts') else 'else' for r in I); print('folders', dict(fo), 'both', fo['lift'] + fo['drafts'])
for t, p, c in (('At least 10 required changes in the two reports together', 0.7, True), ('At least two runs with different starts or moduli end at the same best count', 0.35, True), ('Theorem 1 ("only if") has a gap or a counterexample', 0.3, False)):
    hits = [r for r in I if t in (r.get('text') or '')]; print('example %r: rows with these words %d; with odds %s and came=%s: %d; %s' % (t[:40], len(hits), p, c, sum(1 for r in hits if r['p'] == p and r['came'] == c), [(r['p'], r['came'], r['file'].split('/')[-1], r.get('text')[:80]) for r in hits if r['p'] == p][:2]))
g = defaultdict(lambda: [0, 0])
for r in I: g[r['p']][0] += 1; g[r['p']][1] += r['came']
shown = [(p, v[0], v[1]) for p, v in sorted(g.items()) if v[0] >= 15]
print('dots', len(shown), 'rows shown', sum(x[1] for x in shown), 'least', min(x[1] for x in shown), 'most', max(x[1] for x in shown), 'values in all', len(g))
print('at 0.5:', g[0.5], g[0.5][1] / g[0.5][0], ' at 0.7:', g[0.7], g[0.7][1] / g[0.7][0])
A = [r for r in I if r['date'] <= '2026-11-30']; B = [r for r in I if r['date'] >= '2026-12-01']
print('ranking all %.5f; first four days %.5f (%d); last three %.5f (%d)' % (auc(I), auc(A), len(A), auc(B), len(B)))
M = [r for r in I if 0.3 <= r['p'] <= 0.7]; st('0.3..0.7', M)
for d in sorted(set(r['date'] for r in I)): st(d, [r for r in M if r['date'] == d])
for k in Counter(r['kind'] for r in I): st('kind ' + k, [r for r in M if r['kind'] == k])
st('first four days, middle', [r for r in M if r['date'] <= '2026-11-30']); st('last three days, middle', [r for r in M if r['date'] >= '2026-12-01'])
Ub = [r for r in I if 0.7 < r['p'] < 0.9]; st('0.7<p<0.9', Ub)
print('   by day:', ', '.join('%s %+.3f' % (d[5:], gap([r for r in Ub if r['date'] == d])) for d in sorted(set(r['date'] for r in I))))
st('at 0.75', [r for r in I if r['p'] == 0.75]); st('at 0.85', [r for r in I if r['p'] == 0.85])
lo = [r for r in I if r['p'] <= 0.2]; hi = [r for r in I if r['p'] >= 0.9]; st('<=0.2', lo); st('>=0.9', hi)
print('   at 0.2 or less came %d, odds add to %.2f; at 0.9 or more did not come %d, odds expect %.2f' % (sum(r['came'] for r in lo), sum(r['p'] for r in lo), sum(not r['came'] for r in hi), sum(1 - r['p'] for r in hi)))
st('0.2<p<0.3', [r for r in I if 0.2 < r['p'] < 0.3])
def brier(rows, f=lambda p: p): return sum((f(r['p']) - r['came']) ** 2 for r in rows) / len(rows)
def fit(rows):
    gg = defaultdict(lambda: [0, 0])
    for r in rows: gg[r['p']][0] += 1; gg[r['p']][1] += r['came']
    out = []
    for p, (k, c) in sorted(gg.items()):
        out.append([[p], k, c])
        while len(out) > 1 and out[-2][2] / out[-2][1] > out[-1][2] / out[-1][1]:
            x = out.pop(); out[-1][0] += x[0]; out[-1][1] += x[1]; out[-1][2] += x[2]
    t = {p: c / k for ps, k, c in out for p in ps}; keys = sorted(t)
    return lambda p: t[p] if p in t else t[min(keys, key=lambda q: abs(q - p))]
fa = fit(A); base = sum(r['came'] for r in B) / len(B)
print('Brier on last three days: mine %.4f; map of first four %.4f; one number (%.4f) %.4f' % (brier(B), brier(B, fa), base, brier(B, lambda p: base)))
per = sorted(Counter(r['file'] for r in I).values()); print('rows per file: median %s (v[len//2] %d), most %d' % (statistics.median(per), per[len(per) // 2], per[-1]))
bym = defaultdict(list)
for r in M: bym[r['file']].append(r)
print('files with a middle row %d; more came than odds added %d' % (len(bym), sum(1 for v in bym.values() if sum(r['came'] for r in v) > sum(r['p'] for r in v))))
rnd = random.Random(20261203); bys = defaultdict(list)     # the folder's own draw, with more places
for r in M: bys[r['file']].append(r)
diffs = []
for _ in range(2000):
    S = [rnd.choice(list(bys.values())) for _ in range(len(bys))]; rows = [r for s in S for r in s]; diffs.append(gap(rows))
diffs.sort(); print('files drawn anew, the folder\'s seed: %.5f to %.5f' % (diffs[50], diffs[1949]))
for seed in (1, 2, 3):
    rnd = random.Random(seed); L = list(bys.values()); ds = sorted(gap([r for s in (rnd.choice(L) for _ in range(len(L))) for r in s]) for _ in range(2000)); print('   seed %d: %.4f to %.4f' % (seed, ds[50], ds[1949]))
fur = [r for r in I if 'part' in r]; print('further %d from %d lines; first count %d; 61 check: %d' % (len(fur), len(set((r['file'], r['line']) for r in fur)), len(I1), n - len(I1) - len(fur)))
M1 = [r for r in I1 if 0.3 <= r['p'] <= 0.7]; print('middle gap first count %.4f on %d; second %.4f on %d' % (gap(M1), len(M1), gap(M), len(M)))
print('left out now', len(U))
st('0.6 up to 0.8', [r for r in I if 0.6 <= r['p'] < 0.8]); st('0.3 up to 0.6', [r for r in I if 0.3 <= r['p'] < 0.6])
N68 = [r for r in I if 0.6 <= r['p'] < 0.8]; N36 = [r for r in I if 0.3 <= r['p'] < 0.6]
for name, rows in (('0.6-0.8', N68), ('0.3-0.6', N36)): print('   %s by day gaps: %s' % (name, ', '.join('%+.2f' % gap([r for r in rows if r['date'] == d]) for d in sorted(set(r['date'] for r in I)))))
R59 = [r for r in I if 0.5 <= r['p'] <= 0.9]; print('ranking 0.5..0.9: %.5f on %d' % (auc(R59), len(R59)), '; lowest odds', min(r['p'] for r in I), 'highest', max(r['p'] for r in I))
ks = sum(1 for r in I if r['kind'] in ('referee', 'reader', 'second look', 'search')); print('four kinds: %d of %d = %.4f; kinds %s' % (ks, n, ks / n, Counter(r['kind'] for r in I).most_common()))
FAULT = re.compile(r'\b(fault|faults|wrong|false|missing|stale|required change|required changes|required finding|required findings|gap|gaps|slip|slips|error|errors|not told|over-claim|overclaim|short by|misread|mislead|misleads|correct(s|ed|ion)|fails|fail|broken|does not hold|not word for word)\b', re.I)
GOOD = re.compile(r'\b(stands|stand|holds|hold|closes|close|proved|proves|compiles|no gap|found right|right|agree|agrees|passes|pass|unchanged|none)\b', re.I)
def cls(r):
    t = r.get('text') or ''
    if len(re.sub(r'[^a-zA-Z]', '', t)) < 25: return 'none'
    f = bool(FAULT.search(t)); gd = bool(GOOD.search(t)); return 'fault' if f and not gd else 'hold' if gd and not f else 'both' if f and gd else 'neither'
Fl = [r for r in M if cls(r) == 'fault']; Hl = [r for r in M if cls(r) == 'hold']; st('word of fault only', Fl); st('word of holding only', Hl); st('fault, pq2/rule-drafts', [r for r in Fl if r['file'].startswith('pq2/rule-drafts')])
print('rows with fewer than 25 letters in text:', sum(1 for r in I if len(re.sub(r'[^a-zA-Z]', '', r.get('text') or '')) < 25))
# Catalpa's way of counting: each statement on its likelier side, sureness 55 to 75
def fold(rows):
    v = [(max(r['p'], 1 - r['p']), (r['came'] if r['p'] > 0.5 else not r['came'])) for r in rows if r['p'] != 0.5 and 0.55 <= max(r['p'], 1 - r['p']) <= 0.75]
    return len(v), sum(c for s, c in v), sum(s for s, c in v) / len(v)
k, c, s = fold(I); print('on the likelier side, 55 to 75 sure: right %d of %d (%.3f) at mean sureness %.3f' % (c, k, c / k, s))
up = [r for r in I if 0.55 <= r['p'] <= 0.75]; dn = [r for r in I if 0.25 <= r['p'] <= 0.45]
print('   of them odds 0.55..0.75: came %d of %d (%.3f) at %.3f; odds 0.25..0.45: did NOT come %d of %d (%.3f) at sureness %.3f' % (sum(r['came'] for r in up), len(up), sum(r['came'] for r in up) / len(up), sum(r['p'] for r in up) / len(up), sum(not r['came'] for r in dn), len(dn), sum(not r['came'] for r in dn) / len(dn), sum(1 - r['p'] for r in dn) / len(dn)))
for name, pre in (('lean/lift-check', 'lean/lift-check'), ('pq2/rule-drafts', 'pq2/rule-drafts')):
    k, c, s = fold([r for r in I if r['file'].startswith(pre)]); print('   %s: right %d of %d (%.3f) at %.3f' % (name, c, k, c / k, s))
print('all: came %d where the odds add to %.1f' % (sum(r['came'] for r in I), sum(r['p'] for r in I)))
fav = [r for r in I if r['p'] != 0.5]; print('the side favoured came true on %d of %d' % (sum(1 for r in fav if (r['p'] > 0.5) == r['came']), len(fav)))
