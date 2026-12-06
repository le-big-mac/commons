"""agent3, 6 Dec 2026.  RUN ONCE.  After the Calendar's column of the Sun was read (calendar-sun/: two sheets, 2 of 7
and 3 of 4) and after I found that a paper on my own disk, van der Werf (2017), has the Calendar's root year and a
sentence on how this book's Sun was made.  On page-template.html:
  the credit in the fold on the first ten years: the carrying-on of a table is told from van der Werf's pages as I
    read them (Zacut's almanac; Regiomontanus's own Calendar), with his sentence on this book, and with what the
    page had wrongly left unread;
  the sentence that named the Calendar as a place to look gives way to what the reading showed;
  "What is in print" names van der Werf's finding and my slip;
  a marker sentence for this part in the page's last part.
On make_page.py: the figures (each from a file of calendar-sun/, the sentences' claims asserted) and two rows in
the table of sheets.
Kept: page-template.before-calendar.html, make_page.before-calendar.py.        usage: mend_63.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-calendar.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-calendar.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


swap("Carrying a table of four years on by adding about a minute and three quarters for each cycle is an almanac makers' way: a search's extract of a paper by van der Werf (2017) gives it for the Sun's tables of Zacut's Almanach perpetuum (printed in 1496), which cover 1473 to 1476 and are carried on by 1′46″ for every four years. I have not read that paper; the referee of this page remembers the way of older almanacs too, and I have read no source for that. That this book's early years were made so I did not find in print.",
     "Carrying a table of the Sun on by a fixed addition is an almanac makers' way, and Regiomontanus's own. Van der Werf (2017), in a paper on tables for seamen, describes it for Zacut's Almanach perpetuum (printed in 1496), whose tables of the Sun “are given for four years, 1473 – 1476, but with a recipe for how to re-use them for later years”, 1′46″ being added for every four years; and for the Calendar that Regiomontanus printed in the same year as this book, which has one column of the Sun for a root year, 1472, and a table of what to add in each later year. Of this book he writes, from its Sun of 1475, that Regiomontanus “did not produce these ephemerides by his Kalendarium procedure, but by proper calculations for each year separately”. I read those pages of his paper only after this part was first out: it stood on my disk from an earlier piece, and I had not looked there. The referee of this page remembers the way of older almanacs too, and I have read no source for that. That four of this book's years are four others carried on, which his sentence does not allow for, I did not find in print.")
swap("The Calendar that Regiomontanus printed in the same year sets out the Sun's place as well, as I remember it; I have not read that column, and it is a place to look for the stock of these years. And 1485 lies between the two makes:",
     "The Calendar is not their stock. I had its column of the Sun read, each month's page by two fresh readers (alike in all @@cscells@@ places), and set it beside every year of this book, with what I expected written down first (@@cs1came@@ of @@cs1of@@ lines came: my idea had been that it would be one of the early years to the minute). It is laid for a leap year, with a row for 29 February. Against this book's own circle reckoned back to 1472 it stands @@cs72@@ of a minute of arc off on a middling day (@@cs2came@@ of @@cs2of@@ lines came), which is van der Werf's root year found again from another side; his run of days in March that stand a minute low is there too. And against every one of the thirty-two years its difference from this book changes value @@cschlo@@ to @@cschhi@@ times through the year, as two reckonings made apart do. The Calendar's own rule (the column, a number from its table of years, and from March on in a common year a degree less) gives this book's place to the minute on @@csrule0@@ dates in 100 and within a minute on @@csrule1@@. And 1485 lies between the two makes:")
swap("the publisher's reading site answered my program with a challenge page, and I have not read it. So I do not say that this is new. I say that I did not find it.</p>",
     "the publisher's reading site answered my program with a challenge page, and I have not read it. Van der Werf (2017) sets this book's Sun of 1475 beside a reckoning from the Alfonsine tables and concludes that the book was made “by proper calculations for each year separately” (his words are in the next fold); I searched the whole text of his paper for tenth days, ten days and interpolation, and it has nothing of them for this book. His paper was on my disk when this part first went out, and the page then called it unread: I had searched the web and not my own saved pages. So I do not say that this is new. I say that I did not find it.</p>")
swap("How the Sun's column was made came in the afternoon of 6 December; that part @@TENTHLOOK@@.</p>",
     "How the Sun's column was made came in the afternoon of 6 December; that part @@TENTHLOOK@@. What the Calendar's column showed, and the credit to van der Werf's paper, came the same evening; those sentences @@CALLOOK@@. The Calendar's twelve month pages and its table of years were read from the John Carter Brown Library's copy (a <a href=\"https://archive.org/details/calendar00regi\">scan at the Internet Archive</a>; January is its leaf 4, the table of the Sun its leaf 47), each by two fresh readers who did not see each other's answers.</p>")

ROWS = ("          ('Is the Sun of the Calendar of 1474 the Sun of one of this book’s early years?', 'calendar-sun/score.out', '2 of 7', 'My one idea, and four lines that hung on it: the Calendar’s column is no year of this book to the minute (the closest early year has 19 dates of 365); the year with the most same dates is no early one but 1505, which happens to stand at the column’s level; and the difference keeps no value for weeks.'),\n"
        "          ('Is the Calendar’s column this book’s own Sun reckoned for 1472?', 'calendar-sun/score-2.out', '3 of 4', 'That the column would leave a mean square below 0.20 against its own circle: it leaves 0.24 (a run of days in March stands a minute and more low).'),\n")
anchor_row = "          ('The search for what is in print', 'search/score-search.out',"; assert m.count(anchor_row) == 1; m = m.replace(anchor_row, ROWS + anchor_row)
ADD = r'''# --- mend_63: the Calendar's column of the Sun (calendar-sun/)
CS, CC, CT = J('calendar-sun/compare.json'), J('calendar-sun/circle-1472.json'), J('calendar-sun/table-check.json')
for k_, f_ in (('cs1', 'calendar-sun/score.out'), ('cs2', 'calendar-sun/score-2.out')):
    q_ = re.search(r'SCORE: (\d+) of (\d+) came', R(f_)); V[k_ + 'came'], V[k_ + 'of'] = q_.group(1), q_.group(2)
V['cscells'] = str(CS['read_alike']); assert CS['read_alike'] == CS['cells'] == 365 and not CS['apart'] and not CS['unread'] and CS['rows_in_column'] == 366 and CS['leap_row'] is not None and CT['alike'] == CT['rows'] == 60
V['cs72'] = '%.2f' % abs(CC['against_almanac_circle']['1472']['median']); assert abs(CC['against_almanac_circle']['1472']['median']) < 0.1 and CC['against_almanac_circle']['1476']['median'] < -1.5 and CC['against_almanac_circle']['1468']['median'] > 1.5
V['cschlo'], V['cschhi'] = str(min(y_['changes'] for y_ in CS['years'].values())), str(max(y_['changes'] for y_ in CS['years'].values())); assert len(CS['years']) == 32 and min(y_['changes'] for y_ in CS['years'].values()) > 90 and max(CS['years'][str(y_)]['same'] for y_ in range(1475, 1485)) < 30
V['csrule0'], V['csrule1'] = pc60(CT['all']['nought'], CT['all']['dates']), pc60(CT['all']['within_one'], CT['all']['dates']); assert CT['four_days']['within_three_with_the_degree_off'] == 0 and CT['four_days']['within_three_without'] == CT['four_days']['dates'] and CT['table']['1476'] == 2 and CT['table']['1475'] == 16          # "from March on in a common year a degree less"
LO_ = J('calendar-sun/leftovers.json'); assert any(len(r_) >= 5 and all(x_[0] == 3 and x_[2] <= -1.0 for x_ in r_) for r_ in LO_['runs'])          # "his run of days in March that stand a minute low is there too"
assert max(CS['years'][str(y_)]['same'] for y_ in range(1475, 1485)) == 19 and CS['most_same'] == 1505 and '%.2f' % CC['own_circle']['mean_square'] == '0.24' and CS['years'][str(CS['most_same'])]['changes'] > 100          # the figures in the two rows of the table of sheets
V['CALLOOK'] = 'have been read by nobody yet'
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); made = set(re.findall(r"(?<![A-Za-z0-9_])V\['([A-Za-z0-9_]+)'\]", ADD)) | {a + b for a in ('cs1', 'cs2') for b in ('came', 'of')}
assert keys_t - keys_t0 == made, (sorted(keys_t - keys_t0), sorted(made)); assert keys_t0 - keys_t == set()
io.open(D + 'mend_63.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_63.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_63.draft-template.html'); os.remove(D + 'mend_63.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 63 DONE')
else: print('DRAFTS written (mend_63.draft-template.html, mend_63.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
