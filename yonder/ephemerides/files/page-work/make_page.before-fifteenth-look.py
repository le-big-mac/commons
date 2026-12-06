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
AFT = J('reader-22/after-reader.json'); APR = J('earlier/april/april.json')
TM = J('terms/turns-more.json'); T12t = J('map/all/turns-twelve.json'); T4t = J('earlier/turns-four.json'); OC = J('earlier/october/october.json'); WH = J('earlier/october/which.json')
twenty = [x for y in ('1489', '1497', '1499', '1506') for x in TM[y]] + [x for y in sorted(T12t) if y.isdigit() for x in T12t[y]] + [x for y in sorted(T4t) if y.isdigit() for x in T4t[y]]
isS = lambda x: abs(x['shift']) > 2.0 and abs(x['shift']) > 4 * x['se'] and x['after'] < 5.0; shf = [x for x in twenty if isS(x)]; fitted = [x for x in twenty if x['after'] < 5.0 and not isS(x)]
assert len(twenty) == 267 and len(shf) == 1 and (shf[0]['first'], shf[0]['last']) == ('10-13', '11-02') and len(fitted) == 248 and 10 < sum(x['days'] for x in twenty) / len(twenty) < 12
V['tmn'] = '%d' % len(twenty); V['tmfit'] = '%d' % len(fitted); V['tmrest'] = '%d' % (len(twenty) - len(fitted) - 1); V['tmmax'] = '%.1f' % max(abs(x['shift']) for x in fitted); assert (V['tmrest'], V['tmmax']) == ('18', '1.8')
ot = OC['the_turn']; assert (ot['first'], ot['last'], ot['days']) == ('10-10', '11-06', 28) and OC['cells'] == OC['same'] == 244 and ot['place_first'] < 6 and ot['place_last'] > 354 and ot['shifted'] and 'SCORE: 4 of 4 came' in R('earlier/october/count.out')
wb, wl, w93 = WH['1485, 10 October to 6 November']['both'], WH['1485, 10 October to 6 November']['level only'], WH['1493, 6 January to 2 February']
assert wb['values'][0] < 0 and wb['values'][1] < 0 and abs(w93['both']['values'][1]) < 0.5 and w93['the phase']['left'] < 2          # in 1493 the distance from the Sun alone; in 1485 two figures, both too small
V['o85d'], V['o85dse'], V['o85a'], V['o85ase'], V['o85after'] = '%.1f' % abs(wb['values'][0]), '%.1f' % wb['give_or_take'][0], '%.1f' % abs(wb['values'][1]), '%.1f' % wb['give_or_take'][1], '%.1f' % wb['left']
V['o85p'], V['o85pse'], V['o85pleft'] = '%.1f' % abs(ot['shift']), '%.1f' % ot['se'], '%.1f' % ot['after']; oc = AFT['october']; V['o85lvl'] = '%.0f' % (oc['neighbours_level'] - wb['values'][2]); assert 11 < oc['neighbours_level'] - wb['values'][2] < 15 and oc['two_shifts_level_held']['left'] > 9          # without a level of its own the two shifts leave as much as before
un = AFT['unfitted']; assert un['n'] == len(twenty) - len(fitted) - 1 == 18 and un['left_16_or_more'] == 7 and len(un['the_rest']) == 11 and [r[:3] for r in un['the_rest'] if abs(r[4]) > 2.5] == [['1491', '04-14', '05-03']]; V['tmwild'] = 'seven'; V['tmmild'] = 'eleven'
AC = R('earlier/april/count.out'); at = APR['the_turn']; assert APR['cells'] == APR['same'] == 244 and (at['first'], at['last'], at['days']) == ('04-14', '05-10', 27) and not at['shifted'] and 'SCORE: 3 of 5 came' in AC
lo = re.search(r'04-14 to 05-10, 27 days .*?left-overs: (.*)', AC).group(1).split(); run = [int(v) for v in lo[2:6]]; assert run == [-22, -22, -14, -17] and all(abs(int(v)) <= 14 for v in lo[:2] + lo[6:])
A2L = J('reader-22/after-second-look.json')['without_16_to_19_april']; assert A2L['days'] == 23 and A2L['left'] < 5 and abs(A2L['shift']) < 2
V['APRIL'] = 'I had April and May 1491 read whole as well (two readers, alike in every cell). By the test fixed beforehand it is no shifted turn: the best shift of the whole turn (%.1f degrees, give or take %.1f) still leaves %.1f minutes of arc, and %.1f with a second figure. What is there is a run of four days, 16 to 19 April, on which the book stands %d to %d minutes of arc behind the theory, like the run of July 1493 named below; without those four days the turn asks for %.1f degrees and %.1f minutes of arc are left.' % (abs(at['shift']), at['se'], at['after'], APR['both']['left'], -max(run), -min(run), abs(A2L['shift']), A2L['left'])
V['SECONDLOOK'] = '; at a short second look it found them met, asked for one change more and offered five, and those six are made in its words where it gave them and have not been read again'
# ---- the Moon's turns once more, with the ten years read from the first printing (6 December)
T10t = J('first-printing/turns-ten.json'); W76 = J('first-printing/whole-1476.json'); W82 = J('first-printing/whole-1482.json'); LV = J('first-printing/levels-ten.json'); LV22 = J('first-printing/levels-22.json')
thirty = twenty + [x for y in sorted(T10t) if y.isdigit() for x in T10t[y]]; shf30 = [x for x in thirty if isS(x)]; fitted30 = [x for x in thirty if x['after'] < 5.0 and not isS(x)]; rest30 = [x for x in thirty if x['after'] >= 5.0]; wild30 = [x for x in rest30 if x['after'] >= 16.0]
assert len(thirty) == len(twenty) + T10t['n_turns'] == 401 and [(x['first'], x['last']) for x in shf30] == [('10-13', '11-02'), ('07-28', '08-14'), ('11-01', '11-20')] and len(fitted30) + len(rest30) + len(shf30) == len(thirty)
NUM = ['none', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen']
V['tmn'] = '%d' % len(thirty); V['tmfit'] = '%d' % len(fitted30); V['tmrest'] = '%d' % len(rest30); V['tmwild'] = NUM[len(wild30)]; V['tmmax'] = '%.1f' % max(abs(x['shift']) for x in fitted30); del V['tmmild']
t76 = W76['the_turn']; assert (t76['first'], t76['last'], t76['days']) == ('07-28', '08-23', 27) and t76['shifted'] and W76['cells'] == W76['same'] == 248 and t76['place_first'] < 15 and t76['place_last'] > 350 and abs(W76['both']['place']) < 0.5 and t76['shift'] < 0
V['t76'], V['t76se'], V['t76before'], V['t76after'] = '%.1f' % abs(t76['shift']), '%.1f' % t76['se'], '%.1f' % t76['before'], '%.1f' % t76['after']
t82 = W82['the_turn']; assert (t82['first'], t82['last']) == ('11-01', '11-27') and not t82['shifted'] and abs(t82['shift']) < 1.5 and W82['cells'] == W82['same'] == 244; V['t82'] = '%.1f' % abs(t82['shift'])
lo82 = re.search(r'11-01 to 11-27, 27 days .*?left-overs: (.*)', R('first-printing/whole-1482.out')).group(1).split(); assert [int(v) for v in lo82[2:5]] == [-7, -8, -8] and all(int(v) >= -1 for v in lo82[:2] + lo82[5:])          # "three days running, 3 to 5 November, 7 or 8 minutes of arc behind"
a75, a79 = LV['1475']['far'], LV['1479']['far']; assert len(a75) == 1 and len(a79) == 1 and (a75[0]['begins'], a75[0]['next_begins']) == ('06-10', '07-08') and (a79[0]['begins'], a79[0]['next_begins']) == ('05-13', '06-10')          # the hand: 10 June to 7 July 1475; 13 May to 9 June 1479
V['lv75'], V['lv79'] = '%.0f' % (LV['1475']['middle_level'] - a75[0]['level']), '%.0f' % (LV['1479']['middle_level'] - a79[0]['level']); assert (V['lv75'], V['lv79']) == ('29', '28')
assert all(len(LV[y]['far']) == 0 for y in LV if y not in ('1475', '1479')) and [y for y in LV22 if LV22[y]['far']] == ['1485'] and LV22['1485']['far'][0]['begins'] == '10-10' and len(LV) + len(LV22) == 30          # "none stands more than 12 off but that of October 1485"
assert 'SCORE: 4 of 6 came' in R('first-printing/score-whole.out')
V['THIRDLOOK'] = 'was looked at once more by the same referee, which found its nine findings met, asked for two changes more and offered five; those seven are made in its words where it gave them, and at a third look it found them met'; r3 = R('reader-32/report-reader-3.md'); assert 'My seven points of the second look: all MET.' in r3 and r3.count('REQUIRED.') == 1 and r3.count('SUGGESTED.') == 1 and 'The quoted sentence stands word for word' in r3; r2 = R('reader-32/report-reader-2.md'); assert 'My nine findings: all MET.' in r2 and 'SCORE: 2 of 4 came' in R('reader-32/score-second-look.out') and 'further changes marked REQUIRED: 2 (1, 2); SUGGESTED: 5' in R('reader-32/score-second-look.out')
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
# ---- the aspect hours.  First the six years as the page first had them: their figures stay in the fold as the history of the measure
YEARS = ['1489', '1493', '1497', '1498', '1499', '1506']; C = {y: J('map/%s/count.json' % y) for y in YEARS}; TS = J('map/share-ts.json'); A2 = J('after-reader-2.json')
nasp6 = sum(C[y]['n'] for y in YEARS); assert nasp6 == 439; pc = lambda v: '%d' % round(100 * v); sp = lambda v: ('−' if round(100 * v) < 0 else '') + '%d' % abs(round(100 * v))
na = AR['share_six_without_either_noon']; al = TS['all the years']; assert AR['either_noon'] == nasp6 - na['n'] == 36 and AR['switched'] == 17 and al['n'] == nasp6; V['either6'] = '36'; V['switched'] = '17'
V['share6'], V['better6'], V['ls6'] = pc(na['share']), pc(al['share']), pc(al['least_squares']); assert (V['share6'], V['better6']) == ('53', '54')
# ---- then all thirty-two years of the book (written on 6 December): 1475 to 1483 and 1488 from Regiomontanus's own printing of 1474, 1484 to 1487 from Ratdolt's Venice printing of 1484, 1489 to 1506 from his Augsburg printing of 1488 (1489's hours from the older printings)
A32 = J('first-printing/thirty-two-set-right.json'); A22 = J('earlier/twenty-two-set-right.json'); A22raw = J('earlier/twenty-two.json'); N9 = J('first-printing/nine.json'); E88 = J('first-printing/y1488.json'); L5 = J('first-printing/lot-1484-1488.json'); LE = J('earlier/lot-1490-1496.json'); LL = J('earlier/lot-1497-1505.json'); T12 = J('map/all/twelve.json'); O22 = J('earlier/order22-set-right.json'); CMP = J('earlier/compare.json'); FP = J('first-printing/compare.json'); S89 = J('earlier/same-1489.json'); NB = J('first-printing/neighbours.json')
Y32 = A32['years']; YA = [str(y) for y in range(1475, 1484)]; YB = [str(y) for y in range(1484, 1489)]; YE = [str(y) for y in range(1490, 1497)]; YL = [str(y) for y in range(1497, 1506)]; ALL32 = [str(y) for y in range(1475, 1507)]
assert sorted(Y32) == ALL32 and sorted(N9['years']) == YA and [str(y) for y in L5['all given']['years']] == YB and [str(y) for y in LE['all given']['years']] == YE and [str(y) for y in LL['all given']['years']] == YL and len(T12['years']) == 12
for y in YA: assert abs(N9['years'][y]['without'] - Y32[y]['without']) < 1e-9, y          # the same count in every file
for y in A22['years']: assert abs(A22['years'][y]['without'] - Y32[y]['without']) < 1e-9, y
assert abs(E88['years']['1488']['without'] - Y32['1488']['without']) < 1e-9
for y in YEARS: assert abs(A2[y]['without_either_noon'] - Y32[y]['without']) < (0.03 if y == '1489' else 0.005) and abs(Y32[y]['plain'] - C[y]['slope'] / 4.5) < 0.03, y          # and the six years as the page first had them (1489 since set right)
assert abs(S89['years']['1489']['without'] - Y32['1489']['without']) < 1e-9 and Y32['1489']['n'] == 69 and A22raw['years']['1489']['n'] == 71; V['s89raw'] = pc(A22raw['years']['1489']['without'])
wsh = lambda y: Y32[y]['without']; gA, gB, gE, gL, g32 = N9['all given'], L5['all given'], LE['all given'], LL['all given'], A32['all given']
assert (g32['n'], g32['n_without']) == (sum(Y32[y]['n'] for y in ALL32), sum(Y32[y]['n_without'] for y in ALL32)); V['nasp'] = '{:,}'.format(g32['n']); V['either'] = '%d' % (g32['n'] - g32['n_without'])
V['sA'], V['sB'], V['sBlo'], V['sBhi'], V['sE'], V['sL'] = sp(gA['without']), sp(gB['without']), sp(gB['without_from']), sp(gB['without_to']), pc(gE['without']), pc(gL['without'])
assert 0.30 < gA['without'] < 0.40 and gB['without_from'] < 0 < gB['without_to'] and abs(gB['without']) < 0.1 and 0.2 < gE['without'] < 0.3 and 0.62 < gL['without'] < 0.72          # "about a third"; "none"; "about a quarter"; "about two thirds"
assert all(Y32[y]['without_from'] < 0 < Y32[y]['without_to'] and abs(wsh(y)) < 0.25 for y in YB) and sum(1 for y in YA if 0.295 <= wsh(y) <= 0.455) == 8 and [y for y in YA if wsh(y) < 0.295] == ['1482']          # "They are low, all four" (and 1488 with them); "eight of the nine come out between 30 and 45"
V['s89'], V['s06'], V['s88'], V['s98'] = pc(wsh('1489')), pc(wsh('1506')), sp(wsh('1488')), pc(wsh('1498'))
assert max(ALL32, key=wsh) == '1498' and wsh('1498') > 0.9 and sorted(wsh(y) for y in ALL32)[-2] < 0.85 and sorted(y for y in ALL32 if Y32[y]['without_to'] >= 1.0) == ['1498', '1502', '1504', '1505']          # "Only 1498 ... comes out at the whole shortcut; ... 1502, 1504 and 1505 could just pass for it"
o18 = O22['eighteen, without']; V['odds18'] = '%d' % round(1 / o18['as_large_by_chance']); assert V['odds18'] == '45'
nbw = NB['without']; st = NB['largest_steps'][0]; assert 3400 < 1 / nbw['as_much_by_chance'] < 4100 and (st['from'], st['to'], st['ranges_apart']) == ('1488', '1489', True); V['oddsnb'] = '3,700'; V['nb'], V['nbplain'], V['nbbetter'] = ['%.2f' % NB[k]['neighbour_correlation'] for k in ('without', 'plain', 'better')]
es = R('earlier/score.out'); fs = R('first-printing/score.out'); assert 'item 1 (odds 0.55): did not come' in es and 'item 2 (odds 0.20): CAME' in es and 'item 6 (odds 0.75): did not come' in fs          # "one chance in five"; "three chances in four"
V['cmpcells'], V['cmpsame'] = '%d' % CMP['together']['cells_1488'], '%d' % CMP['together']['same']; assert all(CMP[y]['same'] == CMP[y]['cells_1488'] for y in ('1493', '1498')) and (V['cmpcells'], V['cmpsame']) == ('297', '294')
assert CMP['1489']['kinds'] == {'other hour': 0, 'other sign': 1, 'other minutes': 0, 'other day': 0, 'not there': 2} and [c[:3] for c in CMP['1489']['only_in_1484']] == [['02', '10', 'triangle'], ['03', '26', 'star']] and sorted(r['cell_1488'][0] for r in CMP['1489']['not_same']) == ['02', '07', '07']          # a triangle set as a square; two cells of July; a star dropped
V['fpcells'] = '%d' % FP['together']['cells_1488']; assert FP['together']['same'] == FP['together']['cells_1488'] == 295 and all(FP[y]['same'] == FP[y]['cells_1488'] and not FP[y]['only_in_1484'] for y in ('1486', '1489', '1498'))          # the first printing's 1489 is the Venice printing's cell for cell: "none of the four"
sr = AFT['single_reading_1485']; assert sr['days_shared'] == sr['alike'] == 25
V['pA'], V['pB'], V['pBlo'], V['pBhi'], V['pE'], V['pElo'], V['pEhi'], V['pL'] = sp(gA['plain']), sp(gB['plain']), sp(gB['plain_from']), sp(gB['plain_to']), sp(gE['plain']), sp(gE['plain_from']), sp(gE['plain_to']), sp(gL['plain']); assert gE['plain_from'] <= gB['plain_to'] and gB['plain'] < gE['plain'] < gA['plain'] < gL['plain']
V['bA'], V['bB'], V['bE'], V['bL'] = sp(gA['better']), sp(gB['better']), sp(gE['better']), sp(gL['better']); V['all32'], V['all32lo'], V['all32hi'] = pc(g32['without']), pc(g32['by_years_from']), pc(g32['by_years_to'])
V['s12'] = pc(T12['all given']['without']); assert 0.30 < T12['all given']['without'] < 0.70 and not any(T12['years'][y]['without'] < 0.15 or T12['years'][y]['without'] > 0.85 for y in T12['years'])
V['p98'], V['p93'] = sp(Y32['1498']['plain']), sp(Y32['1493']['plain']); assert (V['p98'], V['p93']) == ('92', '−21')
farh = [(y, f) for y in ALL32 for f in Y32[y]['far']]; fitsh = [(y, f) for y in ALL32 for f in Y32[y]['far_fits']]; first2 = ('1493', '1498')
assert sum(1 for y, f in farh if y in first2) == 8 and sum(1 for y, f in fitsh if y in first2) == 5 and len(A22raw['years']['1489']['far']) - len(Y32['1489']['far']) == 2 and len(Y32['1484']['far']) == 2 == len(Y32['1484']['far_fits']) and (len(Y32['1493']['far']), len(Y32['1493']['far_fits'])) == (5, 4) and abs(wsh('1493')) < 0.1 and not any(abs(abs(f[3] - f[2]) - 12) <= 0.75 for f in Y32['1484']['far_fits'])
V['far'], V['fits'] = '%d' % len(farh), '%d' % len(fitsh); V['farafter'], V['fitsafter'] = '%d' % (len(farh) - 8), '%d' % (len(fitsh) - 5)
assert any(round(f[2]) == 3 and round(f[3]) == 21 for y, f in fitsh if y in first2) and any(round(f[2]) == 14 and round(f[3]) == 10 for y, f in fitsh if y in first2)
tw = [(y, f) for y, f in fitsh if abs(abs(f[3] - f[2]) - 12) <= 0.75]; assert any(round(f[2]) == 6 and round(f[3]) == 18 for y, f in tw); V['twelve'] = ['none', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'][len(tw)]
row = lambda lab, n1, n, s, lo, hi, p, b: '<tr><td>%s</td><td class="n">%d of %d</td><td class="n">%s (%s to %s)</td><td class="n">%s</td><td class="n">%s</td></tr>' % (lab, n1, n, sp(s), sp(lo), sp(hi), sp(p), sp(b))
yr = lambda y: row(y, Y32[y]['n_without'], Y32[y]['n'], wsh(y), Y32[y]['without_from'], Y32[y]['without_to'], Y32[y]['plain'], Y32[y]['better'])
lot = lambda lab, g: row('<b>%s</b>' % lab, g['n_without'], g['n'], g['without'], g['without_from'], g['without_to'], g['plain'], g['better'])
V['yearrows'] = '\n'.join([yr(y) for y in YA] + [lot('1475 to 1483', gA)] + [yr(y) for y in YB] + [lot('1484 to 1488', gB), yr('1489')] + [yr(y) for y in YE] + [lot('1490 to 1496', gE)] + [yr(y) for y in YL] + [lot('1497 to 1505', gL), yr('1506'), lot('all thirty-two', g32)])
M98, M93 = A2['moon_1498'], A2['moon_1493']
for w in (M98, M93): assert round(w['perigee_only']['perigee']) == 16 and w['perigee_only']['sinM'] < -15 and round(w['with_node_and_twice_perigee']['node']) in (6, 7) and round(w['with_node_and_twice_perigee']['twice_perigee']) in (5, 6)
assert (round(M98['perigee_only']['median_left']), round(M93['perigee_only']['median_left'])) == (11, 12); V['left2'] = '11 to 12'; V['peri'] = '16'; V['node'] = '6'; V['twoperi'] = '5'
V['tw98b'] = '%.1f' % M98['perigee_only']['twice_a_month']; V['tw93b'] = '%.1f' % M93['perigee_only']['twice_a_month']; V['yr98b'] = '%.1f' % M98['perigee_only']['yearly']; V['yr93b'] = '%.1f' % M93['perigee_only']['yearly']; assert (V['tw98b'], V['tw93b'], V['yr98b'], V['yr93b']) == ('40.0', '39.9', '10.6', '10.9')
# ---- after the referee of the thirty-two-year state (6 December): my recounts of its findings, the daily places of two years from the first printing, the hand's line under July 1498, my look at the feet of the tables
RS2_EARLY = R('earlier/search/report-search.md'); r4_early = R('reader-32/report-reader-4.md'); AR32 = J('reader-32/after-reader.json'); DC = J('first-printing/days-compare.json'); F86 = J('first-printing/first-1486.json')['years']['1486']; F98 = J('first-printing/first-1498.json')['years']['1498']; JUL = J('first-printing/july.json'); O32 = J('first-printing/order32.json')['thirty-two, without']
nba, nbn = AR32['neighbours']['augsburg'], AR32['neighbours']['nine']; assert 100 < nba['drawings'] / nba['hits'] < 120 and abs(AR32['neighbours']['all']['neighbour_correlation'] - NB['without']['neighbour_correlation']) < 1e-9; V['oddsaug'] = '110'          # "inside the Augsburg printing alone, once in about 110"
sg = lambda v: ('%.2f' % v).replace('-', '−'); V['nbaug'], V['nbnine'] = sg(nba['neighbour_correlation']), sg(nbn['neighbour_correlation']); assert (V['nbaug'], V['nbnine']) == ('0.46', '−0.18')
V['rho32'] = '%.2f' % O32['rho']; V['odds32'] = '%d' % round(O32['drawings'] / O32['hits']); assert (V['rho32'], V['odds32']) == ('0.49', '195')
wd = AR32['withdrawn']; assert wd['drawings'] / wd['hits'] > 1 / nbw['as_much_by_chance']          # "the reading I took back had as good a figure"
assert 'item 1 (odds 0.55): did not come' in es and 'item 6 (odds 0.75): did not come' in fs          # "both forecasts I made from it failed"
V['sAlo'], V['sAhi'], V['sElo'], V['sEhi'] = sp(gA['without_from']), sp(gA['without_to']), sp(gE['without_from']), sp(gE['without_to']); V['s06lo'], V['s06hi'] = sp(Y32['1506']['without_from']), sp(Y32['1506']['without_to']); V['s89lo'], V['s89hi'] = sp(Y32['1489']['without_from']), sp(Y32['1489']['without_to'])
assert gE['without_from'] <= gA['without_to'] and gA['without_from'] <= gE['without_to'] and gB['without_to'] < min(gA['without_from'], gE['without_from']) and max(gA['without_to'], gE['without_to']) < gL['without_from']          # "three levels apart and not four"
assert all(Y32['1506']['without_from'] <= g['without_to'] and g['without_from'] <= Y32['1506']['without_to'] for g in (gA, gB, gE, gL)) and Y32['1489']['without_from'] <= gE['without_to']          # "the range of 1506 by itself meets all of theirs"; 1489's meets the seven's
stp, stw = AR32['steps']['plain'], AR32['steps']['without']; assert stw[0][:2] == ['1488', '1489'] and stp[0][:2] == ['1483', '1484'] and stp[1][:2] == ['1488', '1489'] and abs(stp[0][2]) >= abs(stp[1][2])          # "by the plain rule that from 1483 to 1484 is as large"
gno = LL['all but 1498']; V['sLno98'], V['sLno98lo'], V['sLno98hi'] = pc(gno['without']), pc(gno['without_from']), pc(gno['without_to']); assert (V['sLno98'], V['sLno98lo'], V['sLno98hi']) == ('62', '49', '75') and len(gno['years']) == 8
V['dc86'], V['dc98same'], V['dc98'] = '%d' % DC['1486']['cells'], '%d' % DC['1498']['same'], '%d' % DC['1498']['cells']; assert DC['1486']['same'] == DC['1486']['cells'] and (V['dc86'], V['dc98same'], V['dc98']) == ('580', '578', '584')
ns98 = DC['1498']['not_same']; assert len(ns98) == 6 and [(r['month'], r['day']) for r in ns98 if r['first_printing'].isdigit()] == [(7, d) for d in range(24, 29)] and all(r['cell'] == 'Moon minutes' and int(r['first_printing']) - int(r['ratdolt']) == 10 for r in ns98 if r['first_printing'].isdigit()) and sum(1 for r in ns98 if '?' in r['first_printing']) == 1
V['f86'], V['f98'], V['s86'] = sp(F86['without']), pc(F98['without']), sp(wsh('1486')); assert (V['f86'], V['f98'], V['s86'], V['s98']) == ('1', '92', '1', '96')          # "count alike from it"
assert len(ALL32) - len(YA) - 1 - 2 == 20          # "the other twenty years": thirty-two less the ten read from the first printing and the two tried
assert JUL['days_10_above'] == [19, 20, 21, 22, 24, 25, 26, 27, 28, 29] and JUL['days_other'] == [] and JUL['readers_alike_days'] == 31 and JUL['rest_days_same'] == 20; V['jul10'] = 'ten'
JA, JB = R('first-printing/july-1498/days-A.md'), R('first-printing/july-1498/days-B.md'); dl = lambda s: [ln for ln in s.splitlines() if ln.startswith('day |')]; assert dl(JA) == dl(JB) and len(dl(JA)) == 31          # "they agree in every cell"
V['julaug'], V['julfirst'] = '%.0f' % JUL['middle_abs_left_less_level_augsburg'], '%.0f' % JUL['middle_abs_left_less_level_first']; assert (V['julaug'], V['julfirst']) == ('2', '12')
V['julaugraw'], V['julfirstraw'] = '%.1f' % JUL['middle_abs_left_augsburg'], '%.1f' % JUL['middle_abs_left_first']; assert (V['julaugraw'], V['julfirstraw']) == ('5.4', '15.4') and 'item 3 (odds 0.85): CAME: middle of the left-overs without their signs on the eleven days: Augsburg 5.4, first printing 15.4' in R('first-printing/score-july.out')          # the sealed count
assert 'I changed nothing on its account' in JA and 'I did not act on it' in JB and 'A handwritten line under July' in R('first-printing/days-1498/days.md')          # all three readers of that July reported the line
assert 'THE TURN THAT HOLDS 19 JULY 1498 BEGINS 07-11 AND THE NEXT BEGINS 08-07' in R('first-printing/turn-of-july.out')          # "this one is no turn of the Moon on its small circle": the stretch of 19 to 29 July lies inside one turn
kp = S + 'earlier/search/pages/r04-openalex-kremer-controlling-errors.json'; QK = 'By examining the forty known copies of the Ephemerides, this chapter questions Regiomontanus’s correcting procedures'          # the summary of Kremer's chapter as OpenAlex gives it (the saved record is at home only: fetched pages are not passed on)
if os.path.exists(kp):
    kr = json.load(open(kp, encoding='utf-8')); kr = (kr.get('results') or [kr])[0]; ab = ' '.join(w for _, w in sorted((p_, w_) for w_, ps_ in kr['abstract_inverted_index'].items() for p_ in ps_)); assert QK in ab and 'CONTROLLING ERRORS IN THE FIRST PRINTED BOOK OF ASTRONOMICAL TABLES' in kr['title'].upper() and kr['publication_year'] == 2023
V['qkremer'] = html.escape(QK, quote=False); assert 'It cites Kremer' in RS2_EARLY

assert 'SCORE: 5 of 5 came' in R('first-printing/score-days.out') and 'SCORE: 4 of 4 came' in R('first-printing/score-july.out')
VJ = J('first-printing/venice-july.json'); assert VJ['ten_venice_is_augsburg'] == 10 and VJ['rest_venice_is_augsburg'] == 21 and VJ['days_read'] == 31 and 'SCORE: 2 of 2 came' in R('first-printing/score-venice-july.out'); V['vjdays'] = '%d' % (VJ['ten_venice_is_augsburg'] + VJ['rest_venice_is_augsburg'])          # "on all 31 days of the month"
A91 = J('first-printing/augsburg-1491.json'); L91 = J('first-printing/line-1491.json'); k91 = lambda r: (r['month'], r['day']); LOW91 = [(1, d) for d in range(24, 29)] + [(2, d) for d in range(1, 13)] + [(2, 15), (2, 16), (2, 17)]; EIGHT91 = [(1, 21), (1, 22), (1, 23), (1, 29), (1, 30), (1, 31), (2, 13), (2, 14)]
low91 = [r for r in A91['rows'] if k91(r) in LOW91]; e91 = {k91(r): r for r in A91['rows'] if k91(r) in EIGHT91}; out91 = [r for r in A91['rows'] if k91(r) not in LOW91 and k91(r) not in EIGHT91]; assert (len(low91), len(e91), len(out91)) == (20, 8, 31)          # "twenty days of that turn"; "the other eight"
assert all(r['augsburg_less_first'] == 11 for r in low91) and [k for k in EIGHT91 if e91[k]['augsburg_less_first'] == 11] == [(1, 22), (1, 30)] and all(e91[k]['augsburg_less_first'] == 0 for k in EIGHT91 if k not in ((1, 22), (1, 30))) and all(r['augsburg_less_first'] == 0 for r in out91)          # "11 added on each of the twenty"; "added on the 22nd and the 30th"
assert max(r['left_first'] for r in low91) < min(r['left_first'] for r in e91.values()) - 3 and min(e91[(1, 22)]['left_augsburg'], e91[(1, 30)]['left_augsburg']) > max(r['left_first'] for r in out91)          # "in line with the days around it on the other eight"; "higher above the theory than any day outside the turn"
import statistics as st91; V['l91low'] = '%d' % round(st91.median(r['left_first'] for r in out91) - st91.median(r['left_first'] for r in low91)); assert V['l91low'] == '14'
assert L91['readers_alike_days'] == 59 and A91['days_read'] == 59 and A91['shared_with_the_reading_of_5_december'] == A91['alike_in_all_four_numbers'] == 23 and 'THE TURN THAT HOLDS 21 JANUARY 1491 BEGINS 1491-01-21 AND THE NEXT BEGINS 1491-02-18' in R('first-printing/turn-of-january.out')          # "one turn of the Moon on its small circle by my reckoning"
f235 = R('first-printing/my-look-feet-235.md'); assert 'LINES UNDER THE 235 TABLES: 1' in f235 and 'LINES ABOUT A BODY OTHER THAN THE MOON: 0' in f235 and 144 + 5 + 235 == 384 and 32 * 12 == 384 and 'SCORE: 2 of 4 came' in R('first-printing/score-feet.out') and 'SCORE: 2 of 3 came' in R('first-printing/score-line-1491.out')          # "four of the 384 daily tables": three among the 149 looked at before, one among the other 235
TF91 = J('first-printing/turns-first.json'); VN91 = J('first-printing/venice-1491.json'); V['tfsame'] = '%d' % sum(TF91[y]['moon_same'] for y in ('1485', '1493', '1491')); V['tfdays'] = '%d' % sum(TF91[y]['days'] for y in ('1485', '1493', '1491')); assert (V['tfsame'], V['tfdays']) == ('180', '181') and TF91['1491']['april_16_to_19_same'] == 4 and len(TF91['1485']['apart']) == 1 and '?' in TF91['1485']['apart'][0]['first'][3] and TF91['1493']['moon_same'] == 59 and TF91['1491']['moon_same'] == 61          # "figure for figure"; "the one other is a figure that the reader could not make out"
V['v91days'] = '%d' % VN91['venice_is_augsburg_days']; assert VN91['venice_is_augsburg_days'] == VN91['days_read'] == 59 and VN91['d22'] and VN91['d30'] and 'SCORE: 3 of 3 came' in R('first-printing/score-turns-first.out') and 'SCORE: 2 of 2 came' in R('first-printing/score-venice-1491.out') and 1 + 2 + 2 + 2 + 2 == 9          # nine months read whole from the first printing and from one of Ratdolt's: July 1498; January and February 1491; October and November 1485; January and February 1493; April and May 1491
LT = J('first-printing/level-turns.json'); assert LT['1475']['low_days'] == LT['1479']['low_days'] == 28 and not LT['1475']['not_low'] and not LT['1479']['not_low'] and 'SCORE: 2 of 2 came' in R('first-printing/score-level-turns.out')          # "low on every one of their 28 days"
V['lt75'], V['lt79'] = ['%d' % round(LT[y]['middle_left_outside'] - LT[y]['middle_left_low']) for y in ('1475', '1479')]; assert (V['lt75'], V['lt79']) == ('29', '29')
ltl = lambda y: {(r['month'], r['day']): r['left'] for r in LT[y]['rows']}; assert all(ltl('1475')[k] > LT['1475']['middle_left_outside'] - 15 for k in ((6, 9), (7, 8))) and all(ltl('1479')[k] > LT['1479']['middle_left_outside'] - 15 for k in ((5, 12), (6, 10)))          # "the day before and the day after each stretch are in line"
assert LT['1475']['shared_with_first_reading'] == LT['1475']['alike_in_all_four_numbers'] and LT['1479']['shared_with_first_reading'] == LT['1479']['alike_in_all_four_numbers']
V['SEVENTHLOOK'] = 'was read by the same referee, which found it borne out by its own recount of the Moon\'s daily steps; the end of the sentence is in its words'
r7 = R('reader-32/report-reader-7.md'); assert '**Borne out.**' in r7 and 'All four ends hold to the day.' in r7 and r7.count('**SUGGESTED.**') == 2
def lt_steps(y, days):
    m = {(r['month'], r['day']): r['moon'] for r in LT[y]['rows']}; o = []
    for a, b in zip(days, days[1:]):
        d = ((int(m[b][0]) * 60 + int(m[b][1])) - (int(m[a][0]) * 60 + int(m[a][1]))) % 1800; d = d if d > 9 * 60 else d + 1800; o.append(d)
    return o
for y, days in (('1475', [(6, 8), (6, 9), (6, 10), (6, 11)]), ('1475', [(7, 6), (7, 7), (7, 8), (7, 9)]), ('1479', [(5, 11), (5, 12), (5, 13), (5, 14)]), ('1479', [(6, 8), (6, 9), (6, 10), (6, 11)])):
    s3 = lt_steps(y, days); assert abs(abs(s3[1] - (s3[0] + s3[2]) / 2.0) - 30) <= 12, (y, days, s3)          # "the same break of 30 there": the step across each end stands some 30 from the middle of the steps beside it
assert 'I changed nothing on its account' in R('first-printing/line-1475-06/days.md') and 'I did not apply it' in R('first-printing/line-1479-05/days.md')          # "said that they had left their reading as it was"
V['SIXTHLOOK'] = 'were read by the same referee, which recounted them from the readings, found them borne out and offered three small changes, made in its words'
r6 = R('reader-32/report-reader-6.md'); assert r6.count('Borne out.') == 3 and r6.count('**SUGGESTED:**') == 3 and 'on 180 of 181 days' in r6 and sum(TF91[y]['sun_same'] for y in ('1485', '1493', '1491')) == 181          # "the Moon and Sun of 181 days": the Sun on all, the Moon on all but the one cell left open
V['FOURTHLOOK'] = 'was read twice by the same referee, which found my reading of the line and the counts borne out, twice asked me to draw less from them, and offered five smaller changes; all are made in its words'
r5 = R('reader-32/report-reader-5.md'); assert 'Points 1 to 4: MET.' in r5 and 'The figures are borne out.' in r5 and len(re.findall(r'(?m)^\*\*\d+\. SUGGESTED', r4_early)) + r5.count('**SUGGESTED:**') == 5 and r5.count('**REQUIRED:**') == 2          # one of the two required changes of the fifth look is this very sentence
mn91 = lambda c: int(c[0]) * 60 + int(c[1]); by91 = {k91(r): r for r in A91['rows']}; U91 = lambda k: by91[k]['augsburg']; F91 = lambda k: by91[k]['first']
def st91s(a, b):
    d = (mn91(b) - mn91(a)) % 1800; d = d if d > 9 * 60 else d + 1800; return '%d°%02d′' % (d // 60, d % 60)
V['st22b'] = '%s and %s' % (st91s(U91((1, 21)), U91((1, 22))), st91s(U91((1, 22)), U91((1, 23)))); V['st22a'] = '%s and %s' % (st91s(U91((1, 21)), F91((1, 22))), st91s(F91((1, 22)), U91((1, 23)))); V['st22before'], V['st22after'] = st91s(U91((1, 20)), U91((1, 21))), st91s(U91((1, 23)), U91((1, 24)))
V['st30b'] = '%s and %s' % (st91s(U91((1, 29)), U91((1, 30))), st91s(U91((1, 30)), U91((1, 31)))); V['st30a'] = '%s and %s' % (st91s(U91((1, 29)), F91((1, 30))), st91s(F91((1, 30)), U91((1, 31))))
assert (V['st22b'], V['st22a'], V['st22before'], V['st22after'], V['st30b'], V['st30a']) == ('11°55′ and 11°45′', '11°44′ and 11°56′', '11°41′', '12°09′', '13°48′ and 13°35′', '13°37′ and 13°46′')          # the referee's recount and mine
assert st91s(F91((1, 30)), U91((1, 31))) == st91s(U91((1, 31)), U91((2, 1))) == '13°46′' and e91[(1, 31)]['left_first'] < min(r['left_first'] for r in out91)          # "The 31st stands lower ... but its steps to both neighbours are even"
V['l91left'] = '%d' % round(st91.median(r['left_first'] for r in out91) - st91.median(r['left_augsburg'] for r in low91)); assert V['l91left'] == '3'
assert JUL['days_10_above'] == [19, 20, 21, 22, 24, 25, 26, 27, 28, 29] and VJ['ten_venice_is_augsburg'] == 10          # "less 10 on each of ten"
r4 = R('reader-32/report-reader-4.md'); assert 'would share a day in 13 cases of 28' in r4 and len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', r4)) == 1 and len(re.findall(r'(?m)^\*\*\d+\. SUGGESTED', r4)) == 4 and 28 - 15 == 13          # two of eight days each: 28 pairs, 15 of them clear of a given pair
fl = R('first-printing/my-look-feet-all.md'); assert 'LINES BY HAND UNDER THE 144 TABLES: 3' in fl and 'LINES BY HAND UNDER THE FIVE FURTHER TABLES: 0' in fl and 'HANDWRITING UNDER THE FOUR TABLES: none' in R('first-printing/my-look-feet.md')          # "three of the 144 daily tables"; "I found no line by the hand"
r79 = [f for f in ([x.strip() for x in ln.split('|')] for ln in R('map/1479/days.md').splitlines() if ln.startswith('day |')) if f[1] == '06' and f[2] in ('9', '10')]; assert len(r79) == 2          # 9 and 10 June 1479 were read: the last day the hand names lies inside the low stretch (first-printing/levels-ten.out: read to 06-09)
assert '05-13 to 06-09 read on 11 days' in R('first-printing/levels-ten.out') and '06-11 to 06-28 read on 10 days' in R('first-printing/levels-ten.out')
gwp = S + 'earlier/search/pages/r02-gw-REGIJOH.htm'          # the catalogue page my searcher saved (at home only: fetched pages are not passed on)
if os.path.exists(gwp):
    gw = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', open(gwp, encoding='utf-8', errors='replace').read()))); assert sorted(set(re.findall(r'14[0-7]\d\s?[–-]\s?1[45]\d\d', gw))) == ['1475–1506', '1479–1484'] and 'Ephemerides 1482–1506 . Venedig : Erhard Ratdolt , 1481' in gw          # "the catalogue's list has none [other] that holds that year": the one range that begins at or before 1475 is the first printing's
sr2 = AR32['single_readings']; assert sr2['alike_in_all'] == sr2['shared_in_all'] == 102 and len(sr2['rows']) == 4; V['singledays'] = '%d' % sr2['alike_in_all']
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
          ('The other twelve years of the later printing', 'map/all/score.out', '5 of 8', 'I had expected some of the twelve to be as far out as 1493 and 1498, and none is; and a second shifted turn of the Moon among them, and there is none.'),
          ('Four earlier years: like 1489, or does the rise go on backwards?', 'earlier/score.out', '7 of 11', 'The line I had priced highest, that they would be like 1489, and two lines that hung on it. They have none of the shortcut, which I had given one chance in five. And a line that no turn of the Moon in them would be shifted: one is.'),
          ('October and November 1485 read whole: does the second shifted turn stand?', 'earlier/october/count.out', '4 of 4', 'None.'),
          ('April and May 1491 read whole: a third shifted turn?', 'earlier/april/count.out', '3 of 5', 'The two lines that asked for a clean fit. It is no shifted turn: four days running stand behind.'),
          ('Regiomontanus’s own printing: are the hours his, what of 1488, are the years 1475 to 1483 clean?', 'first-printing/score.out', '8 of 12', 'That the nine years 1475 to 1483 would be clean, which I had priced at three in four, with the two lines that hung on it; and one of the two sides of 1488, which is clean.'),
          ('July and August 1476, October and November 1482 read whole', 'first-printing/score-whole.out', '4 of 6', 'The turn of 1482: with every day read it is no shifted turn.'),
          ('Are Ratdolt’s daily places the first printing’s? Two years tried', 'first-printing/score-days.out', '5 of 5', 'None. The fifth line was scored by my own look at five pages.'),
          ('A hand’s line under July 1498: does Ratdolt’s printing carry the mending?', 'first-printing/score-july.out', '4 of 4', 'None. One line was loosely written, which I said before the readers reported; it came by its letter and by the fairer count.'),
          ('Has Ratdolt’s Venice printing of 1484 the mended July 1498 already?', 'first-printing/score-venice-july.out', '2 of 2', 'None.'),
          ('The feet of the other 235 daily tables of the Munich copy: how many more lines by the hand?', 'first-printing/score-feet.out', '2 of 4', 'I expected at least two more lines and found one; and none is about a body other than the Moon.'),
          ('The line under January 1491, day by day in Ratdolt’s Augsburg printing', 'first-printing/score-line-1491.out', '2 of 3', 'My own idea: that Ratdolt would have the 11 on both 21 and 22 January. He has it on the 22nd only.'),
          ('Are the two shifted turns and the run of April 1491 in the first printing too?', 'first-printing/score-turns-first.out', '3 of 3', 'None.'),
          ('January and February 1491 in Ratdolt’s Venice printing of 1484', 'first-printing/score-venice-1491.out', '2 of 2', 'None.'),
          ('The two turns that the hand mends by 30 minutes, read whole: are all their days low?', 'first-printing/score-level-turns.out', '2 of 2', 'None.'),
          ('All the years read from the first printing: are Ratdolt’s hours and daily places its own?', 'first-printing/score-whole-first.out', '5 of 6', 'That Ratdolt’s text would have a further run of days set right (one chance in three, I had said): on the days read it has none. And a line that came I had given one chance in four: that five or more single cells would be apart.'),
          ('A second reading of the cells apart: a difference in the print, or a reader’s slip?', 'first-printing/score-second.out', '4 of 6', 'That at least five of the 35 cells would turn out to be a first reader’s slip: none did, for the second readers repeated the first, misreadings and all. And that four of the six cells where the run of the column goes with Ratdolt would come out apart by the program’s rule: three did.'),
          ('The altered figures in Ratdolt’s two printings: were they right in his text by 1484?', 'first-printing/score-venice-cells.out', '5 of 6', 'That some figure would turn out to have been set right between his two settings (one chance in four, I had said): none was.'),
          ('The circle of the book’s Sun', 'sun-circle/score.out', '5 of 6', 'That the circle would leave little more than rounding does: a middle size below 0.30 minutes of arc, I had said, and it leaves 0.32 and 0.31.'),
          ('The year of the book’s Sun, from all thirty-two years', 'sun-year/score.out', '5 of 6', 'That the book’s year would come out within 8 seconds of the Alfonsine year: it comes out 13 seconds short of it.'),
          ('The search for what is in print', 'search/score-search.out', '1 of 5', 'What I hoped was in print was not found: how the hours were made, a figure for Mercury, and one sentence giving the old Moon’s error between the quarters with its size.'),
          ('A second search, on the aspect hours, the reckoner and the printings', 'earlier/search/score-search.out', '3 of 4', 'No sentence was found on who reckoned the book or over what time, beyond that it was Regiomontanus.')]
for name, fn, want, _ in SHEETS: assert tally(fn) == want, (fn, tally(fn), want)
V['sheetrows'] = '\n'.join('<tr><td>%s</td><td class="n">%s</td><td>%s</td></tr>' % (html.escape(n, quote=False), w, html.escape(t, quote=False)) for n, _, w, t in SHEETS)
# ---- what is in print: every quoted sentence is found in the searcher's report first
RS = R('search/report-search.md'); RS2 = R('earlier/search/report-search.md')
def q(s): assert s in RS, s; return html.escape(s, quote=False)
def q2(s): assert s in RS2, s; return html.escape(s, quote=False)
V['inprint'] = '<ul>\n' + '\n'.join('<li>%s</li>' % x for x in [
 'The book’s own instructions, by a machine reading of the scan that I have not held against the leaf: “%s” (the hours at which the aspects are completed take their beginning from noon).' % q('horis autem quibus aspectus ipsi perficiuntur a meridie inicium sumentibus'),
 'J. L. E. Dreyer, <i>Tycho Brahe</i> (1890), p. 338, read on the page: the variation “%s”.' % q("reaches its maximum of 39'.5 (Tycho found 40'.5) in the octants"),
 'P. Brosche and W. Kokott, “A Simple Error Formula for the Lunar Ephemeris of Regiomontanus”, <i>Naturwissenschaften</i> 86 (1999), p. 234: unread. A search service’s retelling, the service’s words and not the paper’s: “%s”. The retelling puts the largest error at the quarters. My count puts it halfway between the quarters and new or full Moon, where the variation must have it; what the paper itself says I cannot tell.' % q('a sinusoidal error constituent (with zero point at syzygies and an amplitude ±0°.66 at the first and last quarters), plus a constant error due to longitude inconsistencies and a random part ±0°.5'),
 'Copernicus’s note on the tables, as Owen Gingerich gives it in <i>The Book Nobody Read</i> (2004); a search extract, cut short: “%s”. The searcher reads the figure that follows, from another book’s garbled Latin, as a degree and a half, Saturn behind the tables’ place: the sense, and nearly the size, of what 1498 shows.' % q('Mars surpasses the numbers by more than two degrees. Saturn'),
 'Gingerich (1975 and 1993); search extracts, cut short: “%s”.' % q('In the Regiomontanus and Stoeffler ephemerides, the error in longitude for Mars is sometimes as large'),
 'R. Kremer (2003), a search extract, on new and full Moons and not on aspects: Regiomontanus’s manuscript ephemerides list “%s”.' % q('the times of true syzygy in both mean and true (i.e., with equation of time added) solar time'),
 'Not found in nineteen requests: a figure of ten degrees or more for Mercury in places reckoned from the old tables; anyone who has held the aspect hours against the daily places; the Moon’s twice-monthly wave shown for any other almanac of the kind. On the aspect hours the searcher calls its own search weak: two questions to a search engine, and “%s”.' % q("Stöffler's canons of 1531 and Leovitius were not looked for"),
 'The catalogue of fifteenth-century printing (Gesamtkatalog der Wiegendrucke), read on the page by a second searcher. The later printing: “%s”. The older: “%s”. And of Regiomontanus’s own printing of 1474: “%s” (in many copies the misprints in the tables were mended by hand while still in the shop).' % (q2('Almanach ad annos XVIII calculatum (1489–1506). Augsburg: Erhard Ratdolt, 11.IX.1488'), q2('Ephemerides 1484–1506. Venedig: Erhard Ratdolt, 4.IV.1484'), q2('In zahlreichen Exemplare wurden die Druckfehler in den Tabellen noch in der Offizin händisch korrigiert')),
 'Not found in the second search (twelve requests, two of them on the aspect hours): how the aspect hours of any printed almanac were reckoned; a test of them against the daily places; who helped reckon the book, or over what time. Found and unread: C. P. E. Nothaft, “Ephemerides in high medieval Europe: The textual evidence”, <i>Journal for the History of Astronomy</i> (2021), whose abstract speaks of “%s”, from the twelfth century to just after 1300.' % q2('texts describing different approaches to constructing ephemerides and computing their various entries'),
 'Not reached: Gingerich’s papers themselves, one on the theory of Mercury among them; Brosche and Kokott; Kremer’s papers on Regiomontanus’s ephemerides.']) + '\n</ul>'
assert '19 numbered requests' in RS
# ---- the pictures' numbers
def asp(y, kind):
    c = C[y]; import statistics as st
    lvl = st.median(r['carried'] - c['slope'] * r['hours_from_nearer_noon'] for r in c['rows']); return {'kind': kind, 'slope': round(c['slope'], 2), 'level': round(lvl, 1), 'rows': [[round(r['hours_from_nearer_noon'], 2), round(r['carried'], 1), r['key'], int(r['printed'] // 60)] for r in c['rows']]}
FIG = {'1498': {'days': a['days'], 'moon_fit': a['moon_fit'], 'planets': {'mercury': a['planets']['mercury']}}, '1493': {'days': b['days'], 'moon_fit': b['moon_fit']},
       'aspects': {'1498': asp('1498', 'where I first saw it'), '1493': asp('1493', 'drawn by lot')},
       'share': {'years': [{'year': int(y), 'share': round(100 * wsh(y), 1), 'from': round(100 * Y32[y]['without_from'], 1), 'to': round(100 * Y32[y]['without_to'], 1), 'n': Y32[y]['n_without'], 'src': 'n' if int(y) <= 1483 or int(y) == 1488 else 'v' if int(y) <= 1487 else 'a'} for y in ALL32], 'lots': [{'from': 1475, 'to': 1483, 'share': round(100 * gA['without'], 1)}, {'from': 1484, 'to': 1488, 'share': round(100 * gB['without'], 1)}, {'from': 1490, 'to': 1496, 'share': round(100 * gE['without'], 1)}, {'from': 1497, 'to': 1505, 'share': round(100 * gL['without'], 1)}]}}
V['FIG'] = json.dumps(FIG, separators=(',', ':'), ensure_ascii=False); V['CHARTS'] = open(H + 'charts.js', encoding='utf-8').read()
# ---- the whole book from the first printing (6 December; mend_42.py): figures from ../first-printing/whole-first-facts.json, lists from my own looks, a reader's words from its report
WF = J('first-printing/whole-first-facts.json'); LOOK = R('first-printing/my-look-cells.md'); RD2 = R('first-printing/second/first-days-2/reading.md'); lk = WF['look']
assert WF['readers_first'] == 39 and WF['readers_second'] == 15 and WF['sheet1'] == [5, 6] and WF['sheet2'] == [4, 6] and WF['doubted_daily'] == 35 and WF['second_slips'] == 0 and WF['second_same'] == WF['second_cells']
V['wfreaders'] = '%d' % WF['readers_first']; V['wfcame'], V['wfof'] = '%d' % WF['sheet1'][0], '%d' % WF['sheet1'][1]; V['wfsecondreaders'] = 'fifteen'; V['wfdoubted'] = '%d' % WF['doubted_daily']; V['wfcame2'], V['wfof2'] = '%d' % WF['sheet2'][0], '%d' % WF['sheet2'][1]; V['wfsecond'] = '%d' % WF['second_same']
V['wfhcells'], V['wfhsame'], V['wfhpct'] = '{:,}'.format(WF['hours_cells']), '{:,}'.format(WF['hours_same']), '%.1f' % WF['hours_in_100']; V['wfdcells'], V['wfdsame'], V['wfdpct'] = '{:,}'.format(WF['days_cells']), '{:,}'.format(WF['days_same']), '%.1f' % WF['days_in_100']
V['wfB'], V['wfE'], V['wfL'], V['wf32'], V['wf32n'] = sp(WF['B']['without']), pc(WF['E']['without']), pc(WF['L']['without']), pc(WF['all32']['without']), '{:,}'.format(WF['all32']['n'])
assert abs(WF['B']['without'] - gB['without']) < 0.05 and abs(WF['E']['without'] - gE['without']) < 0.05 and abs(WF['L']['without'] - gL['without']) < 0.05 and abs(WF['all32']['without'] - g32['without']) < 0.05          # "the first printing's own": each stretch within 5 parts in 100 of the count above
y89 = WF['y1489']; V['wf89'], V['wf89lo'], V['wf89hi'], V['wf89three'] = pc(y89['first_printing']), pc(y89['from']), pc(y89['to']), pc(y89['three_slips_set_right']); assert abs(y89['page'] - Y32['1489']['without']) < 1e-9 and y89['from'] + 0.1 < y89['first_printing'] < y89['page'] < y89['to'] - 0.1          # "both well inside that year's range"
assert WF['largest_changes'][0]['year'] == 1489 and abs(WF['largest_changes'][1]['first_printing'] - WF['largest_changes'][1]['page']) < 0.12 and 0.25 < (y89['page'] - y89['three_slips_set_right']) / (y89['page'] - y89['first_printing']) < 0.4          # "one year moves much"; "about a third of the change"
assert (lk['run_fits_first'], lk['ratdolt_plain'], lk['ratdolt_unsure'], lk['no_difference'], lk['altered'], lk['altered_with_ratdolt'], lk['altered_pen_plain'], lk['aspect_days_plain']) == (18, 13, 4, 1, 9, 8, 2, 10)          # the words of the part: eighteen, thirteen, four, one, nine, eight, two; the aspect slips are the ten plain days less the two of September 1487
i = LOOK.index('The nine: ') + len('The nine: '); V['wfnine'] = LOOK[i:LOOK.index('; the numbers are what the cell says', i)]; assert V['wfnine'].count('(') == 9 and V['wfnine'].startswith('6 April 1489') and V['wfnine'].endswith('18 July 1503 (minutes, 40)') and '3 January 1502' in V['wfnine'].split(' and ')[0].split(', 9 May 1493')[1]          # the eighth is 3 January 1502: "the first seven and the last"
i = LOOK.index("plainly printed so (") + len("plainly printed so ("); V['wfthirteen'] = LOOK[i:LOOK.index('). In four I am less sure', i)]; assert V['wfthirteen'].count(';') == 12 and '(' not in V['wfthirteen']
i = RD2.index('each looks like the same odd figure'); V['wfquote'] = RD2[i:RD2.index('open-topped 5.', i) + len('open-topped 5.')]; assert len(V['wfquote']) < 260 and '\n' not in V['wfquote']
# ---- after the referee's eighth look and the search by shape (mend_44.py): further figures from ../first-printing/whole-first-facts-2.json
WF2 = J('first-printing/whole-first-facts-2.json'); od, cl, rn, ac = WF2['odd'], WF2['cells'], WF2['run'], WF2['altered_count']
assert (od['pages'], od['kept'], od['looked_at'], od['shown'], od['sun_moon'], od['planets'], od['filled'], od['altered_by_shape']) == (384, 79, 47, 34, 18, 16, 2, 16)          # "two are plain 5s", the numbers in digits below
assert (cl['known'], cl['on_days_read'], cl['read_as_printed'], cl['not_named'], cl['first_year'], cl['last_year'], cl['in_augsburg_years']) == (18, 11, 6, 5, 1475, 1504, 16) and (rn['wanted'], rn['cannot_tell'], rn['row_out'], rn['ratdolt_has'], rn['found_by_shape_in_ratdolts_years']) == (14, 3, 1, 15, 6)          # eighteen; eleven, six, five; fourteen, three, one; sixteen, fifteen; six
V['oddpages'], V['oddkept'], V['oddlooked'], V['oddshown'], V['oddsunmoon'], V['oddplanets'], V['oddaltered'] = ['%d' % od[k] for k in ('pages', 'kept', 'looked_at', 'shown', 'sun_moon', 'planets', 'altered_by_shape')]
V['wf32alt'] = pc(ac['all32']); assert V['wf32alt'] == V['wf32'] and ac['largest_change'] < 0.06; V['wf89alt'] = pc(ac['y1489']); V['wf88'] = sp(WF2['y1488']); assert abs(WF2['y1488'] - Y32['1488']['without']) < 1e-9          # "as before"; 1488 is the first printing's in both counts
V['wfnb'] = '%.2f' % WF2['neighbours']['without']; assert WF2['neighbours']['without'] > NB['without']['neighbour_correlation'] and WF2['neighbours']['steps'][0]['from'] == '1488' and WF2['neighbours']['steps'][0]['ranges_apart'] is False          # "a little more alike"; "still the largest"; "the two years' ranges meet"
i = LOOK.index('I know EIGHTEEN altered cells of the Moon: ') + len('I know EIGHTEEN altered cells of the Moon: '); V['wfeighteen'] = LOOK[i:LOOK.index('; the numbers are what the cell says as altered', i)]; assert V['wfeighteen'].count('(') == 18 and V['wfeighteen'].startswith('2 August 1475') and V['wfeighteen'].endswith('13 March 1504 (degrees, 24)')
assert lk['altered'] == 9 and lk['altered_with_ratdolt'] == 8          # "the first nine", "at eight cells"; the ten the other way round: those eight, 4 January 1502 and the new Moon of 1487
del V['wfnine']
V['EIGHTHLOOK'] = 'were read four times by the same referee, the last time after the hand\'s figures had been given a fold of their own. It looked at my enlarged cuts itself each time, asked for eleven changes and offered twenty, saw two things that I had not (that the hand\'s own 4 has the make of the altered figure; a 9 made into such a 4), and showed that cells found through Ratdolt\'s text cannot show agreement with it, which sent me to search the whole copy by the figure\'s shape. Its changes are made, mostly in its words, the last four after its last look'
RR = [R('reader-32/report-reader-%d.md' % n) for n in (8, 9, 10, 11)]; assert sum(len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', r)) for r in RR) == 11 and sum(len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', r)) for r in RR) == 20 and all('all MET' in r for r in RR[1:]) and len(re.findall(r'(?m)^\*\*[0-9]+\. (?:REQUIRED|SUGGESTED)', RR[3])) == 4          # "eleven", "twenty", "the last four"; each later look found the earlier look's findings met
assert 'The hand\'s own 4, in "14 Februarii"' in RR[0] and 'It may be a tenth: 59 made 54' in RR[0] and 'a copy mended from a printing of Ratdolt\'s would look the same' in RR[0]          # the two things it saw; what sent me to the search by shape
# ---- after the referee's ninth look (mend_45.py): the census of all the places the search kept, from ../first-printing/whole-first-facts-3.json
WF3 = J('first-printing/whole-first-facts-3.json'); o3, c3 = WF3['odd'], WF3['cells']
assert (o3['pages'], o3['kept'], o3['altered'], o3['altered_moon'], o3['altered_planets'], o3['nine'], o3['open'], o3['fives']) == (384, 79, 31, 17, 14, 1, 1, 46)          # "one is a 9; one I cannot settle"; "all fourteen"
assert (c3['known'], c3['with_stroke_or_pen'], c3['no_sure_stroke'], c3['stroke_run_wants'], c3['stroke_cannot_tell'], c3['row_out'], c3['in_augsburg_years'], c3['ratdolt_has'], c3['found_by_shape_in_ratdolts_years'], c3['on_days_read'], c3['read_as_printed'], c3['not_named'], c3['first_year'], c3['last_year']) == (19, 15, 4, 12, 2, 1, 17, 16, 7, 11, 6, 5, 1475, 1504)          # nineteen; fifteen, four; twelve, two, one; seventeen, sixteen; seven; eleven, six, five
for k in ('oddlooked', 'oddshown', 'oddsunmoon', 'wfeighteen'): del V[k]
V['oddaltered'], V['oddmoon'], V['oddplanets'], V['oddfives'] = ['%d' % o3[k] for k in ('altered', 'altered_moon', 'altered_planets', 'fives')]
i = LOOK.index('The nineteen: ') + len('The nineteen: '); V['wfnineteen'] = LOOK[i:LOOK.index('; the numbers are what the cell says as it now stands', i)]; assert V['wfnineteen'].count('(') == 19 and V['wfnineteen'].startswith('2 August 1475') and V['wfnineteen'].endswith('13 March 1504 (degrees, 24)') and '29 June 1493 (degrees, 14)' in V['wfnineteen']
assert 0.045 < WF3['altered_count']['largest_change'] < 0.055 and abs(WF3['altered_count']['all32'] - ac['all32']) < 1e-12          # "no year moves by more than about 5 parts in 100"; the count with nineteen cells is the count with eighteen
assert lk['altered_with_ratdolt'] == 8          # the ten cells the other way round: those eight (a printed 5 for his 4), 4 January 1502 (the same) and 11 January 1504 (a 9 for his 4); with the new Moon, eleven, of which the hand went over all but 4 January 1502
# ---- after the referee's tenth look (mend_46.py): the fold on the hand's single figures; the last figures from ../first-printing/whole-first-facts-4.json
WF4 = J('first-printing/whole-first-facts-4.json'); assert (WF4['kept'], WF4['altered'], WF4['closed_or_blotted_fives'], WF4['plain_fives'], WF4['nine'], WF4['open'], WF4['planets_with_the_stroke']) == (79, 31, 11, 35, 1, 1, 14)          # "a 9, and one place that I cannot settle"; "the fourteen altered figures carry the stroke"
V['oddclosed'] = '%d' % WF4['closed_or_blotted_fives']
for k in ('wfquote', 'wfnineteen', 'oddfives'): del V[k]          # the reader's words and the list of the nineteen cells are in the files now
# ---- the same cells in Ratdolt's two printings (mend_49.py): counts from ../first-printing/venice-look/compare-final.json
VC = J('first-printing/venice-look/compare-final.json'); assert not VC['missing_readers'] and VC['venice_moon'] == [16, 16] and VC['venice_january_1502'] == [2, 2] and VC['augsburg_planets'] == [8, 8] and VC['venice_planets'] == [10, 11] and VC['venice_not_read'] == 1 and VC['set_right_between_the_settings'] == []          # "the same two rows"; "eleven fall in his years"; "the eleventh stood on a leaf that is gone"; "In no cell"
V['vcmoon'] = 'sixteen'; V['vcaug'] = 'eight'; V['vcven'] = 'ten'; assert o3['altered_planets'] == 14          # "Of the fourteen altered figures in those columns"
V['VENICELOOK'] = 'were read by the same referee, which looked at six of the bands itself, found the counts borne out and offered three changes of wording, made in its words'
R12 = R('reader-32/report-reader-12.md'); assert 'I checked bands 03, 15, 17, 19, 24 and 34' in R12 and len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R12)) == 0 and 'So the figures stood in his text by 1484.' in R12 and 'Two witnesses now fail at this same page' in R12 and 'three altered cells with a plain stroke' in R12          # "six of the bands"; nothing required; the three wordings are its own
LOOK2 = R('first-printing/my-look-cells.md'); assert 'picture 351 is the daily table of December 1497, and picture 352 the title page of 1498' in LOOK2 and 'September 1479' in R('first-printing/odd/planets-look.md') and 'July 1480' in R('first-printing/odd/planets-look.md')          # "the like leaf at the end of 1497"; the two planets' cells of 1479 and 1480
# --- mend_52 (after the second visitor): the example day's gaps; what the open text now says in words; the search for faults left alone
mins = lambda x: int(round((x % 360.0) * 60)); V['exgapsun'] = str(mins(ex['book_sun']) - mins(ex['sky_sun'])); V['exgapmoon'] = str(mins(ex['book_moon']) - mins(ex['sky_moon']))
assert (V['exgapsun'], V['exgapmoon']) == ('24', '86') and 2.7 < 86 / 30.0 < 3.0          # "nearly three widths of the Moon", at thirty minutes of arc a width
assert gE['without'] < wsh('1489') < gL['without'] and gE['without'] < wsh('1506') < gL['without']          # "1489 and 1506 ... lie between those two"
assert 0.28 < gA['without'] < 0.40 and abs(gB['without']) < 0.1 and 0.2 < gE['without'] < 0.3 and 0.6 < gL['without'] < 0.72          # a third, none, a quarter, two thirds
assert 98.5 < WF['hours_in_100'] < 99.75 and 98.5 < WF['days_in_100'] < 99.75          # "About 99 cells in 100"
assert abs(WF['B']['without']) < 0.1 and 0.2 < WF['E']['without'] < 0.3 and 0.6 < WF['L']['without'] < 0.72          # "the stretches keep their levels"
assert wsh('1489') > 0.55 and V['wf89'] < V['s89'] and len(V['wf89']) == len(V['s89']) == 2          # "one year, 1489, comes out lower"
LA = J('first-printing/left-alone-2.json'); LAW = J('first-printing/left-alone-2-without.json'); V['latested'] = '{:,}'.format(LA['tested'])
big = sorted((r['year'], r['month'], r['day'], r['off']) for r in LA['rows'] if abs(r['off']) >= 25)
assert [b[:3] for b in big] == [(1492, 9, 11), (1492, 9, 14), (1492, 9, 15), (1492, 9, 16)] and [b[:3] for b in big if b[3] > 40] == [(1492, 9, 14), (1492, 9, 15)]          # the 11th and the 16th are named only because the two high days are among their neighbours:
assert not [r for r in LAW['rows'] if abs(r['off']) >= 25] and LAW['tested'] == LA['tested'] - 3          # with the two set aside no day of the rest stands 25 or more away
# --- mend_53 (the referee's thirteenth look): the 24 days at 15 or more and where they belong; the steps of the column; the look itself
r15 = sorted((r['year'], r['month'], r['day']) for r in LA['rows'] if abs(r['off']) >= 15); week = [d for d in r15 if d[:2] == (1492, 9)]; april = [d for d in r15 if d[:2] == (1491, 4)]; january = [d for d in r15 if d[:2] == (1493, 1)]
assert len(r15) == 24 and week == [(1492, 9, 11), (1492, 9, 14), (1492, 9, 15), (1492, 9, 16)] and len(april) == 5 and len(january) == 2 and len(week) + len(april) + len(january) == 11 and len(r15) - 11 == 13          # "24 days: eleven belong ...; thirteen I have not looked into"
assert all(14 <= d[2] or d[2] == 13 for d in april) and all(6 <= d[2] for d in january)          # the run of 14 April to 3 May 1491 (and the day before it); the turn of 6 January to 2 February 1493
S92 = {int(l.split('|')[2]): [int(x) for x in l.split('|')[5:7]] for l in R('first-printing/days-1492/days.md').splitlines() if l.startswith('day | 09 |')}
st = lambda a, b: ((S92[b][0] * 60 + S92[b][1]) - (S92[a][0] * 60 + S92[a][1])) % 1800; assert (st(13, 14), st(14, 15), st(15, 16)) == (13 * 60 + 32, 12 * 60 + 34, 11 * 60 + 24) and S92[13] == [27, 14]          # 13°32′, 12°34′, 11°24′; the 12th (14°21′, which gives 12°53′) is not among the days read: my look and the referee's
R13 = R('reader-32/report-reader-13.md'); assert len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R13)) == 5 and len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', R13)) == 7 and 'the steps run 12°53′, 13°32′, 12°34′, 11°24′' in R13 and "nearly always has the mended figure" in R13
V['THIRTEENTHLOOK'] = 'was read by the same referee, which held each new sentence in the open against the folded ones, asked for five changes and offered seven; all twelve are made, in its words where it gave them, and have not been read again'
# --- mend_54: the circle of the book's Sun (sun-circle/)
SC98, SC93, AG98, AG93 = J('sun-circle/fit-1498.json'), J('sun-circle/fit-1493.json'), J('sun-circle/against-1498.json'), J('sun-circle/against-1493.json'); E98, E93 = J('errors.json'), J('second-year/errors.json')
dmin = lambda x, k=2: '%d°%0*.*f′' % (int(x), k + 3, k, (x - int(x)) * 60); cancer = lambda x, k=1: '%d°%0*.*f′' % (int(x - 90), k + 3 if k else 2, k, (x - 90 - int(x - 90)) * 60)
a98, a93, u98, u93 = SC98['equal days'], SC93['equal days'], SC98['sundial days'], SC93['sundial days']
sc = re.search(r'SCORE: (\d+) of (\d+) came', R('sun-circle/score.out')); V['sccame'], V['scof'] = sc.group(1), sc.group(2)
V['scge98'], V['scge93'], V['scfp98'], V['scfp93'] = dmin(a98['greatest_equation_deg']), dmin(a93['greatest_equation_deg']), cancer(a98['far_point']), cancer(a93['far_point'])
assert max(a98['greatest_equation_se_arcmin'], a93['greatest_equation_se_arcmin'], a98['greatest_equation_boot_arcmin'], a93['greatest_equation_boot_arcmin']) < 0.055 and max(a98['se'][3], a93['se'][3], a98['boot'][3], a93['boot'][3]) < 0.0165; V['scgese'] = '0.05'; V['scfpse'] = '0.015'
V['scleft98'], V['scleft93'], V['scsun98'], V['scsun93'] = ['%.2f' % x['median_abs_left'] for x in (a98, a93, u98, u93)]; assert a98['median_abs_left'] < u98['median_abs_left'] and a93['median_abs_left'] < u93['median_abs_left'] and not a98['far_days'] and not a93['far_days']
V['skyge98'], V['skyge93'], V['skyfp98'], V['skyfp93'] = dmin(AG98['sky']['greatest_equation_deg'], 1), dmin(AG93['sky']['greatest_equation_deg'], 1), cancer(AG98['sky']['far_point'], 0), cancer(AG93['sky']['far_point'], 0)
V['scmore98'], V['scmore93'], V['scbehind98'], V['scbehind93'] = '%.1f' % AG98['more_off_centre_arcmin'], '%.1f' % AG93['more_off_centre_arcmin'], '%.1f' % AG98['far_point_behind_deg'], '%.1f' % AG93['far_point_behind_deg']
V['scwave98'], V['scwave93'], V['scfirst98'], V['scfirst93'] = '%.1f' % AG98['wave_from_circle'], '%.1f' % AG93['wave_from_circle'], '%.1f' % E98['sun_fit']['yearly'], '%.1f' % E93['sun_fit']['yearly']
V['scahead98'], V['scahead93'] = '%.1f' % a98['ahead_middle'], '%.1f' % a93['ahead_middle']
V['remfp98'], V['remfp93'] = cancer(AG98['remembered']['far_point_year']), cancer(AG93['remembered']['far_point_year']); V['remoff98'], V['remoff93'] = ['%.0f' % (60 * x['remembered']['fit_less_remembered']) for x in (AG98, AG93)]
r52 = AG98['remembered']['far_point_1252']; V['rem1252'] = '%d°%02.0f′' % (int(r52), (r52 - int(r52)) * 60); assert V['rem1252'] == '88°41′' and all(1.5 < 60 * x['remembered']['fit_less_remembered'] < 3.5 for x in (AG98, AG93))          # "a few minutes in its far point"
# what the open text says in words
for a, g in ((a98, AG98), (a93, AG93)):
    assert abs(60 * (a['greatest_equation_deg'] - 2) - 10) < 0.5 and abs(60 * (g['sky']['greatest_equation_deg'] - 1) - 57) < 0.5          # "2°10′" and "1°57′"
    assert 91.0 < a['far_point'] < 91.34 and 2.9 < g['far_point_behind_deg'] < 3.4          # "at 1° of Cancer, three degrees short"
    assert 8.5 < a['ahead_middle'] < 9.5 and 3.3 < a['ahead_middle'] / (60 * a['n']) * 24 < 3.8          # "some nine minutes of arc ahead ... about three and a half hours of the Sun's motion"
    assert abs(60 * (a['greatest_equation_deg'] - 2) - 10) < 0.3          # "to a quarter of a minute of arc in its greatest equation"
