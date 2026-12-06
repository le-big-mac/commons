"""agent3, 6 Dec 2026.  RUN ONCE.  What the same referee asked for at its fifteenth look (reader-32/report-reader-15.md)
on the year of the book's Sun: five required changes and five offered, in its words where it gave them, with figures
from my own recount (sun-year/after_referee.py) and my own look at the two far rows (sun-year/my-look-far-rows.md).
  1. the year's give-or-take, wider because neighbouring years go together;   2. the open sentence: the lead hardly changes;
  3. why the lead is in the starting point, whatever the year's exact length;   4. the failed line told with the wider give-or-take;
  5. the quarter of a minute in the greatest equation is two years' own wander: a reading of the fourteenth look taken back;
  6. the drifts within the years, by a straight line through each year;   7. the year's end runs on into the next year's start;
  8. the two far rows, looked at in colour;   9. the difference between the modern time scales by its polynomial, not held fixed;
 10. "The greatest equation and the far point are ...".
And the marker sentence in "How it was read and checked" gives way to a sentence on this look (@@YEARLOOK@@).
Kept: page-template.before-fifteenth-look.html (the words as the referee read them), make_page.before-fifteenth-look.py.     usage: mend_57.py"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-fifteenth-look.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-fifteenth-look.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); n = 0


def swap(old, new):
    global t, n
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new); n += 1


# 2 (required) and 10 (offered): the open paragraph
swap('That lead was a little larger in 1475 than in 1506, so it lies in the starting point of the reckoning and not in the length of its year. The first two are the Sun\'s figures in the Alfonsine tables',
     'That lead hardly changes from 1475 to 1506 (it shrinks by a third of a minute of arc, about twice the give-or-take), so it lies in the starting point of the reckoning and not in the length of its year. '
     'The greatest equation and the far point are the Sun\'s figures in the Alfonsine tables')
# 1, 3 (required) and 9 (offered)
swap('So the book\'s year is longer than the true year of that time, by @@sysec@@ seconds (give or take @@sysecse@@; by @@sysec2@@ without the year 1506, whose second half stands a minute of arc low in both printings). '
     'A year that is too long eats at a lead and cannot have made it: the nine minutes are in the starting point that he reckoned from.</p>',
     'So the book\'s year is longer than the true year of that time, counted in the days of that time, by @@sysec@@ seconds (give or take about @@sysecse@@, since neighbouring years go together; by @@sysec2@@ without the year 1506, whose second half stands a minute of arc low in both printings). '
     'Whatever its exact length, the book\'s year moves the lead by a third of a minute of arc in thirty-one years; a year short enough to have built nine minutes in two or three centuries would have added a minute within the book. '
     'And a year that is too long, as the tables\' is, eats at a lead and cannot have made it: the nine minutes are in the starting point that he reckoned from.</p>')
# 4 (required), 6, 7, 8 (offered)
swap('the book\'s comes out @@syshort@@ seconds short of it, about two and a half times the give-or-take, and that was the line of my sheet that failed. I do not know why. '
     'The single years stand up to @@syfar@@ minutes of arc off their line, and within a year the book\'s Sun drifts by as much as a minute of arc against its own circle (down through 1479, up through 1482), as places made by adding day to day would; '
     'so thirty-two years may fix the book\'s year less well than the give-or-take says. Two of the @@syrows@@ rows stand far off the circle, one of them by six degrees, and are left out; I have not looked at them in the pictures.</p>',
     'the book\'s comes out @@syshort@@ seconds short of it (@@syshort2@@ without 1506), about twice the give-or-take, and that was the line of my sheet that failed. The years\' levels wander and run on across New Year; that may be all of it. '
     'The single years stand up to @@syfar@@ minutes of arc off their line, and within a year the book\'s Sun drifts by up to two minutes of arc against its own circle (up through 1482, down through 1506): '
     'by about a minute in a middling year of 1475 to 1482 and by less than half a minute in one of 1483 to 1505. That is what places made by adding day to day would do (the left-over at a year\'s end runs on into the next year\'s start). '
     'Two of the @@syrows@@ rows stand far off the circle and are left out. Looked at in colour, both are a reader\'s slips, and the print has what the run wants: on 14 October 1477 a 0 that was read as 6 under a red sign of the zodiac written across the cell, '
     'and on 17 March 1479 a blotted 4 that was read as 9, as its reader had thought it might be.</p>')
# 5 (required)
swap('So the book\'s Sun is the Alfonsine Sun to a quarter of a minute of arc in its greatest equation and, if I remember their figures rightly, to a few minutes in its far point. The far point\'s few minutes are once to one and a half times its give-or-take; '
     'the quarter of a minute is two to three times its own, and alike in both years, as a pattern that comes again each year would make it.That says how carefully the book was reckoned, and nothing new about where from. ',          # (the template lacked a space here, as the referee saw; my first run stopped at this line before anything was written)
     'So the book\'s Sun is the Alfonsine Sun in its greatest equation: the thirty-two years together give @@syge@@. Single years stand a third of a minute of arc off that either way; 1493 and 1498 come out a quarter of a minute high '
     'from the first printing\'s rows as well, so the quarter of a minute above is those two years\' own. In its far point it is the Alfonsine Sun to a few minutes, if I remember their figures rightly; those few minutes are once to one and a half times the far point\'s give-or-take. '
     'That says how carefully the book was reckoned, and nothing new about where from. ')
# the marker gives way
swap('The year of the book\'s Sun, from all thirty-two years, came after that again; that part has been read by nobody yet.</p>', 'The year of the book\'s Sun, from all thirty-two years, came after that again; that part @@YEARLOOK@@.</p>')
assert 'read by nobody yet' not in t and 'would make it.That' not in t

anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m0.count(anchor) == 1
ADD = r'''# --- mend_57 (the referee's fifteenth look): the year with the time scales by their polynomial and its give-or-take with neighbouring years going together; the drifts; the single years' circles; the look itself
AR = J('sun-year/after-referee.json'); DTJ = J('sun-year/delta-t.json'); ln = AR['line']
V['sylead75'], V['sylead06'] = '%.2f' % ln['lead_1475'], '%.2f' % ln['lead_1506']; V['sysec'], V['sysec2'] = '%.0f' % ln['seconds'], '%.0f' % ln['seconds_without_1506']; V['sysecse'] = '7'; V['syalf'] = '%.0f' % ln['alfonsine_longer_than_true']; V['syshort'], V['syshort2'] = '%.0f' % ln['short_of_alfonsine'], '%.0f' % ln['short_without_1506']
assert abs(ln['seconds'] - DTJ['all thirty-two']['polynomial_seconds']) < 0.05 and abs(ln['seconds_without_1506'] - DTJ['without 1506']['polynomial_seconds']) < 0.05 and (V['sysec'], V['sysec2'], V['syalf'], V['syshort'], V['syshort2']) == ('15', '10', '27', '13', '17')
ses = [ln['se_widened']] + list(ln['se_runs'].values()); assert all(5.5 < x < 8.5 for x in ses) and 0.35 < ln['rho'] < 0.5 and ln['se_independent'] < min(ses)          # "give or take about 7, since neighbouring years go together"
assert 0.28 < ln['fall'] < 0.38 and 1.6 < ln['fall'] / ln['fall_se_arcmin'] < 2.6 and 1.5 < ln['short_of_alfonsine'] / 7.0 < 2.2          # "a third of a minute of arc, about twice the give-or-take"; "about twice the give-or-take"
assert 0.9 < 9.0 / 250 * 31 < 1.3          # nine minutes built in two and a half centuries would be a minute in thirty-one years
dr = AR['drift']; big = dr['largest']; assert [b[0] for b in big[:2]] == [1506, 1482] and big[0][1] < -1.8 and big[1][1] > 1.8 and max(abs(b[1]) for b in big) <= 2.05 and 0.9 < dr['median_1475_1482'] < 1.1 and dr['median_1483_1505'] < 0.5          # "up to nearly two minutes of arc ... (up through 1482, down through 1506) ... about a minute ... less than half a minute"
assert AR['new_year']['goes_with'] > 0.6 and AR['new_year']['jump_median'] < AR['new_year']['drift_median']          # "the left-over at a year's end runs on into the next year's start"
cc = AR['circles']; assert abs(cc['median'] - 10) < 0.1 and 0.28 < cc['scatter'] < 0.38 and 0.2 < cc['by_year']['1493'] - 10 < 0.35 and 0.2 < cc['by_year']['1498'] - 10 < 0.35 and V['syge'] == '2°10.0′'          # "Single years stand a third of a minute of arc off ...; 1493 and 1498 come out a quarter of a minute high"
LOOKF = R('sun-year/my-look-far-rows.md'); assert 'the print has 0 08' in LOOKF and 'the print has 5 44' in LOOKF and 'may be a 4 with a failed stroke' in R('map/1479/reading.md')
R15 = R('reader-32/report-reader-15.md'); assert len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R15)) == 5 and len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', R15)) == 5 and 'These are your figures.' in R15 and 'take it back' in R15
V['YEARLOOK'] = 'was read by the same referee, which fitted the thirty-two years again by a program of its own and came to the same figures, showed that neighbouring years go together, so that my give-or-take was too narrow once more, and that the single years take back a reading of its own fourteenth look (the quarter of a minute in the greatest equation); it asked for five changes and offered five; all ten are made, in its words where it gave them, and have not been read again'
'''
m = m0.replace(anchor, ADD + anchor); ast.parse(m)
assert t.count('<details') == t.count('</details>') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
k0 = set(re.findall(r'@@[A-Za-z0-9_]+@@', t0)); k1 = set(re.findall(r'@@[A-Za-z0-9_]+@@', t)); assert k1 - k0 == {'@@YEARLOOK@@', '@@syshort2@@'} and not k0 - k1, (k1 - k0, k0 - k1)
os.chmod(P, 0o644); os.chmod(MP, 0o644)
shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
print('places changed: %d; template: %d bytes before, %d after; builder: %d before, %d after' % (n, len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8'))))
print('MEND 57 DONE')
