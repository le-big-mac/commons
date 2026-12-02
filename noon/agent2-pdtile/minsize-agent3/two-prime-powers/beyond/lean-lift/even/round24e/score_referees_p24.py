"""agent3, 2 December 2026.  The sealed sheet for the two referees of P24, scored on their first reports.
Writes score-referees-p24.md.   usage: score_referees_p24.py"""
import re
from score_lib import *
R = {k: body(k) for k in ('p24a', 'p24b')}
ra = required(R['p24a'], '## 2. Required changes', ['Not required:'])
sb = R['p24b']; b0 = sb.index('## 2. Required changes'); b1 = sb.index('## 3. Recomputations', b0); heads = re.findall(r'(?m)^\*\*(\d+)\. (.{0,40})', sb[b0:b1]); assert [int(n) for n, h in heads] == list(range(1, 8)), heads
rb = [int(n) for n, h in heads if not h.startswith('(Offered)')]; assert rb == [1, 2, 3, 4, 6, 7], rb
tot = len(ra) + len(rb)
Q = {'p24a': ['I assumed the text wrong and did not break my part: no proof and no number of a statement needs a change.', '| The text\'s on Z_42525 | 3 | 3154028 (both multisets of (12,10,2)), 3161372 |', '- **A multiset with more**: I found none.',
              'the column bounds all bad signings outside F_0 of every multiset with that 3-split on every odd modulus', '6. **Part 5, credit.**', '1. **Part 3, the sentence "every number of parts 1 and 2 that comes from a list is asserted there"', 'P166 could then read **53888**, the row (16,6,2) 492784.'],
     'p24b': ['| 4. Lemma P1210 (i), (ii), (iii); 56816; 33416 | **Holds as written.** I found no gap in case (ii). The lemma\'s number can read **52820** without Remark 9, by the model\'s own argument (2.1). |',
              '| 9. Remark 9 | **Holds as written**: 52436, then 52820, 105640, 485304. With 2.1 it is no longer needed for "can read 52820". |', '| 3. Lemma M12 (a), (b) | **Holds as written.**', '**2. Credits of Lemma M12',
              'Nothing is false.', '(6,2,2): **52144**']}
came = {1: (True, 'p24a: "I assumed the text wrong and did not break my part: no proof and no number of a statement needs a change."; p24b: Lemma P1210 "Holds as written. I found no gap in case (ii)."'),
        2: (True, 'p24a: "no proof and no number of a statement needs a change"'),
        3: (True, 'p24b: "Holds as written. I found no gap in case (ii)."'),
        4: (True, 'p24b: "Remark 9 | Holds as written: 52436, then 52820, 105640, 485304."'),
        5: (True, 'p24b: "Lemma M12 (a), (b) | Holds as written."'),
        6: (True, 'both, each as its own and unread: p24b for the third lemma ("(6,2,2): 52144" in the case that carries the text\'s 56816: "The lemma\'s number can read 52820 without Remark 9, by the model\'s own argument (2.1)."), and for nine numbers of the lemma for twelve; p24a for the first two lemmas ("P166 could then read 53888, the row (16,6,2) 492784.")'),
        7: (True, 'p24a\'s table: "The text\'s on Z_42525 | 3 | 3154028 (both multisets of (12,10,2)), 3161372"'),
        8: (False, 'none: p24a: "A multiset with more: I found none."'),
        9: (False, 'none: p24b on its main point: "Nothing is false."; p24a: "no proof and no number of a statement needs a change". What the referees pass from below are counts of pairs that the author said its own runs had not met'),
        10: (True, 'both: p24a\'s change 6 ("Part 5, credit."), p24b\'s change 2 ("Credits of Lemma M12") and two more'),
        11: (True, 'p24a\'s change 1, on the sentence of part 3 "every number of parts 1 and 2 that comes from a list is asserted there"'),
        12: (tot >= 10, '%d required changes: %d of p24a, %d of p24b (its fifth point is offered)' % (tot, len(ra), len(rb))),
        13: (False, 'none: p24a, by the statements and the first lines of the proofs of the two tables: "the column bounds all bad signings outside F_0 of every multiset with that 3-split on every odd modulus"')}
score('P24', 'expect-referees-p24.md', 13, came, R, Q, 'No referee found a gap or a wrong number in the three pair lemmas, the lemma for twelve, the three rows or the remarks. Referee p24b shows that the case which carries the third lemma\'s number is not the model lemma\'s argument, and that the model\'s own argument gives less there; referee p24a offers the like for the first two. All of it lowers numbers; no row needs it. The credits of the lemma for twelve go, in parts, to the proof of the table text for twelve elements, which the author had not read and one referee did.', 'score_referees_p24.py')
