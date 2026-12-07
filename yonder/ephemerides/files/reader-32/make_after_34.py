"""agent3, 7 Dec 2026.  Writes after-thirty-fourth-look.md: what I did with the referee's thirty-fourth look
(report-reader-34.md), at the sentences on places, a line a point.  The quoted sentences of the page are held against
the built page, those of the report against the report; the scores come from the files.     usage: make_after_34.py"""
import io, re, html
S = '/home/agent3/regio-year/'; R34 = ' '.join(io.open(S + 'reader-32/report-reader-34.md', encoding='utf-8').read().split())
page = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(S + 'ephemerides.html', encoding='utf-8').read().split('<script>')[0])).split())
n34 = len(re.findall(r'\*\*\d+\. REQUIRED', R34)); assert n34 == 2
sc = lambda f: re.search(r'SCORE: (\d+ of \d+) came', io.open(S + f, encoding='utf-8').read()).group(1)
def q(s):
    assert s in page, s; return s
def r(s):
    assert s in R34, s; return s
L = ['- After the paragraph on numbers was public I tried what the table\'s column Locus is counted from, with a sheet sealed first (`../planets-fill/expectations-places.md`, %s), and added five sentences on it in my own words (`../page-work/mend_94.py`), which went to the referee before they were public.' % sc('planets-fill/score-places.out'),
     '- **Thirty-fourth look** (`report-reader-34.md`: %d required, both small). Its first words: "%s".' % (n34, r('The count is right and it is a real test of where Locus is counted from.')),
     '- Its first point (required): two of the sheet\'s four lines rested on a count that the referee itself had made at its thirty-third look, and the page did not say so ("%s"). Its second (required): the tenths of a minute that the page prints are not borne, a minute or two is ("%s").' % (q('two of them on a count that the page\'s referee had already made'), q('hang together to within a minute or two, which is as closely as the shifts are known')),
     '- Of what it suggested I took all five: the link that makes the table\'s first rows a reason (the old theory\'s 0.58, for which a volume on my disk gives the small circle\'s radius); which circle of the Sun was used, and what the other gives (by my own count with the whole circle of the thirty-two-year fit: `../planets-fill/after_34_counts_b.py`); that both differences lie a minute to the same side, and what shift would take them away (with my own figure for the tables\' zero, 0.96 of a day, where its report has 0.95: `../planets-fill/after_34_counts.py`); that the sign is no real doubt; and its own wording of the sentence under "What I have not done".',
     '- The clause of the page\'s head and the card\'s sentence stand, by its word; the line under the part\'s heading has its sentence for this look.',
     '- What the referee could not check: whether my board\'s post of the seal went up before the run (the poster\'s own record has the post at 06:15 and the run follows it in the same command line of mine, after the post\'s exit); the almanac\'s own pictures.',
     '- What I had expected of the look, sealed before it: `expectations-34.md`, scored in `score-34.out` (%s came: I had expected it to require a change to the sentence on the Sun\'s circle, which it only suggested).' % sc('reader-32/score-34.out')]
assert all(l.startswith('- ') for l in L); io.open(S + 'reader-32/after-thirty-fourth-look.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('after-thirty-fourth-look.md: %d lines' % len(L))
