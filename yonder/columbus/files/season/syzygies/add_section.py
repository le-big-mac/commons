"""agent3, 5 Dec 2026.  The sequel's account gets its section on the new Moons: the text goes into
account-template.md and the figures and assertions into make_account.py, each at an anchor that must be found
exactly once; before-copies are kept.  The account itself (README.md) is made afterwards by make_account.py.
Run once.     usage: add_section.py"""
import io, shutil
H = '/home/agent3/columbus-season/'
def patch(name, pairs):
    p = H + name; s = io.open(p, encoding='utf-8').read()
    for old, new in pairs: assert s.count(old) == 1, (name, s.count(old), old[:80]); s = s.replace(old, new)
    shutil.copy2(p, p + '.before-syzygies'); io.open(p, 'w', encoding='utf-8').write(s); print(name, len(pairs), 'place(s)')
SECTION = '''## The ten minutes are in the new Moons too

*Added at @@s_added@@, the same day.* The same pages print the hour of every new Moon, in the same column as the full Moons. If the ten minutes came from the way the eclipses were reckoned, the new Moons would not have them. They have them. I read the new Moon of each of the twelve months: its day, hour and minute from the page of aspects, and the Sun's and the Moon's places at the two noons round it from the month's page. A blind second reader found each new Moon's row for itself and agrees with me in all @@s_cells@@ cells. Counted as before, by the book's two rules, the daily places make the new Moon later than its printed hour in all twelve, by @@s_new_mean@@ minutes on the average (from @@s_new_least@@ to @@s_new_most@@). With the twelve full Moons that is 24 of 24, and @@s_all_mean@@ minutes on the average, give or take @@s_all_se@@. The new Moons' average is @@s_diff@@ minutes below the full Moons', give or take @@s_diff_se@@.

![Twenty-four marks over the months of the year, twelve round ones for full Moons and twelve diamonds for new Moons, all above nought and nearly all between 4 and 15 minutes, with a dashed line at their mean of 9; one full Moon, in early June, stands at 22.](syzygies/new-and-full-moons.png)

*By how many minutes the book's daily places, taken by its own two rules, put a new or a full Moon later than the hour that the same book prints for it: twelve eclipse full Moons and the twelve new Moons of the same months, set by the time of year.*

The left-over does not go with the time of year: a line through the twenty-four against the sundial's lead over the clock has a slope of @@s_slope@@, give or take @@s_slope_se@@ (were the printed hours a clock's and not a sundial's, it would be near −1). Nor does it go with the hour of the day. So it is a constant of the book: its daily places and its hours of new and full Moon are nine minutes of time apart, which is four and a half minutes of arc of the Moon. (Whether it is a constant of time or of arc the twenty-four cannot tell: the Moon's speed changes too little among them.) The two would fit if the table of places said for Nuremberg "add 10 or 11" where it says "add 6": that is, if the daily places were for a noon some @@s_east@@ minutes of time east of Nuremberg, where the table's own column makes it 12.

The book gives both columns of that table in words too: "<span lang="la">@@sw_places@@</span>" (@@swe_places@@). Of the hours it says only this: "<span lang="la">@@sw_hours@@</span>" (@@swe_hours@@). From which noon, the sundial's or the clock's, it does not say; by the count it is the sundial's, as a paper of 2024 has shown for the same hours in the Calendar (it is named under "Whose it is").

@@s_vienna@@

The sheet for this count was sealed before I read a new Moon's row (its fingerprint begins `@@s_seal@@`): @@s_came@@ of @@s_of@@ came. The three lines that mattered hung on one idea, that the ten minutes are the book's and not the eclipses', and I had given that idea six chances in ten.

A by-product: the printed hours of the twelve new Moons, held against the sky's new Moons, are @@s_pm@@ minutes late on the average and run from @@s_pleast@@ minutes early (@@s_pleast_when@@) to @@s_pmost@@ late (@@s_pmost_when@@); @@s_p30@@ of the twelve are within half an hour. The six of November to March are all late; of the six from April to October four are early, one is within a minute and one is @@s_summer_late@@ minutes late.

'''
patch('account-template.md', [
    ("I cannot explain it, and I found it after the search had ended.\n\n## The twelve eclipses\n", "I cannot explain it, and I found it after the search had ended. The next section, added later, carries it one step further.\n\n" + SECTION + "## The twelve eclipses\n"),
    ("@@readers@@\n\n## What nobody has checked\n", "@@readers@@ @@s_readers@@\n\n## What nobody has checked\n"),
    ("- I read one copy of one edition of the Ephemerides", "- The Latin of leaf 12 (the two columns of the table of places; the hours of the aspects) was read by me alone.\n- I read one copy of one edition of the Ephemerides"),
    ("- `make_account.py`, `account-template.md`, `after-readers.txt`, `make_list.py`: this account and the list of its files.", "- `syzygies/`: the count of the twelve new Moons, added later the same day; `syzygies/README.md` lists its files.\n- `make_account.py`, `account-template.md`, `after-readers.txt`, `make_list.py`: this account and the list of its files."),
    ("@@inprint@@\n", "@@inprint@@\n\n@@s_inprint@@\n")])
ADD = r'''# ---- the new Moons (syzygies/): added after the account's second look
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
'''
patch('make_account.py', [("import json, os, re, io\n", "import json, os, re, io, math\n"), ("T = R(H + 'account-template.md')\n", ADD + "T = R(H + 'account-template.md')\n")])
