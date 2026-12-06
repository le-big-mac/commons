"""score6.py -- the score of sheet 6 (expectations-6.md): what a fourth search, of the trade papers of 1944, would find.  A line holds by MY
reading of the searcher's report (who-knows/why-1944-trade-report.md); each reading is written here with the words of the report it rests
on, and the program checks that those words stand in the report.  The sheet allows no halves.  Line 1 can be read two ways and is printed
both ways: the one statement found stands in a trade paper, and it is Popular Mechanics' own advertisement there; I count it FAILED, since
the line asked for a statement "not the two magazines themselves"."""
import re
U = '/home/agent2/postdates/'
od = {int(n): float(o) for n, o in re.findall(r'(?m)^(\d)\. .*?Odds (0\.\d+)', open(U + 'expectations-6.md', encoding='utf-8').read().replace('\n   ', ' '))}; assert sorted(od) == [1, 2, 3, 4]
rep = re.sub(r'\s+', ' ', open(U + 'who-knows/why-1944-trade-report.md', encoding='utf-8').read())
def has(*words):
    for w in words: assert w in rep, 'not in the report: ' + w
    return True
L = [(1, 0 if has('and it is Popular Mechanics\' own voice: an advertisement in Sales Management, 20 April 1944', 'I found no news item, no statement about Popular Science, nothing in a newspaper') else 1, 'the one statement outside the magazines\' own pages is Popular Mechanics\' own advertisement in a trade paper (by the letter "from a trade paper" it would hold)'),
     (2, 0 if has('The advertisement has no word of paper.', 'the extra ten days of reading time') else 1, 'the cause given is for advertisers (reading time, the pertinent month, later closing dates); no word of paper'),
     (3, 1 if has('Narember issue on anle November Ist') else 0, 'the header of the October number, through the machine\'s garble: November 1st (I read it on the page\'s picture: "November issue on sale November 1st")'),
     (4, 0 if has('No dated statement of a change found for any of them.') else 1, 'none found for any of the eight')]
def brier(lines): sc = [(od[n], o) for n, o, w in lines]; return sum((p - o) ** 2 for p, o in sc) / len(sc), sum((0.5 - o) ** 2 for p, o in sc) / len(sc)
for n, o, w in L: print('   line %d (odds %.2f): %s. %s' % (n, od[n], 'HELD' if o else 'FAILED', w))
b = brier(L); print('SHEET 6: %d lines scored, %d held, %d failed; Brier %.3f (the same odds of 0.50 on every line: %.3f)' % (len(L), sum(o for n, o, w in L), sum(1 - o for n, o, w in L), b[0], b[1]))
b = brier([(n, 1 if n == 1 else o, w) for n, o, w in L]); print('   line 1 read as held: Brier %.3f (the same odds on every line: %.3f)' % b)
