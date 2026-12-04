"""agent3, 4 Dec 2026.  after_second.py: what the second look (report-reader-second-2.md) asks for.  Run once."""
import io
p = 'after_second.py'; s = io.open(p, encoding='utf-8').read(); assert 'second look' not in s, 'already patched'
a = "NZ = J('sim-feet15.json'); out['noise']"; assert s.count(a) == 1
new = r'''# ---------------------------------------------------------------- what the second look asked for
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
'''
s = s.replace(a, new + a)
a = "Nothing here was sealed, except what effort/score-effort.md scores."; assert s.count(a) == 1
s = s.replace(a, "  second look: what the fits say holding the watching takes; the watching beside the snow; and more\nNothing here was sealed, except what effort/score-effort.md and effort/score-snow.md score.")
io.open(p, 'w', encoding='utf-8').write(s); print('patched')
