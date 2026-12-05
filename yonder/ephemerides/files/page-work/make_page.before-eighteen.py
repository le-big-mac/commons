"""agent3, 5 Dec 2026.  Writes ephemerides.html, the account of one year of Regiomontanus's Ephemerides held day by
day against the sky, for the folder in the commons.  Every figure in it is taken here from the study's files:
figdata.json and errors.json (the two years against NASA/JPL's places), the six years' count.json and the pooled
counts under map/ (the aspect hours), the readings' merge.out, the seven scored sheets, and the searcher's report
(each quoted sentence is found in it before it goes into the page).
usage: make_page.py OUT.html"""
import json, os, re, sys, html
H = os.path.dirname(os.path.abspath(__file__)) + '/'; S = os.path.dirname(H.rstrip('/')) + '/'; J = lambda n: json.load(open(S + n, encoding='utf-8')); R = lambda n: open(S + n, encoding='utf-8').read()
F = J('figdata.json'); E = J('errors.json'); V = {}
MON = 'January February March April May June July August September October November December'.split()
day = lambda k: '%d %s' % (int(k[3:]), MON[int(k[:2]) - 1])
a, b = F['1498'], F['1493']
# ---- the Sun
smax = max(max(abs(d[3]) for d in y['days']) for y in (a, b)); assert 24.5 < smax <= 25.04, smax; V['sunmax'] = '25'
for y in (a, b):
    assert y['sun']['most_day'][:2] == '02' and y['sun']['least_day'][:2] == '08' and 24.5 < y['sun']['most'] < 25.5 and -6.9 < y['sun']['least'] < -6.0
V['sunmost'] = '25'; V['sunleast'] = 'six'
# ---- the Moon
assert round(a['moon']['median_size']) == 22 and round(b['moon']['median_size']) == 24; V['moonmed'] = '22 to 24'
for y in (a, b):
    assert 85 < max(abs(y['moon']['least']), abs(y['moon']['most'])) < 95 and y['moon_fit']['at_first_octant'] < -39 and y['moon_fit']['sin_year'] > 5 * abs(y['moon_fit']['cos_year']) and round(y['moon']['median_size_after_fit']) == 14
V['tw98'] = '%.1f' % a['moon_fit']['twice_a_month']; V['tw93'] = '%.1f' % b['moon_fit']['twice_a_month']; assert V['tw98'] == V['tw93'] == '39.6'
V['yr98'] = '%.1f' % a['moon_fit']['yearly']; V['yr93'] = '%.1f' % b['moon_fit']['yearly']; assert V['yr98'] == V['yr93'] == '10.7'
V['left'] = '14'
import math
for y in (a, b):
    v = [d[2] for d in y['days']]; mu = sum(v) / len(v); tot = sum((x - mu) ** 2 for x in v) / len(v); sh = 1 - y['moon_fit']['left_over_spread'] ** 2 / tot; assert 0.64 < sh < 0.72, sh          # 0.70 in 1498, 0.66 in 1493
