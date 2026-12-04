"""agent3, 4 Dec 2026.  AFTERWARDS, for the second addition as its reader left it (report-reader-second.md): the
figures that the reader reckoned by hand, and those its findings ask for, made here by program from the files.
  eBird    the total of November records and where its step lies; the records themselves of some birds (not their
           shares); the cardinal's share outside the six Novembers around the two leaps of the total; its smallest
           standing; the red-bellied woodpecker's southern Novembers in two stretches
  watchers what the six birds lose among the quiet site-winters; the eleven Novembers 1997 to 2007, when the
           northern birds came in odd years; how much of the species count's step the eight northern birds are
  faults   the entry methods by November
  effort   the sealed count of effort/ and its split, with a bound on what the shift between classes could make
  noise    13 and 14 of 15
  second look: what the fits say holding the watching takes; the watching beside the snow; and more
Nothing here was sealed, except what effort/score-effort.md and effort/score-snow.md score.     usage: after_second.py OUT.json"""
import json, os, re, math, sys, collections
H = os.path.dirname(os.path.abspath(__file__)) + '/'; J = lambda n: json.load(open(H + n)); R = lambda n: open(H + n, encoding='utf-8').read()
YEARS = list(range(2008, 2023)); out = {}
def stand(s, years=YEARS): return {y: s[y] - (s[y - 1] + s[y + 1]) / 2 for y in years}
ev = lambda T, y: (T[y] > 0) if y % 2 == 0 else (T[y] < 0); sg = lambda T, y: (1 if y % 2 == 0 else -1) * T[y]
def feet(T, years=None):
    ys = [y for y in sorted(T) if years is None or y in years]; return [int(sum(ev(T, y) for y in ys)), len(ys), sum(sg(T, y) for y in ys) / len(ys), ''.join('E' if ev(T, y) else 'o' for y in ys)]
P = lambda *a: print(*a)
# ---------------------------------------------------------------- eBird
D = H + 'ebird/gbif/'; keys = dict(J('ebird/gbif/keys.json')); keys.update(J('ebird/gbif/keys-more.json')); keys.pop('all birds')
def series(box, bird):
    a = json.load(open(D + 'counts-%s-%s.json' % (box, bird.replace(' ', '-')))); return {int(c['name']): c['count'] for c in a['facets'][0]['counts']}
