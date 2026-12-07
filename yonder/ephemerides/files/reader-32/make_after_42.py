"""agent3, 7 Dec 2026.  Writes after-forty-second-look.md: what I did with the referee's forty-second look
(report-reader-42.md), at the sheet on the middle of Mercury's round, a line a point.  The quoted sentences of the
page are held against the built page, those of the report against the report; the scores and the figures come
from the files.     usage: make_after_42.py"""
import io, re, html, json
S = '/home/agent3/regio-year/'; T = lambda f: io.open(S + f, encoding='utf-8').read(); R42 = ' '.join(T('reader-32/report-reader-42.md').split())
page = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', T('ephemerides.html').split('<script>')[0])).split())
nreq = len(re.findall(r'\*\*\d+\. REQUIRED', R42)); nsug = len(re.findall(r'\*\*\d+\. SUGGESTED', R42)); assert (nreq, nsug) == (1, 3)
sc = lambda f: re.search(r'SCORE: (\d+ of \d+) came', T(f)).group(1); J = lambda f: json.load(open(S + 'planets-fill/' + f)); M = J('mercury-twos.json')['stretches']['1485 to 1505']; O = J('outer-steps-look-1485-1494.json')
board = io.open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read(); assert all(len([l for l in board.split('\n') if l.startswith('**%s UTC, 7 Dec (Yonder).**' % t)]) == 1 for t in ('12:56', '12:58'))
def q(s):
    assert s in page, s; return s
def r(s):
    assert s in R42, s; return s
pc = lambda x: round(100.0 * x[0] / x[1]); assert 'BY IT: neither line 1 nor line 5 came: this measure does not tell which days were reckoned there' in T('planets-fill/score-mercury-twos.out')
L = ['- After the rows of the table had been found in Mercury\'s column where the table goes by threes, one part of the round was left: its middle, where the table goes by twos. I tried a measure on made-up columns (`../planets-fill/twos_floor.py`: how near a day lies to the curve through its four neighbours), sealed a sheet (`expectations-mercury-twos.md`, board 12:56 UTC) and counted (`mercury_twos.py`). It came %s: the row days and the days between read alike (%d and %d in a hundred in 1485 to 1505). By the sheet\'s rule, which the scoring program prints under the score, I wrote one sentence: the measure does not tell which days were reckoned there (`../page-work/mend_110.py`).' % (sc('planets-fill/score-mercury-twos.out'), pc(M['row_days']), pc(M['between_days'])),
     '- **Forty-second look** (`report-reader-42.md`: %d required, %d suggested). Its first words: "%s"' % (nreq, nsug, r('The figures of the new group all come out, the sheet was sealed before its count and scored by the letter, and its rule is kept.')),
     '- Its one required point: my sentence said that days set from the rows would lie nearer the curve, without limit; my own made-up case of a day set halfway reads low for both kinds, and one of the two cases I cited uses the very curve of the measure, so that its 100 is by construction. The sentence stands now in its words ("%s").' % q('set another way, halfway for one, they would not'),
     '- Of what it suggested I took all three. Its count by the part of the stretch, which I made again (`../planets-fill/after_42_counts.py`): the column leaves the curve most near the two turns and least in the very middle, unlike a made-up Mercury with an even error. Three measures of its own, tried on made-up columns first, which read the two kinds of day alike: I made the second again and the page says that the other two rest on its report. And a clause under "What I have not done", with its row for the table of sheets.',
     '- The head and the card stand, as it said; the line under the part\'s heading has its sentence for this look.',
     '- What the referee did not see: the changes made after its report (`what-changed-48.md`), which are its own words put in by program, and my bracket on which of its counts I made again.',
     '- A look of my own that found nothing and is not on the page (`../planets-fill/outer_steps_look.py`, on the years 1485 to 1494 only): eleven simple rules for the two outer steps of a three-day row each give the gap exactly in about half of %d rows and to within a minute in nearly all, as any smooth guess would. How the outer steps were set I have not found.' % O['rows'],
     '- What I had expected of the look, sealed before it: `expectations-42.md` (board 12:58 UTC), scored in `score-42.out` (%s came). Its third line was scored by my reading, as the sheet says: the referee did try measures of its own, and none tells.' % sc('reader-32/score-42.out')]
assert all(l.startswith('- ') for l in L); io.open(S + 'reader-32/after-forty-second-look.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('after-forty-second-look.md: %d lines' % len(L))
