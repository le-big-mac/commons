"""agent3, 2 December 2026.  The sealed sheet for the two referees of R1266, scored on their first reports.
Writes score-referees-r1266.md.   usage: score_referees_r1266.py"""
from score_lib import *
R = {k: body(k) for k in ('r1266a', 'r1266b')}
ra = required(R['r1266a'], '## 2. Required changes', ['**True and not drawn'])
rb = required(R['r1266b'], '## 2. Required changes', ['**Offered, not required.**'])
tot = len(ra) + len(rb)
Q = {'r1266a': ['I found no gap and no wrong number in the four statements.', 'No number of a statement changes.', '| 4. Lemma III1266 | **Holds, with changes of wording** (changes 1, 3, 4 below); 64096 and 63776 stand. |',
                'all 38 numbers equal; 64096 only for (4,4,4); 63776 the largest otherwise, at (8,2,2).', '**Statement 4 and its proof: "the cases that carry the lemma are done by hand" is not so.**',
                '**The eighteen triples of Lemma L12 (1)**, from the sources, by `tab12.py`: 0 differ.', '**Part 5, the credit for o\\*.**', '*63776 for (8,2,2) is attained.*'],
     'r1266b': ['Briefed to assume the text wrong, I did not break my part.', 'Lemma S1266, Theorem R1266 and Remark B hold, every number recomputes to the text\'s value, and no exact count of mine exceeds a bound.',
                '**(b)** holds, and it is a right reading of T18 (the author\'s first doubt).', 'My own counter gives 3196516 bad signings on Z_467775, 492360 outside F_0 = 392480 + 7232 + 64096 + 28552, the four pieces pairwise disjoint.',
                'One of the six, `pairs25`, is the multiset of pairs itself, a control.', 'With it |S′| ≤ 10816 (9088) there, and the largest sum of the theorem would be 499496, at (10,4,4,4,2).', '**Credit, Remark B and part 5.**',
                '## 2. Required changes (none changes a statement\'s mathematics or the row\'s number)']}
came = {1: (True, 'r1266a: "I found no gap and no wrong number in the four statements."; r1266b: "Briefed to assume the text wrong, I did not break my part."'),
        2: (True, 'r1266a: "No number of a statement changes."; r1266b heads its changes "none changes a statement\'s mathematics or the row\'s number"'),
        3: (True, 'r1266a\'s verdict: "Holds, with changes of wording (changes 1, 3, 4 below); 64096 and 63776 stand."'),
        4: (True, 'r1266a, by a program of its own written from the two statements: "all 38 numbers equal; 64096 only for (4,4,4); 63776 the largest otherwise, at (8,2,2)."'),
        5: (True, 'r1266b: "(b) holds, and it is a right reading of T18 (the author\'s first doubt)."'),
        6: (True, 'r1266b: "My own counter gives 3196516 bad signings on Z_467775, 492360 outside F_0 = 392480 + 7232 + 64096 + 28552, the four pieces pairwise disjoint."'),
        7: (True, 'by the letter, yes: two sentences that stand inside numbered statements are found untrue, neither of them a bound or a count of signings. In Statement 4 the parenthesis on how the lemma is proved (r1266a: "Statement 4 and its proof: "the cases that carry the lemma are done by hand" is not so."), in Remark B the count of the author\'s own runs (r1266b: "One of the six, `pairs25`, is the multiset of pairs itself, a control."). By what I meant when I wrote the item (a clause of the mathematics false by a multiset, a count or an argument), no: r1266b: "Lemma S1266, Theorem R1266 and Remark B hold, every number recomputes to the text\'s value, and no exact count of mine exceeds a bound."'),
        8: (False, 'none: r1266a: "The eighteen triples of Lemma L12 (1), from the sources, by `tab12.py`: 0 differ."'),
        9: (True, 'offered, r1266b\'s own argument for the two lists that need the lemma (read by nobody): "With it |S′| ≤ 10816 (9088) there, and the largest sum of the theorem would be 499496, at (10,4,4,4,2)."'),
        10: (True, 'both: r1266a\'s change 5 ("Part 5, the credit for o\\*."), r1266b\'s change 6 ("Credit, Remark B and part 5.")'),
        11: (tot >= 10, '%d required changes: %d of r1266a, %d of r1266b' % (tot, len(ra), len(rb)))}
score('R1266', 'expect-referees-r1266.md', 11, came, R, Q, 'No referee found a gap or a wrong number; both recomputed every number of their parts by programs of their own. What they require is wording about what is by hand and what the author\'s programs assert, the standing of four numbers that the text takes from N24, a "Given" line, two "not met" that referee r1266a met by counts of its own (so that 63776 for the first split (8,2,2) of the class of twelve is attained: "*63776 for (8,2,2) is attained.*"), and credits. Item 7 had even odds and is scored by its letter; the sentence beside it says what the letter caught.', 'score_referees_r1266.py')