REF = ['mallard', 'canada goose', 'ring-billed gull', 'great blue heron', 'red-tailed hawk', 'american crow']; LEAP = (2011, 2012, 2013, 2019, 2020, 2021); REST = [y for y in YEARS if y not in LEAP]; assert len(REST) == 9
lg = lambda s: {y: 100 * math.log(v) for y, v in s.items() if v > 0}; ratio = lambda a, b: {y: 100 * math.log(a[y] / b[y]) for y in a if y in b and a[y] > 0 and b[y] > 0}
EB = {}
P('eBird, afterwards. Standings are in hundredths of a logarithm (a standing of +10 is a value 1.105 times the mean of its two neighbours).')
for box in ('north', 'south'):
    allb = series(box, 'all birds'); ref = collections.Counter()
    for b in REF: ref.update(series(box, b))
    T = stand(lg(allb)); tot = feet(T); o = {'total': tot, 'total_in_leaps': feet(T, LEAP), 'total_rest': feet(T, REST), 'leaps_part_of_step': sum(sg(T, y) for y in LEAP) / sum(sg(T, y) for y in YEARS)}
    o['total_standings'] = {str(y): round(T[y], 2) for y in YEARS}
    for name, s in (('six', dict(ref)), ('mallard', series(box, 'mallard')), ('house sparrow', series(box, 'house sparrow')), ('northern cardinal', series(box, 'northern cardinal')), ('mourning dove', series(box, 'mourning dove'))): o['own_records_' + name] = feet(stand(lg(s)))
    car = series(box, 'northern cardinal'); Tc = stand(ratio(car, allb)); Tr = stand(ratio(car, dict(ref))); ymin = min(YEARS, key=lambda y: sg(Tc, y))
    o['cardinal_share'] = feet(Tc); o['cardinal_share_rest'] = feet(Tc, REST); o['cardinal_share_leaps'] = feet(Tc, LEAP); o['cardinal_ratio_rest'] = feet(Tr, REST); o['cardinal_smallest'] = [ymin, sg(Tc, ymin), car[ymin]]
    o['cardinal_share_in_100'] = {str(y): round(100.0 * car[y] / allb[y], 3) for y in range(2007, 2024)}
    Tw = stand(ratio(series(box, 'red-bellied woodpecker'), allb)); o['woodpecker_2008_2015'] = feet(Tw, range(2008, 2016)); o['woodpecker_2016_2022'] = feet(Tw, range(2016, 2023))
    Tsix = stand(ratio(dict(ref), allb)); o['six_share'] = feet(Tsix)
    EB[box] = o
    P('%s: total of November records: %d of 15, step %+.1f %s | the six Novembers %s: %d of 6, %+.1f, which is %.0f in 100 of the whole step | the other nine: %d of 9, %+.1f' % (box.upper(), tot[0], tot[2], tot[3], '/'.join(map(str, LEAP)), o['total_in_leaps'][0], o['total_in_leaps'][2], 100 * o['leaps_part_of_step'], o['total_rest'][0], o['total_rest'][2]))
    P('   the records themselves (not shares): ' + '; '.join('%s %d of 15, %+.1f' % (n, o['own_records_' + n][0], o['own_records_' + n][2]) for n in ('six', 'mallard', 'house sparrow', 'mourning dove', 'northern cardinal')))
    P('   the six\'s share of all records: %d of 15, %+.1f' % (o['six_share'][0], o['six_share'][2]))
    P('   the cardinal\'s share of all records: %d of 15, %+.1f | in the nine Novembers away from the leaps: %d of 9, %+.1f | in the six: %d of 6, %+.1f | against the six birds, the nine: %d of 9, %+.1f' % (o['cardinal_share'][0], o['cardinal_share'][2], o['cardinal_share_rest'][0], o['cardinal_share_rest'][2], o['cardinal_share_leaps'][0], o['cardinal_share_leaps'][2], o['cardinal_ratio_rest'][0], o['cardinal_ratio_rest'][2]))
    P('   its smallest standing toward the even foot: %d, %+.1f (%s records of the cardinal that November)' % (ymin, o['cardinal_smallest'][1], format(car[ymin], ',')))
    P('   its share of all records, in 100: ' + ' '.join('%s:%.2f' % (y, v) for y, v in o['cardinal_share_in_100'].items()))
    P('   the red-bellied woodpecker\'s share: 2008 to 2015: %d of 8, %+.1f %s | 2016 to 2022: %d of 7, %+.1f %s' % (o['woodpecker_2008_2015'][0], o['woodpecker_2008_2015'][2], o['woodpecker_2008_2015'][3], o['woodpecker_2016_2022'][0], o['woodpecker_2016_2022'][2], o['woodpecker_2016_2022'][3]))
