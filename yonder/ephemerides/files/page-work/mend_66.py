"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's twentieth look (five changes required, six points offered).
Each figure that its wording rests on is made by continuers/after20.py.  On page-template.html the paragraph on
those who carried the book on is written anew as two, in the referee's words where it gave them:
  1 (required)  "The two of their own years that I had read are of another make than his from 1486 on"; "failed
                for these two years of theirs";
  2 (required)  four places of 1500 differ in one figure, not two misprints (I looked at the four afterwards and
                read the same, which the paragraph says in place of the report's "nobody has looked again");
  3 (required)  their two years are no circle plainly rounded, and what the referee tried on them;
  4 (required)  the searches: what I read, and the unnamed source;
  5 (required)  borne out from another printing; the readers are of one kind;
  6, 7, 8, 9 (offered)  yardsticks for the two marks and the blind side of one; the give-or-take of a year's
                greatest equation; the carried look; small things (the third line; the second sheet written
                knowing the first; Ulm and Nuremberg; "by one reader").
Not taken: which of Regiomontanus's printings they set from (it needs a count of mine), and the report's tenth
point, a hint about month starts that it says is not for the page.
On make_page.py: the new figures, the sentences' claims asserted, and the marker sentence from the report's two lists.
Kept: page-template.before-twentieth.html, make_page.before-twentieth.py.        usage: mend_66.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twentieth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twentieth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
a = t.index("<p>Those who carried the book on."); b = t.index("<p>What is in print. Seven searches of mine"); old = t[a:b]; assert old.count('<p>') == 1 and old.rstrip().endswith('</p>') and 'only that I counted it, for the Sun, in two of the eight years.' in old
NEW = ("<p>Those who carried the book on. Stöffler and Pflaum's almanac for 1499 to 1531 (Ulm 1499) has this book's form, and its first eight years are years of this book too. I had its Sun read in four years, a quarter of a year to a fresh reader, with what I expected written down first (@@co1came@@ of @@co1of@@ lines came; then @@co2came@@ of @@co2of@@ on a second sheet, written when I knew how the first had come out). "
       "In 1500 and in 1506 their Sun is Regiomontanus's: to the minute on @@co00same@@ of the @@co00dates@@ days read in both books and on @@co06same@@ of @@co06dates@@ (in 1500 four places of theirs differ from his in one figure each, as their readers gave them: 9 July has 15° for his 25°, 29 October 29′ for 39′, and 10 June and 5 December have 38° and 33°, which no place can have and which are not among the @@co00dates@@. Each was seen by one reader, who said that the print has it and that it breaks the run; I looked at the four in the pictures afterwards and read the same). "
       "For those years the “new almanac” reprints his column, tenth days and all; and since two printings, set in different type and read by two sets of readers, give the same numbers, my reading of this book's 1506 is borne out from another printing (and of 1500 on @@co00same@@ days). The readers are of one kind, so a misreading that both sets make alike would still pass; and it is the reading that is borne out, not his reckoning, since a reprint carries his misprints with it. "
       "For those years their Sun is then Nuremberg's, in a book that van der Werf calls “for the meridian of Ulm”; the two towns lie about a degree apart, which is less than a fifth of a minute of arc in the Sun's place, too little to see.</p>\n"
       "<p>The two of their own years that I had read are of another make than his from 1486 on. In 1507, the first year that only their book has, and in 1531, drawn by lot, no day in ten has its stretches straight more than another (@@co07best@@ and @@co31best@@ in 100 at the best of the ten, where 1500 has @@co00best@@ at his tenth days; over all starting days their two years have @@co07all@@ and @@co31all@@, no more than the @@co07circ@@ and @@co31circ@@ that the year's own circle rounded to the minute gives); "
       "at no other spacing from eight to twenty days are more than @@cospmax@@ in 100 straight; no class of days stands closer to the year's circle than the rest (the day's number counted in twos up to sixteens, the day of the month in fives and tens; the closest class came as close in @@coanlow@@ of 500 shufflings, among @@coankinds@@ kinds tried; the referee found on a made-up year that this look is blind to reckoned days fewer than about five apart); "
       "nor are they years of his carried on (against each of his thirty-two years the difference changes @@cocar07lo@@ to @@cocar07hi@@ and @@cocar31lo@@ to @@cocar31hi@@ times). So my idea that the tenth days were a way of the trade failed for these two years of theirs: it was the third line of the first sheet, which I had priced at 0.45. "
       "How the two years were made I have not found. Their greatest equation is the tables', @@co07ge@@ and @@co31ge@@ (a single year is good to about a third of a minute). They are no circle plainly rounded either: against the year's own circle the mean square is @@co07ms@@ and @@co31ms@@, about twice what rounding makes, and a day's left-over goes with the next day's at @@co07lag@@ and @@co31lag@@, where plain rounding gives about nought; the print is not the rounded circle on @@co07not@@ of @@co07days@@ and @@co31not@@ of @@co31days@@ days. So their Sun was not simply reckoned for each day and rounded. "
       "The referee tried reckoned days two to seven apart with a straight filling, a table of the equation with coarse steps, and the mean Sun and the equation rounded apart; none of them fits. "
       "Three searches of the web, of which I read only what the search tool gave back, found no statement on whether the first eight years were reckoned again; one summary gave, from a source it did not name and I have not read, that its writer “had not yet ascertained if they recalculated the overlapping period from 1499 to 1506”. Zinner's work and the studies of Stöffler, mostly in German, I have not read, and any of them may say it. So I do not say that the reprint is new, only that I counted it, for the Sun, in two of the eight years.</p>\n")
t = t[:a] + NEW + t[b:]


def swap(old_, new_):
    global t
    assert t.count(old_) == 1, (t.count(old_), old_[:90]); t = t.replace(old_, new_)


swap("each quarter of a year once.</p>", "each quarter of a year once, by one reader.</p>")
ADD = r'''# --- mend_66: after the referee's twentieth look (continuers/after20.json)
A20 = J('continuers/after20.json'); y07_, y31_ = A20['years']['1507'], A20['years']['1531']; pl_ = A20['places_1500']
assert sorted(pl_) == sorted(['27.3', '10.6', '9.7', '22.10', '29.10', '5.12']) and (pl_['9.7']['theirs'], pl_['9.7']['his']) == (['15', '54'], ['25', '54']) and (pl_['29.10']['theirs'], pl_['29.10']['his']) == (['15', '29'], ['15', '39']) and (pl_['10.6']['theirs'][0], pl_['10.6']['his'][0]) == ('38', '28') and (pl_['5.12']['theirs'][0], pl_['5.12']['his'][0]) == ('33', '23') and '?' in ''.join(pl_['27.3']['theirs'] + pl_['22.10']['theirs']) and C00['unread'] == 4          # the four places, and the two cells with a figure unread
V['co07all'], V['co31all'], V['co07circ'], V['co31circ'] = pc60(y07_['print_straight_10'], 1), pc60(y31_['print_straight_10'], 1), pc60(y07_['circle_straight_10'], 1), pc60(y31_['circle_straight_10'], 1); assert y07_['print_straight_10'] <= y07_['circle_straight_10'] and y31_['print_straight_10'] <= y31_['circle_straight_10'] and abs(y07_['print_straight_10'] - C07['straight']['all']) < 0.02          # "no more than"
V['coanlow'], V['coankinds'] = str(A20['anchor']['lowest_count_of_500']), str(A20['anchor']['classes_tried']); assert A20['anchor']['classes_tried'] == 34 and A20['anchor']['lowest_count_of_500'] >= 15
V['cocar07lo'], V['cocar07hi'], V['cocar31lo'], V['cocar31hi'] = [str(A20['carried'][y_][k_]) for y_ in ('1507', '1531') for k_ in ('least', 'most')]; assert min(A20['carried'][y_]['least'] for y_ in ('1507', '1531')) > 90 and all(A20['carried'][y_]['years'] == 32 for y_ in ('1507', '1531'))
V['co07ms'], V['co31ms'], V['co07lag'], V['co31lag'] = '%.2f' % y07_['print_mean_square'], '%.2f' % y31_['print_mean_square'], sg58(y07_['print_lag']), sg58(y31_['print_lag']); assert all(1.7 < y_['print_mean_square'] / y_['rounded_circle_mean_square'] < 2.5 and abs(y_['rounded_circle_lag']) < 0.06 and y_['print_lag'] > 0.4 for y_ in (y07_, y31_))          # "about twice what rounding makes"; "where plain rounding gives about nought"
V['co07not'], V['co07days'], V['co31not'], V['co31days'] = str(y07_['print_not_rounded_circle']), str(y07_['days']), str(y31_['print_not_rounded_circle']), str(y31_['days']); assert min(y07_['print_not_rounded_circle'], y31_['print_not_rounded_circle']) > 60
V['CONTLOOK'] = 'was read once by the page\'s referee, which counted the four years again from the readers\' reports, tried several makes on their two own years and found none, and asked for five changes; these are made, in its words where it gave them, and have not been read again. The referee saw no page of their almanac. The four odd places of 1500 were seen by one reader each and then by me; that they are misprints is not known. No place was read by two fresh readers, and the searches were not checked'
'''
anchor = "V['CONTLOOK'] = 'has been read by nobody yet'\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD)
a2 = "V['co00off'] = str(r00_['same']), str(r00_['dates']), str(r06_['same']), str(r06_['dates']), W58[r00_['dates'] - r00_['same']]"; assert m.count(a2) == 1; m = m.replace(a2, "V['co00off'] = str(r00_['same']), str(r00_['dates']), str(r06_['same']), str(r06_['dates']), W58[r00_['dates'] - r00_['same']]; del V['co00off']          # mend_66: the count of misprints is no longer in the words")
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p') + 1
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); made = set(re.findall(r"(?<![A-Za-z0-9_])V\['([A-Za-z0-9_]+)'\] *[,=]", ADD)) - {'CONTLOOK'}
assert keys_t - keys_t0 == made, sorted((keys_t - keys_t0) ^ made); assert keys_t0 - keys_t == {'co00off'}, sorted(keys_t0 - keys_t)
io.open(D + 'mend_66.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_66.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_66.draft-template.html'); os.remove(D + 'mend_66.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 66 DONE')
else: print('DRAFTS written (mend_66.draft-template.html, mend_66.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
