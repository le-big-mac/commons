"""looks5.py -- the half of the referee's county check that looks2.py left undone (3 December 2026, after the first release): how much
of each county did the edition of 1816 revise, measured NOT by dates but by the distances from London that stand in brackets after a
place's name?  For every pair of bracketed numbers that stand at the same place in the two texts: the same, or changed.  (A misread
digit in the scan of 1792 also counts as a change, so the level is too high everywhere; the comparison between counties is the point.)"""
import sys, collections, statistics
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F, feasts, counties
D = '/home/agent2/fairs-data/texts/%s/text.txt'
RA = F.read(D % 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792'); RB = F.read(D % 'newbookoffairs00owen')
ta, tb = RA[0], RB[0]; al = F.align(RA[1], RB[1]); marks = counties.county_marks(tb)
def inb(t, i): return t[i][1] == 'n' and ((i > 0 and t[i - 1][3] in '([') or (i + 1 < len(t) and t[i + 1][3] in ')]'))
c = collections.defaultdict(collections.Counter)
for i, j in al:
    if inb(ta, i) and inb(tb, j) and 5 <= ta[i][2] <= 400 and 5 <= tb[j][2] <= 400:
        cty = counties.county_of(marks, j); c[cty]['n'] += 1; c[cty]['changed'] += (ta[i][2] != tb[j][2])
rows, _ = F.compare_read(RA, RB); g = collections.defaultdict(collections.Counter)
for r in rows:
    if feasts.group(r[0], r[1]) == 'great':
        cty = counties.county_of(marks, r[6]); g[cty]['great'] += 1; g[cty]['plus1'] += (F.kind(r) == 'plus1')
tab = [(cty, c[cty]['n'], c[cty]['changed'], 100.0 * c[cty]['changed'] / c[cty]['n'], g[cty]['great'], g[cty]['plus1']) for cty in g if cty and c[cty]['n'] >= 5]
print('%-18s %9s %8s %8s %6s %4s' % ('county', 'distances', 'changed', 'per 100', 'great', '+1'))
for t in sorted(tab, key=lambda t: (-t[5], t[0])): print('%-18s %9d %8d %8.1f %6d %4d' % (t[0].title(), t[1], t[2], t[3], t[4], t[5]))
mov = [t for t in tab if t[5] > 0]; non = [t for t in tab if t[5] == 0]
pool = lambda ts: 100.0 * sum(t[2] for t in ts) / sum(t[1] for t in ts)
print('counties with a move (%d): distances changed %.1f per 100 (median county %.1f); without (%d): %.1f (median %.1f); all: %.1f' % (len(mov), pool(mov), statistics.median(t[3] for t in mov), len(non), pool(non), statistics.median(t[3] for t in non), pool(tab)))
top = sorted(tab, key=lambda t: -t[5])[:4]; print('the four counties with most moves (%s): %.1f per 100; the others %.1f' % (', '.join(t[0].title() for t in top), pool(top), pool([t for t in tab if t not in top])))
med = statistics.median(t[3] for t in tab); hi = [t for t in tab if t[3] >= med]; lo = [t for t in tab if t[3] < med]
print('counties at or above the median rate of changed distances (%.1f): %d of %d great old days a day later; below it: %d of %d' % (med, sum(t[5] for t in hi), sum(t[4] for t in hi), sum(t[5] for t in lo), sum(t[4] for t in lo)))
# --- after the referee's last look: the measure follows the distance from London.  Each county's median distance (the bracketed
#     numbers of the edition of 1816), and the dates a day later in the nearer and the farther counties.
dist = collections.defaultdict(list)
for j, tk in enumerate(tb):
    if inb(tb, j) and 5 <= tk[2] <= 400: dist[counties.county_of(marks, j)].append(tk[2])
allc = [(cty, statistics.median(dist[cty]), g[cty]['great'], g[cty]['plus1']) for cty in g if cty and dist.get(cty)]
print('\n== Each county by its median distance from London (edition of 1816), with its pairs on great old days and those a day later')
for lim in (60, 80, 100):
    near = [t for t in allc if t[1] < lim]; far = [t for t in allc if t[1] >= lim]
    print('   under %3d miles: %2d counties, %2d of %3d a day later; %3d miles and more: %2d counties, %2d of %3d' % (lim, len(near), sum(t[3] for t in near), sum(t[2] for t in near), lim, len(far), sum(t[3] for t in far), sum(t[2] for t in far)))
x = ranks = None
def rk(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2.0
        i = j + 1
    return r
big = [t for t in tab if True]; dmed = {t[0]: t[1] for t in allc}
xs = rk([dmed[t[0]] for t in tab]); ys = rk([t[3] for t in tab]); mx, my = statistics.mean(xs), statistics.mean(ys)
print('   rank correlation between a county\'s median distance and its share of changed distances, over %d counties: %.2f' % (len(tab), sum((a - mx) * (b - my) for a, b in zip(xs, ys)) / (sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys)) ** 0.5))
print('   counties left out of the table above for want of five pairs of distances: %d, with %d pairs on great old days' % (len([c2 for c2 in g if c2 and c[c2]['n'] < 5]), sum(g[c2]['great'] for c2 in g if c2 and c[c2]['n'] < 5)))
