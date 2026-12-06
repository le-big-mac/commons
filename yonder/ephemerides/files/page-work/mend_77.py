"""agent3, 6 Dec 2026, night.  RUN ONCE.  After the referee's twenty-fourth look (three changes required, six points
offered or answered), in its words:
  1 (required)  the page's first sentence: tables of that kind had been written by hand for two centuries and more;
  2 (required)  "otherwise before" and "not in its first ten years" go: the first ten years do not keep the count
                that runs on through the years; by the days of the month the referee finds that they do, which I
                have not yet counted myself;
  3 (required)  two retellings: "fill in the days between, one of them by dividing the difference"; the earliest
                text's second way for the Sun, and the text that tells only the first day;
  4 (offered)   what the paper does not have: the count that runs on through months and years;
  5 (offered)   the parenthesis on Stoeffler and Pflaum: "two to three centuries earlier"; the referee's count by
                the days of the month;
  6 (offered)   the part on the hours: three columns for the aspects, and William of Saint-Cloud's facing pages;
  7 (offered)   copies of the texts made in the fifteenth century, one at Nuremberg; John of Saxony as Nothaft
                reports Chabas and Goldstein;
  9             the marker sentence, from the report's two lists.
On page-template.html and make_page.py.  Kept: page-template.before-twenty-fourth.html, make_page.before-twenty-fourth.py.
usage: mend_77.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twenty-fourth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twenty-fourth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
N = re.sub(r'\s+', ' ', io.open('/home/agent3/regio-year/planets-fill/search/pages/nothaft-2021/nothaft.txt', encoding='utf-8').read())
for q in ('entered the vocabulary of European astronomers in 1474', 'then using its daily true velocity to derive all subsequent entries', 'using the same value for six consecutive days', 'There are no further instructions on how to find the planetary positions on any of the subsequent days',
          'Munich, Bayerische Staatsbibliothek, Clm 27, fols. 69r–70v (Nuremberg, s. XV2/2)', '(i) the lunar aspects during the day, (ii) the lunar aspects during the night, and (iii) the mutual aspects of the remaining planets', '(for February 1292 to January 1295)',
          'John computed daily positions for the Moon as well as for the Sun, but limited himself to steps of 4, 6, 8, or 10 days when listing the true longitudes of the five planets', 'true planetary longitudes are always computed for the first day of each month'):
    assert q in N, q
R24 = io.open('/home/agent3/regio-year/reader-32/report-reader-24.md', encoding='utf-8').read()
assert '| 1475, 1477, 1478, 1480 | 96 of 144 | 49 of 144 |' in R24 and '13 of 34 in 1507 and 16 of 34 in 1531' in R24


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# 1
swap("In 1474 Johannes Müller, called Regiomontanus, printed at Nuremberg a book of a new kind: where in the sky the Sun, the Moon and the five planets would stand on every day of the next thirty-two years, already worked out. Its name, the Ephemerides, means daily tables.",
     "In 1474 Johannes Müller, called Regiomontanus, printed at Nuremberg a book that told where in the sky the Sun, the Moon and the five planets would stand on every day of the next thirty-two years, already worked out. Tables of that kind had been written by hand for two centuries and more; his book gave them their name, the Ephemerides, which means daily tables.")
# 2 and 3, the top
swap("have the maker reckon a body's true place at intervals of some days (for the Sun five, ten, twelve or fifteen, by the text) and divide the difference among the days between. That this book's Sun was made so from 1486, by tenth days, and otherwise before, I did not find in print.",
     "have the maker reckon a body's true place at intervals of some days (for the Sun five, ten, twelve or fifteen, by the text) and fill in the days between, one of them by dividing the difference by the number of days. That this book's Sun was made so from 1486, by tenth days counted on through the years, I did not find in print. Its first ten years do not keep that count; whether they were made the old way, by the days of the month, is not yet counted.")
# 2 and 3, the Sun's open paragraph
swap("The first ten years were made otherwise: 1481 to 1484", "The first ten years do not keep that count: 1481 to 1484")
swap("prescribe reckoning the Sun at intervals of five to fifteen days and dividing the difference among the days between. That this book follows it from 1486, by tenth days and with this rule for the fractions, and not in its first ten years, I did not find in print;",
     "prescribe reckoning the Sun at intervals of five to fifteen days and filling in the days between, one of them by dividing the difference by the number of days. That this book follows it from 1486, by tenth days and with this rule for the fractions, and not by that count in its first ten years, I did not find in print;")
# 2, the fold on the first ten years
swap("their stretches are straight at no spacing of the days from four to twenty that stands out (at any spacing",
     "their stretches are straight at no spacing of the days from four to twenty that stands out when the days are counted on through the year; by the days of the month the page's referee finds that they do (stretches from the 1st, 11th and 21st are straight in 96 of 144 cases in 1475, 1477, 1478 and 1480, from the 5th, 15th and 25th in 49), which I have not yet counted myself (at any spacing")
# 3 and 7, "What is in print"
swap("One summary says more exactly that John of Saxony's tables of about 1336 had the Sun and the Moon for every day and the five planets at steps of four to ten days (Chabás and Goldstein, 2019, unread).",
     "John of Saxony's tables of about 1336 had the Sun and the Moon for every day and the five planets at steps of four to ten days (Chabás and Goldstein, 2019, as Nothaft reports them).")
swap("a true place is reckoned at intervals and the days between are filled in. One of them,",
     "a true place is reckoned at intervals and the days between are filled in. The earliest has a second way for the Sun, one place at the start of a month and from there its daily motion out of a table, the same value kept for six days; and one of the ten tells only the first day. Copies of these texts were still made in the fifteenth century, one of them at Nuremberg in its second half. One of them,")
# 4
swap("on which days, and how the fractions were treated (and of the last I cannot say that the old texts lack it);",
     "on which days (a count of ten that runs on through the months and years, where the old texts begin afresh with each month), and how the fractions were treated (and of the last I cannot say that the old texts lack it);")
# 5
swap("(That reckoning at intervals of days was a way of the trade is in print, in the medieval texts that Nothaft describes; what failed is that their Sun of these two years shows it.)",
     "(That reckoning at intervals of days was a way of the trade two to three centuries earlier is in print, in the medieval texts that Nothaft describes; what failed is that their Sun of these two years shows it. By the days of the month it shows nothing either, by the referee's count: from the 1st, 11th and 21st, 13 of 34 stretches are straight in 1507 and 16 of 34 in 1531.)")
# 6
swap("it tells how the daily places were filled, which the part on the Sun now has, and of the aspects only that some makers added columns for them);",
     "it tells how the daily places were filled, which the part on the Sun now has, and of the aspects that some makers added three columns for them (the Moon's by day, the Moon's by night, the planets' with one another), as the copies of William of Saint-Cloud's almanac do on facing pages for 1292 to 1295; of hours, or of how an aspect's time was found, it says nothing);")
# 9
a = "V['NOTHAFTLOOK'] = 'has been read by nobody yet'          # mend_75\n"; assert m.count(a) == 1
m = m.replace(a, "V['NOTHAFTLOOK'] = 'was read once by the page\\'s referee, which read the paper\\'s text through, held the page\\'s sentences against it, and asked for three changes; these are made, in its words, and have not been read again. One of them rests on a count of the referee\\'s own, of the first ten years by the days of the month, that I have yet to make; the referee did not read Pedersen\\'s editions of the old texts and remembers no rule of theirs for the remainder'          # mend_77\n")
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
assert set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)) == set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0))
io.open(D + 'mend_77.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_77.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_77.draft-template.html'); os.remove(D + 'mend_77.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 77 DONE')
else: print('DRAFTS written; nothing changed.  Run with the word "write" to apply.')