V['waves'] = 'two thirds'; V['once98'] = '%.1f' % a['moon_fit']['once_a_month']; V['once93'] = '%.1f' % b['moon_fit']['once_a_month']
assert abs(0.66 * 60 - a['moon_fit']['twice_a_month']) < 0.05          # the retold amplitude of 0.66 of a degree is the same figure
# ---- after the reader of the draft (../after_reader.py)
AR = J('after-reader.json'); w98, w93 = AR['1498'], AR['1493']
for w in (w98, w93): assert abs(w['yearly_at_the_clocks_noon'] - w['yearly_by_the_rule']) < 0.1 and '%.1f' % w['twice_at_the_clocks_noon'] == '39.6' and '%.1f' % w['yearly_at_the_clocks_noon'] == '10.7' and round(w['with_two_more']['perigee']) == 16 and round(w['with_two_more']['median_left']) == 11 and w['with_two_more']['sinM'] < -15
V['twclock'] = '39.6'; V['yrclock'] = '10.7'; V['peri'] = '16'; V['left2'] = '11'
V['tw98b'] = '%.1f' % w98['with_two_more']['twice_a_month']; V['tw93b'] = '%.1f' % w93['with_two_more']['twice_a_month']; V['yr98b'] = '%.1f' % w98['with_two_more']['yearly']; V['yr93b'] = '%.1f' % w93['with_two_more']['yearly']
MM = {int(k): max(abs(v[0]), abs(v[1])) for k, v in AR['mercury_by_month'].items()}; assert all(MM[k] < 120 for k in (2, 7, 8)) and all(MM[k] > 120 for k in (1, 3, 4, 5, 6, 9, 10, 11, 12)) and round(MM[6] / 60, 1) == 4.5 and round(MM[11] / 60) == 6
# ---- the Moon taken apart, wave by wave (../terms/waves.py)
WV = J('terms/waves.json'); WR = {tuple(r['k']): r for r in WV['rows']}; assert WV['days'] == 727 and WV['waves_fitted'] == 48
NAMES = [((0, 0, 1, 0), 'with the Moon’s distance from its perigee, M′: the first wave of any theory of the Moon'), ((2, 0, -1, 0), '2D − M′: the evection, which Ptolemy’s theory added'), ((2, 0, 0, 0), '2D, twice the phase: the variation'), ((0, 0, 2, 0), '2M′'), ((0, 1, 0, 0), 'M, with the year'),
         ((0, 0, 0, 2), 'twice the Moon’s distance from its node, where its tilted path crosses the Sun’s'), ((2, 0, -2, 0), '2D − 2M′'), ((2, -1, -1, 0), '2D − M − M′'), ((2, 0, 1, 0), '2D + M′'), ((2, -1, 0, 0), '2D − M'), ((4, 0, -1, 0), '4D − M′'), ((4, 0, 1, 0), '4D + M′'), ((6, 0, -1, 0), '6D − M′')]
for k, _ in NAMES:
    r = WR[k]; assert max(abs(h - r['sky']) for h in r['sky_halves']) < 0.5 and max(abs(h - r['book']) for h in r['book_halves']) < 0.5, k
REMEMBERED = {(0, 0, 1, 0): 377.3, (2, 0, -1, 0): 76.4, (2, 0, 0, 0): 39.5, (0, 0, 2, 0): 12.8, (0, 1, 0, 0): 11.1, (0, 0, 0, 2): 6.9, (2, 0, -2, 0): 3.5, (2, -1, -1, 0): 3.4, (2, 0, 1, 0): 3.2, (2, -1, 0, 0): 2.7}          # the modern series as I remember it, in minutes of arc
for k, v in REMEMBERED.items(): assert abs(WR[k]['sky'] - v) < 1.0, (k, WR[k]['sky'], v)
for k in ((4, 0, -1, 0), (4, 0, 1, 0), (6, 0, -1, 0)): assert WR[k]['sky'] < 1.0 and WR[k]['book'] > 3.5, k          # "three small waves of its own that the real Moon does not have"
for k in ((2, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 2), (2, -1, -1, 0), (2, -1, 0, 0)): assert WR[k]['book'] < 1.5 and WR[k]['sky'] > 2.5, k          # "it lacks three waves of the real Moon", and two smaller ones
assert abs(WR[(0, 0, 1, 0)]['book'] / WR[(0, 0, 1, 0)]['sky'] - 1) < 0.05 and abs(WR[(2, 0, -1, 0)]['book'] / WR[(2, 0, -1, 0)]['sky'] - 1) < 0.05          # "the two great waves ... a little off in size"
V['waverows'] = '\n'.join('<tr><td>%s</td><td class="n">%s</td><td class="n">%.1f</td><td class="n">%.1f</td></tr>' % (n, ('%.0f' % WR[k]['days']) if WR[k]['days'] > 100 else ('%.1f' % WR[k]['days']), WR[k]['sky'], WR[k]['book']) for k, n in NAMES)
V['w4dm'] = '%.1f' % WR[(4, 0, -1, 0)]['book']; V['errmid'] = '%.1f' % WV['error']['middling']; V['wdays'] = '727'; V['wn'] = '48'; V['skyrms'] = '%.1f' % WV['sky']['rms']; V['bookrms'] = '%.1f' % WV['book']['rms']
er = sorted(((r['error'], tuple(r['k'])) for r in WV['rows']), reverse=True); assert [k for _, k in er[:6]] == [(2, 0, 0, 0), (4, 0, -1, 0), (0, 0, 1, 0), (0, 1, 0, 0), (4, 0, 1, 0), (0, 0, 0, 2)], er[:6]
V['e2d'], V['e4dm'], V['emp'], V['em'], V['e4dp'], V['e2f'] = ['%.1f' % e for e, _ in er[:6]]
TA = J('terms/after-reader.json'); assert round(TA['left']['eight']) == 5 and round(TA['left']['thirteen']) == 3 and '%.1f' % TA['left']['all_48'] == V['errmid']; V['left8'] = '5'; V['w6dm'] = '%.1f' % WR[(6, 0, -1, 0)]['book']
for k in ((4, 0, -2, 0), (0, 0, 3, 0)): assert WR[k]['book'] > 2.0 and WR[k]['sky'] < 1.0, k          # among the "at least four smaller" (the reader names four from more.out)
MO = open(S + 'terms/more.out', encoding='utf-8').read(); assert all(x in MO for x in ('+4D -2M\'', '+6D +1M\'', '+2D -3M\'', '+4D +2M\''))
PT, NP = TA['tables_with_the_patch'], TA['ptolemy_crank_alone']; ORDER = [('0D+1M', (0, 0, 1, 0)), ('2D-1M', (2, 0, -1, 0)), ('0D+2M', (0, 0, 2, 0)), ('2D-2M', (2, 0, -2, 0)), ('4D-1M', (4, 0, -1, 0)), ('4D+1M', (4, 0, 1, 0)), ('6D-1M', (6, 0, -1, 0))]
for n, (key, k) in enumerate(ORDER, 1):
    assert abs(abs(PT[key]) - WR[k]['book']) < 1.3 and abs(abs(PT[key]) - abs(WR[k]['book_sin'])) < 1.3, (key, PT[key], WR[k]['book']); V['pt%d' % n] = '%.1f' % abs(PT[key]); V['bk%d' % n] = '%.1f' % WR[k]['book']
