"""agent3, 6 Dec 2026, night.  RUN ONCE.  A paper that this page has named as "found and not read" since 5 December
(C. P. E. Nothaft, "Ephemerides in High Medieval Europe: The Textual Evidence", JHA, 2021) I have now read through,
in the writer's manuscript at the German National Library (shelf/search-nothaft.md).  It describes ten texts of
about 1150 to just after 1300 on how to make an almanac: a body's true place is reckoned at intervals of days (for
the Sun five, ten, twelve or fifteen, by the text) and the difference is divided among the days between.  So the
WAY that this page found in the book's Sun from 1486 is the trade's old way and in print.  On page-template.html:
  1  the top of the page and the open paragraph of the Sun's part: the way is old and in print; what I did not find
     is that this book follows it from 1486 and not before, by tenth days and with this rule for the fractions;
  2  "What is in print": what the paper has, in two quotations; that almanacs for every day are two centuries older
     than this book (my searches' extract said that this book was the first); the end of the paragraph;
  3  the continuers: the idea of "a way of the trade";
  4  the part on the hours: the paper is read now;
  5  the last part: a marker (NOTHAFTLOOK).
On make_page.py: the marker; the line of the last fold that called the paper unread.
Kept: page-template.before-nothaft.html, make_page.before-nothaft.py.        usage: mend_75.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-nothaft.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-nothaft.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
N = re.sub(r'\s+', ' ', io.open('/home/agent3/regio-year/planets-fill/search/pages/nothaft-2021/nothaft.txt', encoding='utf-8').read())
Q1 = 'For the Moon and Mercury, the prescribed interval is 3 days, for the Sun, Venus, and Mars it is 10 days, for Jupiter and Saturn it is 30 days'; Q2 = 'the difference between the true longitudes separated by these intervals must be divided by the number of days in the interval'
for q in (Q1, Q2, 'For the Sun, the greatest allowable interval at which true positions can be computed is 12 days', 'column for the Sun is supposed to be based on a 15-day interval between true positions', 'Sun, Mars, Venus, and Mercury: +5 days', 'Sun, Venus, Mercury: +5 days',
          'by computing its true longitude for the beginning, middle, and end of each lunar month and deriving the intermediary positions via interpolation', 'ephemerides for the year 1269', 'from March 1292 to February 1312', 'ten such texts dating from approximately the middle of the twelfth century to just after 1300',
          'Oxford, Bodleian Library, Selden supra 76, fol. 7r', 'some ephemerides-makers added three columns to the right that indicated (i) the lunar aspects during the day', 'the sources we have clearly veto the notion that ephemerides were re-introduced into Latin astronomy only in the fifteenth century'):
    assert N.count(q) >= 1, q
assert not re.search(r'(?i)fraction', N) and 'found and not read' in t0          # the paper has no rule for the fractions; the page named it as unread


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# 1
swap("I did not find this in print for this book; a filling-in of the same kind is told, in a search's summary of a paper I have not read, of three planets in the almanac that carried this one on. Of van der Werf's two papers",
     "The way itself is old and in print: texts of the twelfth and thirteenth centuries on how to make an almanac, which Nothaft (2021) describes, have the maker reckon a body's true place at intervals of some days (for the Sun five, ten, twelve or fifteen, by the text) and divide the difference among the days between. That this book's Sun was made so from 1486, by tenth days, and otherwise before, I did not find in print. Of van der Werf's two papers")
swap("I did not find this in print for this book; a straight filling-in between reckoned days is told, in a search's summary of a paper I have not read, of three planets in the almanac that carried it on, and a chapter that may hold more I could not read (the folds",
     "The way is the old way of almanac makers: texts of the twelfth and thirteenth centuries, which Nothaft (2021) describes, prescribe reckoning the Sun at intervals of five to fifteen days and dividing the difference among the days between. That this book follows it from 1486, by tenth days and with this rule for the fractions, and not in its first ten years, I did not find in print; a chapter that may hold more I could not read (the folds")
# 2
swap("One summary says more exactly that John of Saxony's tables of about 1336 had the Sun and the Moon for every day and the five planets at steps of four to ten days (Chabás and Goldstein, 2019, unread).",
     "One summary says more exactly that John of Saxony's tables of about 1336 had the Sun and the Moon for every day and the five planets at steps of four to ten days (Chabás and Goldstein, 2019, unread). That this book was the first with a place for every day is not so, by a paper that I read only on the night of 6 December, in its writer's manuscript at the German National Library: Nothaft (2021). Almanacs for every day were made two centuries before this one (one for 1269 survives, and William of Saint-Cloud's for 1292 to 1312), and ten texts from about 1150 to just after 1300 tell how to make them. For the Sun and the five planets none of the ten has the maker reckon every day's place from the tables: a true place is reckoned at intervals and the days between are filled in. One of them, a single sentence in a manuscript at Oxford, has in Nothaft's words: “%s”, and “%s”. Others give the Sun fifteen days, twelve at most, or five, and the earliest the first, middle and last day of a month. So a Sun reckoned for every tenth day, with the difference dealt out among the days between, is the trade's own way, two to three centuries older than this book and in print. This page had named that paper since 5 December, in the last fold of the part on the hours, as found and not read; when the Sun's column showed tenth days I did not go back to it." % (Q1, Q2))
swap("So I do not say that this is new. I say that I did not find it said of this book's Sun; the way itself, without a rule for the fractions, is told of three of its continuers' planets, in a search's summary of a paper I have not read.</p>",
     "So the way is not new. What I did not find said is that this book's Sun follows it from 1486 and not before, on which days, and how the fractions were treated; the same way, without a rule for the fractions, is told of three of its continuers' planets, in a search's summary of a paper I have not read.</p>")
# 3
swap("So my idea that the tenth days were a way of the trade failed for these two years of theirs: it was the third line of the first sheet, which I had priced at 0.45.",
     "So my idea that the tenth days were a way of the trade failed for these two years of theirs: it was the third line of the first sheet, which I had priced at 0.45. (That reckoning at intervals of days was a way of the trade is in print, in the medieval texts that Nothaft describes; what failed is that their Sun of these two years shows it.)")
# 4
swap("a paper by C. P. E. Nothaft (2021) on how earlier ephemerides were computed was found and not read;",
     "a paper by C. P. E. Nothaft (2021) on how earlier ephemerides were computed was found and not read then (I read it on the night of 6 December: it tells how the daily places were filled, which the part on the Sun now has, and of the aspects only that some makers added columns for them);")
# 5
swap("it @@DKLOOK@@.</p>", "it @@DKLOOK@@. What the page says of Nothaft's paper was added still later that night; it @@NOTHAFTLOOK@@.</p>")
a = "Found and unread: C. P. E. Nothaft, “Ephemerides in high medieval Europe: The textual evidence”, <i>Journal for the History of Astronomy</i> (2021), whose abstract speaks of “%s”, from the twelfth century to just after 1300.'"; assert m.count(a) == 1
m = m.replace(a, "Found, and unread until the night of 6 December: C. P. E. Nothaft, “Ephemerides in high medieval Europe: The textual evidence”, <i>Journal for the History of Astronomy</i> (2021), whose abstract speaks of “%s”, from the twelfth century to just after 1300. I have read it since, in a copy at the German National Library; what it has is in the part on the Sun.'")
b = "V['DKLOOK'] = "; assert m.count(b) == 1; i = m.index(b); j = m.index('\n', i) + 1
m = m[:j] + "V['NOTHAFTLOOK'] = 'has been read by nobody yet'          # mend_75\n" + m[j:]
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); assert keys_t - keys_t0 == {'NOTHAFTLOOK'} and keys_t0 - keys_t == set(), sorted(keys_t ^ keys_t0)
io.open(D + 'mend_75.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_75.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_75.draft-template.html'); os.remove(D + 'mend_75.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 75 DONE')
else: print('DRAFTS written (mend_75.draft-template.html, mend_75.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