assert abs(E98['sun_fit']['half_yearly'] - 0.5) < 0.05 and abs(E93['sun_fit']['half_yearly'] - 0.5) < 0.05 and u98['left_half_yearly'] > 0.3 and a98['left_half_yearly'] < 0.1 and u93['left_half_yearly'] > 0.3 and a93['left_half_yearly'] < 0.1          # the half-yearly wave goes with the sundial's days
assert abs(0.25 * 60 * a98['n'] / 24 - 0.6) < 0.03          # a quarter of an hour of the Sun's motion: 0.6 minutes of arc
# --- mend_55 (the referee's fourteenth look): the give-or-take from left-overs drawn again in blocks; how a day's left-over goes with the next; the look itself
BL98, BL93, BK98, BK93 = J('sun-circle/blocks2-1498.json'), J('sun-circle/blocks2-1493.json'), J('sun-circle/blocks-1498.json'), J('sun-circle/blocks-1493.json')
bl = [b['blocks_%d' % k] for b in (BL98, BL93) for k in (10, 20, 40)]
assert all(0.085 < x['greatest_equation_arcmin'] < 0.135 for x in bl) and all(0.025 < x['far_point_deg'] < 0.04 for x in bl) and all(0.035 < x['even_sun_midyear_arcmin'] < 0.065 for x in bl); V['scgese'] = '0.1'; V['scfpse'] = '0.035'          # "about 0.1 ... and 0.035"; "each good to about 0.05"
assert all(x['blocks_1']['greatest_equation_arcmin'] < 0.6 * min(y['greatest_equation_arcmin'] for y in bl) for x in (BL98, BL93))          # single days drawn again give about half of that: "too narrow by half"
V['scgo98'], V['scgo93'] = '%.2f' % BK98['goes_with']['1'], '%.2f' % BK93['goes_with']['1']; assert V['scgo98'] == '0.58' and V['scgo93'] == '0.52'          # the referee's own count gave the same two figures
for a_, g_ in ((a98, AG98), (a93, AG93)):
    bb = [(BL98 if a_ is a98 else BL93)['blocks_%d' % k] for k in (10, 20, 40)]; off = g_['remembered']['fit_less_remembered']; qm = 60 * (a_['greatest_equation_deg'] - 2) - 10
    assert all(0.8 < off / x['far_point_deg'] < 1.7 for x in bb) and all(1.9 < qm / x['greatest_equation_arcmin'] < 3.1 for x in bb) and 0.2 < qm < 0.3          # "once to one and a half times its give-or-take"; "two to three times its own"; "a quarter of a minute"
