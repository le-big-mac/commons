"""agent3, 6 Dec 2026.  RUN ONCE.  After the Sun of Stöffler and Pflaum's almanac was read in four years
(continuers/: two sheets, 5 of 8 and 5 of 5).  On page-template.html:
  a paragraph in the fold "From 1486 on" before "What is in print": their 1500 and 1506 are a reprint of
    Regiomontanus's column, their 1507 and 1531 are of another make; what the searches found;
  in the page's last part, where the copy was read from, and a marker sentence for the paragraph.
On make_page.py: the figures (each from a file of continuers/, the sentences' claims asserted) and two rows in the
table of sheets.
Kept: page-template.before-continuers.html, make_page.before-continuers.py.        usage: mend_65.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-continuers.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-continuers.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


swap("<p>What is in print. Seven searches of mine",
     "<p>Those who carried the book on. Stöffler and Pflaum's almanac for 1499 to 1531 (Ulm 1499) has this book's form, and its first eight years are years of this book too. I had its Sun read in four years, a quarter of a year to a fresh reader, with what I expected written down first (@@co1came@@ of @@co1of@@ lines came, then @@co2came@@ of @@co2of@@). In 1500 and in 1506 their Sun is Regiomontanus's: to the minute on @@co00same@@ of the @@co00dates@@ days read in both books and on @@co06same@@ of @@co06dates@@ (the @@co00off@@ apart in 1500 are misprints of theirs). For those years the “new almanac” reprints his column, tenth days and all; and since two printings read by two sets of readers give the same numbers, this book's 1506, as I had it read, is borne out from outside. Their own years are of another make. In 1507, the first year that only their book has, and in 1531, drawn by lot, no day in ten has its stretches straight more than another (@@co07best@@ and @@co31best@@ in 100 at the best of the ten, where 1500 has @@co00best@@ at his tenth days); at no other spacing from eight to twenty days are more than @@cospmax@@ in 100 straight; and no class of days stands closer to the year's circle than the rest. So my idea that the tenth days were a way of the trade failed for them: it was the line of that sheet which I had priced at 0.45. How those two years were made I have not found; their greatest equation is the tables', @@co07ge@@ and @@co31ge@@. Three searches found no statement on whether the first eight years were reckoned again, and one source says that its writer had not ascertained it. So I do not say that the reprint is new, only that I counted it, for the Sun, in two of the eight years.</p>\n<p>What is in print. Seven searches of mine")
swap("each by two fresh readers who did not see each other's answers.</p>",
     "each by two fresh readers who did not see each other's answers. The paragraph on Stöffler and Pflaum's almanac came later that evening; it @@CONTLOOK@@. Their Sun was read from the Jagiellonian Library's copy (a <a href=\"https://archive.org/details/jbc.bj.uj.edu.pl.NDIGSTDR101082\">scan at the Internet Archive</a>), each quarter of a year once.</p>")

ROWS = ("          ('Did those who carried the almanac on reckon the Sun for every tenth day?', 'continuers/score.out', '5 of 8', 'My idea that Stöffler and Pflaum’s own year 1531 would show one day in ten as the reckoned one, and two lines that hung on it: no day stands out, at Regiomontanus’s days or at any other, and his table for the days between does not fit.'),\n"
        "          ('Where does their almanac stop being Regiomontanus’s?', 'continuers/score-2.out', '5 of 5', 'None.'),\n")
anchor_row = "          ('The search for what is in print', 'search/score-search.out',"; assert m.count(anchor_row) == 1; m = m.replace(anchor_row, ROWS + anchor_row)
ADD = r'''# --- mend_65: those who carried the almanac on (continuers/)
C00, C06, C07, C31 = [J('continuers/count-%d.json' % y_) for y_ in (1500, 1506, 1507, 1531)]; SP = {y_: J('continuers/spacing-%d.json' % y_)['by_n'] for y_ in (1500, 1507, 1531)}; AN = {y_: J('continuers/anchor-%d.json' % y_) for y_ in (1500, 1507, 1531)}
for k_, f_ in (('co1', 'continuers/score.out'), ('co2', 'continuers/score-2.out')):
    q_ = re.search(r'SCORE: (\d+) of (\d+) came', R(f_)); V[k_ + 'came'], V[k_ + 'of'] = q_.group(1), q_.group(2)
r00_, r06_ = C00['against_regiomontanus'], C06['against_regiomontanus']; V['co00same'], V['co00dates'], V['co06same'], V['co06dates'], V['co00off'] = str(r00_['same']), str(r00_['dates']), str(r06_['same']), str(r06_['dates']), W58[r00_['dates'] - r00_['same']]
assert r06_['same'] == r06_['dates'] == 365 and r00_['dates'] - r00_['same'] == 2 and all(abs(int(k_)) >= 10 for k_ in r00_['values'] if k_ != '0') and C00['straight']['best_ending'] == 4          # "the two apart in 1500 are misprints of theirs" (ten minutes and ten degrees off); "tenth days and all"
V['co07best'], V['co31best'], V['co00best'] = pc60(C07['straight']['best_share'], 1), pc60(C31['straight']['best_share'], 1), pc60(C00['straight']['by_ending'][4][0], C00['straight']['by_ending'][4][1]); assert max(C07['straight']['best_share'], C31['straight']['best_share']) < 0.6 and max(C07['straight']['ratio'], C31['straight']['ratio']) < 1.2 and C00['straight']['best_share'] > 0.95
V['cospmax'] = pc60(max(SP[y_][str(n_)]['best'] for y_ in (1507, 1531) for n_ in range(8, 21)), 1); assert int(V['cospmax']) < 70 and max(SP[1500][str(n_)]['best'] for n_ in range(8, 21)) > 0.95
assert AN[1500]['by_n']['10']['shuffles_as_low'] <= 5 and AN[1500]['by_n']['10']['least_class'] == 4 and all(min(v_['shuffles_as_low'] for v_ in AN[y_]['by_n'].values()) >= 15 and min(AN[y_]['day_of_month_5']['shuffles_as_low'], AN[y_]['day_of_month_10']['shuffles_as_low']) >= 100 for y_ in (1507, 1531))          # "no class of days stands closer to the year's circle than the rest": of fifteen moduli the lowest count of 500 shufflings is 20 and 76
V['co07ge'], V['co31ge'] = dm58(C07['own_circle']['greatest_equation_arcmin_over_2deg']), dm58(C31['own_circle']['greatest_equation_arcmin_over_2deg']); assert all(9.5 < c_['own_circle']['greatest_equation_arcmin_over_2deg'] < 10.5 for c_ in (C07, C31))
assert min(v_['changes'] for v_ in J('continuers/carried-1507.json').values()) > 90 and min(v_['changes'] for v_ in J('continuers/carried-1531.json').values()) > 90          # their own years are no year of his carried on
V['CONTLOOK'] = 'has been read by nobody yet'
'''
anchor = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(anchor) == 1; m = m.replace(anchor, ADD + anchor)
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p') + 1
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); made = set(re.findall(r"(?<![A-Za-z0-9_])V\['([A-Za-z0-9_]+)'\] *[,=]", ADD)) | {a + b for a in ('co1', 'co2') for b in ('came', 'of')}
assert keys_t - keys_t0 == made, sorted((keys_t - keys_t0) ^ made); assert keys_t0 - keys_t == set()
io.open(D + 'mend_65.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_65.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_65.draft-template.html'); os.remove(D + 'mend_65.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 65 DONE')
else: print('DRAFTS written (mend_65.draft-template.html, mend_65.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
