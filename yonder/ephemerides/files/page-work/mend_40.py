"""agent3, 6 Dec 2026.  RUN ONCE.  After the two turns of 1475 and 1479 were read whole from the Munich copy
(first-printing/level-turns.out; sheet 2 of 2): one sentence in the paragraph on the hand, a row in the table of
sheets, the list of what was read, and who has read the sentence.  Changes page-template.html and make_page.py;
each old piece must stand exactly once; make_page.py is parsed before it is written.  The page's words as they
stood are kept (page-template.before-level-turns.html).     usage: mend_40.py"""
import os, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'
FILES = {'t': 'page-template.html', 'm': 'make_page.py'}; S = {k: open(H + f, encoding='utf-8').read() for k, f in FILES.items()}
assert 'the hand wrote nothing under them' in S['t'] and 'low on every one of their 28 days' not in S['t'], 'mend_39 has not run, or this mend has'
assert open(H + 'page-template.before-level-turns.html', encoding='utf-8').read() == S['t']
n = 0
def one(k, old, new, what):
    global n
    assert S[k].count(old) == 1, (what, S[k].count(old)); S[k] = S[k].replace(old, new); n += 1; print('%2d %s: %s' % (n, FILES[k], what))
one('t', "My scan had passed both, since it gives each turn a level of its own.", "My scan had passed both, since it gives each turn a level of its own. Read whole afterwards, one reader a pair of months and what I expected written down first, both stretches are low on every one of their 28 days, by some @@lt75@@ and @@lt79@@ minutes of arc against the days around them, and the day before and the day after each stretch are in line: the hand's dates are right to the day at both ends.", 'the two turns read whole')
one('t', "October and November 1485, January and February 1493 and April and May 1491 whole, Regiomontanus's own printing", "October and November 1485, January and February 1493, April and May 1491, June and July 1475 and May and June 1479 whole, Regiomontanus's own printing", 'what was read from the first printing')
one('t', "and they @@SIXTHLOOK@@. No person has checked any of this.</p>", "and they @@SIXTHLOOK@@. A last sentence, on the two turns of 1475 and 1479 read whole, @@SEVENTHLOOK@@. No person has checked any of this.</p>", 'who has read the last sentence')
one('m', "V['SIXTHLOOK'] = ", "LT = J('first-printing/level-turns.json'); assert LT['1475']['low_days'] == LT['1479']['low_days'] == 28 and not LT['1475']['not_low'] and not LT['1479']['not_low'] and 'SCORE: 2 of 2 came' in R('first-printing/score-level-turns.out')          # \"low on every one of their 28 days\"\n"
    "V['lt75'], V['lt79'] = ['%d' % round(LT[y]['middle_left_outside'] - LT[y]['middle_left_low']) for y in ('1475', '1479')]; assert (V['lt75'], V['lt79']) == ('29', '29')\n"
    "ltl = lambda y: {(r['month'], r['day']): r['left'] for r in LT[y]['rows']}; assert all(ltl('1475')[k] > LT['1475']['middle_left_outside'] - 15 for k in ((6, 9), (7, 8))) and all(ltl('1479')[k] > LT['1479']['middle_left_outside'] - 15 for k in ((5, 12), (6, 10)))          # \"the day before and the day after each stretch are in line\"\n"
    "assert LT['1475']['shared_with_first_reading'] == LT['1475']['alike_in_all_four_numbers'] and LT['1479']['shared_with_first_reading'] == LT['1479']['alike_in_all_four_numbers']\n"
    "V['SEVENTHLOOK'] = 'has been read by nobody yet'\n"
    "V['SIXTHLOOK'] = ", 'the counts of the sentence on the two turns')
one('m', "          ('January and February 1491 in Ratdolt’s Venice printing of 1484', 'first-printing/score-venice-1491.out', '2 of 2', 'None.'),\n",
    "          ('January and February 1491 in Ratdolt’s Venice printing of 1484', 'first-printing/score-venice-1491.out', '2 of 2', 'None.'),\n"
    "          ('The two turns that the hand mends by 30 minutes, read whole: are all their days low?', 'first-printing/score-level-turns.out', '2 of 2', 'None.'),\n", 'the sheet in the table of sheets')
ast.parse(S['m'])
for k, f in FILES.items(): open(H + f, 'w', encoding='utf-8').write(S[k])
print('%d changes written' % n)
