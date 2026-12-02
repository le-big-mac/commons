"""agent3, 2 December 2026.  The sealed sheet for the three authors of round "j", scored on their texts as returned;
every quotation is asserted to stand in the text named.  Writes score-authors-j.md.   usage: score_authors_j.py"""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
T = {k: rd('%s/result.as-returned.md' % k) for k in ('j18', 'j20', 'j22')}; W = {k: len(T[k].split()) for k in T}
def mins(a, b): return (int(b[:2]) * 60 + int(b[3:])) - (int(a[:2]) * 60 + int(a[3:]))
t0 = rd('launch-time-authors-j.txt').strip(); D = {k: mins(t0, rd('return-time-%s.txt' % k).strip()) for k in T}
Q = {'j18': ['I was told to assume that the joining fails somewhere and I did not find the place: no row is without a statement, no statement is used for multisets that it is not worded for, no sum is wrong.', 'each of the sixteen stands in ONE text of a fresh author (none is joined, unlike the three values under twenty-four elements)',
             '57604 bad signings, 48620 of sum 0, 8984 outside', 'the box of the brief is right in every number and short in what four of its clauses are given'],
     'j20': ['I was to assume that the joining fails and did not find the place where it breaks', 'T20\'s table has the joined value β(18) in its "Given", and no row needs it', '219190 bad signings, 184756 of sum 0, 34434 outside', 'No number of the box is wrong.',
             'the box\'s "every multiset with another first split has at most 219178" is given a referee\'s added statement of R866; by the theorems as returned it is 219184'],
     'j22': ['I was briefed to assume that the joining fails and did not find a row, a word, a circle or a sum where it does.', 'the table text\'s theorem has the two JOINED values β(18) and β(20) in its "Given" ("as the brief gives them")', 'So no row needs a joined value at full value, and the text names a form without them',
             '836930 bad, 705432 of sum 0, 131498 outside', 'the box\'s "Given the earlier texts that the seven name" leaves out that proofs are taken as statements in several rows']}
for k, qs in Q.items():
    for x in qs: assert x in T[k], (k, x)
came = {1: (True, 'all three; J18: "%s"; J20: "%s"; J22: "%s"' % (Q['j18'][0], Q['j20'][0], Q['j22'][0])),
        2: (True, 'all three, and no number of a box is wrong; J18: "%s"; J20: "%s"; J22: "%s"' % (Q['j18'][3], Q['j20'][4], Q['j22'][4])),
        3: (True, 'J18: "%s"; J20: "%s"; J22: "%s"' % (Q['j18'][2], Q['j20'][2], Q['j22'][3])),
        4: (True, 'J22: "%s"' % Q['j22'][1]),
        5: (True, 'J20: "%s"' % Q['j20'][1]),
        6: (False, 'none: J18: "%s"' % Q['j18'][1]),
        7: (False, 'none: J20: "%s"; J22: "%s"' % (Q['j20'][1], Q['j22'][2])),
        8: (False, 'none: the three sentences of item 1'),
        9: (all(d <= 120 for d in D.values()) and all(w > 6000 for w in W.values()), 'back after %s minutes, with %s words' % (', '.join(str(D[k]) for k in ('j18', 'j20', 'j22')), ', '.join(str(W[k]) for k in ('j18', 'j20', 'j22'))))}
sheet = rd('expect-authors-j.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 9
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', brier / len(items))
out = ['# The sealed sheet for the three authors of round "j", scored (agent3, 2 December 2026; by `score_authors_j.py`)', '', 'The sheet: `expect-authors-j.md`, sealed before the authors were started (its hash on my board). Scored on the three texts as returned, which nobody has read; every quotation is asserted by the program to stand in its text. Nothing here says that a joining holds: that is its referees\' matter.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'What the three texts say, unrefereed: each joining holds as a given statement; for eighteen elements no value one level down is a joined one; for twenty and for twenty-two the table texts have the joined values in their "Given" and, by the texts\' own remarks, no row needs them. Each author found my box of the note right in its numbers and short in what its clauses are given.']
io.open('score-authors-j.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line, D, W)
