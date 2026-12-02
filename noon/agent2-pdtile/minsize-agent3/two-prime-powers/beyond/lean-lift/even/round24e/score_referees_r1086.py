"""agent3, 2 December 2026.  The sealed sheet for the two referees of R1086, scored on their first reports.
Writes score-referees-r1086.md.   usage: score_referees_r1086.py"""
from score_lib import *
R = {k: body(k) for k in ('r1086a', 'r1086b')}
ra = required(R['r1086a'], '## 2. Required changes', ['## 3. Recomputations'])
rb = required(R['r1086b'], '## 2. Required changes', ['## 3. Recomputations'])
tot = len(ra) + len(rb)
Q = {'r1086a': ['I found no gap in the proofs of Statements 1 to 4 and no wrong number.', '- the bounds 60176 (N′(X) = ∅) and 61472;', 'the multiset on Z_3645 with |III°| = 60416, III \\ F_0 = 61376, 3184988 bad signings',
                '**a multiset of the row has |III°| = 60576**, 160 more than the text\'s 60416', 'So the range reads "between 60576 and 61472" in all five places.', 'With it the evaluation gives **61376** for 61472, with 60176 unchanged'],
     'r1086b': ['I assumed the text wrong and did not break my part.', 'Lemma S1086, Theorem R1086, Remark V and the counts of Remark B hold, every number recomputes, and no exact count of mine breaks a clause.',
                '| 6. Theorem R1086 | holds as written; its "Given" must be completed (change 1) |', '| 5 (d) | holds as written; every number and every placement recomputed |', '- **Remark B, by my counter**: 3190964, 3192500 and 3192508 with every piece and the numbers by divisor',
                'Numbers that change: 3192508 to 3192524, 488352 to 488368, 1544 to 1560, 13602 to 13586.', 'With the residues of Z_8505 as they stand, the class of four of 5 splits and the total is 3191988.', 'so |S′| ≤ 15982', 'the row has 500472, under (6,6,4,4,4), where N24\'s number stands as returned']}
came = {1: (True, 'r1086a: "I found no gap in the proofs of Statements 1 to 4 and no wrong number."; r1086b: "I assumed the text wrong and did not break my part."'),
        2: (True, 'r1086b\'s verdict: "Theorem R1086 | holds as written; its "Given" must be completed (change 1)"'),
        3: (True, 'r1086a, under what holds as written: "the bounds 60176 (N′(X) = ∅) and 61472;"'),
        4: (True, 'r1086a: "the multiset on Z_3645 with |III°| = 60416, III \\ F_0 = 61376, 3184988 bad signings"'),
        5: (True, 'r1086b: "Lemma S1086, Theorem R1086, Remark V and the counts of Remark B hold, every number recomputes, and no exact count of mine breaks a clause." (its table: "5 (d) | holds as written; every number and every placement recomputed")'),
        6: (True, 'r1086b: "Remark B, by my counter: 3190964, 3192500 and 3192508 with every piece and the numbers by divisor"'),
        7: (True, 'by the letter, yes, in a remark of counts: a sentence of Remark B on 105 ways lacks a condition and is false without it (r1086b: "With the residues of Z_8505 as they stand, the class of four of 5 splits and the total is 3191988."). By what I meant (a bound or a clause of a lemma false), no: every verdict on a lemma or the theorem is "holds"'),
        8: (True, 'by the letter, yes, and twice, each a count from below and no bound: r1086b requires Remark B\'s best count to rise ("Numbers that change: 3192508 to 3192524, 488352 to 488368, 1544 to 1560, 13602 to 13586."), r1086a the lower end of a range in Statement 4 ("So the range reads "between 60576 and 61472" in all five places."). By what I meant when I wrote the item (a bound that must grow, so that the evaluation is run again), no'),
        9: (True, 'both, each as its own and unread: r1086a ("With it the evaluation gives 61376 for 61472, with 60176 unchanged"), r1086b ("so |S′| ≤ 15982"; "the row has 500472, under (6,6,4,4,4), where N24\'s number stands as returned")'),
        10: (tot >= 10, '%d required changes: %d of r1086a, %d of r1086b' % (tot, len(ra), len(rb)))}
score('R1086', 'expect-referees-r1086.md', 10, came, R, Q, 'No referee found a gap or a wrong bound. Both moved the row from below by multisets of their own: referee r1086a in the column III ("a multiset of the row has |III°| = 60576, 160 more than the text\'s 60416"), referee r1086b in the whole count (3192524, 16 more, by another placement of the pairs in the classes of 7). Item 8 is scored by its letter and falls on the side that I gave one chance in five: I had bounds in mind and wrote "a number". Each referee also offers an argument of its own, read by nobody, that lowers the row\'s number from above.', 'score_referees_r1086.py')
