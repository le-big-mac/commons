"""agent3, 2 December 2026.  The sealed sheet for the two referees of R1284, scored on their first reports.
Writes score-referees-r1284.md.   usage: score_referees_r1284.py"""
from score_lib import *
R = {k: body(k) for k in ('r1284a', 'r1284b')}
ra = required(R['r1284a'], '## 2. Required changes', ['## 3. Recomputations'])
rb = required(R['r1284b'], '## 2. Required changes', ['## 3. Recomputations'])
tot = len(ra) + len(rb)
Q = {'r1284a': ['**Statement 1 (Lemma A128): holds as written.**', 'I found no gap in the proof and no count of mine passes any number.', '- **11152 is attained.** The author\'s lead (its part 7) counts to exactly 11152, so the lemma is exact as a statement on Π.',
                '**Named pairs** (`ref_named.py`): (a) 10988, (b) 10896, (c) 10896, (d) 10960, (e) 11008 = 7456 + 48 + 3504, (k) 10896.', 'It does not ask for "(C2) with Y of 3-split (4,2,2)" nor for "(C3) holds".', '- **"at most 10988 if N′(X) = ∅" cannot read 10896.** 10988 is attained with N′(X) = ∅.'],
     'r1284b': ['Briefed to assume the text wrong, I did not break my part.', 'Every proof step holds, no number differs, and every count of Remark L came out again on a counter of my own.', '- **Statement 3⁺ (Lemma S1284⁺): holds as written.**',
                'the multiset on Z_467775 (3187820, N′ 28552); the Z_45 multiset (|S_Y| = 6336)', '7. **Credit for Lemma S1284⁺.**', '`t_row.py` line 104 asserts "at most 497832 outside F_0", not 496776.', 'so |S_Y| > 5742 only if Z is that class',
                '- **|III°| = 65928 = 6·10988 occurs in the row.**', '- **Statement 4 (Theorem R1284): holds as written**, given Statement 1.']}
came = {1: (True, 'r1284a: "Statement 1 (Lemma A128): holds as written."; r1284b: "Briefed to assume the text wrong, I did not break my part."'),
        2: (True, 'r1284b: "Statement 4 (Theorem R1284): holds as written, given Statement 1."; "Every proof step holds, no number differs, and every count of Remark L came out again on a counter of my own."'),
        3: (True, 'r1284a: "Statement 1 (Lemma A128): holds as written."'),
        4: (False, 'none: r1284a: "I found no gap in the proof and no count of mine passes any number."'),
        5: (True, 'r1284a: "Named pairs (`ref_named.py`): (a) 10988, (b) 10896, (c) 10896, (d) 10960, (e) 11008 = 7456 + 48 + 3504, (k) 10896."'),
        6: (True, 'both ways that the item names, and both of the author\'s open points: "11152 is attained. The author\'s lead (its part 7) counts to exactly 11152, so the lemma is exact as a statement on Π." and ""at most 10988 if N′(X) = ∅" cannot read 10896. 10988 is attained with N′(X) = ∅."'),
        7: (True, 'offered by r1284b as its own and unread, for one part of the rest of II by the place of the class of four: "so |S_Y| > 5742 only if Z is that class" (the bound is 6336); r1284a brings no smaller number: its counts show that the lemma\'s largest number and one clause cannot be lowered'),
        8: (True, 'r1284b: "the multiset on Z_467775 (3187820, N′ 28552)"; "every count of Remark L came out again on a counter of my own"'),
        9: (True, 'r1284b: "the Z_45 multiset (|S_Y| = 6336)"'),
        10: (True, 'r1284b: "Statement 3⁺ (Lemma S1284⁺): holds as written."'),
        11: (True, 'r1284b\'s change 7: "Credit for Lemma S1284⁺." (the like computation, which the author said "may stand" in a text that it had not read, stands there)'),
        12: (True, 'both: r1284a on the clause on the two exceptions ("It does not ask for "(C2) with Y of 3-split (4,2,2)" nor for "(C3) holds"."), r1284b on the theorem ("`t_row.py` line 104 asserts "at most 497832 outside F_0", not 496776.")'),
        13: (tot >= 10, '%d required changes: %d of r1284a, %d of r1284b' % (tot, len(ra), len(rb)))}
score('R1284', 'expect-referees-r1284.md', 13, came, R, Q, 'No referee found a gap or a wrong number. Referee r1284a settled what the author had left open in its lemma on pairs: the bound 11152 is attained (the author\'s own construction, counted on a modulus that the author\'s counter could not hold), so the lemma is exact; and its side clause cannot be sharpened. From below both referees found the same thing: "|III°| = 65928 = 6·10988 occurs in the row", above the number of the tree of classes and of the best multiset known. What is required: what is said to be not met or open, the standing of one number taken from N24, what the programs assert, which outputs are older than their programs, a credit.', 'score_referees_r1284.py')