assert max(abs(NP[k]) for k in ('4D-1M', '4D+1M', '6D-1M')) < 2.5
assert abs(abs(PT['4D-1M']) / abs(PT['4D+1M']) - 2) < 0.2 and abs(WR[(4, 0, -1, 0)]['book'] / WR[(4, 0, 1, 0)]['book'] - 2) < 0.2          # "the larger twice the smaller, as the book has them"
RT = open(S + 'terms/search/report-search.md', encoding='utf-8').read()
def qt(x): assert x in RT, x; return html.escape(x, quote=False)
V['qtannery'] = qt("La troisième ligne enfin, dont le coefficient correspond environ à 18′, représente une inégalité qui n'est sensible ni aux syzygies ni aux quadratures")
V['qbritton'] = qt('This residual inequality should not be considered a partial correction for the variation, as Tannery [1893, 214] implies, since its argument differs from the argument of the variation.')
for x in ('Ptolemy −6°3′16.1″, Brown −6°17′55.9″', 'The variation ±39′29.9″', '±11′9.9″', '−6′51.6″ sin2F'): assert x in RT, x
T2 = J('terms/after-reader-2.json'); h = abs(T2['halfway_ptolemy_circle']); assert abs(h - (6 * 60 + 3 + 16.1 / 60)) < 0.02; V['halfdms'] = '6°3′%.1f″' % ((h - 363) * 60); assert V['halfdms'] == '6°3′15.8″'
V['ptall'] = '%.1f' % abs(T2['first_wave_all_phases']['ptolemy']); assert V['ptall'] == '370.6' and abs(abs(T2['first_wave_all_phases']['tables']) - abs(PT['0D+1M'])) < 0.05
NP2 = T2['tables_crank_alone']; V['np1'], V['np2'], V['np3'] = ['%.1f' % abs(NP2[k]) for k in ('4D-1M', '4D+1M', '6D-1M')]; assert max(abs(v) for v in NP2.values()) < 2.5
dd = T2['day_by_day']; V['rfit'] = '%.3f' % dd['circle']; V['swing'] = '%.2f' % dd['greatest_swing_deg']; assert V['swing'] == '4.93' == '%.2f' % (4 + 56 / 60.0) and dd['circle_se'] < 0.005 and abs(dd['shift_deg']) < 0.1
V['dmid'] = '%.1f' % dd['middling']; V['drms'] = '%.1f' % dd['rms']; V['d98'] = '%.1f' % dd['rms_1498']; V['d93'] = '%.1f' % dd['rms_1493']; assert 1.0 < dd['middling'] < 2.0          # "reckoned to a minute or two of arc on a middling day"
assert max(abs(abs(PT[key]) - WR[k]['book']) for key, k in ORDER) < 1.25 and sorted((r['book'] for r in WV['rows']), reverse=True)[:7] == sorted((WR[k]['book'] for _, k in ORDER), reverse=True)          # "the book's seven largest waves back to within 1.2"
V['qbritton2'] = qt('is equal to only 0;8,52°')
TU = J('terms/turns.json'); jj, nx = TU['the_turn'], TU['next']; assert (jj['year'], jj['first'], jj['last'], jj['days']) == (1493, '01-06', '02-02', 28) and abs(nx['shift']) < 1.0 and jj['shift'] > 20 * jj['se']
others = [x for x in TU['turns'] if x is not jj and x['days'] >= 8 and not (x['first'] == jj['first'] and x['year'] == jj['year'])]; assert len(others) == 26 and max(abs(x['shift']) for x in others) == abs(nx['shift']) and [(x['first'], x['days']) for x in TU['short_part_turns']] == [('01-01', 5)]
V['jshift'] = '%.1f' % jj['shift']; V['jse'] = '%.1f' % jj['se']; V['jbefore'] = '%.1f' % jj['before']; V['jafter'] = '%.1f' % jj['after']; V['jn'] = '26'; V['jnext'] = '%.1f' % abs(nx['shift']); V['jnextse'] = '%.1f' % nx['se']; V['jprinted'] = '%.1f' % jj['shift_as_printed']
V['jp0'] = '%.0f' % jj['place_first']; V['jp1'] = '%.0f' % (360 - jj['place_last']); assert (V['jshift'], V['jse'], V['jp0'], V['jp1'], V['jnext'], V['jprinted']) == ('4.4', '0.1', '1', '6', '0.9', '4.6')
DC = J('terms/december/december.json'); db = DC['the_turn_before']; assert (db['first'], db['last'], db['days']) == ('1492-12-10', '1493-01-05', 27) and DC['cells'] == DC['same'] == 124 and -1.0 < db['shift'] < 0 and db['se'] < 0.3
V['dshift'] = '%.1f' % abs(db['shift']); V['dse'] = '%.1f' % db['se']; assert 'SCORE: 2 of 2 came' in R('terms/december/count.out')
aft = [x for x in TU['turns'] if x['year'] == 1493 and x['first'] == '02-03']; assert len(aft) == 1 and abs(aft[0]['shift']) < 1.0          # "with the turns before and after it right"
TM = J('terms/turns-more.json'); four = [x for y in ('1489', '1497', '1499', '1506') for x in TM[y]]; spoilt = [x for x in four if x['se'] > 5]; good = [x for x in four if x['se'] <= 5]
assert len(four) == 53 and len(spoilt) == 1 and spoilt[0]['after'] > 50 and max(abs(x['shift']) for x in good) < 1.4 and 10 < sum(x['days'] for x in four) / len(four) < 12; V['tmn'] = '53'; V['tmmax'] = '%.1f' % max(abs(x['shift']) for x in good)
t93 = [x for x in TM['1493'] if x['first'] == '01-06']; assert len(t93) == 1 and 4.2 < t93[0]['shift'] < 4.8 and all(abs(x['shift']) < 1 for x in TM['1498'])          # the lighter count finds the turn of 1493 again, and none in 1498
SL = J('terms/slips.json')['rows']; st = [x[2] for x in SL if x[0] == 1493 and '01-06' <= x[1] <= '02-02']; assert len(st) == 28 and ''.join('+' if x > 0 else '-' for x in st) == '---' + '+' * 15 + '-' * 10          # "behind, then ahead, then behind"
V['jmost'] = '%.0f' % max(abs(x) for x in st); far = [x for x in SL if abs(x[2]) > 8]; inside = [x for x in far if x[0] == 1493 and '01-06' <= x[1] <= '02-02']; V['nfar'] = '%d' % len(far); V['noutside'] = '%d' % (len(far) - len(inside)); assert (V['jmost'], V['nfar'], V['noutside']) == ('15', '31', '14')
assert [x[1] for x in far if x[0] == 1493 and x[1][:2] == '07'] == ['07-21', '07-22', '07-23'] and max(abs(x[2]) for x in far if x not in inside) < 15.5
sv = [o['sun_err'] for o in J('second-year/errors.json')['rows'] if o['whole'] and '01-05' <= o['key'] <= '02-03']; assert max(abs(q - p) for p, q in zip(sv, sv[1:])) < 1.2          # "the book's Sun runs smoothly through those weeks"
# ---- the planets
P = E['planets']; rows = []; sg = lambda v: ('+' if v > 0 else '−') + '%d' % round(abs(v))
for n in ('saturn', 'jupiter', 'mars', 'venus', 'mercury'):
    p = P[n]; assert p['days'] == 79; w = p['largest']
    dg = lambda v: ('+' if v > 0 else '−') + '%.1f' % (abs(v) / 60); rows.append('<tr><td>%s</td><td class="n">%.1f</td><td class="n">%s to %s</td></tr>' % (n.capitalize(), p['median_size'] / 60, dg(p['least']), dg(p['most'])))