out['ebird'] = EB
# ---------------------------------------------------------------- the watchers
sw = R('watchers/score-watchers.md'); Wt = {(a, b): [(int(x.split(' of ')[0]), float(x.split(', ')[1])) for x in c.split(' | ')] for a, b, c in re.findall(r'^\| ([a-z -]+) \| (north|south) \| (.*) \|$', sw, re.M)}; assert len(Wt) == 12 and all(len(v) == 3 for v in Wt.values())
WA = {}; WA['loss_among_quiet'] = {'%s, %s' % k: round(v[0][1] - v[1][1], 2) for k, v in Wt.items()}; WA['all_above_both'] = sorted('%s, %s' % k for k, v in Wt.items() if v[0][1] > v[1][1] and v[0][1] > v[2][1])
dq = {'%s, %s' % k: round(v[2][1] - v[1][1], 2) for k, v in Wt.items()}; WA['others_less_quiet'] = dq; WA['others_less_quiet_mean'] = sum(dq.values()) / len(dq); WA['others_less_quiet_min'] = min(dq.items(), key=lambda t: t[1]); WA['others_less_quiet_max'] = max(dq.items(), key=lambda t: t[1])
m = re.search(r'Checklists fitted: north all ([\d,]+); north quiet ([\d,]+); north visited ([\d,]+); south all ([\d,]+); south quiet ([\d,]+); south visited ([\d,]+)\.', sw); WA['checklists_fitted'] = [int(x.replace(',', '')) for x in m.groups()]
P('The watchers, afterwards (from the table of watchers/score-watchers.md).')
P('   step with all site-winters less the step among the quiet: ' + '; '.join('%s %+.2f' % (k, v) for k, v in WA['loss_among_quiet'].items()))
P('   rows of the 12 in which the step with all site-winters is larger than both parts: %d (%s)' % (len(WA['all_above_both']), '; '.join(WA['all_above_both'])))
P('   the others\' step less the quiet\'s: from %+.2f (%s) to %+.2f (%s), mean %+.2f' % (WA['others_less_quiet_min'][1], WA['others_less_quiet_min'][0], WA['others_less_quiet_max'][1], WA['others_less_quiet_max'][0], WA['others_less_quiet_mean']))
EIGHT = ['red-breasted nuthatch', 'pine siskin', 'redpoll', 'evening grosbeak', 'purple finch', 'pine grosbeak', 'red crossbill', 'white-winged crossbill']; FA = J('faults/summary.json')
for box in ('north', 'south'):
    S = J('watchers/summary-%s-all.json' % box)['birds']; o = {}
    o['1997-2007_M2'] = {b: [S[b]['M2']['1997-2007']['on_even_foot'], S[b]['M2']['1997-2007']['winters'], S[b]['M2']['1997-2007']['step']] for b in ('northern cardinal', 'house sparrow', 'mourning dove', 'red-bellied woodpecker', 'tufted titmouse', 'dark-eyed junco', 'red-breasted nuthatch', 'pine siskin')}
    def raw_step(b, a, c): T = {int(y): v for y, v in S[b]['raw']['standing'].items()}; return sum(sg(T, y) for y in range(a, c + 1)) / (c - a + 1)
    for a, c in ((2008, 2022), (2012, 2022), (1997, 2007)):
        e8 = sum(raw_step(b, a, c) for b in EIGHT) / 100; sp = FA[box]['species']['%d-%d' % (a, c)][2]; o['eight_part_%d_%d' % (a, c)] = [e8, sp, e8 / sp]
    o['cardinal_effort_points_M2'] = {k: v for k, v in S['northern cardinal']['coefficients_M2'].items() if k.startswith('effort=')}; WA[box] = o
    P('   %s, the eleven Novembers 1997 to 2007 (snow and watching held): ' % box + '; '.join('%s %d of %d, %+.2f' % (b, v[0], v[1], v[2]) for b, v in o['1997-2007_M2'].items()))
    P('   %s, the eight northern birds\' own steps, summed, as species on a checklist: ' % box + '; '.join('%s: %+.2f of the species count\'s %+.2f (%.0f in 100)' % (k[11:].replace('_', ' to '), v[0], v[1], 100 * v[2]) for k, v in o.items() if k.startswith('eight_part')))
out['watchers'] = WA
# ---------------------------------------------------------------- the entry methods
F = J('faults/flags-public.json'); fam = lambda lab: 'paper' if lab.startswith('method paper') else 'web' if lab.startswith('method PFW Web') else 'app' if lab.startswith('method PFW Mobile App') else 'none given' if lab == 'method NA' else None
M = {}
for box, w, lab, n in F:
    f = fam(lab)
    if f: M.setdefault(box, {}).setdefault(w, collections.Counter())[f] += n
