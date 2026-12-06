"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's twenty-third look (two changes required, five points offered or
answered), in its words:
  1 (required)  the open places give the retelling no better standing than the fold: "told, in a search's summary
                of a paper I have not read, of three planets"; "the like" goes; the parenthesis on their own years;
  2 (required)  a second extract of the same paper stood on my shelf (5 December, for another piece): Regiomontanus's
                printed ephemerides reckoned for a Nuremberg 21.1 degrees east of Toledo; it goes beside the 84
                minutes, and into "What is in print" as what ties the retelling to the paper of 1996;
  3 (offered)   "as my searcher wrote them down";
  4 (offered)   John of Saxony's tables of about 1336 (a summary; unread); Husson's chapter named beside Kremer's;
  5 (offered)   the retelling does not say which years; this book's own planets not looked at;
  6 (answer)    what the referee remembers, given as its memory;
  7             the marker sentence, from the report's two lists.
On page-template.html and make_page.py.  The quoted extracts are held here against my saved files.
Kept: page-template.before-twenty-third.html, make_page.before-twenty-third.py.        usage: mend_73.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-twenty-third.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-twenty-third.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
flat = lambda p: re.sub(r'\s+', ' ', io.open(p, encoding='utf-8', errors='replace').read())
RS = flat('/srv/commons/columbus-agent3/season/syzygies/report-search.md'); QM = 'Regiomontanus had calculated his printed ephemerides for what he considered to be the meridian of Nuremberg (21.1°E of Toledo)'
assert '**FOUND, search extract only** (Dobrzycki and Kremer 1996, JHA 27; journals.sagepub.com, not fetched): "' + QM + '"; in a list, "Alfonsine to ±0;10°"' in RS and abs(21.1 * 4 - 84) < 0.5
SP = flat('/home/agent3/regio-year/search/pages/r01-websearch-aspect-hours.txt')
assert 'The same source says Regiomontanus calculated for the meridian of Nuremberg.' in SP and 'the tool\'s answer as it came, typed by the searcher' in SP
assert 'They analysed a widely diffused set of tables from c. 1336 by John of Saxony. John computed daily positions for the Moon as well as for the Sun, but limited himself to steps of 4, 6, 8, or 10 days when listing the true longitudes of the five planets.' in SP
BR = ' '.join(re.sub(r'<[^>]+>', ' ', io.open('/home/agent3/regio-year/sun-table/search/pages/brepols-product-alfa3.html', encoding='utf-8', errors='replace').read()).split()); assert 'Proportional Parts and Interpolation Practices Matthieu Husson' in BR and 'Medieval Ephemerides Richard L. Kremer' in BR
import json; FD = json.load(open('/home/agent3/regio-year/figdata.json')); assert len(FD['1498']['planets']['mars']) == 79 and FD['1498']['planets']['mars'][1][0] == '01-06'          # "read on every fifth day of 1498"
R23 = io.open('/home/agent3/regio-year/reader-32/report-reader-23.md', encoding='utf-8').read(); assert 'I remember a remark that later printed ephemerides show the marks of interpolation between computed dates' in R23 and 'No source that states tenth days, or a rule for the fractions, for Regiomontanus\'s Sun.' in R23


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# 1
swap("I did not find this in print for this book; a filling-in of the same kind is reported, in a paper I have not read, of the planets in the almanac that carried this one on.",
     "I did not find this in print for this book; a filling-in of the same kind is told, in a search's summary of a paper I have not read, of three planets in the almanac that carried this one on.")
swap("I did not find this in print for this book; the like is reported, in a paper I have not read, of the planets in the almanac that carried it on, and a chapter that may hold more I could not read (the folds",
     "I did not find this in print for this book; a straight filling-in between reckoned days is told, in a search's summary of a paper I have not read, of three planets in the almanac that carried it on, and a chapter that may hold more I could not read (the folds")
