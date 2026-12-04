"""agent3, 4 Dec 2026.  AFTERWARDS, for the addition (three-more-looks.md): what its reader summed by hand,
recomputed from the summaries of the three folders, the yearly oak means (which stay at home) and after.json.
usage: after_more.py OUT.json     (run in ~/summer)"""
import json, sys
J = lambda n: json.load(open(n)); C, B, E15 = '1997-2007', '2012-2022', '1997-2011'; out = {}
ev = lambda T, a, b: sum(((T[str(w)] > 0) if w % 2 == 0 else (T[str(w)] < 0)) for w in range(a, b + 1))
stp = lambda T, a, b: sum((1 if w % 2 == 0 else -1) * T[str(w)] for w in range(a, b + 1)) / (b - a + 1)
# ---- fruit
FW, FN, FD, FJ = (J('fruit/summary-%s.json' % k) for k in ('winter', 'november', 'm12', 'm1')); ff = J('fruit/fit-winter.json')
st = lambda S, b, s: S['birds'][b]['M2'][s]['step']; T = lambda S, b: S['birds'][b]['M2']['standing']
o = {}
for b in ('northern flicker', 'downy woodpecker', 'northern mockingbird', 'carolina wren'):
    o[b] = {'even_1997_2011': ev(T(FW, b), 1997, 2011), 'even_2012_2022': ev(T(FW, b), 2012, 2022), 'steps': [st(FW, b, C), st(FW, b, B)]}
o['goldfinch_november'] = [st(FN, 'american goldfinch', C), st(FN, 'american goldfinch', B)]; o['robin_months'] = {k: [st(S, 'american robin', C), st(S, 'american robin', B)] for k, S in (('Nov', FN), ('Dec', FD), ('Jan', FJ))}
o['robin_winter'] = [st(FW, 'american robin', C), st(FW, 'american robin', B)]
new = [b for b in FW['birds'] if b != 'northern cardinal']; o['new_birds_november_9_of_11'] = {b: ev(T(FN, b), 2012, 2022) for b in new if ev(T(FN, b), 2012, 2022) >= 9}
o['share'] = {b: 100 * ff['birds'][b]['checklists_with'] / ff['checklists_used'] for b in FW['birds']}
out['fruit'] = o
print('FRUIT. flicker: %d of 15, then %d of 11 (steps %+.2f, %+.2f); downy woodpecker: %d of 15, then %d of 11 (%+.2f, %+.2f); goldfinch in November %+.2f, %+.2f' % (o['northern flicker']['even_1997_2011'], o['northern flicker']['even_2012_2022'], *o['northern flicker']['steps'], o['downy woodpecker']['even_1997_2011'], o['downy woodpecker']['even_2012_2022'], *o['downy woodpecker']['steps'], *o['goldfinch_november']))
print('   robin by month (1997 to 2007, 2012 to 2022): ' + '; '.join('%s %+.2f, %+.2f' % (k, v[0], v[1]) for k, v in o['robin_months'].items()) + '; December to February %+.2f, %+.2f' % tuple(o['robin_winter']))
print('   new birds on the even foot in 9 or more of the 11 Novembers since 2012: ' + ', '.join('%s %d' % kv for kv in o['new_birds_november_9_of_11'].items()))
# ---- south
SW, SN, SD, SJ = (J('south/summary-%s.json' % k) for k in ('winter', 'november', 'm12', 'm1')); car = 'northern cardinal'; s = {}
T0, T2 = SW['birds'][car]['M0']['standing'], SW['birds'][car]['M2']['standing']; TN = SN['birds'][car]['M2']['standing']
s['cardinal_winter_even'] = {'M0': ev(T0, 1997, 2022), 'M2': ev(T2, 1997, 2022)}; s['cardinal_winter_M0_off'] = [w for w in range(1997, 2023) if not (((T0[str(w)] > 0) if w % 2 == 0 else (T0[str(w)] < 0)))]
s['cardinal_winter_M2_smallest'] = sorted(((abs(T2[str(w)]), w, T2[str(w)]) for w in range(1997, 2023)))[:4]; s['cardinal_november_even'] = ev(TN, 1997, 2022); s['cardinal_november_off'] = [[w, TN[str(w)]] for w in range(1997, 2023) if not (((TN[str(w)] > 0) if w % 2 == 0 else (TN[str(w)] < 0)))]
s['cardinal_november_1995_1997'] = [TN[str(w)] for w in (1995, 1996, 1997)]
s['fits'] = {k: [J('south/fit-%s.json' % k)['checklists_used'], J('south/fit-%s.json' % k)['sites']] for k in ('winter', 'november', 'm12', 'm1')}
s['both_spans_november'] = [b for b in SN['birds'] if SN['birds'][b]['M2'][C]['step'] >= 0.8 and SN['birds'][b]['M2'][B]['step'] >= 0.8]
s['starling'] = {k: [S['birds']['european starling']['M2'][C]['step'], S['birds']['european starling']['M2'][B]['step']] for k, S in (('Nov', SN), ('Dec', SD), ('Jan', SJ))}
TW = SN['birds']['red-bellied woodpecker']['M2']['standing']; s['woodpecker_at_oak_years'] = [[ev(TW, 1997, 2008), 12], [ev(TW, 2009, 2015), 7], [ev(TW, 2016, 2022), 7]]
out['south'] = s
print('SOUTH. cardinal, December to February: sites alone %d of 26 (not %s); snow and watching held %d of 26, the smallest standings %s' % (s['cardinal_winter_even']['M0'], s['cardinal_winter_M0_off'], s['cardinal_winter_even']['M2'], ', '.join('%d: %+.2f' % (w, v) for _, w, v in s['cardinal_winter_M2_smallest'])))
print('   cardinal, November: %d of 26; off: %s; 1995 to 1997: %s' % (s['cardinal_november_even'], s['cardinal_november_off'], ', '.join('%+.1f' % v for v in s['cardinal_november_1995_1997'])))
print('   fits (checklists, sites): ' + '; '.join('%s %d, %d' % (k, v[0], v[1]) for k, v in s['fits'].items()))
print('   birds with a November step of 0.8 or more on the even foot in both spans: %d of 13: %s' % (len(s['both_spans_november']), ', '.join(s['both_spans_november'])))
print('   starling: ' + '; '.join('%s %+.2f, %+.2f' % (k, v[0], v[1]) for k, v in s['starling'].items()) + ' | woodpecker with the stretches cut at the oaks\' years (1997-2008, 2009-2015, 2016-2022): ' + ', '.join('%d of %d' % tuple(x) for x in s['woodpecker_at_oak_years']))
# ---- oaks (the yearly means stay at home)
O = J('acorns/oak-series.json')['series']; a = {}
def feet(d, lo, hi):
    n = t = 0
    for y in d:
        if lo <= y <= hi and y - 1 in d and y + 1 in d:
            v = d[y] - (d[y - 1] + d[y + 1]) / 2
            if v != 0: t += 1; n += (v > 0) if y % 2 else (v < 0)
    return n, t
