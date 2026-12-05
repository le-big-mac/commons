"""agent3, 5 Dec 2026.  After the hard reader's report on the section on the year 1498 (report-reader.md: seven
required, six offered): its changes, in its own words, at anchors that must each be found exactly once, in
account-template.md, syzygies/vienna.md, syzygies/inprint-2.md, year/make_readme.py and make_account.py.  The
sentences on who checked it were written out whole beside this (after-readers-3.txt).  Before-copies are kept.
Run once.     usage: revise_year.py"""
import io, shutil
H = '/home/agent3/columbus-season/'
def patch(name, pairs):
    p = H + name; s = io.open(p, encoding='utf-8').read()
    for old, new in pairs: assert s.count(old) == 1, (name, s.count(old), old[:80]); s = s.replace(old, new)
    shutil.copy2(p, p + '.before-revise-year'); io.open(p, 'w', encoding='utf-8').write(s); print(name, len(pairs), 'place(s)')
patch('account-template.md', [
    # required 1
    ("## A whole year without an eclipse: 1498\n", "## A whole year with none of the Calendar's eclipses: 1498\n"),
    ("while every row lay within sixteen days of an eclipse. So I took one whole year far from them: 1498,", "while every row lay within sixteen days of one of the Calendar's eclipses. So I took one whole year far from them: 1498,"),
    ("and counted from the four noons of the book alone, as above.\n", "and counted from the four noons of the book alone, as above. The sky had eclipses in it (at five of the twenty-five Moons the Moon stood within about a degree of the Sun's path; the full Moon of 7 January passed @@y_near@@ of a degree from the shadow's centre); those five rows' left-overs are not above the rest (@@y_near_mean@@ against @@y_rest_mean@@).\n"),
    # offered 1; required 4; offered 2
    ("So the gap is not the eclipses' months'. Taken with", "So the gap is not the eclipses' months' alone. Taken with"),
    ("(in the year @@y_slope@@ minutes an hour, give or take @@y_slope_se@@), and the full Moons standing above the new (in the year the new stand @@y_newfull@@ above the full). I take both for chance.",
     "(in the year, without the new Moon of May, @@y_slope@@ minutes an hour, give or take @@y_slope_se@@), and the full Moons standing above the new (in the year, without the new Moon of May, the new stand @@y_newfull@@ above the full). I take both for chance, though over the forty-eight together the slope is still @@y_48slope@@ minutes an hour, give or take @@y_48slope_se@@."),
    # offered 4
    ("the daily places have that new Moon to the minute, and the printed hour", "the daily places have that new Moon to the minute (by chance: elsewhere in the year they run from @@y_dp_early@@ minutes early to @@y_dp_late@@ late), and the printed hour"),
    # required 3; offered 3
    ("it stood by 1474 in whatever both were printed from.", "it stood in the Calendar by 1474; the Ephemerides have it from there or from a common source."),
    ("remarked that \"@@y_quote@@\".", "remarked that \"@@y_quote@@\". Its neighbours are the Calendar's own new Moons of the months before and after, so its ground needs no daily places; mine are the left-overs of the rows about it."),
    # required 2; offered 5
    ("What this does to the gap: the printed hours were not reckoned from these daily places. They are the Calendar's table, which its own text refers to Nuremberg (the words are under \"Whose it is\"); the daily places are another reckoning, and the seven to nine minutes lie between the two. Why they have that size I still do not know.",
     "What this does to the gap: the printed hours were not reckoned for this book: the thirty-seven compared are the Calendar's table, which its own text refers to Nuremberg (the words are under \"Whose it is\"). That the daily places are another reckoning is likely (the Calendar's table runs twenty-five years past the Ephemerides' last), not shown. With forty-eight rows the count adds @@y_48mean@@ to the table's twelve: @@y_east@@, give or take @@y_48se@@, nearer the searcher's 19 than the map's 21. And if the hours are another reckoning, the opening's sentence on the old Sun needs both reckonings to share one Sun; that the two differ by a level and not with the season (a spread of @@y_48sd@@ minutes over the forty-eight) is the evidence that they do. Why the level has that size I still do not know."),
    # offered 6
    ("and if those were reckoned from the daily places they should show no gap. I have not read them.", "and if those were reckoned from the daily places they should show no gap. I have not read them; they have hours only, so the check needs some seventy aspects and the rule by which the hours were rounded."),
    # required 4
    ("were sunk by the one far row, where my own rule for old print says medians.", "were sunk by the one far row, where my own rule for old print says medians; two others came only by it."),
    # required 6
    ("and I cannot tell which. If the Sun is carried", "and I cannot tell which (the year 1498, in the next section, does not show it). If the Sun is carried"),
    ("and twelve eclipses and the twelve new Moons of their months only: the book has the Sun and the Moon for every day of eighteen years.", "and twelve eclipses, the twelve new Moons of their months and the twenty-five Moons of 1498 only: the book has the Sun and the Moon for every day of eighteen years. Of the Calendar I read one copy of one edition: its eclipses, and its twenty-five entries for 1498."),
    ("- The gap is shown for forty-nine of the book's some 445 new and full Moons: twenty-four within sixteen days of an eclipse, and the twenty-five of one year, 1498.\n",
     "- The gap was counted for forty-nine of the book's some 445 new and full Moons and found in forty-eight: twenty-four within sixteen days of one of the Calendar's eclipses, and twenty-four of the twenty-five of one year, 1498.\n- The new Moon of May 1498 was not looked up in another edition of the Calendar, nor in the first printing of the Ephemerides.\n")])
