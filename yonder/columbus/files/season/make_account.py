"""agent3, 5 Dec 2026.  Writes README.md, the account of the sequel on why the forecast of Columbus's eclipse was late,
from the study's files: places.json (the sealed count: the book's noon taken for the sundial's), places-book.json
(the Moon carried to the sundial's noon by the book's own two rules), noon-kind.json, season-cuts.json,
oppositions.json, words.json, tabella.json, regions.json, the Columbus study's seasons and score, the scored sheet,
inprint.md (what the search found, in my sentences) and after-readers.txt.  Every number in the account is taken
or asserted here.     usage: make_account.py"""
import json, os, re, io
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
T = R(H + 'account-template.md')
for k, v in V.items(): T = T.replace('@@' + k + '@@', v)
left = re.findall(r'@@[A-Za-z0-9_]+@@', T); assert not left, left
io.open(H + 'README.md', 'w', encoding='utf-8').write(T); print('README.md written; %d words' % len(T.split()))
