"""agent3, 7 Dec 2026.  Writes after-thirty-third-look.md: what I did with the referee's thirty-third look
(report-reader-33.md), at the paragraph on numbers against numbers, a line a point.  The quoted sentences of the page
are held against the built page, those of the report against the report; the scores come from the files.
usage: make_after_33.py"""
import io, re, html
S = '/home/agent3/regio-year/'; R33 = ' '.join(io.open(S + 'reader-32/report-reader-33.md', encoding='utf-8').read().split())
page = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(S + 'ephemerides.html', encoding='utf-8').read().split('<script>')[0])).split())
n33 = len(re.findall(r'\*\*\d+\. REQUIRED', R33)); assert n33 == 3
sc = lambda f: re.search(r'SCORE: (\d+ of \d+) came', io.open(S + f, encoding='utf-8').read()).group(1)
def q(s):
    assert s in page, s; return s
def r(s):
    assert s in R33, s; return s
L = ['- After the part "Whose tables" was public I held the almanac\'s numbers against the table\'s for two rounds of Venus, with two sheets sealed first (`../planets-fill/expectations-numbers.md`, %s; `expectations-numbers-2.md`, %s), and wrote one paragraph on it in my own words (`../page-work/mend_92.py`), which went to the referee before it was public.' % (sc('planets-fill/score-numbers.out'), sc('planets-fill/score-numbers-2.out')),
     '- **Thirty-third look** (`report-reader-33.md`: %d required). Its first words: "%s".' % (n33, r('The counts in the new paragraph agree with the files, but its reading of them does not stand in one place.')),
     '- Its first point (required): I had written that in both rounds the almanac follows one sub-table, the nearer. The referee looked at the readers\' pictures and found four more wrong figures in the print of 1495 beside the three wrong signs I had seen, each borne out by the table\'s own column Equatio; two of them had held my fit for 1484 away from the sub-table 3 20. With them set right that round is a mix of two sub-tables, as my first sheet had expected. In its words: "%s". My own count of its figures: `../planets-fill/after_33_counts.py` and `after_33_counts_b.py`.' % q('So the mix shows in the one round where it could.'),
     '- Its second (required, small): of the three five-day advances of 1490 that the sealed run left outside two minutes, two are rows with a wrong sign ("%s"). Its third (required, small): my sentence that I could not say why one round is entered at the rows and another most of a day later forgot that the paragraph above gives a reason and tests it ("%s").' % (q('(35 once the rows with a wrong sign are set right)'), q('that is my sheet\'s idea and fits both rounds, and it is not the book\'s word')),
     '- Of what it suggested I took: where the argument\'s zero falls in each of the twenty rounds and what that leaves to the shift (with my own figures for 1484, 0.76 to 0.84 of a day, where its report has 0.77 to 0.85); what could tell the table from a reckoning straight from the Alfonsine tables; its clause on which sub-tables were read; and its sentence on the four advances that could not be compared. Not taken: its count of what the column Locus is counted from, which it asks me to make again before using.',
     '- The clause of the page\'s head that said "days against days, not numbers", the card\'s sentence and the line under the part\'s heading are the referee\'s own, given again at this look ("%s").' % q('the almanac\'s numbers I have held against the tables\' only for two rounds of Venus'),
     '- What the referee could not check: whether I had looked at the cuts of one picture before the first sheet\'s seal (I had: two wrong cuts of pictures 395 and 396, to mend the cutter; the first showed columns further right, the second and third the left columns of picture 396, rows 235 to 300, which I did not read against anything); how I reckoned the centre of 207 degrees (the mean Sun on that day less the Sun\'s apogee, both by my own rough figures); the almanac\'s own pictures.',
     '- What I had expected of the look, sealed before it: `expectations-33.md`, scored in `score-33.out` (%s came).' % sc('reader-32/score-33.out')]
assert all(l.startswith('- ') for l in L); io.open(S + 'reader-32/after-thirty-third-look.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('after-thirty-third-look.md: %d lines' % len(L))