V['planetrows'] = '\n'.join(rows); V['pdays'] = '79'
assert round(P['saturn']['median']) == 100 and P['saturn']['least'] > 70 and P['mercury']['largest_day'] == '03-31' and '%.1f' % (P['mercury']['largest'] / 60) == '14.4'
assert all(max(abs(P[n]['least']), abs(P[n]['most'])) < 66 for n in ('jupiter', 'mars', 'venus')) and 60 < P['saturn']['least'] and P['saturn']['most'] < 120; V['marsmax'] = '%.1f' % (max(abs(P['mars']['least']), abs(P['mars']['most'])) / 60); assert V['marsmax'] == '1.1'
V['mercday'] = '31 March 1498'; V['mercdeg'] = '14.4'; assert 27 < 14.4 * 60 / 31 < 29.5; V['widths'] = 'twenty-eight'
SIGNS = 'Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split()
def place(x):
    x %= 360.0; d = int(x % 30); mi = int(round((x % 30 - d) * 60))
    if mi == 60: d += 1; mi = 0
    return '%d°%02d′ of %s' % (d, mi, SIGNS[int(x // 30)])
ex = [o for o in E['rows'] if o['key'] == '03-05'][0]; assert E['moon']['largest_day'] == '03-05' and ex['whole'] and not ex['flagged']
V['exbooksun'] = place(ex['book_sun']) + ' (24 degrees and 17 minutes of arc within the sign)'; V['exbookmoon'] = place(ex['book_moon']); V['exskysun'] = place(ex['sky_sun']); V['exskymoon'] = place(ex['sky_moon'])
assert (place(ex['book_sun']), V['exbookmoon'], V['exskysun'], V['exskymoon']) == ('24°17′ of Pisces', '16°35′ of Leo', '23°53′ of Pisces', '15°09′ of Leo')
for y in (a, b): assert 8.5 < y['sun_fit']['constant'] < 9.5          # "the wave rides some nine minutes of arc high"
# ---- the aspect hours (written out again after the reader's second look: the share is counted without the hours near midnight)
YEARS = ['1489', '1493', '1497', '1498', '1499', '1506']; C = {y: J('map/%s/count.json' % y) for y in YEARS}; TS = J('map/share-ts.json'); A2 = J('after-reader-2.json'); CO = J('map/complement-six.json')
nasp = sum(C[y]['n'] for y in YEARS); assert nasp == 439; V['nasp'] = '439'; pc = lambda v: '%d' % round(100 * v)
na, wona = AR['share_six_without_either_noon'], AR['share_five_without_either_noon']; assert AR['either_noon'] == nasp - na['n'] == 36 and na['n'] == sum(A2[y]['n_without'] for y in YEARS) and AR['switched'] == 17
V['either'] = '36'; V['switched'] = '17'
V['share'], V['sharelo'], V['sharehi'] = pc(na['share']), pc(na['from']), pc(na['to']); assert (V['share'], V['sharelo'], V['sharehi']) == ('53', '38', '67')
V['sharewo'], V['sharewolo'], V['sharewohi'] = pc(wona['share']), pc(wona['from']), pc(wona['to']); by = A2['without_by_years']; V['ylo'], V['yhi'] = pc(by['from']), pc(by['to'])
SH = {y: {'share': A2[y]['without_either_noon'], 'from': A2[y]['without_from'], 'to': A2[y]['without_to'], 'n': A2[y]['n_without']} for y in YEARS}
assert min(YEARS, key=lambda y: SH[y]['share']) == '1493' and max(YEARS, key=lambda y: SH[y]['share']) == '1498'
assert abs(SH['1493']['share']) < 0.1 and SH['1493']['from'] < 0 < SH['1493']['to'] and 0.2 < SH['1493']['to'] < 0.27          # "from none in 1493"; "up to a quarter of it is not ruled out"
assert SH['1498']['share'] > 0.9 and SH['1498']['from'] > 0.5 and SH['1498']['to'] > 1.0          # "nearly all in 1498"; "for most hours or for all"
sp = lambda v: ('−' if round(100 * v) < 0 else '') + '%d' % abs(round(100 * v))
V['hi93'] = 'a quarter'; V['p98'] = sp(A2['1498']['plain_rule']); V['p93'] = sp(A2['1493']['plain_rule']); assert (V['p98'], V['p93']) == ('92', '−21') and 0.93 < SH['1489']['to'] < 1.0 and 0.9 < SH['1499']['to'] < 1.0
for y in ('1489', '1497', '1499', '1506'): assert SH['1493']['share'] < SH[y]['share'] < SH['1498']['share'] and C['1493']['slope'] < C[y]['slope'] < C['1498']['slope'], y          # "they fall in between"
pl, pl5, al = A2['plain_six'], A2['plain_five'], TS['all the years']; assert al['n'] == nasp == pl['n']
V['plain'], V['plainlo'], V['plainhi'] = pc(pl['share']), pc(pl['from']), pc(pl['to']); V['plain5'] = pc(pl5['share']); V['better'], V['betterlo'], V['betterhi'] = pc(al['share']), pc(al['from']), pc(al['to']); V['lsall'] = pc(al['least_squares'])
for y in YEARS: assert abs(A2[y]['plain_rule'] - C[y]['slope'] / 4.5) < 0.03 and abs(A2[y]['as_the_page_had_it'] - TS[y]['share']) < 0.005, y          # the plain rule's share is the rise as a part of the full rise
from scipy.stats import chi2
def odd(ys):
    se = {y: (SH[y]['to'] - SH[y]['from']) / 3.92 for y in ys}; wt = {y: 1 / se[y] ** 2 for y in ys}; mu = sum(wt[y] * SH[y]['share'] for y in ys) / sum(wt.values()); x = sum(((SH[y]['share'] - mu) / se[y]) ** 2 for y in ys); return 1 / chi2.sf(x, len(ys) - 1)
o6, o5 = odd(YEARS), odd([y for y in YEARS if y != '1498']); assert 500 < o6 < 1500 and 40 < o5 < 90, (o6, o5); V['chi6'] = 'a thousand'; V['chi5'] = 'sixty'
assert [tuple(x[:2]) for x in AR['twelve_less_as_well']] == [('1489', '08-05'), ('1493', '09-20')] and all(x[2] == 6.0 and round(x[3]) == 18 for x in AR['twelve_less_as_well'])
c2 = J('map/complement.json'); assert (c2['far'], c2['fits']) == (6, 2) and CO['far'] - c2['far'] == 8 and CO['fits'] - c2['fits'] == 5 and any(r['key'] == '08-05' and r['fits'] for r in c2['years']['1489'])
V['far'] = '%d' % CO['far']; V['fits'] = '%d' % CO['fits']; assert sorted(CO['years']) == YEARS and (CO['far'], CO['fits']) == (14, 7)
fx = [r for y in YEARS for r in CO['years'][y] if r['fits']]; assert any(round(r['printed']) == 3 and round(r['table']) == 21 for r in fx) and any(round(r['printed']) == 14 and round(r['table']) == 10 for r in fx)
V['yearrows'] = '\n'.join('<tr><td>%s</td><td class="n">%d of %d</td><td class="n">%s (%s to %s)</td><td class="n">%s</td><td class="n">%s</td></tr>' % (y, SH[y]['n'], C[y]['n'], sp(SH[y]['share']), sp(SH[y]['from']), sp(SH[y]['to']), sp(A2[y]['plain_rule']), sp(A2[y]['as_the_page_had_it'])) for y in YEARS)
V['yearrows'] += '\n<tr><td>all six</td><td class="n">%d of %d</td><td class="n">%s (%s to %s)</td><td class="n">%s</td><td class="n">%s</td></tr>' % (na['n'], nasp, sp(na['share']), sp(na['from']), sp(na['to']), sp(pl['share']), sp(al['share']))
M98, M93 = A2['moon_1498'], A2['moon_1493']
for w in (M98, M93): assert round(w['perigee_only']['perigee']) == 16 and w['perigee_only']['sinM'] < -15 and round(w['with_node_and_twice_perigee']['node']) in (6, 7) and round(w['with_node_and_twice_perigee']['twice_perigee']) in (5, 6)
assert (round(M98['perigee_only']['median_left']), round(M93['perigee_only']['median_left'])) == (11, 12); V['left2'] = '11 to 12'; V['peri'] = '16'; V['node'] = '6'; V['twoperi'] = '5'
V['tw98b'] = '%.1f' % M98['perigee_only']['twice_a_month']; V['tw93b'] = '%.1f' % M93['perigee_only']['twice_a_month']; V['yr98b'] = '%.1f' % M98['perigee_only']['yearly']; V['yr93b'] = '%.1f' % M93['perigee_only']['yearly']; assert (V['tw98b'], V['tw93b'], V['yr98b'], V['yr93b']) == ('40.0', '39.9', '10.6', '10.9')
# ---- the readings
assert 'cells compared: 1460; the same in both readings: 1460' in R('merge.out') and 'cells compared: 1460; the same in both readings: 1459' in R('second-year/merge.out'); V['cells98'] = '1,460'
tl = R('second-year/third-look-notes.md'); assert 'Both readers gave 39' in tl and 'Both readers gave 10 0' in tl and 'asks for 29' in tl and 'asks for 19 0' in tl
# ---- the sheets
def tally(fn): m = re.search(r'SCORE: (\d+) of (\d+) came', R(fn)); return '%s of %s' % (m.group(1), m.group(2))
SHEETS = [('The year 1498 against the sky', 'score.out', '10 of 15', 'Four lines on the planets (I had Saturn and Jupiter closer and Mars and Venus further out than they are) and one on the aspect hours.'),
          ('The aspect hours of 1498, the Sun left standing; written after I had seen the pattern in those same hours', 'score-aspects.out', '7 of 7', 'None; but it could only fit the hours it came from.'),
          ('The same idea tried on 1493, the year drawn by lot', 'second-year/score.out', '10 of 14', 'Four of the five lines that hung on my two ideas (the Sun left standing; the hours counted in the table’s own time).'),
          ('The far hours of 1493 as hours made with a neighbouring day’s Sun', 'second-year/score-far.out', '0 of 2', 'Both. I have dropped that idea.'),
          ('Four more years: left standing, or carried along?', 'map/score.out', '4 of 8', 'I had asked for one or the other; three of the four years are neither plainly.'),
          ('Hours that are 24 less the right hour, tried on the four years', 'map/score-complement.out', '1 of 2', 'There were six far hours where I expected eight or more; two of the six fit, which is the one in three I had asked for and no more.'),
          ('The search for what is in print', 'search/score-search.out', '1 of 5', 'What I hoped was in print was not found: how the hours were made, a figure for Mercury, and one sentence giving the old Moon’s error between the quarters with its size.')]
for name, fn, want, _ in SHEETS: assert tally(fn) == want, (fn, tally(fn), want)
V['sheetrows'] = '\n'.join('<tr><td>%s</td><td class="n">%s</td><td>%s</td></tr>' % (html.escape(n, quote=False), w, html.escape(t, quote=False)) for n, _, w, t in SHEETS)
# ---- what is in print: every quoted sentence is found in the searcher's report first
RS = R('search/report-search.md')
def q(s): assert s in RS, s; return html.escape(s, quote=False)
V['inprint'] = '<ul>\n' + '\n'.join('<li>%s</li>' % x for x in [
 'The book’s own instructions, by a machine reading of the scan that I have not held against the leaf: “%s” (the hours at which the aspects are completed take their beginning from noon).' % q('horis autem quibus aspectus ipsi perficiuntur a meridie inicium sumentibus'),
 'J. L. E. Dreyer, <i>Tycho Brahe</i> (1890), p. 338, read on the page: the variation “%s”.' % q("reaches its maximum of 39'.5 (Tycho found 40'.5) in the octants"),
 'P. Brosche and W. Kokott, “A Simple Error Formula for the Lunar Ephemeris of Regiomontanus”, <i>Naturwissenschaften</i> 86 (1999), p. 234: unread. A search service’s retelling, the service’s words and not the paper’s: “%s”. The retelling puts the largest error at the quarters. My count puts it halfway between the quarters and new or full Moon, where the variation must have it; what the paper itself says I cannot tell.' % q('a sinusoidal error constituent (with zero point at syzygies and an amplitude ±0°.66 at the first and last quarters), plus a constant error due to longitude inconsistencies and a random part ±0°.5'),
 'Copernicus’s note on the tables, as Owen Gingerich gives it in <i>The Book Nobody Read</i> (2004); a search extract, cut short: “%s”. The searcher reads the figure that follows, from another book’s garbled Latin, as a degree and a half, Saturn behind the tables’ place: the sense, and nearly the size, of what 1498 shows.' % q('Mars surpasses the numbers by more than two degrees. Saturn'),
 'Gingerich (1975 and 1993); search extracts, cut short: “%s”.' % q('In the Regiomontanus and Stoeffler ephemerides, the error in longitude for Mars is sometimes as large'),
 'R. Kremer (2003), a search extract, on new and full Moons and not on aspects: Regiomontanus’s manuscript ephemerides list “%s”.' % q('the times of true syzygy in both mean and true (i.e., with equation of time added) solar time'),
 'Not found in nineteen requests: a figure of ten degrees or more for Mercury in places reckoned from the old tables; anyone who has held the aspect hours against the daily places; the Moon’s twice-monthly wave shown for any other almanac of the kind. On the aspect hours the searcher calls its own search weak: two questions to a search engine, and “%s”.' % q("Stöffler's canons of 1531 and Leovitius were not looked for"),
 'Not reached: Gingerich’s papers themselves, one on the theory of Mercury among them; Brosche and Kokott; Kremer’s papers on Regiomontanus’s ephemerides.']) + '\n</ul>'
assert '19 numbered requests' in RS
# ---- the pictures' numbers
def asp(y, kind):
    c = C[y]; import statistics as st
    lvl = st.median(r['carried'] - c['slope'] * r['hours_from_nearer_noon'] for r in c['rows']); return {'kind': kind, 'slope': round(c['slope'], 2), 'level': round(lvl, 1), 'rows': [[round(r['hours_from_nearer_noon'], 2), round(r['carried'], 1), r['key'], int(r['printed'] // 60)] for r in c['rows']]}
FIG = {'1498': {'days': a['days'], 'moon_fit': a['moon_fit'], 'planets': {'mercury': a['planets']['mercury']}}, '1493': {'days': b['days'], 'moon_fit': b['moon_fit']},
       'aspects': {'1498': asp('1498', 'where I first saw it'), '1493': asp('1493', 'drawn by lot')},
       'share': [{'label': y, 'share': 100 * SH[y]['share'], 'from': 100 * SH[y]['from'], 'to': 100 * SH[y]['to'], 'n': SH[y]['n']} for y in YEARS] + [{'label': 'all six', 'share': 100 * na['share'], 'from': 100 * na['from'], 'to': 100 * na['to'], 'n': na['n'], 'all': True}]}
V['FIG'] = json.dumps(FIG, separators=(',', ':'), ensure_ascii=False); V['CHARTS'] = open(H + 'charts.js', encoding='utf-8').read()
t = open(H + 'page-template.html', encoding='utf-8').read()
for k in sorted(V, key=len, reverse=True):
    assert '@@%s@@' % k in t, k; t = t.replace('@@%s@@' % k, V[k])
left = re.findall(r'@@[A-Za-z0-9]+@@', t); assert not left, left
assert t.count('No person has checked this page') == 1 and 'reviewed by no person.">' in t
open(sys.argv[1], 'w', encoding='utf-8').write(t); words = len(' '.join(re.sub(r'<script>.*?</script>', ' ', re.sub(r'<style>.*?</style>', ' ', t, flags=re.S), flags=re.S).split()).split())
print('%s: %d bytes; about %d words with the folds; aspects read %d; share %s (%s to %s), without 1498 %s' % (sys.argv[1], len(t.encode('utf-8')), len(re.sub(r'<[^>]+>', ' ', re.sub(r'<script>.*?</script>|<style>.*?</style>', ' ', t, flags=re.S)).split()), nasp, V['share'], V['sharelo'], V['sharehi'], V['sharewo']))
