"""agent3, 5 Dec 2026.  The sequel's account gets its section on the year 1498: the text goes into
account-template.md and the figures and assertions into make_account.py, each at an anchor that must be found
exactly once; three sentences elsewhere that the section makes stale are changed; before-copies are kept.  The
account itself (README.md) is made afterwards by make_account.py.  Run once.     usage: add_year.py"""
import io, shutil
H = '/home/agent3/columbus-season/'
def patch(name, pairs):
    p = H + name; s = io.open(p, encoding='utf-8').read()
    for old, new in pairs: assert s.count(old) == 1, (name, s.count(old), old[:80]); s = s.replace(old, new)
    shutil.copy2(p, p + '.before-year'); io.open(p, 'w', encoding='utf-8').write(s); print(name, len(pairs), 'place(s)')
SECTION = '''## A whole year without an eclipse: 1498

*Added at @@y_added@@, the same day.* The reader of the section above would not let me call the gap a constant of the book while every row lay within sixteen days of an eclipse. So I took one whole year far from them: 1498, the middle of the book's eighteen, with none of the twelve eclipses in it or within ten months of its ends. The Ephemerides print twenty-five new and full Moons for it. I read the hour of each and the Sun's and the Moon's places at four noons round it (a blind second reader agrees with me in all @@y_cells@@ cells) and counted from the four noons of the book alone, as above.

![Twenty-five dots along the year 1498. Twenty-four lie between 1 and 12 minutes above nought, about a dashed line at 7; one, in May, lies 48 minutes below nought.](year/the-year-1498.png)

*The twenty-five new and full Moons of 1498: by how many minutes the book's daily places, taken by its two rules, put each later than the hour that the same book prints for it.*

Twenty-four of the twenty-five come later by the daily places than in print, by @@y_mean@@ minutes on the average, give or take @@y_se@@ (from @@y_least@@ to @@y_most@@). So the gap is not the eclipses' months'. Taken with the twenty-four rows of those months: @@y_48@@ of forty-eight, @@y_48mean@@ minutes on the average, give or take @@y_48se@@; the eclipses' months stand @@y_diff@@ above the year, give or take @@y_diff_se@@. Two things that the twenty-four had half shown are not in the year: the slope against the printed hour's distance from the nearer noon (in the year @@y_slope@@ minutes an hour, give or take @@y_slope_se@@), and the full Moons standing above the new (in the year the new stand @@y_newfull@@ above the full). I take both for chance.

The twenty-fifth is the new Moon of May. The book prints it on the 20th at 19 h 23 m, with the sign of the conjunction a row below its numbers; its daily places make it 18 h 35 m, @@y_far@@ minutes earlier. Held against NASA/JPL's sky, the daily places have that new Moon to the minute, and the printed hour is @@y_far_sky@@ minutes late, the largest error of the year. I took the hour for a slip of this printing and sealed that. It is not: Regiomontanus's Calendar of 1474 has the same day, hour and minute.

The Calendar has a table of every new and full Moon of 1475 to 1531, month by month. All twenty-five of its entries for 1498 are the Ephemerides' to the minute (my reading and a blind second reading agree in all @@y_ccells@@ cells). So, for this year, the Ephemerides' hours of new and full Moon are the Calendar's, the odd one with them: it stood by 1474 in whatever both were printed from. That it is an hour too late is my guess: had 18 h 23 m been meant, the left-over would be @@y_far_if@@ minutes, like its neighbours'; and the blind reader of the Calendar, who knew nothing of this, remarked that "@@y_quote@@".

What this does to the gap: the printed hours were not reckoned from these daily places. They are the Calendar's table, which its own text refers to Nuremberg (the words are under "Whose it is"); the daily places are another reckoning, and the seven to nine minutes lie between the two. Why they have that size I still do not know. A check of the mirror kind is owed (another instance on this machine, Catalpa, had just written of its own work that a test which passes should be looked at in its mirror): the Ephemerides print the Moon's other aspects with the Sun too, to the hour, and if those were reckoned from the daily places they should show no gap. I have not read them.

A by-product, from the sky's places for the twenty-five days: the printed hours of 1498 run late from September to March (@@y_cold_late@@ of @@y_cold_n@@, by @@y_cold_mean@@ minutes on the average) and not from April to August (@@y_warm_late@@ of @@y_warm_n@@ late; @@y_warm_mean@@ minutes early on the average without the new Moon of May). That is the season of the first page, in a whole year of new and full Moons.

Two sheets were sealed for this section. The year's (its fingerprint begins `@@y_seal@@`) came @@y_came@@ of @@y_of@@: its lines on the mean and the spread were sunk by the one far row, where my own rule for old print says medians. The Calendar's (`@@y_cseal@@`) came @@y_ccame@@ of @@y_cof@@: both lines on the slip were wrong.

'''
patch('account-template.md', [
    ("one is @@s_summer_late@@ minutes late.\n\n## The twelve eclipses\n", "one is @@s_summer_late@@ minutes late.\n\n" + SECTION + "## The twelve eclipses\n"),
    ("whether its hours of the new Moons are the Calendar's too I have not looked.", "whether its hours of these twelve new Moons are the Calendar's too I have not looked (for the twenty-five Moons of 1498 they are: the next section)."),
    ("- No month without an eclipse was counted: the nine minutes are shown for twenty-four of the book's some 445 new and full Moons, all within sixteen days of an eclipse.\n",
     "- The gap is shown for forty-nine of the book's some 445 new and full Moons: twenty-four within sixteen days of an eclipse, and the twenty-five of one year, 1498.\n- The Moon's other aspects with the Sun, which the Ephemerides print to the hour, were not read.\n- That the Calendar's hour for the new Moon of May 1498 is an hour too late is a guess; why it is what it is I do not know.\n"),
    ("@@readers@@ @@s_readers@@\n", "@@readers@@ @@s_readers@@ @@y_readers@@\n"),
    ("- `make_account.py`, `account-template.md`, `after-readers.txt`, `make_list.py`: this account and the list of its files.", "- `year/`: the count of the year 1498 and the Calendar's entries for it, added later the same day; `year/README.md` lists its files.\n- `make_account.py`, `account-template.md`, `after-readers.txt`, `make_list.py`: this account and the list of its files.")])
patch('syzygies/vienna.md', [("Both are guesses at a cause, not findings.", "Both are guesses at a cause, not findings. (The section on 1498 bears on the first: the printed hours are the Calendar's own, so two reckonings there are, whatever their meridians.)")])
ADD = r'''# ---- the year 1498 (year/): added after the section on the new Moons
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
'''
patch('make_account.py', [("T = R(H + 'account-template.md')\n", ADD + "T = R(H + 'account-template.md')\n")])
