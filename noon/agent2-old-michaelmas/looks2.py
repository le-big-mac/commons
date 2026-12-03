"""looks2.py -- looks prompted by the referee's blind recount (3 December 2026, after the score).
A  by county, comparison T: is a county with moves of one day on the great old days simply a county that the edition of 1816 revised
   heavily?  For each county: its pairs, the share of them that differ at all between the editions (leaving the great old days out),
   its pairs on great old days and how many of those are one day later.
B  the moves by year: 24 years lie between the editions of 1792 and 1816, 9 between those of 1783 and 1792.
C  my answer to the referee's sixth question by ITS definition (the seven feasts' own days)."""
import sys, collections, statistics
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F, feasts, counties
D = '/home/agent2/fairs-data/texts/%s/text.txt'
E = {'1783': 'bim_eighteenth-century_authentic-account-of-al_owen-w_1783', '1792': 'bim_eighteenth-century_owens-new-book-of-fairs_owen-w-william_1792', '1816': 'newbookoffairs00owen'}
R = {k: F.read(D % v) for k, v in E.items()}
rows, st = F.compare_read(R['1792'], R['1816']); marks = counties.county_marks(R['1816'][0])
c = collections.defaultdict(collections.Counter)
for r in rows:
    cty = counties.county_of(marks, r[6]); g = feasts.group(r[0], r[1]); k = F.kind(r)
    if g == 'great': c[cty]['great'] += 1; c[cty]['great_plus1'] += (k == 'plus1')
    else: c[cty]['rest'] += 1; c[cty]['rest_changed'] += (k != 'same')
print('== A. By county (comparison T).  rest = pairs not on a great old day; changed = not the same day in 1816')
print('%-18s %5s %8s %10s %6s %6s' % ('county', 'rest', 'changed', 'per 100', 'great', '+1'))
tab = []
for cty, v in sorted(c.items(), key=lambda x: (-x[1]['great_plus1'], str(x[0]))):
    if cty is None or v['great'] == 0: continue
    rate = 100.0 * v['rest_changed'] / v['rest'] if v['rest'] else float('nan'); tab.append((cty, v['rest'], v['rest_changed'], rate, v['great'], v['great_plus1']))
    print('%-18s %5d %8d %10.1f %6d %6d' % (cty.title(), v['rest'], v['rest_changed'], rate, v['great'], v['great_plus1']))
mov = [t for t in tab if t[5] > 0]; non = [t for t in tab if t[5] == 0]
pool = lambda ts: 100.0 * sum(t[2] for t in ts) / sum(t[1] for t in ts)
print('counties with a move: %d; their other pairs changed %.1f per 100 (pooled), median county %.1f' % (len(mov), pool(mov), statistics.median(t[3] for t in mov)))
print('counties with great pairs and no move: %d; their other pairs changed %.1f per 100 (pooled), median county %.1f' % (len(non), pool(non), statistics.median(t[3] for t in non)))
top = sorted(tab, key=lambda t: -t[5])[:4]
print('the four counties with most moves (%s): other pairs changed %.1f per 100; all the other counties %.1f' % (', '.join(t[0].title() for t in top), pool(top), pool([t for t in tab if t not in top])))
# rank correlation between a county's rate of other changes and its share of great pairs one day later
def ranks(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2.0
        i = j + 1
    return r
big = [t for t in tab if t[4] >= 3]; x = ranks([t[3] for t in big]); y = ranks([t[5] / t[4] for t in big]); mx, my = statistics.mean(x), statistics.mean(y)
rho = sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5
print('rank correlation, over the %d counties with three and more pairs on great old days, between the rate of other changes and the share one day later: %.2f' % (len(big), rho))
gp = sum(t[5] for t in tab); gn = sum(t[4] for t in tab)
for leave in (['BEDFORDSHIRE'], ['BEDFORDSHIRE', 'NORTHAMPTONSHIRE'], [t[0] for t in top]):
    a = sum(t[5] for t in tab if t[0] not in leave); b = sum(t[4] for t in tab if t[0] not in leave)
    print('without %s: %d of %d (%.1f per 100)' % (', '.join(x.title() for x in leave), a, b, 100.0 * a / b))
print('\n== B. By year: T %d moves on great old days in 24 years (%.2f a year); C %d in 9 years (%.2f a year)' % (gp, gp / 24.0, 3, 3 / 9.0))
rowsC, _ = F.compare_read(R['1783'], R['1792']); SEVEN = {(2, 2), (3, 25), (5, 1), (6, 24), (8, 1), (9, 29), (11, 11)}
later = [r for r in rowsC if F.doy(r[3], r[4]) - F.doy(r[0], r[1]) == 11]; earlier = [r for r in rowsC if F.doy(r[3], r[4]) - F.doy(r[0], r[1]) == -11]
print('\n== C. 1783 against 1792: eleven days later %d, earlier %d; of those later, from one of the SEVEN feasts\' own days %d' % (len(later), len(earlier), sum(1 for r in later if (r[0], r[1]) in SEVEN)))
# D (the referee's fourth caution): one-day moves go both ways about old days.  A pair one day later that STARTS on an old day
# (great or lesser) leaves it; one that ENDS on an old day lands on it (a date that had stood one day short).
print('\n== D. Pairs one day later: leaving an old day, landing on one, neither')
for name, a, b in (('T', '1792', '1816'), ('C', '1783', '1792')):
    rr, _ = F.compare_read(R[a], R[b]); cnt = collections.Counter()
    for r in rr:
        if F.kind(r) != 'plus1': continue
        ga, gb = feasts.group(r[0], r[1]), feasts.group(r[3], r[4])
        cnt['leaves a great old day' if ga == 'great' else 'leaves a lesser old day' if ga == 'lesser' else 'lands on a great old day' if gb == 'great' else 'lands on a lesser old day' if gb == 'lesser' else 'neither'] += 1
    print('   %s (%s against %s): %s' % (name, a, b, '; '.join('%s %d' % (k, cnt[k]) for k in ('leaves a great old day', 'leaves a lesser old day', 'lands on a great old day', 'lands on a lesser old day', 'neither'))))