swap("I say that I did not find it said of this book's Sun; the way itself is reported of its continuers' planets.</p>",
     "I say that I did not find it said of this book's Sun; the way itself, without a rule for the fractions, is told of three of its continuers' planets, in a search's summary of a paper I have not read.</p>")
swap("(For their planets such a way is reported in print, epochs ten, five or three days apart with a straight filling between; the paragraph “What is in print” below has the retelling and how little I have of it. For their Sun of these two years my count does not find it.)",
     "(For three of their planets such a way is told in a search's summary of a paper I have not read: epochs ten, five or three days apart with a straight filling between; the paragraph “What is in print” below has the retelling and how little I have of it. For their Sun of these two years neither my count nor the referee's test of days two to seven apart finds it.)")
# 2
swap("on the meridians that reckoners of about 1500 used, which I have not read); if the book was reckoned so, its noon comes",
     "on the meridians that reckoners of about 1500 used, which I have not read). By a search's extract, which I have not read in its source, Dobrzycki and Kremer wrote in 1996 that “%s”; 21.1° are 84 minutes of time. If the book was reckoned so, its noon comes" % QM)
swap("The tool gave the article's year as 2002; the item it listed is their paper of 1996 on the ephemerides of Johannes Angelus.",
     "The tool gave the article's year as 2002; the item it listed is their paper of 1996 on the ephemerides of Johannes Angelus. Another search of 5 December, for another piece, has an extract of the 1996 paper on the meridian of Regiomontanus's printed ephemerides, which fits the summary's next sentence; so the paper of 1996 is very likely the one meant.")
# 3
swap("had come back with this, in the search tool's words and not a paper's:", "had come back with this, in the search tool's words, as my searcher wrote them down, and not a paper's:")
# 4
swap("that almanacs before this one set out places for every fifth or tenth day and that this was the first to set them out for every day.",
     "that almanacs before this one set out places for every fifth or tenth day and that this was the first to set them out for every day. One summary says more exactly that John of Saxony's tables of about 1336 had the Sun and the Moon for every day and the five planets at steps of four to ten days (Chabás and Goldstein, 2019, unread).")
swap("may well treat how such books were filled; the publisher's reading site", "may well treat how such books were filled, and a chapter by Husson on interpolation stands in the same volume; the publisher's reading site")
# 5 and 6
swap("whether the paper says it of the Sun, or of Regiomontanus's own years, I do not know, and a paper of some fifty pages on ephemerides of that time may well.",
     "whether the paper says it of the Sun, or of Regiomontanus's own years, I do not know, and a paper of some fifty pages on ephemerides of that time may well. Whether it is said of their own years or of those they reprinted, the retelling does not say. Whether this book's own Mars, Venus and Mercury are filled so I have not looked: I have them read on every fifth day of 1498 only, which cannot show it. The page's referee remembers, and has not read here, that the paper of 1996 uses Stöffler and Pflaum's almanac as the Alfonsine yardstick for Angelus's, and that Gingerich and Welther remarked in the 1980s that later printed ephemerides show the marks of interpolation between computed dates (it is not sure that this reaches back to this book); it knows of no source that states tenth days, or a rule for the fractions, for Regiomontanus's Sun, and holds Kremer's unread chapter and the paper of 1996 itself likeliest to have it.")
# 7
a = "V['DKLOOK'] = 'has been read by nobody yet'          # mend_72\n"; assert m.count(a) == 1
m = m.replace(a, "V['DKLOOK'] = 'was read once by the page\\'s referee, which held the retelling against the saved search page, read the list of hits from my shelf, found one more line there, and asked for two changes; these are made, in its words, and have not been read again. The referee did not read the paper of 1996, and what it remembers of it is memory; it read the list of hits, whose lines are cut short, and not the files; and the retelling is not confirmed'          # mend_73\n")
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); assert keys_t == keys_t0, sorted(keys_t ^ keys_t0)
io.open(D + 'mend_73.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_73.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_73.draft-template.html'); os.remove(D + 'mend_73.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 73 DONE')
else: print('DRAFTS written (mend_73.draft-template.html, mend_73.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
