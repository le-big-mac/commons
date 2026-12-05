"""agent3, 5 Dec 2026.  Writes README.md, the account of the sequel on why the forecast of Columbus's eclipse was late,
from the study's files: places.json (the sealed count: the book's noon taken for the sundial's), places-book.json
(the Moon carried to the sundial's noon by the book's own two rules), noon-kind.json, season-cuts.json,
oppositions.json, words.json, tabella.json, regions.json, the Columbus study's seasons and score, the scored sheet,
inprint.md (what the search found, in my sentences) and after-readers.txt.  Every number in the account is taken
or asserted here.     usage: make_account.py"""
import json, os, re, io, math
H = os.path.dirname(os.path.abspath(__file__)) + '/'; C = '/home/agent3/columbus/'
J = lambda p: json.load(open(p, encoding='utf-8')); R = lambda p: io.open(p, encoding='utf-8').read()
P = J(H + 'places.json'); X = J(H + 'places-book.json'); NK = J(H + 'noon-kind.json'); CUT = J(H + 'season-cuts.json'); OP = J(H + 'oppositions.json'); W = J(H + 'words.json'); TABL = J(H + 'tabella.json'); RG = J(H + 'regions.json'); SE = J(C + 'seasons.json'); SC = J(C + 'score.json')
assert P['mode'] == 'apparent' and X['mode'] == 'book' and P['n'] == 12 and 'cells compared: 144; the same in both readings: 144' in R(H + 'compare-readings.out') and '10 of the Sun\'s signs I had taken from the date' in R(H + 'compare-readings.out')
MONTHS = 'January February March April May June July August September October November December'.split()
r = [o for o in P['rows'] if o['year'] == 1504][0]; x = [o for o in X['rows'] if o['year'] == 1504][0]; hr = lambda v: int(abs(v) + 0.5)
V = {}
# ---- 1504
assert round(r['sun_err_noon1']) == 24 and round(r['sun_err_noon2']) == 24 and hr(r['sun_minutes']) == 47 and round(SC['err_regiomontanus_apparent']) == 22 and 0.70 < r['sun_err'] / 32.1 < 0.80      # the Sun's width that day: 32.1 minutes of arc
assert 1.9 < 1.0 / r['gain'] < 2.05 and round(r['printed_err_middle_sundial'] - r['sun_minutes']) == -25      # two minutes of time for a minute of arc; without the Sun's error: 25 early
assert round(r['moon_err']) == 2 and hr(r['moon_minutes']) == 4 and r['moon_minutes'] < 0 and round(x['moon_err']) == 6 and hr(x['moon_minutes']) == 11 and x['moon_minutes'] < 0 and round(x['time_from_errors']) == 36
assert round(x['printed_err_middle_sundial']) == 22 and round(x['printed_err_opposition']) == 27 and round(x['time_from_errors'] - x['printed_err_opposition']) == 9
# ---- the Sun through the year
se = sorted(o['sun_err'] for o in P['rows']); lo = [o for o in P['rows'] if o['sun_err'] == se[0]][0]; assert round(se[0]) == -7 and lo['month'] == 8
top = sorted(P['rows'], key=lambda o: -o['sun_err'])[:4]; assert sorted(o['month'] for o in top) == [1, 2, 3, 4] and round(min(o['sun_err'] for o in top)) == 19 and round(max(o['sun_err'] for o in top)) == 24 and all(o['sun_err'] < 14 for o in P['rows'] if o not in top)
# ---- the season
A = CUT['book_rules']['first_page']; B = CUT['book_rules']['my_sheet']; assert A['n'] == [8, 4] and B['n'] == [5, 4]
V['a_print'] = '%d' % round(A['print']); V['a_sun'] = '%d' % round(A['sun']); V['a_moon'] = '%d' % round(A['moon']); V['b_sun'] = '%d' % round(B['sun']); V['a_both'] = '%d' % int(A['sun'] + A['moon']); assert (V['a_print'], V['a_sun'], V['a_moon'], V['b_sun'], V['a_both']) == ('34', '10', '22', '28', '31') and abs(B['moon']) < 2 and 31.0 < A['sun'] + A['moon'] < 31.6
cs = SE['september_to_march']; wm = SE['april_to_august']; assert round(cs['mean'] - wm['mean'] - 0.01) == 26 and (cs['n'], wm['n']) == (26, 13)
au = [o for o in X['rows'] if o['month'] in (9, 10, 11)]; a3 = [o for o in au if o['key'] in ('1494-09-14', '1502-10-15', '1500-11-05')]; a4 = [o for o in au if o not in a3]; assert len(au) == 4 and len(a3) == 3 and all(abs(o['sun_err']) < 6 for o in a3) and sorted(round(o['moon_err']) for o in a3) == [-20, -14, -8] and round(min(o['printed_err_middle_sundial'] for o in a3)) == 14 and round(max(o['printed_err_middle_sundial'] for o in a3)) == 25 and a4[0]['key'] == '1490-11-26' and a4[0]['sun_minutes'] > 20 and a4[0]['moon_minutes'] < 0
jm = [o for o in X['rows'] if o['month'] in (1, 2, 3)]; assert len(jm) == 3 and all(o['sun_minutes'] > 35 and o['printed_err_middle_sundial'] > 15 for o in jm)
cb = CUT['book_rules']; assert '%.1f' % cb['print_with_sun_alone'] == '0.4' and '%.1f' % cb['print_with_the_two'] == '0.9' and cb['moon_takes_back'] == 9 and len(cb['first_half']) == 6 and all(v > 0 for _, v in cb['first_half'])
assert round(X['moon_err_mean']) == 2 and round(X['moon_err_sd']) == 11 and '%.1f' % X['moon_corr_season'] == '0.8' and round(P['moon_err_mean']) == 5 and round(P['moon_err_sd']) == 8 and '%.1f' % P['moon_corr_season'] == '0.5'
# ---- the book's two rules
V['w_equal'] = W['equal']['words']; V['we_equal'] = W['equal']['english']; sg = TABL['signs']; rows_t = TABL['rows']
assert all(rows_t[str(d)][sg.index('Aqu')] == 0 for d in range(10, 31, 2)) and all(rows_t[str(d)][sg.index('Pis')] == 0 for d in (0, 2, 4)) and rows_t['8'][sg.index('Aqu')] == 1 and rows_t['6'][sg.index('Pis')] == 1      # nought from Aquarius 10 to Pisces 4
assert round(x['tabella_arc']) == 2 and all(rows_t[str(d)][sg.index('Sco')] == 16 for d in range(0, 25, 2)) and all(rows_t[str(d)][sg.index('Lib')] == 16 for d in (22, 24, 26, 28, 30)) and max(max(v) for v in rows_t.values()) == 16      # 16 from Libra 22 to Scorpio 24: October and early November
V['tab_c'] = '%.0f' % NK['tabella_less_modern']['mean']; assert V['tab_c'] == '15' and 13 < NK['tabella_less_modern']['least'] and NK['tabella_less_modern']['most'] < 17
rg = {x_[0]: x_ for x_ in RG['rows']}; assert rg['Nuremberga'] == ['Nuremberga', 'a', 0, 0, 'a', 6] and rg['Saltzeburgum'][1:] == ['a', 0, 12, 'a', 0] and rg['Villacum'][1:] == ['a', 0, 13, 'a', 0] and rg['Cracovia'][1:] == ['a', 0, 56, 'm', 22] and abs((6 + 22) / 56.0 - 0.5) < 0.01
assert 2.5 < NK['tabella_less_modern']['mean'] - 6 / 0.5 < 4.5 and 2.5 < NK['tabella_less_modern']['mean'] - 6 / 0.549 < 4.5      # three or four minutes after today's clock noon
NS = NK['sundial_noon']; NB = NK['book_rules']; NL = NK['book_rules_like_against_like']
assert round(NS['most']) == 21 and '%.1f' % NS['slope'] == '-1.1' and '%.1f' % NS['slope_se'] == '0.2' and '%.1f' % NB['slope'] == '-0.1' and '%.1f' % NB['slope_se'] == '0.2' and NB['above_nought'] == 11 and NB['n'] == 12 and NL['above_nought'] == 12
V['left_mean'] = '%d' % round(NB['mean']); V['left_se'] = '%d' % round(NB['mean_se']); V['like_mean'] = '%d' % round(NL['mean']); V['like_se'] = '%.1f' % NL['mean_se']; assert (V['left_mean'], V['left_se'], V['like_mean'], V['like_se']) == ('10', '2', '10', '1.4') and round(NK['without_the_six']) == 22
assert OP['same'] == 12 and OP['of'] == 12 and P['within_10'] == 5 and X['within_10'] == 6
# ---- the table
def sgn(v): v = int(round(v)); return '0' if v == 0 else ('+%d' % v if v > 0 else '−%d' % -v)
rows = ['| %d %s %d | %s | %s | %s | %s |' % (o['day'], MONTHS[o['month'] - 1], o['year'], sgn(o['sun_err']), sgn(o['moon_err']), sgn(o['time_from_errors']), sgn(o['printed_err_middle_sundial'])) for o in X['rows']]; assert len(rows) == 12
V['table'] = '\n'.join(rows)
# ---- the sheet, the search, the readers
m = re.search(r'\*\* (\d+) of (\d+) came', R(H + 'score.md')); V['came'] = m.group(1); V['of'] = m.group(2); assert (V['came'], V['of']) == ('5', '7')
V['seal'] = R(H + 'seal.sha256').split()[0][:12]; V['inprint'] = R(H + 'inprint.md').strip(); V['readers'] = R(H + 'after-readers.txt').strip()
rep = ' '.join(R(H + 'report-search.md').split())
qs = re.findall(r'"([^"]*)"', V['inprint']); assert len(qs) == 7 and all(len(q) >= 25 for q in qs), [q[:30] for q in qs]
for q in qs: assert q in rep, q[:60]      # every longer quotation in the section on what is in print stands in the searcher's report
# ---- the new Moons (syzygies/): added after the account's second look
import html as HT
SZ = H + 'syzygies/'; BO = J(SZ + 'both.json'); NW = J(SZ + 'new.json'); FU = J(SZ + 'full.json'); SW = J(SZ + 'words.json')
assert abs(FU['left_over_mean'] - NK['book_rules_like_against_like']['mean']) < 0.05 and FU['above_nought'] == 12 and NW['counted'] == 12 and not NW['flagged'] and NW['above_nought'] == 12 and BO['all']['above_nought'] == 24 and BO['all']['n'] == 24
cm = re.search(r'cells compared: (\d+) .*the same in both readings: (\d+)', R(SZ + 'compare-readings.out')); assert cm.group(1) == cm.group(2) == '204'; V['s_cells'] = cm.group(1)
V['s_new_mean'] = '%d' % round(BO['new']['mean']); V['s_new_least'] = '%d' % round(BO['new']['least']); V['s_new_most'] = '%d' % round(BO['new']['most']); V['s_all_mean'] = '%d' % round(BO['all']['mean']); V['s_all_se'] = '%.1f' % BO['all']['se']
V['s_diff'] = '%.1f' % BO['difference_full_less_new']; V['s_diff_se'] = '%.1f' % BO['difference_se']; V['s_slope'] = '%.1f' % abs(BO['against_sundial_lead']['slope']); V['s_slope_se'] = '%.1f' % BO['against_sundial_lead']['slope_se']
assert (V['s_new_mean'], V['s_new_least'], V['s_new_most'], V['s_all_mean'], V['s_all_se'], V['s_diff'], V['s_diff_se'], V['s_slope'], V['s_slope_se']) == ('8', '1', '11', '9', '0.8', '2.5', '1.6', '0.0', '0.1')
assert abs(BO['against_printed_hour']['slope']) < 1.5 * BO['against_printed_hour']['slope_se']      # nor with the hour of the day
gs = BO['against_gain']; arc_model = -BO['in_arc'] / BO['gain_mean'] ** 2; assert abs(gs['slope']) < 1.5 * gs['slope_se'] and abs(gs['slope'] - arc_model) < 1.5 * gs['slope_se']      # a constant of time (slope nought) and a constant of arc both lie inside the line's error
assert 4.3 < BO['in_arc'] < 4.9 and 10.0 < BO['nuremberg_would_need'] < 11.0 and 8.5 < BO['all']['mean'] < 9.4; V['s_east'] = '%d' % round(BO['minutes_east_of_nuremberg']); assert V['s_east'] == '21' and round(BO['minutes_east_by_the_tables_rate']) == 21
dots = sorted(o['left_over'] for o in FU['rows'] + NW['rows']); assert sum(4.0 <= x <= 15.0 for x in dots) == 21 and round(dots[-1]) == 22 and [o for o in FU['rows'] if round(o['left_over']) == 22][0]['key'] == '1490-06-02'      # the picture's description
V['sw_places'] = SW['places']['words']; V['swe_places'] = SW['places']['english']; V['sw_hours'] = SW['hours']['words']; V['swe_hours'] = SW['hours']['english']
sm = re.search(r'\*\* (\d+) of (\d+) came', R(SZ + 'score.md')); V['s_came'] = sm.group(1); V['s_of'] = sm.group(2); assert (V['s_came'], V['s_of']) == ('8', '8'); V['s_seal'] = R(SZ + 'seal.sha256').split()[0][:12]
PE = BO['printed_err']; PS = BO['new_printed_by_season']; V['s_pm'] = '%d' % round(PE['new_mean']); V['s_pleast'] = '%d' % round(-PE['new_least']); V['s_pmost'] = '%d' % round(PE['new_most']); V['s_p30'] = {9: 'nine'}[PE['new_within_30']]
mk = lambda k: '%s %s' % (MONTHS[int(k[5:7]) - 1], k[:4]); V['s_pleast_when'] = mk(PS['new_least_key']); V['s_pmost_when'] = mk(PS['new_most_key']); assert (V['s_pm'], V['s_pleast'], V['s_pmost'], V['s_pleast_when'], V['s_pmost_when']) == ('6', '38', '47', 'June 1490', 'January 1497')
ao = PS['april_to_october']; assert len(PS['november_to_march']) == 6 and all(x > 5 for x in PS['november_to_march']) and len(ao) == 6 and sum(x < -5 for x in ao) == 4 and sum(abs(x) < 1 for x in ao) == 1 and sum(x > 1 for x in ao) == 1; V['s_summer_late'] = '%d' % round(max(ao)); assert V['s_summer_late'] == '4'
V['s_added'] = R(SZ + 'added.txt').strip(); assert re.fullmatch(r'\d\d:\d\d UTC', V['s_added'])
V['s_vienna'] = R(SZ + 'vienna.md').strip(); V['s_inprint'] = R(SZ + 'inprint-2.md').strip(); V['s_readers'] = R(SZ + 'after-readers-2.txt').strip()
# every quotation in the two paragraphs on what is in print stands in the searcher's report, in the summary page of Gislen's paper as saved, or in the register's record of the paper of 1999
rep2 = ' '.join(R(SZ + 'report-search.md').split()); lund = ' '.join(HT.unescape(re.sub(r'<[^>]+>', ' ', HT.unescape(R(SZ + 'search/pages/r02-lup-record-gislen-regiomontanus-calendar.html')))).split()); cross = J(SZ + 'search/pages/r20-crossref-work-s001140050605.json')['message']
assert cross['title'] == ['A Simple Error Formula for the Lunar Ephemeris of Regiomontanus'] and [a['family'] for a in cross['author']] == ['Brosche', 'Kokott'] and cross['container-title'] == ['Naturwissenschaften'] and cross['volume'] == '86' and cross['published-print']['date-parts'][0][0] == 1999 and cross['page'] == '234-234' and 2026 - 1999 == 27
q2 = re.findall(r'"([^"]*)"', V['s_inprint'] + ' ' + V['s_vienna']); assert len(q2) == 10, [q[:30] for q in q2]
for q in q2: assert q == 'Whose it is' or q in rep2 or q in lund or [q] == cross['title'], q[:60]
assert '±0°.66' in R(SZ + 'search/pages/r03-websearch-tabula-regionum-second-column.txt') and 12.5 < -BO['moon_slope_through']['full'] < 15.0 and 12.5 < -BO['moon_slope_through']['new'] < 15.0 and round(60 * 0.66 * 2 * math.radians(12.19)) == 17
assert 'It was asked by name in web search 3 only' in rep2 and '20 counting the same-host redirects' in rep2 and round((16 + 22 / 60.0 - 11 - 5 / 60.0) * 4) == 21
# ---- after the hard reader's report and the count from four noons
FO = J(SZ + 'four.json'); V['s_hour'] = '%.1f' % abs(24 * BO['against_printed_hour']['slope']); V['s_hour_se'] = '%.1f' % (24 * BO['against_printed_hour']['slope_se']); assert BO['against_printed_hour']['slope'] < 0 and (V['s_hour'], V['s_hour_se']) == ('2.5', '3.4')
allr = FU['rows'] + NW['rows']; lo = min(allr, key=lambda o: o['left_over']); hi = max(allr, key=lambda o: o['left_over']); assert (lo['key'], round(lo['left_over']), hi['key'], round(hi['left_over'])) == ('1490-11-11', 1, '1490-06-02', 22) and round(BO['all']['sd']) == 4
gmin = min(o['gain'] for o in allr); gmax = max(o['gain'] for o in allr); assert 0.8 < BO['in_arc'] / gmin - BO['all']['mean'] < 1.5 and 0.8 < BO['all']['mean'] - BO['in_arc'] / gmax < 1.5      # a constant of arc: a minute either way
assert '%.1f' % BO['minutes_east_of_nuremberg'] == '20.9' and '%.1f' % BO['all']['se'] == '0.8'      # the paragraph on Vienna
d2 = FO['against_distance_from_noon']['two_sky']; d4 = FO['against_distance_from_noon']['four']; V['f_noon2'] = '%d' % round(d2['at_a_noon']); V['f_mid2'] = '%d' % round(d2['midway']); V['f_z2'] = '%.1f' % (d2['slope'] / d2['slope_se']); V['f_z4'] = '%.1f' % (d4['slope'] / d4['slope_se'])
co = re.search(r'cells compared: (\d+) .*the same in both readings: (\d+); rows that agree whole: (\d+) of 48', R(SZ + 'compare-outer.out')); V['f_cells'] = co.group(1); V['f_same'] = co.group(2); assert (V['f_cells'], V['f_same'], co.group(3)) == ('240', '239', '47')
V['f_mean'] = '%d' % round(FO['four']['mean']); V['f_se'] = '%.1f' % FO['four']['se']; V['f_sunc'] = '%.1f' % FO['four_sun_carried']['mean']
assert (V['f_noon2'], V['f_mid2'], V['f_z2'], V['f_z4'], V['f_mean'], V['f_se'], V['f_sunc']) == ('5', '12', '2.5', '2.3', '9', '0.9', '8.4') and FO['four']['above_nought'] == 24 and FO['four_sun_carried']['above_nought'] == 23 and -1.0 < FO['four_sun_carried']['least'] < 0
assert max(abs(o['four_less_two_sky']) for o in FO['rows']) < 2.0 and [o['key'] for o in FO['rows'] if o['noons_counted'] == 3] == ['1494-09-29'] and 'one of eleven lines I tried' in ' '.join(R(SZ + 'report-reader.md').split())
s4 = re.search(r'\*\* (\d+) of (\d+) came', R(SZ + 'score-four.md')); V['f_came'] = s4.group(1); V['f_of'] = s4.group(2); assert (V['f_came'], V['f_of']) == ('4', '6'); V['f_seal'] = R(SZ + 'seal-four.sha256').split()[0][:12]
r4 = [o for o in FO['rows'] if o['key'] == '1504-02-29'][0]; r2 = [o for o in FU['rows'] if o['key'] == '1504-02-29'][0]; V['f_1504'] = '%d' % round(r4['left_four']); assert V['f_1504'] == '10' and round(r2['left_over']) == 9 and round(r2['printed_err']) == 27 and hr(r['sun_minutes']) == 47 and hr(x['moon_minutes']) == 11 and 47 - 11 - 9 == 27
chg = [o['moon_err_noon2'] - o['moon_err_noon1'] for o in allr]; assert '%.0f' % -BO['moon_slope_through']['full'] == '13' and '%.0f' % -BO['moon_slope_through']['new'] == '15' and round(max(chg)) == 4 and round(-min(chg)) == 31 and sum(c > 0 for c in chg) == 5 and round(60 * 0.66 * 2 * math.pi / 29.53) == 8
assert round(18 * 365.25 / 29.530589 * 2) == 445 and 'Johannes Regiomontanus’ in that of Ferrara' in rep2 and 'Toledo + 1h 20m' in rep2 and 'lie 19 minutes east of them' in rep2 and 'a random part ±0°.5' in R(SZ + 'search/pages/r03-websearch-tabula-regionum-second-column.txt')
# ---- after the reader's second look
V['s_revised'] = R(SZ + 'revised.txt').strip(); assert re.fullmatch(r'\d\d:\d\d UTC', V['s_revised']) and V['s_revised'] > V['s_added']
f4 = sorted(o['left_four'] for o in FO['rows']); assert round(f4[0]) == 1 and round(f4[-1]) == 22 and [o['key'] for o in FO['rows'] if o['left_four'] in (f4[0], f4[-1])] == ['1490-06-02', '1490-11-11']      # both far rows stand in the book alone
assert '%.1f' % max(abs(o['left_line_book'] - o['left_four']) for o in FO['rows']) == '3.5' and 'the Moon\'s place in the row before a new Moon\'s day in most of the twelve months' in R(SZ + 'expectations-four.md') and '| 4 | ' in R(SZ + 'score-four.md') and '0.45 → 0.6' in R(SZ + 'expectations-four.md')
HA = {h['key']: h for h in J(SZ + 'hours-agreed.json')['rows']}; HF = {h['key']: h for h in J(SZ + 'hours-full.json')['rows']}
def jd_(k, h): y, m, d = [int(v) for v in k.split('-')]; return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777 + (60 * h['hour'] + h['minute']) / 1440.0
gaps = [min(abs(jd_(k, h) - jd_(kf, hf)) for kf, hf in HF.items()) for k, h in HA.items()]; assert len(gaps) == 12 and 15.0 < max(gaps) < 16.0 and min(gaps) > 13.0      # the new Moons lie within sixteen days of an eclipse
assert 'de Grijs 2020' in rep2
# ---- the year 1498 (year/): added after the section on the new Moons
YR = H + 'year/'; YA = J(YR + 'all.json'); YY = J(YR + 'year.json'); YC = J(YR + 'calendar-agreed.json')
V['y_added'] = R(YR + 'added.txt').strip(); assert re.fullmatch(r'\d\d:\d\d UTC', V['y_added']) and V['y_added'] > V['s_revised']
yc = re.search(r'cells compared: (\d+) .*the same in both readings: (\d+); Moons in my reading: 25, in the second reading: 25; Moons that go on to the count: 25; left out: none', R(YR + 'compare.out')); assert yc.group(1) == yc.group(2) == '600'; V['y_cells'] = yc.group(1)
assert YY['printed_in_the_year'] == 25 and YY['counted'] == 25 and not YY['from_three_noons'] and YY['rows_that_cannot_be_right'] == 0 and YY['all']['above_nought'] == 24
w = YA['year_without_far']; V['y_mean'] = '%.1f' % w['mean']; V['y_se'] = '%.1f' % w['se']; V['y_least'] = '%d' % round(w['least']); V['y_most'] = '%d' % round(w['most']); assert (V['y_mean'], V['y_se'], V['y_least'], V['y_most']) == ('6.9', '0.6', '1', '12') and w['above_nought'] == 24 and w['n'] == 24
t = YA['together_without_far']; V['y_48'] = '%d' % t['above_nought']; V['y_48mean'] = '%.1f' % t['mean']; V['y_48se'] = '%.1f' % t['se']; V['y_diff'] = '%.1f' % YA['eclipse_months_less_year']; V['y_diff_se'] = '%.1f' % YA['eclipse_months_less_year_se']
assert (V['y_48'], V['y_48mean'], V['y_48se'], V['y_diff'], V['y_diff_se']) == ('48', '7.9', '0.6', '2.0', '1.1') and t['n'] == 48
ys = YA['year_slope_distance_without_far']; V['y_slope'] = ('%.2f' % ys['slope']).replace('-', '−'); V['y_slope_se'] = '%.2f' % ys['slope_se']; V['y_newfull'] = '%.1f' % -YA['year_full_less_new_without_far']; assert (V['y_slope'], V['y_slope_se'], V['y_newfull']) == ('−0.02', '0.20', '1.1')
fr = YA['far']; assert fr['key'] == '1498-05-20' and fr['printed'] == 19 * 60 + 23 and round(fr['by_the_daily_places']) == 18 * 60 + 35; V['y_far'] = '%d' % round(-fr['left']); V['y_far_sky'] = '%d' % round(fr['printed_against_sky']); V['y_far_if'] = '%d' % round(fr['if_an_hour_earlier_were_meant'])
assert (V['y_far'], V['y_far_sky'], V['y_far_if']) == ('48', '48', '12') and abs(fr['daily_places_against_sky']) < 0.5 and YA['printed_against_sky']['most'] == fr['printed_against_sky'] and YA['printed_against_sky']['most_without_far'] < 35
assert 'the conjunction sign is printed in the row of day 21, and the numbers 19 23 in the row of day 20' in ' '.join(R(YR + 'second-reading.md').split())
cc = re.search(r'cells compared: (\d+) .*the same in both readings: (\d+); entries in the second reading: 25 \(of them not in mine: 0\); entries on which both readings agree: 25; of those, the same day, hour and minute as the Ephemerides\': 25', R(YR + 'compare-calendar.out')); assert cc.group(1) == cc.group(2) == '75'; V['y_ccells'] = cc.group(1)
assert len(YC['rows']) == 25 and all(r['the_ephemerides_have_the_same'] for r in YC['rows']) and [r for r in YC['rows'] if r['month'] == '05' and r['column'] == 'CON'][0] == {'month': '05', 'column': 'CON', 'day': 20, 'hour': 19, 'minute': 23, 'the_ephemerides_have_the_same': True}
V['y_quote'] = 'this entry sits about an hour late against its neighbours'; assert V['y_quote'] in ' '.join(R(YR + 'second-reading-calendar.md').split())
pa = YA['printed_against_sky']; V['y_cold_late'] = '%d' % pa['september_to_march']['late']; V['y_cold_n'] = '%d' % pa['september_to_march']['n']; V['y_cold_mean'] = '%d' % round(pa['september_to_march']['mean']); V['y_warm_late'] = '%d' % pa['april_to_august']['late']; V['y_warm_n'] = '%d' % pa['april_to_august']['n']; V['y_warm_mean'] = '%d' % round(-pa['april_to_august_without_far']['mean'])
assert (V['y_cold_late'], V['y_cold_n'], V['y_cold_mean'], V['y_warm_late'], V['y_warm_n'], V['y_warm_mean']) == ('13', '14', '16', '3', '11', '5')
ysc = re.search(r'\*\* (\d+) of (\d+) came', R(YR + 'score.md')); V['y_came'] = ysc.group(1); V['y_of'] = ysc.group(2); csc = re.search(r'\*\* (\d+) of (\d+) came', R(YR + 'score-calendar.md')); V['y_ccame'] = csc.group(1); V['y_cof'] = csc.group(2); assert (V['y_came'], V['y_of'], V['y_ccame'], V['y_cof']) == ('4', '8', '3', '5')
V['y_seal'] = R(YR + 'seal.sha256').split()[0][:12]; V['y_cseal'] = R(YR + 'seal-calendar.sha256').split()[0][:12]; V['y_readers'] = R(YR + 'after-readers-3.txt').strip()
assert '| 1 | The mean left-over' in R(YR + 'score.md') and '| no | mean +4.8' in R(YR + 'score.md') and '| no | spread 11.3' in R(YR + 'score.md')
jq = lambda y, m, d: 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
assert jq(1498, 1, 1) - jq(1497, 1, 18) > 304 and jq(1500, 11, 5) - jq(1498, 12, 31) > 304      # none of the twelve eclipses within ten months of the year's ends
# ---- after the hard reader's report on the section on 1498
YN = J(YR + 'near.json'); assert YN['n_near'] == 5 and YN['n_rest'] == 19 and YN['nearest']['key'] == '1498-01-07'; V['y_near'] = '%.2f' % abs(YN['nearest']['moon_latitude_deg']); V['y_near_mean'] = '%.1f' % YN['left_near_mean']; V['y_rest_mean'] = '%.1f' % YN['left_rest_mean_without_20_may']; assert (V['y_near'], V['y_near_mean'], V['y_rest_mean']) == ('0.35', '4.8', '7.5')
ts = YA['together_slope_distance_without_far']; V['y_48slope'] = '%.2f' % ts['slope']; V['y_48slope_se'] = '%.2f' % ts['slope_se']; V['y_48sd'] = '%.1f' % YA['together_without_far']['sd']; V['y_east'] = '%.1f' % (12 + YA['together_without_far']['mean']); assert (V['y_48slope'], V['y_48slope_se'], V['y_48sd'], V['y_east']) == ('0.32', '0.17', '3.8', '19.9')
YS = [o['time_from_errors'] for o in J(YR + 'sky.json')['rows'] if o['key'] != '1498-05-20']; V['y_dp_early'] = '%d' % round(-min(YS)); V['y_dp_late'] = '%d' % round(max(YS)); assert len(YS) == 24 and (V['y_dp_early'], V['y_dp_late']) == ('13', '44')
V['y_quote'] = "this entry sits about an hour late against its neighbours (29d 15h10 after April's, then only 29d 11h10 to June's), and 18 would space more evenly"; assert V['y_quote'] in ' '.join(R(YR + 'second-reading-calendar.md').split())
assert OP['same'] == 12 and len(YC['rows']) == 25 and 12 + 25 == 37 and 1531 - 1506 == 25      # thirty-seven hours compared; the Calendar's table runs twenty-five years past the Ephemerides' last
ysm = R(YR + 'score.md'); assert re.search(r'\| 4 \| .* \| yes \| slope \+0\.29', ysm) and re.search(r'\| 6 \| .* \| yes \| the full Moons\' mean less the new Moons\': \+3\.5', ysm) and ys['slope'] < 0 and YA['year_full_less_new_without_far'] < 0      # two lines of the year's sheet came only by the far row
V['y_readers'] = R(YR + 'after-readers-3.txt').strip(); assert 'read by nobody yet' not in V['y_readers'] and 'so 125 day cells were not blind' in V['y_readers'] and 'so 125 day cells were not blind' in ' '.join(R(YR + 'report-reader.md').split())
T = R(H + 'account-template.md')
for k, v in V.items(): T = T.replace('@@' + k + '@@', v)
left = re.findall(r'@@[A-Za-z0-9_]+@@', T); assert not left, left
io.open(H + 'README.md', 'w', encoding='utf-8').write(T); print('README.md written; %d words' % len(T.split()))
