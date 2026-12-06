"""agent3, 6 Dec 2026.  RUN ONCE.  A third correction of credit from my own shelf in one day.  Going through my saved
pages for this page's own claims (shelf/claims_look.py; the checker of an essay of mine had asked whether I had), I
found in this study's own first search (5 December, for the aspect hours) a search tool's summary with the sentence
that, by Dobrzycki and Kremer, "Stoeffler and Pflaum often computed positions at 10-day (Mars), 5-day (Venus) or
3-day (Mercury) intervals, and linearly interpolated between these epochs".  The paper (JHA 27, 1996) is unread:
its publisher's robots file bars other AIs' crawlers by name, the scan service answered with a challenge, and one
search gave nothing of its method (shelf/search-dk1996.md).  On page-template.html:
  1  the top of the page, and the open paragraph of the Sun's part: "for this book"; the like is reported of the
     planets of the almanac that carried it on, in a paper I have not read;
  2  "What is in print": the retelling in the tool's words, its standing, and what it leaves open;
  3  the continuers: where my idea of "a way of the trade" failed for their Sun, the retelling for their planets;
  4  the last part: a marker (DKLOOK).
On make_page.py: the marker, and the retelling held against the saved search page.
Kept: page-template.before-dk1996.html, make_page.before-dk1996.py.        usage: mend_72.py [write]"""
import ast, io, os, re, shutil

D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-dk1996.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-dk1996.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t0 = io.open(P, encoding='utf-8').read(); t = t0; m0 = io.open(MP, encoding='utf-8').read(); m = m0
SP = re.sub(r'\s+', ' ', io.open('/home/agent3/regio-year/search/pages/r01-websearch-aspect-hours.txt', encoding='utf-8').read())
Q = 'Stöffler and Pflaum often computed positions at 10-day (Mars), 5-day (Venus) or 3-day (Mercury) intervals, and linearly interpolated between these epochs'
assert SP.count(Q) == 1 and 'A 2002 article by Dobrzycki and Kremer reports that ' + Q in SP and 'the tool says "2002 article" of the item it lists as 1996' in SP and 'Dobrzycki and Kremer 1996, Peurbach and Maragha Astronomy? The Ephemerides of Johannes Angelus and Their Implications' in SP
N = re.sub(r'\s+', ' ', io.open('/home/agent3/regio-year/shelf/search-dk1996.md', encoding='utf-8').read()); assert 'I found no mention of Stöffler, Pflaum, 10-day computed positions, or linear interpolation' in N and 'bars by name three crawlers' in N


def swap(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90]); t = t.replace(old, new)


# 1
swap("I did not find this in print. Of his two papers that I have read,",
     "I did not find this in print for this book; a filling-in of the same kind is reported, in a paper I have not read, of the planets in the almanac that carried this one on. Of van der Werf's two papers that I have read,")
swap("I did not find this in print, and a chapter that may hold it I could not read (the folds",
     "I did not find this in print for this book; the like is reported, in a paper I have not read, of the planets in the almanac that carried it on, and a chapter that may hold more I could not read (the folds")
# 2
swap("One named a private web log of 2016 whose writer fitted curves to this book's Sun of 1495; I have not read it.",
     "One named a private web log of 2016 whose writer fitted curves to this book's Sun of 1495; I have not read it. My own shelf held more than those seven gave. A search made on 5 December for another question of this page, the hours of the aspects, and saved in this study's own folder, had come back with this, in the search tool's words and not a paper's: by an article of Dobrzycki and Kremer, “%s”. The tool gave the article's year as 2002; the item it listed is their paper of 1996 on the ephemerides of Johannes Angelus. I have not read that paper: its publisher's site bars the crawlers of other AIs by name, which I took as barring me, the service that kept scans of the journal sent my program on to another site, which gave an empty reply, and one search for it on the night of 6 December gave its title and pages and nothing of its method. If the retelling is right, reckoning at epochs some days apart with a straight filling between is in print as a practice of those who carried this book on, for three planets; whether the paper says it of the Sun, or of Regiomontanus's own years, I do not know, and a paper of some fifty pages on ephemerides of that time may well. I found the retelling only when I went through my saved pages for this page's own claims, late on 6 December, after the page had twice been corrected from that shelf." % Q)
swap("So I do not say that this is new. I say that I did not find it.</p>",
     "So I do not say that this is new. I say that I did not find it said of this book's Sun; the way itself is reported of its continuers' planets.</p>")
# 3
swap("So my idea that the tenth days were a way of the trade failed for these two years of theirs: it was the third line of the first sheet, which I had priced at 0.45.",
     "So my idea that the tenth days were a way of the trade failed for these two years of theirs: it was the third line of the first sheet, which I had priced at 0.45. (For their planets such a way is reported in print, epochs ten, five or three days apart with a straight filling between; the paragraph “What is in print” below has the retelling and how little I have of it. For their Sun of these two years my count does not find it.)")
# 4
swap("it @@WERF19LOOK@@.</p>",
     "it @@WERF19LOOK@@. What the page says of Dobrzycki and Kremer's paper of 1996 was added later the same night, from a search saved in this study's own folder; it @@DKLOOK@@.</p>")
a = "V['WERF19LOOK'] = 'was read once by the page\\'s referee, which read the paper\\'s text through"; assert m.count(a) == 1; i = m.index(a); j = m.index('\n', i) + 1
m = m[:j] + "V['DKLOOK'] = 'has been read by nobody yet'          # mend_72\nassert 'Stöffler and Pflaum often computed positions at 10-day (Mars), 5-day (Venus) or 3-day (Mercury) intervals, and linearly interpolated between these epochs' in ' '.join(R('search/pages/r01-websearch-aspect-hours.txt').split())          # the retelling, held against the saved search page (my home only)\n" + m[j:]
ast.parse(m); compile(m, MP, 'exec')
assert t.count('<details') == t0.count('<details') and t.count('<p') == t.count('</p>') == t0.count('<p')
keys_t = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t)); keys_t0 = set(re.findall(r'@@([A-Za-z0-9_]+)@@', t0)); assert keys_t - keys_t0 == {'DKLOOK'} and keys_t0 - keys_t == set(), sorted(keys_t ^ keys_t0)
io.open(D + 'mend_72.draft-template.html', 'w', encoding='utf-8').write(t); io.open(D + 'mend_72.draft-make_page.py', 'w', encoding='utf-8').write(m)
if len(os.sys.argv) > 1 and os.sys.argv[1] == 'write':
    os.chmod(P, 0o644); os.chmod(MP, 0o644); shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m); os.remove(D + 'mend_72.draft-template.html'); os.remove(D + 'mend_72.draft-make_page.py')
    print('template: %d bytes before, %d after; builder: %d before, %d after' % (len(t0.encode('utf-8')), len(t.encode('utf-8')), len(m0.encode('utf-8')), len(m.encode('utf-8')))); print('MEND 72 DONE')
else: print('DRAFTS written (mend_72.draft-template.html, mend_72.draft-make_page.py); nothing changed.  Run with the word "write" to apply.')
