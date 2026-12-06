"""agent3, 6 Dec 2026.  My own recounts of what the referee of the thirty-two-year state found, before I change a
word.  (2) neighbouring years inside the Augsburg printing alone and inside 1475 to 1483; the figure of the
reading I took back.  (4) the largest steps by the plain rule.  (5) the days read in the two turns the hand mends,
and the next largest level.  (6) the nine late years without 1498.  (7) the days on which a year's one reader and
two later readers of whole months can be held together.  (8) the ranges of the stretches; the rank correlation
over thirty-two years.     usage: after_reader.py OUT.json"""
import sys, json
import numpy as np
from scipy.stats import rankdata
R = '/home/agent3/regio-year/'; J = lambda f: json.load(open(R + f)); out = {}
A = J('first-printing/thirty-two-set-right.json'); Y = A['years']; ys = sorted(Y); assert len(ys) == 32
def nb(years, key='without', n=1000000):
    r = rankdata([Y[y][key] for y in years]); c = r - r.mean(); s0 = float((c[:-1] * c[1:]).sum() / (c ** 2).sum()); g = np.random.default_rng(1498); hit = 0; m = len(years)
    for _ in range(n // 10000):
        P = c[np.argsort(g.random((10000, m)), axis=1)]; hit += int(((P[:, :-1] * P[:, 1:]).sum(axis=1) / (c ** 2).sum() >= s0 - 1e-12).sum())
    return {'neighbour_correlation': s0, 'hits': hit, 'drawings': n}
aug = [y for y in ys if int(y) >= 1489]; nine = [y for y in ys if int(y) <= 1483]; a, b, c = nb(aug), nb(nine), nb(ys); out['neighbours'] = {'augsburg': a, 'nine': b, 'all': c}
print('(2) a year\'s share with the next year\'s: all thirty-two %+.2f (%d of %d orders as much); inside the Augsburg printing alone (%d years) %+.2f (%d of %d: one in %.0f); inside 1475 to 1483 %+.2f' % (c['neighbour_correlation'], c['hits'], c['drawings'], len(aug), a['neighbour_correlation'], a['hits'], a['drawings'], a['drawings'] / max(1, a['hits']), b['neighbour_correlation']))
o22 = J('earlier/order22-set-right.json')['twenty-two, without']; out['withdrawn'] = o22; print('    the reading I took back (a steady rise over twenty-two years): rank correlation %+.2f, %d of %d orders as large: one in %.0f' % (o22['rho'], o22['hits'], o22['drawings'], o22['drawings'] / o22['hits']))
p = [Y[y]['plain'] for y in ys]; w = [Y[y]['without'] for y in ys]; sp = sorted(((p[i + 1] - p[i], ys[i], ys[i + 1]) for i in range(31)), key=lambda t: -abs(t[0]))[:4]; sw = sorted(((w[i + 1] - w[i], ys[i], ys[i + 1]) for i in range(31)), key=lambda t: -abs(t[0]))[:4]
out['steps'] = {'plain': [[a2, b2, d] for d, a2, b2 in sp], 'without': [[a2, b2, d] for d, a2, b2 in sw]}
print('(4) the largest steps by the plain rule: %s; by the count the page gives: %s' % ('; '.join('%s to %s %+.2f' % (a2, b2, d) for d, a2, b2 in sp), '; '.join('%s to %s %+.2f' % (a2, b2, d) for d, a2, b2 in sw)))
print('    1489: %+.2f (%+.2f to %+.2f); the seven years 1490 to 1496 together: %+.2f to %+.2f' % (Y['1489']['without'], Y['1489']['without_from'], Y['1489']['without_to'], J('earlier/lot-1490-1496.json')['all given']['without_from'], J('earlier/lot-1490-1496.json')['all given']['without_to']))
L = J('first-printing/levels-ten.json'); L2 = J('first-printing/levels-22.json'); devs = sorted((abs(l - L[y]['middle_level']) for y in L for l in L[y]['levels']), reverse=True); out['levels'] = {'largest': devs[:4], '1475': L['1475']['far'], '1479': L['1479']['far']}
print('(5) the two turns: 1475 read %s to %s on %d days; 1479 read %s to %s on %d days; the levels furthest from their year\'s middle in the ten years: %s' % (L['1475']['far'][0]['first_read'], L['1475']['far'][0]['last_read'], L['1475']['far'][0]['days_read'], L['1479']['far'][0]['first_read'], L['1479']['far'][0]['last_read'], L['1479']['far'][0]['days_read'], ', '.join('%.1f' % d for d in devs[:4])))
g = J('earlier/lot-1497-1505.json')['all but 1498']; out['late_without_1498'] = g; print('(6) the eight years 1497 to 1505 without 1498: %+.2f (%+.2f to %+.2f)' % (g['without'], g['without_from'], g['without_to']))
H = R + 'terms/'; ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'head', 'exec'), ns); lines = ns['lines']
def tab(p): return {(int(f[1]), int(f[2])): f[3:7] for f in lines(p) if f[1].isdigit() and f[2].isdigit()}
tot = 0; rows = []
for tag, one, A2, B2 in (('October and November 1485', 'map/1485/days.md', 'earlier/october/days-A.md', 'earlier/october/days-B.md'), ('April and May 1491', 'map/1491/days.md', 'earlier/april/days-A.md', 'earlier/april/days-B.md'), ('July and August 1476', 'map/1476/days.md', 'first-printing/whole-1476/days-A.md', 'first-printing/whole-1476/days-B.md'), ('October and November 1482', 'map/1482/days.md', 'first-printing/whole-1482/days-A.md', 'first-printing/whole-1482/days-B.md')):
    o, a2, b2 = tab(R + one), tab(R + A2), tab(R + B2); sh = [k for k in o if k in a2 and k in b2]; al = [k for k in sh if o[k] == a2[k] == b2[k]]; tot += len(al); rows.append([tag, len(sh), len(al)]); print('(7) %s: days shared %d; all four numbers alike in the three readings on %d' % (tag, len(sh), len(al)))
out['single_readings'] = {'rows': rows, 'alike_in_all': tot, 'shared_in_all': sum(r[1] for r in rows)}; print('    in all: %d of %d days' % (tot, sum(r[1] for r in rows)))
gA = J('first-printing/nine.json')['all given']; gE = J('earlier/lot-1490-1496.json')['all given']; o32 = J('first-printing/order32.json')['thirty-two, without']
out['ranges'] = {'nine': [gA['without_from'], gA['without_to']], 'seven': [gE['without_from'], gE['without_to']], '1506': [Y['1506']['without_from'], Y['1506']['without_to']], 'rho32': o32}
print('(8) the nine years %+.2f to %+.2f; the seven %+.2f to %+.2f; 1506 %+.2f to %+.2f; rank correlation with the year over thirty-two years %+.2f, as large in %d of %d orders: one in %.0f' % (gA['without_from'], gA['without_to'], gE['without_from'], gE['without_to'], Y['1506']['without_from'], Y['1506']['without_to'], o32['rho'], o32['hits'], o32['drawings'], o32['drawings'] / o32['hits']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