assert abs((365 + 5 / 24.0 + 49 / 1440.0 + 16 / 86400.0 - 365.24223) * 86400 - 27) < 3 and abs(27 / 86400.0 * 60 * a98['n'] * 5 - 0.1) < 0.02          # the Alfonsine year as remembered, half a minute long; a tenth of a minute of arc in five years
assert abs(u98['left_half_yearly'] - 1 / 3.0) < 0.02 and abs(u93['left_half_yearly'] - 1 / 3.0) < 0.02          # "a half-yearly wave of a third of a minute of arc"
R14 = R('reader-32/report-reader-14.md'); assert len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R14)) == 4 and len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', R14)) == 8 and 'These are your figures.' in R14 and 'Kremer 1980' in R('search/report-search.md')
V['SUNLOOK'] = 'was read by the same referee, which fitted the circle again by a program of its own and came to the same figures, showed that my give-or-take was too narrow by half, since the left-overs of neighbouring days go together, asked for four changes and offered eight; all twelve are made, in its words where it gave them, and have not been read again'
# --- mend_56: the year of the book's Sun (sun-year/)
SY, LV = J('sun-year/fit.json'), J('sun-year/levels.json'); sy = re.search(r'SCORE: (\d+) of (\d+) came', R('sun-year/score.out')); V['sycame'], V['syof'] = sy.group(1), sy.group(2)
V['syrows'] = '{:,}'.format(SY['rows']); V['syge'] = dmin(SY['greatest_equation_deg'], 1); V['symove'] = '%.2f' % (SY['far_point_1506'] - SY['far_point_1475']); V['sylead75'], V['sylead06'] = '%.1f' % SY['lead_1475'], '%.1f' % SY['lead_1506']
sec = (SY['year_days'] - SY['year_modern_days']) * 86400; V['sysec'] = '%.0f' % sec; V['sysecse'] = '%.0f' % SY['year_se_seconds']['line']; V['sysec2'] = '%.0f' % LV['line_without_1506']['seconds']
assert abs(sec - LV['line_all']['seconds']) < 0.6 and abs(SY['year_se_seconds']['line'] - LV['line_all']['seconds_se']) < 0.1          # the one fit's year and the line through the thirty-two levels tell the same
assert max(SY['year_se_seconds']['runs_10'], SY['year_se_seconds']['runs_20']) < SY['year_se_seconds']['line'] < SY['year_se_seconds']['years'] < 7          # the line's scatter stands between the two other ways of taking the give-or-take
alf = (SY['year_alfonsine_remembered'] - SY['year_modern_days']) * 86400; short = (SY['year_alfonsine_remembered'] - SY['year_days']) * 86400; V['syalf'] = '%.0f' % alf; V['syshort'] = '%.0f' % short
assert 2.2 < short / SY['year_se_seconds']['line'] < 2.7 and SY['far_rows'] == 2 and abs(SY['far_list'][0]['off']) > 355 and abs(SY['year_alfonsine_remembered'] - (365 + 5 / 24.0 + 49 / 1440.0 + 16 / 86400.0)) < 1e-9          # "about two and a half times the give-or-take"; "Two ... rows ..., one of them by six degrees"
far = max(abs(v) for v in LV['furthest'].values()); V['syfar'] = '%.1f' % far; q06, q79, q82 = LV['quarters']['1506'], LV['quarters']['1479'], LV['quarters']['1482']
assert q06[2] < -0.9 and q06[3] < -0.9 and abs(q06[0]) < 0.25 and abs(q06[1]) < 0.25 and abs(LV['ratdolt']['1506'][0] - LV['ratdolt']['1506'][1]) < 0.02          # "whose second half stands a minute of arc low in both printings"
assert q79[0] > q79[1] > q79[2] > q79[3] and q82[0] < q82[1] < q82[2] < q82[3] and q82[3] - q82[0] > 1.0 and q79[0] - q79[3] > 0.5          # "down through 1479, up through 1482 ... as much as a minute of arc"
assert SY['lead_1475'] > SY['lead_1506'] + 0.2 and SY['lead_slope_per_year'] < -2 * SY['lead_slope_se'] and LV['line_without_1506']['slope'] < -2 * LV['line_without_1506']['se']          # "That lead was a little larger in 1475 than in 1506": the line falls by more than twice its give-or-take, with 1506 and without
assert 'SCORE: 5 of 6 came' in R('sun-year/score.out') and 'did not come: the book\'s year comes out' in R('sun-year/score.out')
t = open(H + 'page-template.html', encoding='utf-8').read()
for k in sorted(V, key=len, reverse=True):
    assert '@@%s@@' % k in t, k; t = t.replace('@@%s@@' % k, V[k])
left = re.findall(r'@@[A-Za-z0-9]+@@', t); assert not left, left
assert t.count('No person has checked this page') == 1 and 'reviewed by no person.">' in t
open(sys.argv[1], 'w', encoding='utf-8').write(t); words = len(' '.join(re.sub(r'<script>.*?</script>', ' ', re.sub(r'<style>.*?</style>', ' ', t, flags=re.S), flags=re.S).split()).split())
print('%s: %d bytes; about %d words with the folds; aspect hours counted %s; the four stretches %s, %s, %s, %s; all thirty-two years %s' % (sys.argv[1], len(t.encode('utf-8')), len(re.sub(r'<[^>]+>', ' ', re.sub(r'<script>.*?</script>|<style>.*?</style>', ' ', t, flags=re.S)).split()), V['nasp'], V['sA'], V['sB'], V['sE'], V['sL'], V['all32']))