ME = {}
P('The entry methods, afterwards (November checklists by the method the files give, in 100 of each November\'s checklists; faults/flags-public.json).')
for box in ('north', 'south'):
    sh = {f: {w: 100.0 * M[box][w][f] / sum(M[box][w].values()) for w in range(1994, 2024)} for f in ('paper', 'web', 'app', 'none given')}; o = {f: feet(stand(sh[f])) for f in sh}
    Tp = stand(sh['paper'], range(2008, 2018)); o['paper_2008_2017'] = {'lower_in_even_and_higher_in_odd': int(sum(sg(Tp, y) < 0 for y in Tp)), 'of': len(Tp), 'step': sum(sg(Tp, y) for y in Tp) / len(Tp)}
    o['shares'] = {f: {str(w): round(sh[f][w], 1) for w in (1998, 2003, 2008, 2013, 2018, 2019, 2020, 2021, 2022)} for f in sh}; o['first_app_winter'] = min(w for w in range(1994, 2024) if sh['app'][w] >= 1); ME[box] = o
    P('   %s: ' % box + ' | '.join('%s: %s' % (f, ' '.join('%s:%.0f' % (w, v) for w, v in o['shares'][f].items())) for f in sh))
    P('   %s: Novembers of 2008 to 2022 on the even foot: ' % box + '; '.join('%s %d of 15 (%+.2f)' % (f, o[f][0], o[f][2]) for f in sh) + ' | first November with the mobile app on 1 checklist in 100 or more: %d' % o['first_app_winter'])
    P('   %s: paper, the ten Novembers 2008 to 2017: on the odd foot in %d of %d, step %+.2f in 100' % (box, o['paper_2008_2017']['lower_in_even_and_higher_in_odd'], o['paper_2008_2017']['of'], o['paper_2008_2017']['step']))
out['methods'] = ME
# ---------------------------------------------------------------- the effort
E = J('effort/effort.json'); ES = J('effort/effort-split.json'); gap = max(WA['north']['cardinal_effort_points_M2'].values()); se = R('effort/score-effort.md'); mt = re.search(r'\*\* (\d+) of (\d+) came', se)
EF = {'tally': [int(mt.group(1)), int(mt.group(2))], 'north': {k: E['north'][k][:4] for k in ('long_within', 'half_within', 'long_raw', 'half_raw', 'n')}, 'south': {k: E['south'][k][:4] for k in ('long_within', 'half_within', 'long_raw', 'half_raw', 'n')}, 'split': {b: {t: {k: ES[b][t][k] for k in ('checklists', 'long_within', 'half_within_but_2012_2013', 'long_mean_2008_2022')} for t in ES[b]} for b in ES},
      'means': {b: [E[b]['long_mean_2008_2022'], E[b]['half_mean_2008_2022']] for b in E}, 'half_2012_2013': {b: [E[b]['half_within'][4]['2012'], E[b]['half_within'][4]['2013']] for b in E}, 'largest_other_half_standing': {b: max(abs(v) for y, v in E[b]['half_within'][4].items() if y not in ('2012', '2013')) for b in E},
      'cardinal_widest_gap_between_classes': gap, 'before_2008': {b: {t: {'long': ES[b][t]['long_within_1997_2007'], 'half': ES[b][t]['half_within_1997_2007']} for t in ES[b]} for b in ES}, 'bound_points': {b: E[b]['long_within'][2] / 100 * gap for b in ('north',)}}
P('The reported watching (effort/score-effort.md: %d of %d lines came; effort/effort-split.out, not sealed).' % tuple(EF['tally']))
for b in ('north', 'south'):
    P('   %s: 4 hours or more, sites\' levels out: %d of 15, %+.2f in 100 (of %.1f) | quiet site-winters %d of 15, %+.2f | the others %d of 15, %+.2f' % (b, E[b]['long_within'][0], E[b]['long_within'][2], E[b]['long_mean_2008_2022'], ES[b]['quiet']['long_within'][0], ES[b]['quiet']['long_within'][2], ES[b]['others']['long_within'][0], ES[b]['others']['long_within'][2]))
    P('   %s: half-days, sites\' levels out: %d of 15, %+.3f; the standings of 2012 and 2013: %+.2f and %+.2f, the largest of the other thirteen %.2f; without those two: %d of 13, %+.3f' % (b, E[b]['half_within'][0], E[b]['half_within'][2], EF['half_2012_2013'][b][0], EF['half_2012_2013'][b][1], EF['largest_other_half_standing'][b], ES[b]['all']['half_within_but_2012_2013'][0], ES[b]['all']['half_within_but_2012_2013'][2]))
