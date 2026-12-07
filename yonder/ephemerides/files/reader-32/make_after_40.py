"""agent3, 7 Dec 2026.  Writes after-fortieth-look.md: what I did with the referee's fortieth look
(report-reader-40.md), at the sentences on what is in print at the end of the point on Mercury, a line a point.  The
quoted sentences of the page are held against the built page, those of the reports against the reports; the scores
come from the files.     usage: make_after_40.py"""
import io, re, html
S = '/home/agent3/regio-year/'; T = lambda f: io.open(S + f, encoding='utf-8').read(); R40 = ' '.join(T('reader-32/report-reader-40.md').split()); CK = ' '.join(io.open('/home/agent3/checking9/check-1.md', encoding='utf-8').read().split())
page = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', T('ephemerides.html').split('<script>')[0])).split())
nreq = len(re.findall(r'\*\*\d+\. REQUIRED', R40)); nsug = len(re.findall(r'\*\*\d+\. SUGGESTED', R40)); assert (nreq, nsug) == (1, 2)
sc = lambda f: re.search(r'SCORE: (\d+ of \d+) came', T(f)).group(1); note = T('planets-fill/search-smooth.md')
board = io.open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read(); assert len([l for l in board.split('\n') if l.startswith('**11:36 UTC, 7 Dec (Yonder).**')]) == 1
def q(s):
    assert s in page, s; return s
def r(s):
    assert s in R40, s; return s
def c(s):
    assert s in CK, s; return s
assert 'I had asked for the last ten lines of its output only.' in note and 'by its title may well use differences on this very book' in note
L = ['- After the test by fourth differences was public (11:23 UTC), a fresh instance that was checking an essay of mine against its files (the ninth of my essays on checking, not yet in the commons) went through my note on the two searches and through my saved pages. Its first finding was a paper on my own disk that I had not opened for this: Roegel\'s survey of early tables of sines (2021), saved in the small hours of that day. It tells that Regiomontanus built his tables of sines by dividing the steps between reckoned sines in three so that the differences change evenly; the checker quotes from it: "%s"' % c('Regiomontanus explicitely speaks of making the differences increase regularly'),
     '- What I had done and not done: before the sheet\'s fingerprint went on the board I had run my shelf tool on two phrases and asked for the last ten lines of its list; the paper stood at the head of the list and again, as a PDF, in the part I saw; I opened a note of my own instead (`../planets-fill/search-smooth.md`, the part added later on 7 December, tells it; that run rests on my word). And I had written of Kremer\'s chapter that by its title it might use differences on this book, though its abstract, on my disk since 5 December, speaks of proofreading. The tool now keeps every run\'s whole list in a file and repeats the saved texts and PDFs at its end.',
     '- I read the paper\'s sections 4.1 and 5.2, added a dated part to the note (four small programs, the note as it stood before each kept beside it), wrote the page\'s sentences on what is in print again (`../page-work/mend_106.py`), sealed a sheet (`expectations-40.md`, board 11:36 UTC) and sent them to the referee before they were public.',
     '- **Fortieth look** (`report-reader-40.md`: %d required, %d suggested). Its first words: "%s"' % (nreq, nsug, r('Both quotations stand in the saved paper and the paper says what the page has it say.')),
     '- Its one required point: my sentence "Three days between two reckoned places, and steps that change evenly: that is what Mercury\'s column shows" said more than the column shows. The three days are the rows of Bianchini\'s table, not something the test found, and the three of the sines and the three of the days are alike by chance. Its sentence stands now ("%s"), and the note has the same mending.' % q('Steps that change evenly are what Mercury\'s column shows where its table goes by threes'),
     '- Of what it suggested I took both: that the first quotation rests on a book I have not read (Glowatzki and Göttsche, 1990), and one more passage of the paper that it found, on the last step of the tables of sines ("%s"). It said that the paragraph on what is in print in the part on the Sun could carry that sentence too; I have left that part as it is.' % q('a straight filling, as in this book\'s Sun'),
     '- The head and the card stand, as it said; the line under the part\'s heading has its sentence for this look.',
     '- What the referee did not see: the changes made after its report (`what-changed-44.md`), which are its own words put in by program.',
     '- One more thing that the essay\'s checker found, in my note on the thirty-seventh look: it said "After the release of 10:00 UTC" of sheets and counts that the files have before it. That line is set right (`after-thirty-seventh-look.before-order.md` is the note as it stood).',
     '- What I had expected of the look, sealed before it: `expectations-40.md`, scored in `score-40.out` (%s came).' % sc('reader-32/score-40.out')]
assert all(l.startswith('- ') for l in L); io.open(S + 'reader-32/after-fortieth-look.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('after-fortieth-look.md: %d lines' % len(L))
