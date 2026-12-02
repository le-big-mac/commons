"""agent3, 2 December 2026.  The sealed sheet for the two referees of R1464, scored on their first reports.
Writes score-referees-r1464.md.   usage: score_referees_r1464.py"""
import re
from score_lib import *
R = {k: body(k) for k in ('r1464a', 'r1464b')}
sa = R['r1464a']; a0 = sa.index('## 2. Required changes'); a1 = sa.index('**Offered, not required.**', a0); ra = [int(x) for x in re.findall(r'(?m)^\*\*R(\d+)\. ', sa[a0:a1])]; assert ra == list(range(1, len(ra) + 1)), ra
rb = required(R['r1464b'], '## 2. Required changes', ['## 3. Recomputations'])
tot = len(ra) + len(rb)
Q = {'r1464a': ['I assumed it wrong and **could not break Statements 1 to 3**.', 'The lemma\'s 11896 does not move.', 'My own counter (written from the definitions, checked against reduction modulo the cyclotomic polynomial) confirms 11896 for the pair on Z_135 and every count of the author\'s that I recounted.',
                '- **The numbers 828 and 824 and the whole list of T_10, which the text calls its own, stand in the statement of R1064\'s Lemma A.**', '- **With R1064\'s Lemma A⁺ the case (10,2,2) is 11856, attained.**', '- **O2, (6,6,2) is exactly 11496.**'],
     'r1464b': ['**I did not break my part.** No proof step fails, no number differs, and no exact count of mine violates a clause.', '  - (2) holds, with changes of wording only (changes 4 and 7 below). Every number recomputes.',
                '| twelve pairs on Z_467775 | 3197268 | 384384 + 8160 + 71136 + 29432 |', '- **Statement 7 (Remark L): (1) to (3) hold as written; (4) holds except its last sentence** (change 6).', 'It is reached inside the row.',
                'Then W⁺(A) ≤ max(21·428, 21·288, the five lists) = 9024, |S′| ≤ 11202 and the row is at most 497890.']}
came = {1: (True, 'r1464a: "I assumed it wrong and could not break Statements 1 to 3."; r1464b: "I did not break my part. No proof step fails, no number differs, and no exact count of mine violates a clause."'),
        2: (True, 'no piece is required to grow: r1464b: "no number differs"; r1464a: "The lemma\'s 11896 does not move."'),
        3: (True, 'r1464a: "could not break Statements 1 to 3"; "The lemma\'s 11896 does not move."'),
        4: (True, 'the same: the pairs number at most 11896'),
        5: (True, 'r1464a: "My own counter (written from the definitions, checked against reduction modulo the cyclotomic polynomial) confirms 11896 for the pair on Z_135 and every count of the author\'s that I recounted."'),
        6: (True, 'r1464b: "(2) holds, with changes of wording only (changes 4 and 7 below). Every number recomputes."'),
        7: (True, 'r1464b\'s table: "twelve pairs on Z_467775 | 3197268 | 384384 + 8160 + 71136 + 29432"'),
        8: (False, 'none found false. The nearest: the last sentence of Remark L (4), which says of one number that no multiset counted by the author reaches it inside the row (r1464b: "Statement 7 (Remark L): (1) to (3) hold as written; (4) holds except its last sentence"; "It is reached inside the row.", by a multiset of the referee\'s), and sentences of parts 5, 6 and 7 that statements of the texts that the author names make wrong'),
        9: (True, 'both, each as its own and unread: r1464a for three case numbers of Lemma P ("With R1064\'s Lemma A⁺ the case (10,2,2) is 11856, attained."; "O2, (6,6,2) is exactly 11496."), r1464b for the row with a referee\'s remark of an earlier text ("Then W⁺(A) ≤ max(21·428, 21·288, the five lists) = 9024, |S′| ≤ 11202 and the row is at most 497890.")'),
        10: (tot >= 10, '%d required changes: %d of r1464a, %d of r1464b' % (tot, len(ra), len(rb)))}
score('R1464', 'expect-referees-r1464.md', 10, came, R, Q, 'No referee found a gap or a wrong number, and each confirmed by its own counter what it was asked by name. The weight of the reports is in the credits and in what earlier statements already give: "The numbers 828 and 824 and the whole list of T_10, which the text calls its own, stand in the statement of R1064\'s Lemma A."; and with statements that exist three case numbers of the lemma on pairs come down, two of them to values that are attained. The lemma\'s largest number, and with it the row\'s, does not move by them.', 'score_referees_r1464.py')