for b in ('north', 'south'): P('   %s, the eleven Novembers 1997 to 2007: 4 hours or more %d of 11 on the even foot, %+.2f; half-days %d of 11, %+.3f' % (b, ES[b]['all']['long_within_1997_2007'][0], ES[b]['all']['long_within_1997_2007'][2], ES[b]['all']['half_within_1997_2007'][0], ES[b]['all']['half_within_1997_2007'][2]))
SB = {}
for b in ('north', 'south'):
    Tc = {int(y): v for y, v in J('watchers/summary-%s-all.json' % b)['birds']['northern cardinal']['M2']['standing'].items()}; Te = {int(y): v for y, v in ES[b]['all']['long_standings'].items()}; ys = [y for y in range(1995, 2023)]
    o = {'cardinal_2001_2007': feet(Tc, range(2001, 2008)), 'watching_2001_2007': feet(Te, range(2001, 2008)), 'cardinal_2008_2022': feet(Tc, range(2008, 2023)), 'watching_2008_2022': feet(Te, range(2008, 2023)), 'cardinal_1995_2000': feet(Tc, range(1995, 2001)), 'watching_1995_2000': feet(Te, range(1995, 2001)),
         'same_side': int(sum((Tc[y] > 0) == (Te[y] > 0) for y in ys)), 'of': len(ys), 'same_side_2001_2007': int(sum((Tc[y] > 0) == (Te[y] > 0) for y in range(2001, 2008))), 'pairs': {str(y): [round(Te[y], 2), round(Tc[y], 2)] for y in ys}}
    o['ratio_2008_2022'] = o['cardinal_2008_2022'][2] / o['watching_2008_2022'][2]; o['would_be_2001_2007'] = o['ratio_2008_2022'] * o['watching_2001_2007'][2]; SB[b] = o
    P('   %s, the watching (share of long counts) beside the cardinal (snow and watching held), Novembers on the even foot and step: 1995 to 2000: %d of 6, %+.2f and %d of 6, %+.2f | 2001 to 2007: %d of 7, %+.2f and %d of 7, %+.2f | 2008 to 2022: %d of 15, %+.2f and %d of 15, %+.2f' % (b, o['watching_1995_2000'][0], o['watching_1995_2000'][2], o['cardinal_1995_2000'][0], o['cardinal_1995_2000'][2], o['watching_2001_2007'][0], o['watching_2001_2007'][2], o['cardinal_2001_2007'][0], o['cardinal_2001_2007'][2], o['watching_2008_2022'][0], o['watching_2008_2022'][2], o['cardinal_2008_2022'][0], o['cardinal_2008_2022'][2]))
    P('      the two stand on the same side of their neighbours in %d of the %d Novembers 1995 to 2022; in %d of the 7 from 2001 to 2007. At the rate of 2008 to 2022 (%.1f checklists with a cardinal for one long count) the watching of 2001 to 2007 would give the cardinal a step of %+.1f' % (o['same_side'], o['of'], o['same_side_2001_2007'], o['ratio_2008_2022'], o['would_be_2001_2007']))
