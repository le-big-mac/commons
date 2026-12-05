"""agent3, 5 Dec 2026.  After the referee's short second look (reader-22/report-reader-2.md; my recount of its
April figure in reader-22/after-second-look.out): one change required and five offered, made in its words where
it gave them.  1: the two far hours of 1484 are 24 less the right hour, not twelve hours out: the sentence moves
before the one on twelve hours and names 1493 too.  2: 1489's hours are the older printing's, its daily places
the later's (said in the text, under the picture, and in "How the count was made").  3: "from 1497 to 1505 in
most".  4: April 1491 told with the test fixed beforehand, its give-or-take, the second figure, and the turn
without the four days.  5: by the plain rule the ranges of the two early stretches meet.  6: the description
says which printing was read day by day.  And the sentence in "How it was read" on this second look.
Run once.     usage: mend_25.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; t = open(H + 'page-template.html', encoding='utf-8').read(); m = open(H + 'make_page.py', encoding='utf-8').read()
def T(old, new):
    global t; assert t.count(old) == 1, ('template', old[:60], t.count(old)); t = t.replace(old, new)
def M(old, new):
    global m; assert m.count(old) == 1, ('program', old[:60], m.count(old)); m = m.replace(old, new)
# 1
T("in the twenty years read afterwards @@fitsafter@@ of @@farafter@@ fit, where chance would give one in sixteen. And @@twelve@@ of the @@fits@@ (printed 6 where the table gives 18, or the like) are twelve hours out as well, which a slip between noon and midnight would give too. Both far hours of 1484 are of this kind, in a year without the shortcut: the two kinds of slip do not hang together. (Two cells",
  "in the twenty years read afterwards @@fitsafter@@ of @@farafter@@ fit, where chance would give one in sixteen. Both far hours of 1484 are 24 less the right hour, and four of the five of 1493: years without the shortcut. So this slip is found without the other. And @@twelve@@ of the @@fits@@ (printed 6 where the table gives 18, or the like) are twelve hours out as well, which a slip between noon and midnight would give too. (Two cells")
M("and sum(1 for f in Y22['1484']['far']) == 2 == sum(1 for f in Y22['1484']['far_fits']);", "and sum(1 for f in Y22['1484']['far']) == 2 == sum(1 for f in Y22['1484']['far_fits']) and (len(Y22['1493']['far']), len(Y22['1493']['far_fits'])) == (5, 4) and abs(wsh('1493')) < 0.1 and not any(abs(abs(f[3] - f[2]) - 12) <= 0.75 for f in Y22['1484']['far_fits']);")
# 2
T("For 1489 I therefore count from the older printing's hours (@@s89@@, where the later printing's give @@s89raw@@).", "For 1489 I therefore count from the older printing's hours, with the later printing's daily places (@@s89@@, where the later printing's hours give @@s89raw@@).")
T("The copy of the older printing that I could reach lacks the year 1488.</figcaption>", "The copy of the older printing that I could reach lacks the year 1488. For 1489 the aspect hours are the older printing's and the daily places the later's.</figcaption>")
T("For the years 1484 to 1487, and for a second reading of the aspect hours of 1489, 1493 and 1498, the same printer's Venice printing of 1484", "For the years 1484 to 1487, for the aspect hours of 1489 as they are counted, and for a second reading of those of 1493 and 1498, the same printer's Venice printing of 1484")
# 3
T("from about 1489 left standing in some of the hours; from 1497 in most.", "from about 1489 left standing in some of the hours; from 1497 to 1505 in most.")
# 4
M("V['APRIL'] = 'I had April and May 1491 read whole as well (two readers, alike in every cell). It is no shifted turn: the best shift of the whole turn (%.1f degrees) still leaves %.1f minutes of arc. What is there is a run of four days, 16 to 19 April, on which the book stands %d to %d minutes of arc behind the theory, like the run of July 1493 named below.' % (abs(at['shift']), at['after'], -max(run), -min(run)); V['SECONDLOOK'] = ''",
  "A2L = J('reader-22/after-second-look.json')['without_16_to_19_april']; assert A2L['days'] == 23 and A2L['left'] < 5 and abs(A2L['shift']) < 2\n"
  "V['APRIL'] = 'I had April and May 1491 read whole as well (two readers, alike in every cell). By the test fixed beforehand it is no shifted turn: the best shift of the whole turn (%.1f degrees, give or take %.1f) still leaves %.1f minutes of arc, and %.1f with a second figure. What is there is a run of four days, 16 to 19 April, on which the book stands %d to %d minutes of arc behind the theory, like the run of July 1493 named below; without those four days the turn asks for %.1f degrees and %.1f minutes of arc are left.' % (abs(at['shift']), at['se'], at['after'], APR['both']['left'], -max(run), -min(run), abs(A2L['shift']), A2L['left'])\n"
  "V['SECONDLOOK'] = '; at a short second look it found them met, asked for one change more and offered five, and those six are made in its words where it gave them and have not been read again'")
# 5
T("that the seven have \"about a quarter\" hangs on the way of counting, that they stand between the other two stretches does not.", "that the seven have \"about a quarter\" hangs on the way of counting, that they stand between the other two stretches does not, though by the plain rule their range meets that of the four earlier years (@@p4lo@@ to @@p4hi@@).")
M("V['p4'], V['pE'], V['pElo'], V['pEhi'], V['pL'] = sp(g4['plain']), sp(gE['plain']), sp(gE['plain_from']), sp(gE['plain_to']), sp(gL['plain']);", "V['p4'], V['pE'], V['pElo'], V['pEhi'], V['pL'] = sp(g4['plain']), sp(gE['plain']), sp(gE['plain_from']), sp(gE['plain_to']), sp(gL['plain']); V['p4lo'], V['p4hi'] = sp(g4['plain_from']), sp(g4['plain_to']); assert gE['plain_from'] < g4['plain_to'];")
# 6
T("One whole year of Regiomontanus's printed almanac of 1474, the Ephemerides, read day by day and held against a modern reckoning of the sky:", "One whole year of the Ephemerides, the almanac that Regiomontanus first printed in 1474, read day by day in a printing of 1488 and held against a modern reckoning of the sky:")
open(H + 'page-template.html', 'w', encoding='utf-8').write(t); open(H + 'make_page.py', 'w', encoding='utf-8').write(m); print('page-template.html and make_page.py changed: the second look\'s six')