grp = {'north_carolina': [x for x in O if x['latitude'] < 39], 'ohio': [x for x in O if 39 <= x['latitude'] < 40], 'north': [x for x in O if x['latitude'] >= 40]}; assert (len(grp['north_carolina']), len(grp['ohio']), len(grp['north'])) == (7, 2, 13)
for g, L in grp.items():
    r = {}
    for lab, lo, hi in (('to_2007', 1997, 2007), ('from_2008', 2008, 2017), ('before_2001', 1997, 2000)):
        n = t = 0
        for x in L:
            d = dict(zip(x['years'], x['mean'])); p, q = feet(d, lo, hi); n += p; t += q
        r[lab] = [n, t]
    a[g] = r
def evodd(x):
    d = dict(zip(x['years'], x['mean'])); e = [v for y, v in d.items() if 1996 <= y <= 2018 and y % 2 == 0]; o_ = [v for y, v in d.items() if 1996 <= y <= 2018 and y % 2]; return sum(e) / len(e) > sum(o_) / len(o_)
a['even_mean_larger'] = {'south': [sum(evodd(x) for x in grp['north_carolina'] + grp['ohio']), 9], 'north': [sum(evodd(x) for x in grp['north']), 13]}
a['ohio_years_with_both_neighbours'] = [len([y for y in x['years'] if 1997 <= y <= 2017 and y - 1 in x['years'] and y + 1 in x['years']]) for x in grp['ohio']]; a['ohio_missing_years'] = [[y for y in range(min(x['years']), max(x['years']) + 1) if y not in x['years']] for x in grp['ohio']]
a['last_year'] = max(max(x['years']) for x in grp['north_carolina'] + grp['ohio']); a['places_south'] = sorted({(x['latitude'], x['longitude']) for x in grp['north_carolina'] + grp['ohio']})
out['oaks'] = a
print('OAKS. on the odd-heavy foot, up to 2007 and from 2008: ' + '; '.join('%s %d of %d, %d of %d' % (g, a[g]['to_2007'][0], a[g]['to_2007'][1], a[g]['from_2008'][0], a[g]['from_2008'][1]) for g in grp) + ' | standings before 2001 in the south: %d' % (a['north_carolina']['before_2001'][1] + a['ohio']['before_2001'][1]))
print('   series whose even years have the larger mean: south %d of %d, north %d of %d | Ohio: years with both neighbours %s, years missing %s | the southern series end in %d | places %s' % (*a['even_mean_larger']['south'], *a['even_mean_larger']['north'], a['ohio_years_with_both_neighbours'], a['ohio_missing_years'], a['last_year'], a['places_south']))
# ---- the split of the northern step for other birds, and with the sites alone
A = J('after.json'); m2, m0 = A['steps_by_month_M2'], A['steps_by_month_M0']; sp = {}
for b in (car, 'red-bellied woodpecker', 'tufted titmouse', 'blue jay'):
    sp[b] = {'kept': [(x + y) / 2 for x, y in zip(m2[b][C], m2[b][B])], 'changed': [(y - x) / 2 for x, y in zip(m2[b][C], m2[b][B])]}
sp['cardinal_changed_sites_alone'] = [(y - x) / 2 for x, y in zip(m0[car][C], m0[car][B])]; out['split'] = sp
print('SPLIT (north, snow held; Nov, Dec, Jan, Feb, Mar-Apr). ' + '; '.join('%s kept %s, changed %s' % (b, ' '.join('%+.1f' % v for v in sp[b]['kept']), ' '.join('%+.1f' % v for v in sp[b]['changed'])) for b in (car, 'red-bellied woodpecker', 'tufted titmouse', 'blue jay')))
print('   cardinal, changed part with the sites alone: ' + ' '.join('%+.2f' % v for v in sp['cardinal_changed_sites_alone']))
sim = J('sim-feet.json'); out['noise'] = sim; print('NOISE. 19 or more of 26 by noise alone: once in %.0f; 20 or more: once in %.0f; 26: once in %.0f; a coin: once in 69' % (1 / sim['p_at_least']['19'], 1 / sim['p_at_least']['20'], 1 / sim['p_at_least']['26']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