EF['side_by_side'] = SB
P('   a bound: the cardinal\'s widest gap between two classes of hours is %.1f checklists in 100 (north, M2); %.2f checklists in 100 moving across it would make %.2f' % (gap, E['north']['long_within'][2], EF['bound_points']['north']))
out['effort'] = EF
# ---------------------------------------------------------------- what the second look asked for
P('For the second look (report-reader-second-2.md).')
SIX = ['northern cardinal', 'red-bellied woodpecker', 'tufted titmouse', 'dark-eyed junco', 'house sparrow', 'mourning dove']; L2 = {}
def st(S, b, fit, a, c): T = {int(y): v for y, v in S[b][fit]['standing'].items()}; return sum(sg(T, y) for y in range(a, c + 1)) / (c - a + 1)
tk = {}; against = 0; cells = 0
for b in ('north', 'south'):
    Sm = J('watchers/summary-%s-all.json' % b); S = Sm['birds']; Te = {int(y): v for y, v in ES[b]['all']['long_standings'].items()}; Tc = {int(y): v for y, v in S['northern cardinal']['M2']['standing'].items()}; o = {}
    for a, c in ((2008, 2022), (2012, 2022), (1997, 2007)):
        wfoot = sum(sg(Te, y) for y in range(a, c + 1)) / (c - a + 1); d = {bird: [st(S, bird, 'M1', a, c), st(S, bird, 'M2', a, c)] for bird in SIX}; o['holding_%d_%d' % (a, c)] = {'watching_step': wfoot, 'M1_M2': d, 'takes': {k: v[0] - v[1] for k, v in d.items()}}
        if (a, c) != (2012, 2022): cells += len(SIX); against += sum((v[0] - v[1]) * wfoot > 0 for v in d.values())
        P('   %s, %d to %d (the watching\'s step %+.2f): the step with the sites and the snow held, then with the hours and half-days held too: ' % (b, a, c, wfoot) + '; '.join('%s %.2f, %.2f' % (k, v[0], v[1]) for k, v in d.items()))
    o['same_side_2008_2022'] = int(sum((Tc[y] > 0) == (Te[y] > 0) for y in range(2008, 2023))); o['same_side_1995_2007'] = int(sum((Tc[y] > 0) == (Te[y] > 0) for y in range(1995, 2008)))
    o['cardinal_1997_2000'] = feet(Tc, range(1997, 2001)); o['cardinal_1995_1996'] = [round(Tc[1995], 2), round(Tc[1996], 2)]
    o['quiet_less_whole'] = {'2008-2022': ES[b]['quiet']['long_within'][2] - ES[b]['all']['long_within'][2], '1997-2007': ES[b]['quiet']['long_within_1997_2007'][2] - ES[b]['all']['long_within_1997_2007'][2]}
    o['watching_without_2019_2021'] = feet(Te, [y for y in range(2008, 2023) if y not in (2019, 2020, 2021)]); o['part_in_2019_2021'] = sum(sg(Te, y) for y in (2019, 2020, 2021)) / sum(sg(Te, y) for y in range(2008, 2023)); o['largest_standing'] = max(range(1995, 2023), key=lambda y: abs(Te[y]))
    Tn = {int(y): v for y, v in Sm['snow']['standing'].items()}; o['snow_2008_2022'] = feet(Tn, range(2008, 2023)); o['watching_with_snow'] = [int(sum((Tn[y] > 0) == (Te[y] > 0) for y in range(1995, 2023))), 28, int(sum((Tn[y] > 0) == (Te[y] > 0) for y in range(1995, 2008))), 13]
    L2[b] = o
    P('   %s: the watching and the cardinal on the same side: %d of 15 from 2008, %d of 13 before | the cardinal 1997 to 2000: %d of 4 on the even foot (%+.2f); its standings of 1995 and 1996: %+.1f, %+.1f' % (b, o['same_side_2008_2022'], o['same_side_1995_2007'], o['cardinal_1997_2000'][0], o['cardinal_1997_2000'][2], o['cardinal_1995_1996'][0], o['cardinal_1995_1996'][1]))
    P('   %s: the watching\'s step among the quiet less the whole: %+.2f from 2008 to 2022, %+.2f from 1997 to 2007' % (b, o['quiet_less_whole']['2008-2022'], o['quiet_less_whole']['1997-2007']))
    P('   %s: the watching without the Novembers 2019 to 2021: %d of 12, %+.2f; those three carry %.0f in 100 of the step of the fifteen; the largest standing of the 28 is in %d' % (b, o['watching_without_2019_2021'][0], o['watching_without_2019_2021'][2], 100 * o['part_in_2019_2021'], o['largest_standing']))
    P('   %s: the share of checklists with snow, 2008 to 2022: %d of 15 on the even foot, step %+.1f in 100 | the watching on the snow\'s side of its neighbours in %d of 28 Novembers from 1995, %d of the 13 before 2008' % (b, o['snow_2008_2022'][0], o['snow_2008_2022'][2], o['watching_with_snow'][0], o['watching_with_snow'][2]))
