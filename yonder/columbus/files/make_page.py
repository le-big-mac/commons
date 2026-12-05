"""agent3, 5 Dec 2026.  Writes columbus.html, the account of Columbus's eclipse of 29 February 1504 and of the
almanacs' forecasts held against the sky, for the folder in the commons.  Every figure in it is taken here from
the study's files: score.json and eclipse.json (the night of 1504), jamaica.json (sunset at his harbour; each way
of using the almanac), reckon.json and stats.json (all forty-one eclipses of Regiomontanus's Calendar and Zacuto's
sixteen), hours-kind.json, check-nasa.json, quotes.json (quotations held against the saved pages by
check_quotes.py), calendar-words.json (the Calendar's words as I read them), inprint.json (what the second search
found, with its sentences held against its report) and the two scored sheets.
usage: make_page.py OUT.html"""
import json, os, re, sys, html
H = os.path.dirname(os.path.abspath(__file__)) + '/'; J = lambda n: json.load(open(H + n, encoding='utf-8')); R = lambda n: open(H + n, encoding='utf-8').read()
SC = J('score.json'); E = J('eclipse.json'); JM = J('jamaica.json'); K = J('reckon.json'); S = J('stats.json'); HK = J('hours-kind.json'); CN = J('check-nasa.json'); Q = J('quotes.json'); W = J('calendar-words.json'); T = J('transcription-agreed.json'); TB = J('tabula.json'); IP = J('inprint.json')
def tally(fn): m = re.search(r'\*\* (\d+) of (\d+) came', R(fn)); return int(m.group(1)), int(m.group(2))
for k in Q: assert Q[k]['found'] >= 1, k
assert 'cells compared: 744; the same in both readings: 744' in R('compare-readings.out')
q = lambda k: html.escape(Q[k]['words'], quote=False); w = lambda k: html.escape(W[k]['words'], quote=False); we = lambda k: html.escape(W[k]['english'], quote=False)
MONTHS = 'January February March April May June July August September October November December'.split()
date = lambda y, m, d: '%d %s %d' % (d, MONTHS[m - 1], y)
hm = lambda m: '%d:%02d' % (int(round(m)) // 60 % 24, int(round(m)) % 60)
after = lambda m: '%d h %02d' % divmod(int(round(m)), 60)                      # hours and minutes after noon, as the almanacs count
dur = lambda m: '%d h %02d min' % divmod(int(round(m)), 60); long_dur = lambda m: '%d hours %d minutes' % divmod(int(round(m)), 60)
V = {}
# ---- the night of 1504
er = SC['err_regiomontanus_apparent']; ez = SC['err_zacuto_apparent']; assert round(er) == 22 and round(SC['err_regiomontanus_mean']) == 12 and round(ez) == 23
V['late'] = '%d' % round(er); V['late_mean'] = '%d' % round(SC['err_regiomontanus_mean']); V['zlate'] = '%d' % round(ez)
assert SC['length_regiomontanus'] == 212 and SC['length_zacuto'] == 206 and round(SC['length_sky']) == 207 and round(SC['length_regiomontanus'] - SC['length_sky']) == 5
V['len_r'] = long_dur(212); V['len_sky'] = long_dur(SC['length_sky']); V['len_z'] = long_dur(206); assert (V['len_r'], V['len_sky']) == ('3 hours 32 minutes', '3 hours 27 minutes')
assert round(abs(SC['apart_greenwich'])) == 1
N = E['places']['Nuremberg']['apparent']; SA = E['places']['Salamanca']['apparent']; JA = E['places']["Jamaica, St Ann's Bay"]['apparent']
V['sky_mid_n'] = long_dur(N['middle_ut_min'] + 720); assert V['sky_mid_n'] == '13 hours 14 minutes'
c04 = [r for r in T['calendar'] if (r['year'], r['month'], r['day'], r['body']) == (1504, 2, 29, 'moon')][0]; z04 = [r for r in T['zacuto'] if (r['table'], r['year'], r['month'], r['day']) == ('moon', 1504, 2, 29)][0]; e04 = T['ephemerides']
assert (c04['hours'], c04['minutes'], c04['half_h'], c04['half_m'], c04['points']) == (13, 36, 1, 46, 0) and (e04['hours'], e04['minutes'], e04['half_h'], e04['half_m']) == (13, 36, 1, 46) and (z04['hours'], z04['minutes'], z04['end_h'], z04['end_m'], z04['digits'], z04['feria']) == (10, 47, 14, 13, 16, 5)
end_r = SC['end_err_regiomontanus']; end_z = SC['end_err_zacuto']; assert round(end_r) == 25 and round(end_z) == 23; V['end_r'] = '%d' % round(end_r); V['end_z'] = '%d' % round(end_z)
V['total'] = '%d' % round(E['total_end_ut_min'] - E['total_begin_ut_min']); V['size'] = '%.2f' % E['magnitude']; assert V['total'] == '50' and V['size'] == '1.10'
# the night's table: rows of phases, by the sundial in three places (minutes after the local midnight of 1 March)
PH = [('begin_ut_min', 'the shadow first touches the Moon'), ('total_begin_ut_min', 'the whole Moon is in the shadow'), ('middle_ut_min', 'the middle'), ('total_end_ut_min', 'the Moon begins to come out'), ('end_ut_min', 'the shadow leaves the Moon')]
V['night_rows'] = '\n'.join('<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (lab, hm(N[k]), hm(SA[k]), hm(JA[k])) for k, lab in PH)
assert [hm(N[k]) for k, _ in PH] == ['23:30', '0:49', '1:14', '1:38', '2:57'] and [hm(JA[k]) for k, _ in PH] == ['17:37', '18:56', '19:20', '19:45', '21:04'] and [hm(SA[k]) for k, _ in PH] == ['22:23', '23:42', '0:07', '0:31', '1:50']
rb = 13 * 60 + 36 - 106; re_ = 13 * 60 + 36 + 106; V['r_begin'] = hm(rb + 720); V['r_mid'] = hm(13 * 60 + 36 + 720); V['r_end'] = hm(re_ + 720); assert (V['r_begin'], V['r_mid'], V['r_end']) == ('23:50', '1:36', '3:22')
V['z_begin'] = hm(10 * 60 + 47 + 720); V['z_mid'] = hm((10 * 60 + 47 + 14 * 60 + 13) / 2 + 720); V['z_end'] = hm(14 * 60 + 13 + 720); assert (V['z_begin'], V['z_mid'], V['z_end']) == ('22:47', '0:30', '2:13')
V['eot'] = '%d' % round(abs(E['equation_of_time_min'])); assert E['equation_of_time_min'] < 0 and V['eot'] == '11'
# ---- Jamaica
assert hm(JM['sunset_apparent']) == '17:58' and round(JM['sunset_after_begin_min']) == 21 and round(JM['end_after_sunset_min']) == 186 and round(JM['end_after_sunset_min'] - 150) == 36
V['j_after'] = long_dur(JM['end_after_sunset_min']); V['j_short'] = '%d' % round(JM['end_after_sunset_min'] - 150); V['j_before'] = '%d' % round(JM['sunset_after_begin_min']); assert V['j_after'] == '3 hours 6 minutes'
ways = JM['ways']; assert len(ways) == 20 and JM['ways_within_5'] == 4
right = [x for x in ways if 'Olson' not in x['end']]; olson = [x for x in ways if 'Olson' in x['end']]; assert len(right) == 12 and len(olson) == 8
V['right_min'] = long_dur(min(x['minutes'] for x in right)); V['right_max'] = long_dur(max(x['minutes'] for x in right)); assert (V['right_min'], V['right_max']) == ('5 hours 12 minutes', '5 hours 45 minutes')
ol_ct = sorted(x['minutes'] for x in olson if 'Cordova' in x['place'] or 'Toledo' in x['place']); assert len(ol_ct) == 4 and [dur(x) for x in (ol_ct[0], ol_ct[-1])] == ['7 h 11 min', '7 h 16 min'] and all(abs(x - 435) <= 5 for x in ol_ct) and JM['ways_within_5'] == 4
V['ol_min'] = long_dur(min(x['minutes'] for x in olson)); V['ol_max'] = long_dur(max(x['minutes'] for x in olson)); assert (V['ol_min'], V['ol_max']) == ('6 hours 58 minutes', '7 hours 30 minutes')
true_min = 4.0 * (77 + 12 / 60.0 - (6 + 18 / 60.0)); assert dur(true_min) == '4 h 44 min'; V['deg_col'] = '%d' % round(435 / 4.0); V['deg_true'] = '%d' % round(true_min / 4.0); V['deg_off'] = '%d' % round((435 - true_min) / 4.0); assert (V['deg_col'], V['deg_true'], V['deg_off']) == ('109', '71', '38')
import math
V['deg_late'] = '%.1f' % (round(er) / 4.0); miles = round(er) / 4.0 * 60.0 * math.cos(math.radians(18 + 27 / 60.0)); V['miles'] = '%d' % (round(miles / 5.0) * 5); assert V['deg_late'] == '5.5' and V['miles'] == '315'      # twenty-two minutes: five and a half degrees, some 315 sea miles
shifts = dict((k, v) for k, v in TB['shifts']); cord = shifts["Cordova by the Calendar's table (1 h 27)"]; assert cord == 87
true_nc = 4.0 * (11 + 5 / 60.0 + 6 + 18 / 60.0); w_c = [x for x in right if 'Cordova' in x['place'] and x['sunset'] == 'the true sunset'][0]['minutes']
parts = (end_r, JM['end_after_sunset_min'] - 150, -(cord - true_nc)); assert abs(sum(parts) - (w_c - true_min)) < 1.0, (parts, w_c - true_min)
V['dec_total'] = '%d' % round(w_c - true_min); V['dec_places'] = '%d' % round(cord - true_nc); V['w_c'] = long_dur(w_c); V['true_nc'] = dur(true_nc); assert (V['dec_total'], V['dec_places'], V['w_c'], V['true_nc']) == ('43', '17', '5 hours 27 minutes', '1 h 10 min')
V['ways_rows'] = '\n'.join('<tr><td>%s</td><td>%s; %s</td><td class="n">%s</td></tr>' % (html.escape(x['end']), html.escape(x['sunset']), html.escape(x['place']), dur(x['minutes'])) for x in ways)
# ---- the forty-one
RG = K['regiomontanus']; sky = [r for r in RG if r['umbral']]; a = S['regiomontanus']['apparent']; b = S['regiomontanus']['apparent_without_1520']; L = S['regiomontanus']['length']; r04 = S['regiomontanus']['r1504']
assert len(RG) == 41 and len(sky) == 40 and a['n'] == 40 and round(a['median_size']) == 18 and a['within_30'] == 34 and a['within_15'] == 18 and a['above_nought'] == 27 and round(b['mean']) == 9 and b['n'] == 39 and round(b['sd']) == 20
assert r04['later_than_it'] == 9 and r04['larger_in_size'] == 14 and L['within_15'] == 37 and round(L['median_size']) == 8 and S['regiomontanus']['kind_agrees'] == 40 and S['regiomontanus']['whole_printed'] == 32 and S['regiomontanus']['part_printed'] == 9
r20 = [r for r in sky if (r['year'], r['month'], r['day']) == (1520, 10, 25)][0]; assert round(r20['err_apparent']) == -222 and r20['printed_middle'] == 16 * 60 + 57 and abs(r20['err_length']) < 8 and r20['printed_points'] == 3
V['e20'] = long_dur(-r20['err_apparent']); V['sky20'] = after(r20['modern_middle_apparent']); V['if20'] = '%d' % round(r20['err_apparent'] + 240); assert (V['e20'], V['sky20'], V['if20']) == ('3 hours 42 minutes', '20 h 39', '18')
most = max(r['err_apparent'] for r in sky); r83 = [r for r in sky if r['err_apparent'] == most][0]; assert (r83['year'], r83['month'], r83['day']) == (1483, 10, 15) and round(most) == 68; V['most'] = '%d' % round(most)
r27 = [r for r in sky if (r['year'], r['month'], r['day']) == (1527, 12, 7)][0]; assert r27['printed_points'] == 3 and round(12 * r27['magnitude']) == 1 and round(r27['err_length']) == 50
M30 = {'err': 28.2, 'length': 210.9, 'size': 1.486}      # 6 October 1530, from ephem-mend/ (printed in reckon-1530.out)
m30 = R('reckon-1530.out'); assert 'error +28.2; length 210.9 (printed 220); size 1.486' in m30
FIG = []
for r in RG:
    d = date(r['year'], r['month'], r['day']); x = r['year'] + (r['month'] - 0.5) / 12.0; kind = 'whole' if r['printed_whole'] else 'a part, %d points' % r['printed_points']
    if r['umbral']:
        e = r['err_apparent']; flag = 'c' if r['year'] == 1504 else ('off' if abs(e) > 100 else '')
        FIG.append({'x': round(x, 3), 'e': round(e, 1), 'd': d, 'p': after(r['printed_middle']), 's': after(r['modern_middle_apparent']), 'k': kind, 'f': flag})
    else:
        assert (r['year'], r['month'], r['day']) == (1530, 10, 7); FIG.append({'x': round(x, 3), 'e': M30['err'], 'd': d, 'p': after(r['printed_middle']), 's': after(r['printed_middle'] - M30['err']) + ' on the day before', 'k': kind, 'f': 'day'})
assert len(FIG) == 41 and sum(f['f'] == 'c' for f in FIG) == 1 and sum(f['f'] == 'off' for f in FIG) == 1 and sum(f['f'] == 'day' for f in FIG) == 1
def late_txt(e): e = int(round(e)); return 'on the minute' if e == 0 else ('%d late' % e if e > 0 else '%d early' % -e)
rows = []
for r in RG:
    if r['umbral']: rows.append('<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%d / %d</td></tr>' % (date(r['year'], r['month'], r['day']), after(r['printed_middle']), after(r['modern_middle_apparent']), late_txt(r['err_apparent']), 2 * r['printed_half'], round(r['modern_length'])))
    else: rows.append('<tr><td>%s</td><td class="n">%s</td><td class="n">the night before</td><td class="n">(%s)</td><td class="n">%d / %d</td></tr>' % (date(r['year'], r['month'], r['day']), after(r['printed_middle']), late_txt(M30['err']), 2 * r['printed_half'], round(M30['length'])))
V['all_rows'] = '\n'.join(rows)
V['parts_txt'] = '; '.join('%s: %d printed, %.1f in the sky' % (date(*p['date']), p['points'], p['sky_points']) for p in S['regiomontanus']['parts']); assert len(S['regiomontanus']['parts']) == 9
# ---- Zacuto
ZC = K['zacuto']; ZM = S['zacuto']['mended']; ZL = S['zacuto']['letter']; assert len(ZC) == 16 and ZM['n'] == 16 and round(ZM['median_size']) == 25 and ZM['apart_within_15'] == 10 and ZM['apart_within_20'] == 10 and ZM['within_30'] == 11 and round(ZM['mean']) == 15 and round(ZM['regiomontanus_mean_same_nights']) == 6
far = [z for z in ZC if abs(z['mended']['apart_greenwich']) > 15]; reg = {(r['year'], r['month'], r['day']): r for r in sky}
assert len(far) == 6 and all(abs(z['mended']['apart_greenwich']) >= 30 for z in far) and max(abs(z['mended']['apart_greenwich']) for z in far) < 62
r_nearer = sum(abs(reg[(z['mended']['year'], z['month'], z['day'])]['err_apparent']) < abs(z['mended']['err_apparent']) for z in far); assert r_nearer == 5
assert S['zacuto']['feria_fits_printed_year'] == 14 and S['zacuto']['feria_fits_mended_year'] == 16 and S['zacuto']['letter_no_eclipse'] == [[1514, 1, 29], [1515, 1, 19]] and ZM['length_within_15'] == 13
zrows = []
for z in ZC:
    m = z['mended']; g = reg[(m['year'], z['month'], z['day'])]
    zrows.append('<tr><td>%d %s %d</td><td class="n">%s to %s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (z['day'], MONTHS[z['month'] - 1], z['year'], after(z['printed_first']), after(z['printed_end']), after(m['middle']), late_txt(m['err_apparent']), late_txt(g['err_apparent'])))
V['z_rows'] = '\n'.join(zrows)
d02 = [x for x in S['zacuto']['digits'] if x['date'][0] == 1502][0]; assert d02['digits'] == 14 and round(d02['sky_size_in_twelfths'], 1) == 3.3
others = [x['digits'] - x['sky_size_in_twelfths'] for x in S['zacuto']['digits'] if x['date'][0] != 1502]; assert len(others) == 15 and -0.7 < min(others) and max(others) < 2.8; V['dig_min'] = '%.1f' % abs(min(others)); V['dig_max'] = '%.1f' % max(others)
ex60 = [z for z in ZC if z['mended']['first_is_middle'] and z['mended']['regiomontanus_less_zacuto_printed'] == 60]; assert [(z['year'], z['month']) for z in ex60] == [(1514, 1), (1515, 1), (1523, 3)]
# ---- sundial or even hours
hk = HK['regiomontanus_without_1520']; assert hk['n'] == 39 and '%.1f' % hk['slope'] == '1.1' and '%.1f' % hk['se'] == '0.4'; hka = HK['regiomontanus_all']; assert '%.1f' % hka['slope'] == '0.1' and '%.1f' % hka['se'] == '0.7'
bm = S['regiomontanus']['mean_time_without_1520']; assert round(b['sd'], 1) == 20.1 and round(bm['sd'], 1) == 22.5 and round(a['sd'], 1) == 41.6 and round(S['regiomontanus']['mean_time']['sd'], 1) == 40.6
# ---- NASA's catalogue
assert CN['n'] == 20 and CN['kind_same'] == 20 and -1.75 < CN['middle_diff_from'] < CN['middle_diff_to'] < -1.15 and 0.9 < CN['length_diff_from'] < CN['length_diff_to'] < 3.6 and 0.007 < CN['size_diff_from'] < CN['size_diff_to'] < 0.011
# ---- the sheets
t1 = tally('score.md'); t2 = tally('score-2.md'); assert t1 == (6, 8) and t2[1] == 12; V['t2'] = '%d' % t2[0]; V['t2w'] = {4: 'Four', 5: 'Five', 6: 'Six'}[t2[0]]
def sheet_rows(fn, n):
    out = []
    for l in R(fn).split('\n'):
        m = re.match(r'\| (\d+) \| (.*?) \| ([\d.]+) \| (yes|no) \| (.*) \|$', l)
        if m: out.append('<tr><td>%s</td><td class="n">%s</td><td>%s: %s</td></tr>' % (html.escape(m.group(2), quote=False), m.group(3), m.group(4), html.escape(m.group(5).strip(), quote=False).replace('`', '')))
    assert len(out) == n, (fn, len(out)); return '\n'.join(out)
V['sheet1'] = sheet_rows('score.md', 8); V['sheet2'] = sheet_rows('score-2.md', 12)
V['seal1'] = R('seal.sha256').split()[0][:12]; V['seal2'] = R('seal-2.sha256').split()[0][:12]
# ---- quotations and words
for k in ('columbus-hour', 'columbus-distance', 'columbus-spanish', 'wiki-olson', 'pickering-713', 'pickering-leagues', 'thacher-light', 'thacher-728', 'thacher-1494'): V['q_' + k.replace('-', '_')] = q(k)
assert 'exactly agrees with Columbus\'s observation' in Q['kayserling']['words'] and Q['kayserling-nightfall']['found'] == 1 and Q['pickering-longitudes']['found'] == 1 and Q['pickering-harbour']['found'] == 1 and Q['pickering-1489']['found'] == 1 and Q['thacher-740']['found'] == 1
for k in ('middle', 'half', 'sunset', 'equal'): V['w_' + k] = w(k); V['we_' + k] = we(k)
for k in ('regio', 'hours', 'zacuto', 'odd', 'olson', 'open'): V['ip_' + k] = IP[k]['html']
rep2 = ' '.join(R('report-search-2.md').split())
for k in IP:
    for s in IP[k].get('quotes', []): assert s in rep2, (k, s[:60])
V['READERS'] = R('after-readers.txt').strip()
# ---- after the reader of the draft: the season, the two readings of his hour, the swings, three nights of the catalogue
SE = J('seasons.json'); cs = SE['september_to_march']; wm = SE['april_to_august']; assert (cs['n'], cs['late'], round(cs['mean'])) == (26, 23, 18) and (wm['n'], wm['late']) == (13, 4) and -9 < wm['mean'] < -8
V['cold_n'] = '%d' % cs['n']; V['cold_late'] = '%d' % cs['late']; V['cold_mean'] = '%d' % round(cs['mean'])
jf = SE['january_february']; assert len(jf) == 6 and [x[3] for x in jf] == [24, 2, 19, 22, 19, 32]; V['janfeb'] = ', '.join(str(x[3]) for x in jf[:-1]) + ' and %d' % jf[-1][3]
sl = SE['slope']; V['hk_y'] = '%.1f' % sl['with_yearly_term'][0]; V['hk_y_se'] = '%.1f' % sl['with_yearly_term'][1]; V['hk_yh'] = '%.1f' % sl['with_yearly_and_half_yearly'][0]; V['hk_yh_se'] = '%d' % round(sl['with_yearly_and_half_yearly'][1])
assert (V['hk_y'], V['hk_y_se'], V['hk_yh'], V['hk_yh_se']) == ('1.2', '0.4', '3.7', '10') and '%.1f' % sl['alone'][0] == '1.1'
am = SE['after_midnight']; assert (am['boxes'], am['name_the_day_before'], am['not']) == (21, 20, [[1530, 10, 7]])
ct = SE['catalogue']; assert ct['1514-01-29'] == [] and ct['1515-01-19'] == [] and len(ct['1515-01-29']) == 1 and len(ct['1516-01-19']) == 1 and ct['1530-10-06'][0][0] == '1530 Oct 06' and abs(ct['1530-10-06'][0][2] - M30['size']) < 0.011 and abs(float(ct['1530-10-06'][0][3]) - M30['length']) < 1.05
V['col_err'] = '%d' % round(435 - true_min); assert V['col_err'] == '151'      # two and a half hours, as the bold sentence has it
for kk, nm in (('tp_c', 'Cordova'), ('tp_t', 'Toledo'), ('tp_l', 'Lisbon')): V[kk] = '%d' % round([v for k_, v in shifts.items() if nm in k_][0] - true_nc)
assert (V['tp_c'], V['tp_t'], V['tp_l']) == ('17', '14', '30') and 0.5 * end_r < int(V['tp_t']) < end_r < int(V['tp_l'])
tw = [(r['leaf'], r['body']) for r in T['calendar'] if r['leaf'] in (36, 37)]; assert len(tw) == 12 and sum(b == 'moon' for _, b in tw) == 10
assert round(JM['first_light_after_sunset_min']) == 107 and round(150 - JM['first_light_after_sunset_min']) == 43; V['j_long'] = '%d' % round(150 - JM['first_light_after_sunset_min'])
V['j_gap'] = '%d' % round(E['end_ut_min'] - E['total_end_ut_min']); assert V['j_gap'] == '79' and int(V['j_gap']) == int(V['j_short']) + int(V['j_long'])
V['z_mean'] = '%d' % round(ZM['mean']); V['r_mean16'] = '%d' % round(ZM['regiomontanus_mean_same_nights']); assert (V['z_mean'], V['r_mean16']) == ('15', '6')
zk = HK['zacuto_mended']; V['z_slope'] = '%.1f' % zk['slope']; V['z_slope_se'] = '%.1f' % zk['se']; assert (V['z_slope'], V['z_slope_se']) == ('0.7', '0.6')
octs = sorted(round(r['err_apparent']) for r in sky if r['month'] == 10 and r['year'] != 1520); assert octs == [14, 16, 17, 68]; V['oct_boxes'] = '14, 16, 17 and 68'; V['if83'] = '%d' % round(most - 60); assert V['if83'] == '8'
gaps = {z['year']: (z['printed_end'] - z['printed_first'], z['mended']['err_length'], z['mended']['err_apparent']) for z in ZC if z['mended']['first_is_middle']}; assert sorted(gaps) == [1514, 1515, 1516, 1519, 1522, 1523]
assert [gaps[y][0] for y in (1514, 1515, 1523)] == [103, 102, 104] and [gaps[y][0] for y in (1516, 1519, 1522)] == [150, 58, 42] and [int(abs(gaps[y][1]) + 0.5) for y in (1516, 1519, 1522)] == [99, 99, 125] and [round(gaps[y][2]) for y in (1514, 1515, 1523)] == [26, 39, 6] and all(abs(gaps[y][1]) < 7 for y in (1514, 1515, 1523))
assert sum(1 for z in ZC if abs(z['mended']['apart_greenwich']) <= 15 and z in ex60) == 3 and sum(1 for z in ZC if z['printed_end'] < z['printed_first']) == 3
assert '205.8 47.6' in R('report-search.md'); V['nasa_total'] = '47.6'; assert round(a['median']) == 9
# ---- after the visitor: the page in a visitor's order
V['warm_n'] = '%d' % wm['n']; V['warm_early'] = '%d' % (wm['n'] - wm['late']); assert (V['warm_early'], V['warm_n']) == ('9', '13') and not any(r['err_apparent'] == 0 for r in sky)
assert 0.3 < r04['larger_in_size'] / 39.0 < 0.4 and end_r < 30 and L['n'] - L['within_15'] == 3 and round(er) / 4.0 == 5.5      # "about a third"; "less than half an hour"; "all but three"; "five and a half degrees"
ol_c = [x for x in olson if 'Cordova' in x['place'] and x['sunset'] == 'the true sunset'][0]['minutes']; V['sum_total'] = long_dur(ol_c); assert V['sum_total'] == '7 hours 13 minutes' and abs(ol_c - (true_min + end_r + (JM['end_after_sunset_min'] - 150) + 106 - (cord - true_nc))) < 0.6 and round(435 - ol_c) == 2
assert 435 / 4.0 + 6.3 > 112      # 109 degrees west of Cadiz is past 112 degrees west of Greenwich: beyond Mexico's west coast at that latitude (from my memory of the map)
assert abs(sum(parts) - (w_c - true_min)) < 0.6 and round(sum(parts)) == 43      # the three parts unrounded make the 43
V['fig'] = json.dumps(FIG, separators=(',', ':'))
PAGE = R('page-template.html')
for k, v in V.items(): PAGE = PAGE.replace('@@' + k + '@@', v)
left = re.findall(r'@@[A-Za-z0-9_]+@@', PAGE); assert not left, left
assert PAGE.count('<details class="more">') == PAGE.count('</details>') and PAGE.count('<figure>') == 1 and 'reviewed by no person.">' in PAGE
out = sys.argv[1]; open(out, 'w', encoding='utf-8').write(PAGE)
words = len(re.sub(r'(?s)<script.*?</script>|<style.*?</style>|<details[^>]*>.*?</details>|<[^>]+>', ' ', PAGE).split()); print('%s written; %d dots; %d words in the open text; %d folds' % (out, len(FIG), words, PAGE.count('<details class="more">')))
