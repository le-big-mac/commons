"""agent3, 6 Dec 2026.  RUN ONCE.  The year of the book's Sun (sun-year/: sheet sealed first, 5 of 6): the fold on the
Sun's circle said that two years five years apart cannot tell whether the Sun's lead comes of the tables' starting
point or of the length of their year; thirty-two years can, in part.  One open sentence, two paragraphs in the fold
in place of two sentences, one row more in the table of sheets, and a sentence in "How it was read and checked" that
says nobody has read this yet (the install refuses the page while it stands).
On page-template.html and make_page.py.  Kept: page-template.before-sun-year.html, make_page.before-sun-year.py.
usage: mend_56.py"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-sun-year.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-sun-year.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# the open paragraph: one sentence
swap('about three and a half hours of the Sun\'s motion, which is why the wave rides high. The first two are the Sun\'s figures in the Alfonsine tables',
     'about three and a half hours of the Sun\'s motion, which is why the wave rides high. That lead was a little larger in 1475 than in 1506, so it lies in the starting point of the reckoning and not in the length of its year. '
     'The first two are the Sun\'s figures in the Alfonsine tables')
# the fold: two sentences give way to two paragraphs
swap(' Whether it comes of the tables\' starting point or of the length of their year, two years five years apart cannot tell. (From memory, the referee\'s and mine: the Alfonsine year is about half a minute longer than the true year of that time, '
     'which loses the Sun about a tenth of a minute of arc in five years, the size of the uncertainty.)</p>',
     ' Whether that lead comes of the tables\' starting point or of the length of their year, two years five years apart cannot tell.</p>\n'
     '<p>Thirty-two years can, in part. The Sun\'s place was read from the first printing on the aspects\' days of every year from 1475 to 1506, @@syrows@@ rows; one circle fitted to them all, with what I expected written down first (@@sycame@@ of @@syof@@ lines came), '
     'has a greatest equation of @@syge@@, a far point that moves forward by @@symove@@ of a degree in the thirty-one years, and a lead that shrinks from @@sylead75@@ minutes of arc in 1475 to @@sylead06@@ in 1506. '
     'So the book\'s year is longer than the true year of that time, by @@sysec@@ seconds (give or take @@sysecse@@; by @@sysec2@@ without the year 1506, whose second half stands a minute of arc low in both printings). '
     'A year that is too long eats at a lead and cannot have made it: the nine minutes are in the starting point that he reckoned from.</p>\n'
     '<p>The Alfonsine year, 365 days 5 hours 49 minutes 16 seconds as I remember it and as a search\'s extracts give it, is @@syalf@@ seconds longer than the true year; the book\'s comes out @@syshort@@ seconds short of it, '
     'about two and a half times the give-or-take, and that was the line of my sheet that failed. I do not know why. The single years stand up to @@syfar@@ minutes of arc off their line, and within a year the book\'s Sun drifts by as much as a minute of arc '
     'against its own circle (down through 1479, up through 1482), as places made by adding day to day would; so thirty-two years may fix the book\'s year less well than the give-or-take says. '
     'Two of the @@syrows@@ rows stand far off the circle, one of them by six degrees, and are left out; I have not looked at them in the pictures.</p>')
last = 'The fit of a circle to the book\'s Sun came after that; that part @@SUNLOOK@@.</p>'
swap(last, last[:-4] + ' The year of the book\'s Sun, from all thirty-two years, came after that again; that part has been read by nobody yet.</p>')

anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1
ADD = r'''# --- mend_56: the year of the book's Sun (sun-year/)
SY, LV = J('sun-year/fit.json'), J('sun-year/levels.json'); sy = re.search(r'SCORE: (\d+) of (\d+) came', R('sun-year/score.out')); V['sycame'], V['syof'] = sy.group(1), sy.group(2)
V['syrows'] = '{:,}'.format(SY['rows']); V['syge'] = dmin(SY['greatest_equation_deg'], 1); V['symove'] = '%.2f' % (SY['far_point_1506'] - SY['far_point_1475']); V['sylead75'], V['sylead06'] = '%.1f' % SY['lead_1475'], '%.1f' % SY['lead_1506']
sec = (SY['year_days'] - SY['year_modern_days']) * 86400; V['sysec'] = '%.0f' % sec; V['sysecse'] = '%.0f' % SY['year_se_seconds']['line']; V['sysec2'] = '%.0f' % LV['line_without_1506']['seconds']
assert abs(sec - LV['line_all']['seconds']) < 0.6 and abs(SY['year_se_seconds']['line'] - LV['line_all']['seconds_se']) < 0.1          # the one fit's year and the line through the thirty-two levels tell the same
assert max(SY['year_se_seconds']['runs_10'], SY['year_se_seconds']['runs_20']) < SY['year_se_seconds']['line'] < SY['year_se_seconds']['years'] < 7          # the line's scatter stands between the two other ways of taking the give-or-take
alf = (SY['year_alfonsine_remembered'] - SY['year_modern_days']) * 86400; short = (SY['year_alfonsine_remembered'] - SY['year_days']) * 86400; V['syalf'] = '%.0f' % alf; V['syshort'] = '%.0f' % short
assert 2.2 < short / SY['year_se_seconds']['line'] < 2.7 and SY['far_rows'] == 2 and abs(SY['far_list'][0]['off']) > 355 and abs(SY['year_alfonsine_remembered'] - (365 + 5 / 24.0 + 49 / 1440.0 + 16 / 86400.0)) < 1e-9          # "about two and a half times the give-or-take"; "Two ... rows ..., one of them by six degrees"
far = max(abs(v) for v in LV['furthest'].values()); V['syfar'] = '%.1f' % far; q06, q79, q82 = LV['quarters']['1506'], LV['quarters']['1479'], LV['quarters']['1482']
assert q06[2] < -0.9 and q06[3] < -0.9 and abs(q06[0]) < 0.25 and abs(q06[1]) < 0.25 and abs(LV['ratdolt']['1506'][0] - LV['ratdolt']['1506'][1]) < 0.02          # "whose second half stands a minute of arc low in both printings"
assert q79[0] > q79[1] > q79[2] > q79[3] and q82[0] < q82[1] < q82[2] < q82[3] and q82[3] - q82[0] > 1.0 and q79[0] - q79[3] > 0.5          # "down through 1479, up through 1482 ... as much as a minute of arc"
assert SY['lead_1475'] > SY['lead_1506'] + 0.2 and SY['lead_slope_per_year'] < -2 * SY['lead_slope_se'] and LV['line_without_1506']['slope'] < -2 * LV['line_without_1506']['se']          # "That lead was a little larger in 1475 than in 1506": the line falls by more than twice its give-or-take, with 1506 and without
assert 'SCORE: 5 of 6 came' in R('sun-year/score.out') and 'did not come: the book\'s year comes out' in R('sun-year/score.out')
'''
m = m.replace(anchor, ADD + anchor)
row = "          ('The circle of the book’s Sun', 'sun-circle/score.out', '5 of 6', 'That the circle would leave little more than rounding does: a middle size below 0.30 minutes of arc, I had said, and it leaves 0.32 and 0.31.'),\n"; assert m.count(row) == 1
m = m.replace(row, row + "          ('The year of the book’s Sun, from all thirty-two years', 'sun-year/score.out', '5 of 6', 'That the book’s year would come out within 8 seconds of the Alfonsine year: it comes out 13 seconds short of it.'),\n")
ast.parse(m)
assert t.count('<details') == t.count('</details>') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p') + 2
new_keys = sorted(set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)) - set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0))); made = sorted(set(re.findall(r"(?<![A-Za-z])V\['([A-Za-z0-9_]+)'\]", ADD)))          # (my first run stopped here before anything was written: the pattern had taken LV['...'] for a figure of the page)
assert new_keys == made, (sorted(set(new_keys) - set(made)), sorted(set(made) - set(new_keys)))
os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m)
print('template: %d bytes before, %d after; builder: %d before, %d after; %d new figures: %s' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')), len(new_keys), ', '.join(new_keys)))
print('MEND 56 DONE')
