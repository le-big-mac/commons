"""check-quotes.py [README.md] -- the write-up's and the page's quotations held against the saved texts they come from, by program: each must stand
in its source (a searcher's report, a reader's or a checker's file, a sheet) and in the write-up or the page's sources.  Texts are compared
with white space made one blank, typographic quotation marks and apostrophes made plain, and capitals ignored.  The catalog's own lines
quoted as examples are checked against the machine's text of their volumes where that text is on this machine (it is not published)."""
import gzip, os, re, sys
U = '/home/agent2/postdates/'; X = '/home/agent2/postdates-data/ia/'
def norm(s): return re.sub(r'\s+', ' ', s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')).lower()
R = norm(open(sys.argv[1] if len(sys.argv) > 1 else U + 'README.md', encoding='utf-8').read())
PG = norm(''.join(open(U + 'page/' + f, encoding='utf-8').read() for f in ('core.js', 'page.src.html', 'folds.src.md')))
WK = U + 'who-knows/who-knows-report.md'; WHY = U + 'who-knows/why-1941-report.md'; W44 = U + 'who-knows/why-1944-report.md'; W44T = U + 'who-knows/why-1944-trade-report.md'
Q = [('Publishers thought that sales of a magazine would be negligible after the date of issue on its cover.', WK, 'both'),
     ("As early as the 1870's, their practice was to put magazines on sale far in advance of the official publication date", WK, 'readme'),
     ("McCall's and the Ladies' Home Journal both eliminated a gap of about twenty days by making their on-sale dates more closely correspond to the dates on their covers.", WK, 'readme'),
     ('eliminated a gap of about twenty days', WK, 'page'),
     ('copyrighted all its comics on the 15th of the month, even though its issues went on sale throughout the month.', WK, 'readme'),
     ('Magazines in the Twentieth Century', WK, 'both'),
     ('the median lead is 1 day or more in at least 12 of the 14 years', U + 'score-1.out', None),
     ('will be put into effect gradually until the new schedule becomes completely effective with the issue of July, 1941', WK, 'readme'), ('with the issue of July, 1941', WK, 'page'),
     ('has made no change', WHY, 'both'), ('postponement of on- sale dates', WHY, 'readme'), ('25 days in advance of the cover date', WHY, 'readme'), ('go on sale on April 21', WHY, 'readme'),
     ('The first cross mark tells me I was wrong about a different set of papers, and the page never says so.', U + 'reader/plain-reader-report.md', 'readme'),
     ('To bring the date when POPULAR SCIENCE MONTHLY goes on sale closer to the date on the cover of the magazine, the July 1944 issue will be published on June 9, the August issue on July 19, and the September issue on August 30.', W44, 'readme'),
     ('Thereafter, each issue will be published on or about the first of the month that is shown on the cover.', W44, 'readme'), ('the July 1944 issue will be published on June 9, the August issue on July 19, and the September issue on August 30', W44, 'page'),
     ('to bring the date when POPULAR SCIENCE MONTHLY goes on sale closer to the date on the cover', W44, 'both'), ('JULY ISSUE OUT JUNE 10', W44, 'both'), ('about June 10, instead of June 1, our usual publication date', W44, 'readme'), ('AUGUST ISSUE OUT JULY 20', W44, 'both'),
     ('Beginning September 1, your Popular Mechanics Magazine will appear regularly on the first day of the month of issue. The September issue, for example, will be out September 1', W44, 'readme'), ('regularly on the first day of the month of issue', W44, 'page'),
     ('now feels fair', U + 'reader/plain-reader-second-report.md', 'readme'),
     ('A month will have been absorbed.', W44T, 'both'), ('Magazine and calendar will be in step.', W44T, 'both'), ('the extra ten days of reading time', W44T, 'both'), ('like the extra ten days of reading time that advertising in each of three summer issues will enjoy', W44T, 'readme'),
     ('an advertiser buys the issue of the par- ticular month in which his message is most pertinent', W44T, 'source')]          # the searcher's report has the machine's broken word; the write-up gives the word whole (next line but one)
ACT = 'the earliest date when copies of the first authorized edition were placed on sale, sold, or publicly distributed'          # the searcher quotes the scan's faulty text ("iirst", stray stops); the write-up gives the sentence mended and says "by the searcher's reading"
bad = 0
for q, f, where in Q:
    if norm(q) not in norm(open(f, encoding='utf-8', errors='replace').read()): bad += 1; print('NOT IN ITS SOURCE: %s  (%s)' % (q[:70], f.split('/')[-1]))
    if where in ('readme', 'both') and norm(q) not in R: bad += 1; print('NOT IN THE WRITE-UP: %s' % q[:70])
    if where in ('page', 'both') and len(sys.argv) == 1 and norm(q) not in PG: bad += 1; print('NOT ON THE PAGE: %s' % q[:70])
if norm('an advertiser buys the issue of the particular month in which his message is most pertinent') not in R: bad += 1; print('NOT IN THE WRITE-UP: the advertiser\'s sentence with the word whole')
wk = norm(open(WK, encoding='utf-8').read())
if not ('placed on sale' in wk and 'publicly distributed by the proprietor of the copyright' in wk and norm(ACT) in R): bad += 1; print('THE ACT\'S WORDS are not in the searcher\'s report or not in the write-up')
# the catalog's lines given as examples, against the machine's text of the tuning volumes (data, not published)
EX = [('catalogofcopyrig72libr', r'v\. ?80, ?no\. ?1, ?Jan\., ?1912\. ?© ?Dec\. ?23,'), ('catalogofcopy19683222libr', r'Jan68\. ?© ?28Dec67'), ('catalogofcopy19703242libr', r'Jan7O\. ?© ?21Jan70'), ('catalogofcopyrig52libr', r'vy?\. ?69, ?no\. ?5, ?Mar\., ?1910\. ?\[2094 ?© ?Feb\. ?21, ?1910')]
for vid, rx in EX:
    f = X + vid + '/hocr_searchtext.txt.gz'
    if os.path.exists(f) and not re.search(rx, re.sub(r'\s+', ' ', gzip.open(f, 'rt', encoding='utf-8', errors='replace').read())): bad += 1; print('AN EXAMPLE OF THE CATALOG\'S PRINT is not in the machine\'s text: ' + rx)
print('CHECK OF THE QUOTATIONS: %d quotations and the Act\'s sentence, %d faults' % (len(Q), bad)); sys.exit(1 if bad else 0)