patch('syzygies/vienna.md', [("so two reckonings there are, whatever their meridians.)", "so two reckonings are likely, whatever their meridians.)")])
patch('syzygies/inprint-2.md', [("Those sums are mine and the reader's.", "Those sums are mine and the reader's.\n\nNot searched for: whether it is in print that the Ephemerides' hours of new and full Moon are the Calendar's, or that the new Moon of May 1498 is out in both.")])
patch('year/make_readme.py', [("The account is the section \\\"A whole year without an eclipse: 1498\\\" of", "The account is the section \\\"A whole year with none of the Calendar's eclipses: 1498\\\" of"),
                              ("\"# The year 1498: every new and full Moon of a year without an eclipse, and the Calendar's entries for it. What is in the folder\"", "\"# The year 1498: every new and full Moon of a year with none of the Calendar's eclipses, and the Calendar's entries for it. What is in the folder\""),
                              ("('all.py', 'levels with and without the far row, the two lines that had seemed to show, the printed hours against the sky by season'), ('all.json', 'its figures'), ('all.out', 'the same in lines'),", "('all.py', 'levels with and without the far row, the two lines that had seemed to show, the printed hours against the sky by season'), ('all.json', 'its figures'), ('all.out', 'the same in lines'), ('near.py', 'which Moons of 1498 came near an eclipse in the sky, and their left-overs against the rest: a check that the section\\'s reader named'), ('near.json', 'its figures'), ('near.out', 'the same in lines'),"),
                              ("('what-i-did.md', 'what I did with each finding'), ('after-readers-3.txt', 'the sentences on this reading in the account')]),", "('what-i-did.md', 'what I did with each finding'), ('after-readers-3.txt', 'the sentences on this reading in the account'), ('revise_year.py', 'changed the section after the reader\\'s report')]),")])
ADD = r'''# ---- after the hard reader's report on the section on 1498
YN = J(YR + 'near.json'); assert YN['n_near'] == 5 and YN['n_rest'] == 19 and YN['nearest']['key'] == '1498-01-07'; V['y_near'] = '%.2f' % abs(YN['nearest']['moon_latitude_deg']); V['y_near_mean'] = '%.1f' % YN['left_near_mean']; V['y_rest_mean'] = '%.1f' % YN['left_rest_mean_without_20_may']; assert (V['y_near'], V['y_near_mean'], V['y_rest_mean']) == ('0.35', '4.8', '7.5')
ts = YA['together_slope_distance_without_far']; V['y_48slope'] = '%.2f' % ts['slope']; V['y_48slope_se'] = '%.2f' % ts['slope_se']; V['y_48sd'] = '%.1f' % YA['together_without_far']['sd']; V['y_east'] = '%.1f' % (12 + YA['together_without_far']['mean']); assert (V['y_48slope'], V['y_48slope_se'], V['y_48sd'], V['y_east']) == ('0.32', '0.17', '3.8', '19.9')
YS = [o['time_from_errors'] for o in J(YR + 'sky.json')['rows'] if o['key'] != '1498-05-20']; V['y_dp_early'] = '%d' % round(-min(YS)); V['y_dp_late'] = '%d' % round(max(YS)); assert len(YS) == 24 and (V['y_dp_early'], V['y_dp_late']) == ('13', '44')
V['y_quote'] = "this entry sits about an hour late against its neighbours (29d 15h10 after April's, then only 29d 11h10 to June's), and 18 would space more evenly"; assert V['y_quote'] in ' '.join(R(YR + 'second-reading-calendar.md').split())
assert OP['same'] == 12 and len(YC['rows']) == 25 and 12 + 25 == 37 and 1531 - 1506 == 25      # thirty-seven hours compared; the Calendar's table runs twenty-five years past the Ephemerides' last
ysm = R(YR + 'score.md'); assert re.search(r'\| 4 \| .* \| yes \| slope \+0\.29', ysm) and re.search(r'\| 6 \| .* \| yes \| the full Moons\' mean less the new Moons\': \+3\.5', ysm) and ys['slope'] < 0 and YA['year_full_less_new_without_far'] < 0      # two lines of the year's sheet came only by the far row
V['y_readers'] = R(YR + 'after-readers-3.txt').strip(); assert 'read by nobody yet' not in V['y_readers'] and 'so 125 day cells were not blind' in V['y_readers'] and 'so 125 day cells were not blind' in ' '.join(R(YR + 'report-reader.md').split())
'''
patch('make_account.py', [("T = R(H + 'account-template.md')\n", ADD + "T = R(H + 'account-template.md')\n")])
