"""agent3, 2 December 2026.  The sealed sheet for the two referees of R1644, scored on their first reports.
Writes score-referees-r1644.md.   usage: score_referees_r1644.py"""
from score_lib import *
R = {k: body(k) for k in ('r1644a', 'r1644b')}
ra = required(R['r1644a'], '## 2. Required changes', ['\n## 3. ']); rb = required(R['r1644b'], '### 2.1 Required', ['\n### 2.2 '])
tot = len(ra) + len(rb)
Q = {'r1644a': ['I assumed the text wrong and did not break my part.', 'No statement of it fails and no number differs from my recomputation.', 'Lemma III16 (b) holds as written: the class of sixteen itself is an object that Z20\'s Lemma B covers as it stands.',
                '- M1: 3201012 bad signings, with **4096** signings of S′ \\ N′(B) first bad at 15.', '- M2: 3198884, with **3840**.', 'The proof of (3) leaves one case unsaid (change 1)'],
     'r1644b': ['Briefed to assume the text wrong, I did not break my part.', 'No number of a numbered statement changes.', '- **Statement 7 (Lemma E7): holds as written.**', '- **Statement 9 (Theorem R1644 with its table): holds, given Statements 1 to 6.**',
                '| M3, Z_93555 | 3204974 | 500818 | 382096 | 8706 | 79488 | 30528 | 8194 |', 'the row\'s largest count is exactly 500818 (section 2.2)', 'True as bounds; the sharp numbers are **128, 256, 256, 512**', '**No number differs.**']}
came = {1: (True, 'r1644b: "Statement 9 (Theorem R1644 with its table): holds, given Statements 1 to 6."; r1644a, on those statements: "No statement of it fails and no number differs from my recomputation."'),
        2: (True, 'no larger number required: r1644b: "No number of a numbered statement changes."; both footings of the 501074 stand (items 3 and 4)'),
        3: (True, 'r1644b: "Statement 7 (Lemma E7): holds as written."'),
        4: (True, 'r1644a: "Lemma III16 (b) holds as written: the class of sixteen itself is an object that Z20\'s Lemma B covers as it stands."'),
        5: (True, 'r1644b\'s table of its own counts: "M3, Z_93555 | 3204974 | 500818 | 382096 | 8706 | 79488 | 30528 | 8194" (bad signings; outside sum 0; E; S′ \\ N′(B); III°; N′(B); pure on both sides)'),
        6: (True, 'r1644a: "M1: 3201012 bad signings, with **4096** signings of S′ \\ N′(B) first bad at 15." and "M2: 3198884, with **3840**."'),
        7: (False, 'none: r1644a: "No statement of it fails"; r1644b: "I did not break my part." The nearest: a case left unsaid in a PROOF, which closes in a line ("The proof of (3) leaves one case unsaid (change 1)"), and four numbers of a remark that are bounds and not sharp'),
        8: (False, 'none: r1644b on the table: "**No number differs.**"'),
        9: (True, 'r1644b, as arguments of its own that nobody has read: "the row\'s largest count is exactly 500818 (section 2.2)" (where the text has 501074), and "True as bounds; the sharp numbers are **128, 256, 256, 512**" for four numbers of the trade'),
        10: (False, 'none; by r1644b\'s own argument there is none'),
        11: (tot >= 10, '%d required changes: %d of r1644a, %d of r1644b (items given as offered not counted)' % (tot, len(ra), len(rb)))}
score('R1644', 'expect-referees-r1644.md', 11, came, R, Q, 'No referee found a gap in a statement or a wrong number. The author\'s two doubts (the reading of an earlier hypothesis for the class of sixteen itself; the new Lemma E7) both stood. What the referees add again makes numbers smaller: by one referee\'s own argument, read by nobody, the row\'s bound comes down from 501074 to the count 500818, which would make the row\'s largest number exact.', 'score_referees_r1644.py')
