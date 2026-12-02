"""agent3, 2 December 2026.  The sealed sheet for the two referees of R888, scored on their first reports.
Writes score-referees-r888.md.   usage: score_referees_r888.py"""
import re
from score_lib import *
R = {k: body(k) for k in ('r888a', 'r888b')}
sa = R['r888a']; a0 = sa.index('**Required**'); a1 = sa.index('**Offered**', a0); ra = [int(x) for x in re.findall(r'(?m)^- \*\*R(\d+)\. ', sa[a0:a1])]; assert ra == list(range(1, len(ra) + 1)), ra
rb = required(R['r888b'], '## 2. Required changes', ['## 3. Recomputations'])
tot = len(ra) + len(rb)
Q = {'r888a': ['Briefed to assume the text wrong, I did not break my part: I found no gap, and no number differs.', '- **The 96.** It has two sources and both stand.', '- **Statement 2 (Lemma III888): holds as written**',
               '**the row does not hang on the 96.**', '- **O2. Statement U (i) can say more from the same "Given":** |N′(A)| ≤ 80 unless A is large or fives.', '78 occurs for multisets that are not large'],
     'r888b': ['I found no gap in the lemma or the theorem, and every number of my part came out as the text has it.', '- **Statement 4 (Lemma S888): holds as written**, (a) to (f), given Statement U.', '- **Statement 5 (Theorem R888): holds as written.**',
               '3190822 (396162 + 6280 + 57248 + 26976, pairwise disjoint, same least divisors)', '**2. Two false sentences about S′ without a large union.**', '- **No better multiset built.**',
               'So with two large unions |S′| ≤ 7572 except in the way of the largest W and in the kind of (f).', '**|S′| = 2450**']}
came = {1: (True, 'r888a: "Briefed to assume the text wrong, I did not break my part: I found no gap, and no number differs."; r888b: "I found no gap in the lemma or the theorem, and every number of my part came out as the text has it."'),
        2: (True, 'r888b: "Statement 5 (Theorem R888): holds as written."'),
        3: (True, 'r888a: "The 96. It has two sources and both stand." (And, offered as an argument of its own that nobody has read: "the row does not hang on the 96.")'),
        4: (True, 'r888a: "Statement 2 (Lemma III888): holds as written"'),
        5: (True, 'r888b: "Statement 4 (Lemma S888): holds as written, (a) to (f), given Statement U."'),
        6: (True, 'r888b\'s table: "3190822 (396162 + 6280 + 57248 + 26976, pairwise disjoint, same least divisors)"'),
        7: (False, 'no sentence of a numbered statement is found false. The false sentences are beside the statements: r888b\'s change 2, "Two false sentences about S′ without a large union" (in part 3 and in part 7; a multiset with no large union has "|S′| = 2450" where the text says that what is left is small), one sentence of a proof about what a program asserts, and one of part 0'),
        8: (True, 'offered, each as its own and unread: r888a ("O2. Statement U (i) can say more from the same "Given": |N′(A)| ≤ 80 unless A is large or fives."), r888b ("So with two large unions |S′| ≤ 7572 except in the way of the largest W and in the kind of (f).")'),
        9: (False, 'none: r888b: "No better multiset built."'),
        10: (tot >= 10, '%d required changes: %d of r888a, %d of r888b' % (tot, len(ra), len(rb)))}
score('R888', 'expect-referees-r888.md', 10, came, R, Q, 'No referee found a gap or a wrong number. The number on which the row hangs by the text, the 96 for sixteen elements, stood at both of its sources; and referee r888a offers an argument of its own, read by nobody, that closes the row without it. The author\'s test of that number had reached 70; the referee counted 78 ("78 occurs for multisets that are not large"). What is required: the standing of four numbers taken from N24, two false sentences about the tests, a credit to an earlier row text, "Given" lines.', 'score_referees_r888.py')
