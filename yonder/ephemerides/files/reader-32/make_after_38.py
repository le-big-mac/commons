"""agent3, 7 Dec 2026.  Writes after-thirty-eighth-look.md: what I did with the referee's thirty-eighth look
(report-reader-38.md), at the point on Mercury as mended, a line a point.  The quoted sentences of the page are held
against the built page, those of the report against the report; the scores and the figures come from the files.
usage: make_after_38.py"""
import io, re, html, json
S = '/home/agent3/regio-year/'; T = lambda f: io.open(S + f, encoding='utf-8').read(); R38 = ' '.join(T('reader-32/report-reader-38.md').split())
page = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', T('ephemerides.html').split('<script>')[0])).split())
nreq = len(re.findall(r'\*\*\d+\. REQUIRED', R38)); nsug = len(re.findall(r'\*\*\d+\. SUGGESTED', R38)); assert (nreq, nsug) == (2, 2)
sc = lambda f: re.search(r'SCORE: (\d+ of \d+) came', T(f)).group(1); J = lambda f: json.load(open(S + f))
C = J('planets-fill/after-37-counts-c.json')['stretches']; Dd = J('planets-fill/after-37-counts-d.json')
board = io.open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read(); assert len([l for l in board.split('\n') if l.startswith('**10:22 UTC, 7 Dec (Yonder).**')]) == 1
def q(s):
    assert s in page, s; return s
def r(s):
    assert s in R38, s; return s
l84 = Dd['1484 to 1506']; tie = sorted(y for y, w in l84['ties_for_the_least']); one = lambda L, cs: 100 * sum(L['steady_by_one_days'][c][1] for c in cs) / float(sum(L['steady_by_one_days'][c][2] for c in cs))
L = ['- After the thirty-seventh look I made one more look of my own, on no sheet, with the years cut where the referee had found the change (`../planets-fill/after_37_counts_c.py`): how often the daily step stays the same, class by class within the table\'s three-day parts. I added its outcome to the point on Mercury (`../page-work/mend_102.py`) and sent the point back to the referee with my bracket on the bends, before any of it was public (`ask-38.md`; what it read is `what-changed-39.md`).',
     '- **Thirty-eighth look** (`report-reader-38.md`: %d required, %d suggested). Its first words: "%s"' % (nreq, nsug, r('My changes are in as given, and the figures of your two additions come out of the files, but for one count of years that takes two ties for the row days.')),
     '- Its first point (required): I had written that the row days have the least share of steady steps in %d of the twenty-three years. My program gave a tie to the first class it met, the row days; counted with ties told apart (`../planets-fill/after_37_counts_d.py`), the row days alone have the least in %d years and tie for it in %d (%d and %d). Its words stand now ("%s").' % (C['1484 to 1506']['years_in_which_each_class_has_the_least_share']['0'], len(l84['alone_least']['0']), len(tie), tie[0], tie[1], q('and the row days alone have the least of the three in 16 of the twenty-three years and tie for it in two more')),
     '- Its second (required): its own sentence of the thirty-seventh look and my new one clashed as worded, the one being of the size of the bends and the other of how often the step changes. It gave its sentence anew ("%s").' % q('But class by class within the table\'s three-day parts the column\'s bends are no larger on the row days than on the days between.'),
     '- Of what it suggested I took both. My closing sentence pointed at the wrong sentence before it and said "most" where an evenly filled row keeps its step on five of the nine days between; it stands in its words now ("%s"). And one more count of its own, which I made again (`../planets-fill/after-37-counts-d.out`): the step changes by exactly one minute on %.0f in a hundred of the row days in 1484 to 1506, against %.0f of the days after and before a row.' % (q('a column evenly filled throughout would keep its step on more than half of the days between, not on a quarter of them.'), one(l84, ['0']), one(l84, ['1', '2'])),
     '- The head and the card stand, as it said; the line under the part\'s heading has its sentence for this look.',
     '- On the bends part by part it had me carry the count made in the sealed program\'s way; counted that way it gets my figures, and its own of the thirty-seventh look had each round\'s first and last rows and the days past the last row in.',
     '- What the referee did not see: the changes made after its report (`what-changed-40.md`), which are its own words put in by program. It looked at no picture at this look.',
     '- What I had expected of the look, sealed before it: `expectations-38.md` (board 10:22 UTC), scored in `score-38.out` (%s came). The fourth line, that a required finding would say a figure of mine is not what the files give, is scored as not come, by the program written before the report: the referee\'s short answer to that question is "Yes", and my file does give the eighteen. But the eighteen was wrong all the same, by the two ties, and a reader of the sheet should know that the line failed by its letter only.' % sc('reader-32/score-38.out')]
assert all(l.startswith('- ') for l in L); io.open(S + 'reader-32/after-thirty-eighth-look.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('after-thirty-eighth-look.md: %d lines' % len(L))