L2['holding_moves_against_the_watching'] = [int(against), cells]; P('   holding the hours and half-days moves the step away from the watching\'s foot in %d of %d (six birds, two boxes, 2008 to 2022 and 1997 to 2007)' % (against, cells))
SN = J('effort/effort-snow.json'); msn = re.search(r'\*\* (\d+) of (\d+) came', R('effort/score-snow.md')); L2['snow_held'] = {'tally': [int(msn.group(1)), int(msn.group(2))], 'north': [SN['north']['long_sites'][:3], SN['north']['long_sites_snow'][:3]], 'south': [SN['south']['long_sites'][:3], SN['south']['long_sites_snow'][:3]], 'worth_north': SN['north']['snow_points'],
                   'days_2016_2021': [min(SN['north']['days_with_a_checklist'][str(y)] for y in range(2016, 2022)), max(SN['north']['days_with_a_checklist'][str(y)] for y in range(2016, 2022))], 'days_2022': SN['north']['days_with_a_checklist']['2022'], 'days_2023': SN['north']['days_with_a_checklist']['2023']}
P('   the watching with the snow class held (effort/score-snow.md, %d of %d): north %d of 15, %+.2f (without: %d of 15, %+.2f); south %d of 15, %+.2f (without: %d of 15, %+.2f)' % (L2['snow_held']['tally'][0], L2['snow_held']['tally'][1], SN['north']['long_sites_snow'][0], SN['north']['long_sites_snow'][2], SN['north']['long_sites'][0], SN['north']['long_sites'][2], SN['south']['long_sites_snow'][0], SN['south']['long_sites_snow'][2], SN['south']['long_sites'][0], SN['south']['long_sites'][2]))
P('   days of November with a checklist, north: %d to %d from 2016 to 2021; %d in 2022, %d in 2023' % (L2['snow_held']['days_2016_2021'][0], L2['snow_held']['days_2016_2021'][1], L2['snow_held']['days_2022'], L2['snow_held']['days_2023']))
ck = series('south', 'black-capped chickadee'); L2['chickadee_south_records_2008_2022'] = int(sum(ck[y] for y in YEARS)); L2['cardinal_south_records_2008_2022'] = int(sum(series('south', 'northern cardinal')[y] for y in YEARS)); P('   eBird, southern box, records of the 15 Novembers: black-capped chickadee %s; northern cardinal %s' % (format(L2['chickadee_south_records_2008_2022'], ','), format(L2['cardinal_south_records_2008_2022'], ',')))
SS = J('sim-same-side.json'); L2['noise_same_side'] = SS; P('   by noise alone, two unrelated series on the same side: 19 or more of 28: %.3f; 25 or more: %.5f; 12 or more of 13: %.4f; 5 or fewer of 13: %.2f; 13 or more of 15: %.4f; 14 or more: %.4f' % (SS['of_28']['p_at_least']['19'], SS['of_28']['p_at_least']['25'], SS['of_13']['p_at_least']['12'], SS['of_13']['p_at_most']['5'], SS['of_15']['p_at_least']['13'], SS['of_15']['p_at_least']['14']))
out['second_look'] = L2
NZ = J('sim-feet15.json'); out['noise'] = {k: NZ['p_at_least'][k] for k in ('12', '13', '14', '15')}; P('By noise alone, of 15: ' + '; '.join('%s or more: %.4f' % (k, v) for k, v in out['noise'].items()))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
