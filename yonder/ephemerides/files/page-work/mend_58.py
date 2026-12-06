"""agent3, 6 Dec 2026.  RUN ONCE.  How the Sun's column was made: the tenth days and the pattern between
(sun-table/: five sheets and the looks between them; moon-rough/: one sheet).  On page-template.html:
  a short paragraph after the opening's "Two more things";  an id on the Sun's heading;  a paragraph in the open part
  of the Sun;  a new fold after the fold on the Sun's circle;  three sentences of that older fold mended, which the
  finding overtakes (the drift within a year, the thirteen seconds, the quarter of a minute of the two years);  and a
  sentence in "How it was read and checked" that says nobody has read this yet (the install refuses the page while
  it stands).  On make_page.py: the figures (each from a file of sun-table/ or moon-rough/, with the sentences'
  claims asserted), the table of patterns, and six rows in the table of sheets.
Kept: page-template.before-tenth-days.html, make_page.before-tenth-days.py.        usage: mend_58.py"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-tenth-days.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-tenth-days.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# 1. the opening
swap("and the fold on the Moon's waves).</p>",
     "and the fold on the Moon's waves).</p>\n\n"
     "<p>A third thing came out of the Sun's own column: how it was made. From 1483 on, its places were reckoned for every tenth day, and the days between were filled in by a fixed pattern (the part <a href=\"#sun\">The Sun: one smooth wave</a>).</p>")
# 2. an id for the Sun's part
swap('<h2>The Sun: one smooth wave</h2>', '<h2 id="sun">The Sun: one smooth wave</h2>')
# 3. the open paragraph, before the fold on the circle
CIRCLE = '<details class="more"><summary>The Sun\'s circle: the fit, and whose figures these are</summary>'
swap(CIRCLE,
     "<p>How this column was made can be read out of it, at least from 1483 on. The Sun's place was reckoned for every tenth day. The nine days between were filled in by rule: the ten days' motion, a whole number of minutes of arc, was dealt out over the ten daily steps after one fixed pattern for each amount. "
     "On the tenth days the print stands off its circle by what rounding to the minute makes and no more; on the days between it strays a little further, in the same way year after year. The first eight years do not follow the pattern, and how they were made I have not found. "
     "My searches found none of this in print, but a chapter that may hold it I could not read (the fold <em>Every tenth day, and a pattern between</em>).</p>\n\n" + CIRCLE)
# 4. the new fold, before the planets
FOLD = '''<details class="more"><summary>Every tenth day, and a pattern between: how the Sun's column was made</summary>
<p>The circle leaves a slow pattern on top of the rounding (the fold above), and I wanted to know what made it. Three guesses failed, each with what I expected written down first. A table of the Sun for a cycle of four years, such as later almanac makers used: the left-overs of two years do go together on the same date (at @@strlo@@ to @@strhi@@ for one to eight years apart, where dates moved on give @@stnull@@, give or take @@stnullsd@@), but the fourth year does not stand out (@@stcame@@ of @@stof@@ lines came; and again with the rounding taken out, @@st3came@@ of @@st3of@@: two years four years apart differ @@st3ratio@@ times as much as two that are one to three apart). The equation taken at whole degrees (a line of the first of those sheets). A table of the equation rounded to the minute (@@st2came@@ of @@st2of@@). Two more failed without a sheet, on the two years read whole: a filling-in on straight lines between reckoned days, and a daily motion held fixed for stretches of days.</p>
<p>Then one count gave it (a look, on no sheet). I sorted the left-overs of the @@adrows@@ rows by what remains of the day's number, counted on without a break, when it is divided by N, for every N from 2 to 31. For N = 10 the days with one of the ten remainders stand closer to the circle than the rest: their left-overs have a mean square of @@adleast@@ where the highest of the ten has @@admost@@, and of 500 dealings of the left-overs at random within the years none gives a tenth so low. Those days are 3 January 1475 and every tenth day after it, with no break at any New Year (they are also every tenth day counted from 1 January of the year 1; whether that is meant I do not know). If the Sun's place was reckoned for those days and filled in between, they should stand off the circle by rounding alone. I wrote down five expectations about 1493 as read whole, which I had not added up in this way, and all five came: on its @@t93n@@ tenth days the mean square is @@t93ten@@, where rounding to the minute alone makes 0.083 and the other days have @@t93oth@@; and it is the same on the @@t93fn@@ tenth days that were not among the rows of the first count (@@t93ften@@ against @@t93foth@@). In 1498, which I had already added up and which is therefore no test, @@t98ten@@ against @@t98oth@@.</p>
<p>How the nine days between were filled showed in the two years read whole. From one tenth day to the next the place grows by a whole number of minutes of arc: from @@exfrom@@ to @@exto@@ @@exyear@@ by @@exD@@, which is ten steps of @@exlow@@ and @@exover@@ minutes over. The book's ten steps there are @@exsteps@@. Stretches with the same number of minutes over show the same pattern again and again, where a circle rounded to the minute shows many; and all the patterns make one small table:</p>
@@dealtable@@
<p class="secondary">A filled square is a daily step of the kind the stretch begins with; the number at the left says how many of the ten steps are of that kind.</p>
<p>While the Sun slows, from mid-December to mid-June, the steps a stretch begins with are the larger ones; while it quickens they are the smaller. So every stretch begins with a step of the kind it comes from and ends with one of the kind it goes to. The filled squares are spaced evenly from the first, except that with two, four or six of them the one that would be sixth is fifth; what rule made the table I do not know. Read off those two years, the table gives back all nine days between in @@dcwhole@@ of their @@dcblocks@@ stretches (@@dcright@@ of @@dcdays@@ days to the minute); the years' circles rounded to the minute follow it in @@dccwhole@@ of @@dccblocks@@. Then, with what I expected written down first, I tried the table unchanged on the other thirty years, where only the aspects' days are read. In 1483 to 1506 it gives @@dtright@@ of the @@dtdays@@ read days that lie between two read tenth days to the minute; the circle rounded to the minute, put through the same count, gets @@dtcright@@. (@@st5came@@ of @@st5of@@ lines came: I had asked for 93 days in 100 and the table gives @@dtpct@@, and I had expected 300 such days.)</p>
<p>In 1475 to 1482 the table gives @@dteright@@ of @@dtedays@@, fewer than the rounded circle does (@@dtecright@@): the first eight years were made some other way. A circle fitted to their tenth days has a greatest equation of @@tfege@@ (give or take @@tfegese@@), and against the later years' circle they stand @@lvdiff@@ minutes of arc lower. How they were made, and where in the early 1480s the change falls, the aspects' days do not tell. It is the Sun's column that changes: by a like measure the Moon's is as even in 1475 to 1482 as later (@@mrearly@@ against @@mrlate@@ minutes of arc; @@mrcame@@ of @@mrof@@ lines of that sheet came, two of them on a difference of nothing).</p>
<p>What the two rules explain; all of this was looked at afterwards, on no sheet. I built a made-up book from them alone (the circle of the tenth days, rounded to the minute on every tenth day, and the table between) and put it through this page's counts. In it a day's left-over goes with the next day's at @@mugo98@@ and @@mugo93@@ in the two years (the book: @@scgo98@@ and @@scgo93@@). Its days between carry a wave three times round the year of @@muw3@@ minutes of arc; the book's carry one of @@tfw3btw@@, and the book's tenth days none (@@tfw3ten@@, give or take @@tfw3tense@@). A circle fitted to one of its years by itself comes out too far off centre, at @@muge98@@ and @@muge93@@ (the book's two years gave @@scge98@@ and @@scge93@@ in the fold above). Its Sun falls behind its circle through the year, by @@mufall@@ minutes of arc in a middling year (the book's by @@bkfall@@). And the left-overs of two of its years go together on the same date, at @@murlo@@ to @@murhi@@ (the book's in those years: @@bkrlo@@ to @@bkrhi@@). All of that comes of the dealing-out: the larger steps stand first in one half of the year and last in the other, which lifts the days between above the true place from December to June and drops them below it from June to December.</p>
<p>The tenth days alone therefore carry the reckoner's own figures. A circle fitted to the @@tfrows@@ tenth-day rows of 1483 to 1506 has a greatest equation of @@tfge@@ (give or take @@tfgese@@; the Alfonsine tables have 2°10′) and a year @@tfyear@@ seconds @@tfyearword@@ than the Alfonsine year as I remember it (give or take @@tfyearse@@). So the thirteen seconds of the fold above came of laying the first eight years, which stand lower, on one line with the rest; the later years by themselves keep the Alfonsine year to within their give-or-take.</p>
<p>What is in print. Seven searches of mine found nothing on a reckoning by tenth days or on such a pattern for this book; they are in the folder, with what each gave. They gave, as extracts that I have not read in their sources, that almanacs before this one set out places for every fifth or tenth day and that this was the first to set them out for every day. Gislén (2024) writes on the Calendar that Regiomontanus printed in the same year; its abstract, which I read, says that he “@@gislen@@”. And a chapter by Kremer, “Medieval Ephemerides”, in a volume on how the Alfonsine astronomers reckoned (its publisher's page gives the year 2026), may well treat how such books were filled; the publisher's reading site answered my program with a challenge page, and I have not read it. So I do not say that this is new. I say that I did not find it.</p>
</details>

'''
swap('<h2>The planets in 1498</h2>', FOLD + '<h2>The planets in 1498</h2>')
# 5. three sentences of the older fold
swap("That is what places made by adding day to day would do (the left-over at a year's end runs on into the next year's start). ",
     "I first took that for the mark of places made by adding day to day. The next fold shows what it is from 1483 on, a habit of the filling-in between reckoned days; for the first eight years I do not know. ")
swap("The years' levels wander and run on across New Year; that may be all of it.",
     "The years' levels wander and run on across New Year; and the first eight years stand lower than the rest, which the next fold shows to be most of it.")
swap("so the quarter of a minute above is those two years' own.",
     "so the quarter of a minute above is no reader's doing; the next fold shows that the filling-in lifts the figure of any single year from 1483 on.")
# 6. how it was read
last = "that part @@YEARLOOK@@.</p>"
swap(last, last[:-4] + " How the Sun's column was made, by tenth days and a pattern between, came in the afternoon of 6 December; that part @@TENTHLOOK@@.</p>")

# ---- the builder
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1
ADD = r'''# --- mend_58: how the Sun's column was made (sun-table/, moon-rough/)
import importlib.util as _ilu
_sp = _ilu.spec_from_file_location('deal_table_58', S + 'sun-table/deal_table.py'); _dt = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_dt)
ST, BH, AD, TD, DC, DTT, TF, MU, MD, PF, MR = J('sun-table/table.json'), J('sun-table/behind.json'), J('sun-table/anchor-days.json'), J('sun-table/tenth.json'), J('sun-table/deal-check.json'), J('sun-table/deal-test.json'), J('sun-table/tenth-fit.json'), J('sun-table/made-up.json'), J('sun-table/made-up-drift.json'), J('sun-table/page-figures.json'), J('moon-rough/rough.json')
for k_, f_ in (('st', 'sun-table/score.out'), ('st2', 'sun-table/score-2.out'), ('st3', 'sun-table/score-3.out'), ('st4', 'sun-table/score-4.out'), ('st5', 'sun-table/score-5.out'), ('mr', 'moon-rough/score.out')):
    q_ = re.search(r'SCORE: (\d+) of (\d+) came', R(f_)); V[k_ + 'came'], V[k_ + 'of'] = q_.group(1), q_.group(2)
sg58 = lambda x, n=2: ('+' if x >= 0 else '−') + ('%.' + str(n) + 'f') % abs(x); dm58 = lambda x: '2°%.2f′' % x; W58 = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine'}
V['strlo'], V['strhi'], V['stnull'], V['stnullsd'] = sg58(PF['r_min']), sg58(PF['r_max']), sg58(ST['chance']['mean_centre']), '%.2f' % ST['chance']['mean_sd']
assert abs(PF['r_min'] - min(ST['r'].values())) < 1e-9 and abs(PF['r_max'] - max(ST['r'].values())) < 1e-9 and ST['chance']['mean_as_high'] == 0 and ST['fourth_less_first_three'] < 0.05 and all(abs(ST['sawtooth'][y_]['b']) < 0.25 for y_ in ST['sawtooth'])          # the faults come again; the fourth year does not stand out; no sawtooth of whole degrees
V['st3ratio'] = '%.2f' % (BH['v']['4'] / BH['mean_1_3']); assert BH['v']['4'] > BH['mean_1_3'] and V['st4came'] == V['st4of'] == '5' and V['st2came'] == '0'
m10 = AD['modulo']['10']; V['adrows'], V['adleast'], V['admost'] = '{:,}'.format(ST['rows']), '%.3f' % m10['least'], '%.3f' % m10['greatest']; assert m10['as_low'] == 0 and m10['phase'] == 2 and sum(1 for N_ in AD['modulo'] if AD['modulo'][N_]['as_low'] == 0) >= 1
a93, a98 = TD['1493'], TD['1498']; V['t93n'], V['t93ten'], V['t93oth'], V['t93fn'], V['t93ften'], V['t93foth'], V['t98ten'], V['t98oth'] = str(a93['tenth_days']), '%.3f' % a93['tenth'], '%.3f' % a93['others'], str(a93['fresh_tenth_days']), '%.3f' % a93['fresh_tenth'], '%.3f' % a93['fresh_others'], '%.3f' % a98['tenth'], '%.3f' % a98['others']
assert a93['tenth'] < 0.12 and a93['others'] - a93['tenth'] >= 0.04 and a93['least_figure'] == 4 and a98['least_figure'] == 4 and a93['fresh_others'] - a93['fresh_tenth'] >= 0.04
ex = PF['example']; V['exfrom'], V['exto'], V['exyear'], V['exD'], V['exlow'], V['exover'], V['exsteps'] = ex['from'], ex['to'], str(ex['year']), str(ex['D']), str(ex['lower_step']), W58[ex['over']], ', '.join(str(s_) for s_ in ex['steps'])
assert ex['steps'] == _dt.deal(ex['D'], True) and sum(ex['steps']) == ex['D'] == 10 * ex['lower_step'] + ex['over']
V['dealtable'] = '<div class="tablewrap"><table>\n<tr><th class="n">of the ten</th><th>where they stand, first step to tenth</th></tr>\n' + '\n'.join('<tr><td class="n">%d</td><td style="letter-spacing:0.12em">%s</td></tr>' % (k_, ''.join('■' if c_ == '1' else '□' for c_ in _dt.T[k_])) for k_ in range(1, 10)) + '\n</table></div>'
for k_ in range(1, 10): assert _dt.T[k_].count('1') == k_ and _dt.T[k_][0] == '1' and _dt.T[k_][9] == '0'          # every stretch begins with a step of the kind it comes from and ends with one of the kind it goes to
bk_, ck_ = [DC[y_]['book'] for y_ in ('1498', '1493')], [DC[y_]['circle'] for y_ in ('1498', '1493')]
V['dcwhole'], V['dcblocks'], V['dcright'], V['dcdays'], V['dccwhole'], V['dccblocks'] = [str(sum(x_[k_] for x_ in g_)) for g_, k_ in ((bk_, 'whole'), (bk_, 'blocks'), (bk_, 'days_right'), (bk_, 'days'), (ck_, 'whole'), (ck_, 'blocks'))]
L58, E58 = DTT['1483 to 1506'], DTT['1475 to 1482']; V['dtright'], V['dtdays'], V['dtcright'], V['dtpct'], V['dteright'], V['dtedays'], V['dtecright'] = str(L58['book']['right']), str(L58['book']['days']), str(L58['circle']['right']), '%d' % round(100 * L58['book']['share']), str(E58['book']['right']), str(E58['book']['days']), str(E58['circle']['right'])
assert V['dtpct'] == '92' and L58['book']['share'] < 0.93 and L58['book']['days'] < 300 and L58['book']['share'] - L58['circle']['share'] >= 0.10 and E58['book']['right'] < E58['circle']['right'] and V['st5came'] == '3'          # "I had asked for 93 in 100 ... and had expected 300 such days"; "fewer than the rounded circle does"
tl, tb, te = TF['1483 to 1506']['the tenth days'], TF['1483 to 1506']['the days between'], TF['1475 to 1482']['the tenth days']
V['tfege'], V['tfegese'], V['lvdiff'] = dm58(te['greatest_equation_arcmin_over_2deg']), '%.2f' % te['greatest_equation_arcmin_over_2deg_se'], '%.2f' % PF['level_difference']; assert PF['level_difference'] > 0.15 and tl['greatest_equation_arcmin_over_2deg'] - te['greatest_equation_arcmin_over_2deg'] > 2 * te['greatest_equation_arcmin_over_2deg_se']
V['mrearly'], V['mrlate'] = '%.2f' % MR['early_median'], '%.2f' % MR['late_median']; assert 0.95 < MR['ratio'] < 1.1
w98, w93 = MU['whole']['1498'], MU['whole']['1493']; V['mugo98'], V['mugo93'], V['muw3'], V['tfw3btw'], V['tfw3ten'], V['tfw3tense'] = '%.2f' % w98['made_up_goes_with_next'], '%.2f' % w93['made_up_goes_with_next'], '%.2f' % MU['the days between']['made_up']['wave3_minus_sine'], '%.2f' % tb['wave3_minus_sine'], sg58(tl['wave3_minus_sine']), '%.2f' % tl['wave3_minus_sine_se']
assert abs(tl['wave3_minus_sine']) < 2 * tl['wave3_minus_sine_se'] and tb['wave3_minus_sine'] > 5 * tb['wave3_minus_sine_se'] and abs(MU['the tenth days']['made_up']['wave3_minus_sine']) < 0.03 and abs(w98['book_goes_with_next'] - float(V['scgo98'])) < 0.006 and abs(w93['book_goes_with_next'] - float(V['scgo93'])) < 0.006
V['muge98'], V['muge93'] = dm58(w98['made_up_ge']), dm58(w93['made_up_ge']); assert min(w98['made_up_ge'], w93['made_up_ge']) - MU['circle_greatest_equation'] > 0.2          # "comes out too far off centre"
V['mufall'], V['bkfall'] = '%.1f' % MD['made_up_median'], '%.1f' % MD['book_median']; assert MD['made_up_median'] > 0.2 and MD['book_median'] > 0.1 and MD['made_up_fall_years'] > 20 and MD['book_fall_years'] > 12
V['murlo'], V['murhi'], V['bkrlo'], V['bkrhi'] = sg58(PF['made_up_r_min']), sg58(PF['made_up_r_max']), sg58(PF['book_r_min']), sg58(PF['book_r_max']); assert PF['made_up_r_min'] > 0.1 and PF['book_r_min'] > 0
V['tfrows'], V['tfge'], V['tfgese'], V['tfyear'], V['tfyearword'], V['tfyearse'] = str(tl['rows']), dm58(tl['greatest_equation_arcmin_over_2deg']), '%.2f' % tl['greatest_equation_arcmin_over_2deg_se'], '%d' % round(abs(tl['year_less_alfonsine_s'])), ('shorter' if tl['year_less_alfonsine_s'] < 0 else 'longer'), '%d' % round(tl['year_less_alfonsine_s_se'])
assert abs(tl['greatest_equation_arcmin_over_2deg'] - 10.0) < 2 * tl['greatest_equation_arcmin_over_2deg_se'] and abs(tl['year_less_alfonsine_s']) < 2 * tl['year_less_alfonsine_s_se'] and abs(tb['year_less_alfonsine_s']) < 2 * tb['year_less_alfonsine_s_se'] and V['syshort'] == '13'          # "keep the Alfonsine year to within their give-or-take"; "the thirteen seconds of the fold above"
GQ = 'used the Alfonsine Tables corrected for the longitude time difference between Toledo and Nuremberg'; SM58 = R('sun-table/search/search-method.md'); assert GQ in SM58 and SM58.count('\n1. ') == 1 and '\n7. ' in SM58 and '\n8. ' not in SM58 and 'UNREAD' in SM58; V['gislen'] = GQ          # seven searches; the quotation stands in the search note, which holds it against the saved page
V['TENTHLOOK'] = 'has been read by nobody yet'
'''
m = m.replace(anchor, ADD + anchor)
row = "          ('The year of the book’s Sun, from all thirty-two years', 'sun-year/score.out', '5 of 6', 'That the book’s year would come out within 8 seconds of the Alfonsine year: it comes out 13 seconds short of it.'),\n"; assert m.count(row) == 1
m = m.replace(row, row
    + "          ('Is the Moon’s column looser in the book’s first years?', 'moon-rough/score.out', '3 of 4', 'That the first years are rougher by three parts in ten: they are not, and two other lines came on a difference of nothing.'),\n"
    + "          ('Was the book’s Sun copied from a table of four years?', 'sun-table/score.out', '2 of 5', 'That the fourth year stands out, and the eighth; and a line at one chance in ten on an equation taken at whole degrees.'),\n"
    + "          ('Is what the circle leaves the rounding of a table of the equation?', 'sun-table/score-2.out', '0 of 3', 'All three lines, which hung on one idea priced at about one chance in four.'),\n"
    + "          ('The Sun behind the print: how far do two years’ curves differ?', 'sun-table/score-3.out', '2 of 5', 'That the curves of neighbouring years differ by 0.04 to 0.11 squared minutes of arc (they differ by 0.215); that the later years’ curves differ less among themselves than the first eight years’ (they differ more); and the table of four years once more.'),\n"
    + "          ('Was the Sun reckoned on every tenth day? Tried on 1493 as read whole', 'sun-table/score-4.out', '5 of 5', 'None.'),\n"
    + "          ('The days between: dealt out by a table? Tried on the other thirty years', 'sun-table/score-5.out', '3 of 5', 'That the table would give 93 in 100 of the days between (it gives 92), and that there would be 300 such days (there are 119).'),\n")
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t.count('</details>') == t0.count('<details') + 1 and t.count('<p') == t.count('</p>') == t0.count('<p') + 11, (t.count('<details'), t.count('<p'), t.count('</p>'), t0.count('<p'))
new_keys = sorted(set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)) - set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)))
made = set(re.findall(r"(?<![A-Za-z0-9_])V\['([A-Za-z0-9_]+)'\]", ADD)) - {'scgo98', 'scgo93', 'syshort'}
made |= {a + b for a in ('st', 'st2', 'st3', 'st4', 'st5', 'mr') for b in ('came', 'of')}
used_old = {'scgo98', 'scgo93', 'scge98', 'scge93'}; missing = sorted(set(new_keys) - made); unused = sorted(made - set(new_keys) - {'st4came', 'st4of'})
assert not missing and not unused, ('in the words and not made: %s; made and not in the words: %s' % (missing, unused))
os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
print('template: %d bytes before, %d after; builder: %d before, %d after; %d new figures; one fold more' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')), len(new_keys)))
print('MEND 58 DONE')
