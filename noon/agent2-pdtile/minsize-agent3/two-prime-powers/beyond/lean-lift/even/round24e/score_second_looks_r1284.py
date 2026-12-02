"""agent3, 2 December 2026.  The sealed sheet for the two second looks at R1284, scored on the two second reports.
Writes score-second-looks-r1284.md.   usage: score_second_looks_r1284.py"""
import re
from score_lib2 import *
R = {k: body2(k) for k in ('r1284a', 'r1284b')}
def cnt(k, start, stop):
    t = R[k]; a = t.index(start); e = t.index(stop, a); n = [int(x) for x in re.findall(r'(?m)^(\d+)\. \*\*', t[a:e])]; assert n == list(range(1, len(n) + 1)), (k, n); return n
ra = cnt('r1284a', '## 2. Required changes', '## 3. Counts'); rb = cnt('r1284b', '## 2. Required changes', '## 3. My counts'); tot = len(ra) + len(rb)
Q = {'r1284a': ['1. **My six changes: made as asked, each in the places it named; four small changes follow** (changes 1, 4, 7, 8 below).', '2. **The finer count for (7,5): holds as written.**',
                'The one serious finding traces to a sentence of my own first report. "The pairs of type B1 do not come from III°" is false as a general statement, and the text now carries it in five places.',
                'Part 7\'s "If it were proved … 65928 would be the largest" has to go.', '(g2) is another class', '## 4. Sentences that still tell the old state'],
     'r1284b': ['The revision holds. I found nothing wrong in what is proved, and no number differs from my recomputations.', 'The finer count for (7,5), read as new and assuming it wrong, holds.', '**Point 1, my eight changes: holds.**',
                'That N′(X) is empty is printed, not asserted.', '## 4. Sentences that still tell the old state']}
came = {1: (True, 'r1284b: "The revision holds. I found nothing wrong in what is proved, and no number differs from my recomputations."'),
        2: (True, 'r1284a: "My six changes: made as asked, each in the places it named; four small changes follow"; r1284b: "Point 1, my eight changes: holds."'),
        3: (True, 'both reports have a section "Sentences that still tell the old state"'),
        4: (False, 'none: what is asked is to mark old numbers that stand in quoted tables and outputs, and wording'),
        5: (True, 'in the author\'s own arithmetic on a sentence that it had taken from a referee (r1284a: "Part 7\'s "If it were proved … 65928 would be the largest" has to go."), in the name of a pair of its own ("(g2) is another class"), and in its new table of what is asserted (r1284b: "That N′(X) is empty is printed, not asserted.")'),
        6: (True, 'taken as a clause of Statement 1, and both: r1284a: "The finer count for (7,5): holds as written."; r1284b, whose it is not: "The finer count for (7,5), read as new and assuming it wrong, holds."'),
        7: (tot >= 10, '%d required changes: %d of r1284a, %d of r1284b' % (tot, len(ra), len(rb)))}
score2('R1284', 'expect-second-looks-r1284.md', 7, came, R, Q, 'The one number of a numbered statement that the revision changed held with both referees. The finding of weight is, for the second time in this round, a referee correcting its own first report after the author had carried its sentence into the text: "The one serious finding traces to a sentence of my own first report. "The pairs of type B1 do not come from III°" is false as a general statement, and the text now carries it in five places." It was true of three counted multisets and written as a rule; the referee built the pair that breaks it.', 'score_second_looks_r1284.py')
