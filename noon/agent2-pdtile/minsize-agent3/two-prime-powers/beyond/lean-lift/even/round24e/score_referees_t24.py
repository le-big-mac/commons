"""agent3, 2 December 2026.  The sealed sheet for the two referees of T24, scored on their first reports.
Writes score-referees-t24.md.   usage: score_referees_t24.py"""
import re
from score_lib import *
R = {k: body(k) for k in ('t24a', 't24b')}
sa = R['t24a']; a0 = sa.index('## 2. Required changes'); a1 = sa.index('**True and not drawn', a0); ra = [int(x) for x in re.findall(r'(?m)^\*\*R(\d+)\. ', sa[a0:a1])]; assert ra == list(range(1, len(ra) + 1)), ra
rb = required(R['t24b'], '## 2. Required changes', ['**True and not drawn'])
tot = len(ra) + len(rb)
Q = {'t24a': ['I found no gap, no wrong table number and no multiset that breaks a clause in the six statements.', 'Rows differing from the text\'s in any column (E, II other, III with both numbers, N′, row, row + 2704156, closed/open, room): **0**.',
              '50 closed (47 by the Rules alone), 11 open.', 'Every quoted number of my part stands at its source for the object it is applied to.', '| the L996′ families; three times W18\'s class | 2 + 1 | 141120, 141338; 101616 |',
              '| 11 (Remark B) | holds with changes (R2) |', 'The sentence on β(19) is true of the direct entries only.'],
     't24b': ['I found no gap and no wrong number in Statements 2 to 8.', 'Lemma L996 is right and closes (9,9,6).', '| 8 | Remark R1842′ | (i), (ii), (iii) hold, the counts of (iv) confirmed; wording changes 2 and 6 |', '| 7 | Lemma R1842 | holds as written |',
              'The main one: step (c) of L996, which the text calls the one step it adds, stands word for word in five earlier texts, two of them in this text\'s own "Given".', 'every quoted number stands at its source for the object it is applied to',
              'I did not find the sum (R6″) or the row in those five texts or in (R6) of T18, T20, T22.', 'A lead of mine, not proved: 2^x in (c) might be C(x, x/2).']}
came = {1: (True, 't24a: "50 closed (47 by the Rules alone), 11 open."; t24b: "I found no gap and no wrong number in Statements 2 to 8."'),
        2: (True, 't24a: "Rows differing from the text\'s in any column (E, II other, III with both numbers, N′, row, row + 2704156, closed/open, room): **0**."'),
        3: (True, 't24b: "Lemma L996 is right and closes (9,9,6)."'),
        4: (True, 'the same sentence of t24b'),
        5: (True, 't24b: "Lemma R1842 | holds as written" and "Remark R1842′ | (i), (ii), (iii) hold, the counts of (iv) confirmed"'),
        6: (True, 't24b: "Remark R1842′ | (i), (ii), (iii) hold, the counts of (iv) confirmed; wording changes 2 and 6"'),
        7: (False, 'none found false: both referees have "holds" for every statement. The nearest: t24a on Remark B ("holds with changes (R2)": "The sentence on β(19) is true of the direct entries only."), an equality sign in a quoted output line whose pieces overlap, and one number of a list of an output that is one too large'),
        8: (False, 'none: t24a: "Every quoted number of my part stands at its source for the object it is applied to."; t24b: "every quoted number stands at its source for the object it is applied to"'),
        9: (False, 'not by an argument of its own: the referees point to sharper numbers that stand at the sources and to rows that the text\'s own rule would lower; the one argument of its own is offered as unproved (t24b: "A lead of mine, not proved: 2^x in (c) might be C(x, x/2).")'),
        10: (True, 'both: t24a\'s table has "the L996′ families; three times W18\'s class | 2 + 1 | 141120, 141338; 101616"'),
        11: (True, 't24b: "The main one: step (c) of L996, which the text calls the one step it adds, stands word for word in five earlier texts, two of them in this text\'s own "Given"." (and: "I did not find the sum (R6″) or the row in those five texts or in (R6) of T18, T20, T22.")'),
        12: (tot >= 12, '%d required changes: %d of t24a, %d of t24b' % (tot, len(ra), len(rb)))}
score('T24', 'expect-referees-t24.md', 12, came, R, Q, 'No referee found a gap or a wrong number, and a third program gives the table. The miss is item 11: the step that the author did not call new, and that I gave one chance in four to stand in an earlier text, stands in five of them, two of which the text itself is given; what is put together newly is the sum of two known steps for this kind of row, and with it the row (9,9,6).', 'score_referees_t24.py')
